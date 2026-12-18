<?php
/*
 * Project  : Corso Programmazione Arduino - Christmas Arduino Contest
 * File     : api.php
 * Title    : Server della votazione a turni (voti da 0 a 5, timer)
 * Author   : Fabrizio Bogoni (Bosmart)
 * Date     : 2026-12-18
 * Revision : 03
 * Hardware : web server con PHP 7.4 o successivo
 * Notes    : cambiare ADMIN_PASSWORD prima dell'uso.
 *            REV01: il docente sceglie il gruppo appena esibito; gli altri studenti danno
 *            un voto da 0 a 5 per categoria entro TIMER secondi (predefinito 20).
 *            REV02: azione resetVotes (cancella voti e turni, tiene gruppi, categorie e timer).
 *            REV03: carico ridotto per hosting condiviso: lettura con lock condiviso,
 *            stato con ETag (risposta 304 se non cambia), ora del server nell'header X-Now.
 *            I dati stanno in data/voti.json.php: la cartella data deve essere scrivibile.
 */

const ADMIN_PASSWORD = 'natale2026';
const DATA_DIR  = __DIR__ . '/data';
const DATA_FILE = DATA_DIR . '/voti.json.php';      // .php: se aperto dal browser non mostra nulla
const GUARD     = "<?php http_response_code(403); exit; ?>\n";
const DEF_CATS  = ['Effetto più natalizio', 'Più a tempo con la musica', 'Effetto più creativo', 'Taratura migliore'];
const TOLLERANZA = 2;                               // [s] ritardo di rete accettato a fine timer

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function fail($msg, $code = 400) { http_response_code($code); echo json_encode(['error' => $msg]); exit; }
function fresh() { return ['groups' => [], 'cats' => DEF_CATS, 'timer' => 20, 'current' => null, 'rounds' => [], 'votes' => [], 'shown' => false]; }

if (!is_dir(DATA_DIR) && !@mkdir(DATA_DIR, 0775, true)) fail('Impossibile creare la cartella data', 500);
$in = json_decode(file_get_contents('php://input'), true) ?: [];
$action = $_GET['action'] ?? ($in['action'] ?? 'state');
$readOnly = in_array($action, ['state', 'admin'], true);  // le letture non bloccano le altre letture
$fp = @fopen(DATA_FILE, 'c+');
if (!$fp) fail('Impossibile scrivere in data/voti.json.php', 500);
flock($fp, $readOnly ? LOCK_SH : LOCK_EX);
$raw = stream_get_contents($fp);
if (strpos($raw, GUARD) === 0) $raw = substr($raw, strlen(GUARD));
$S = $raw ? json_decode($raw, true) : null;
if (!is_array($S) || !isset($S['rounds'])) $S = fresh();
$now = microtime(true);

function store($fp, $S) { ftruncate($fp, 0); rewind($fp); fwrite($fp, GUARD . json_encode($S, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT)); fflush($fp); }
function people($S) { $p = []; foreach ($S['groups'] as $gi => $g) foreach ($g['members'] as $m) $p[] = ['name' => $m, 'group' => $gi]; return $p; }
function voters($S, $gi) { return array_values(array_filter(people($S), fn($p) => $p['group'] !== $gi)); }
function results($S) {
  $out = [];
  foreach ($S['groups'] as $gi => $g) {
    $vs = $S['votes'][$gi] ?? [];
    $n = count($vs);
    $avg = array_fill(0, count($S['cats']), 0);
    foreach ($vs as $sc) foreach ($sc as $ci => $x) if (isset($avg[$ci])) $avg[$ci] += $x;
    if ($n) $avg = array_map(fn($x) => round($x / $n, 2), $avg);
    $out[] = ['name' => $g['name'], 'voted' => isset($S['rounds'][$gi]), 'n' => $n,
              'expected' => count(voters($S, $gi)), 'avg' => $avg, 'tot' => round(array_sum($avg), 2)];
  }
  return $out;
}
function publicState($S, $now) {
  $cur = null;
  if ($S['current'] !== null && isset($S['rounds'][$S['current']])) {
    $gi = $S['current']; $r = $S['rounds'][$gi];
    $cur = ['group' => $gi, 'name' => $S['groups'][$gi]['name'], 'end' => $r['end'],
            'duration' => $r['end'] - $r['start'], 'voted' => array_keys($S['votes'][$gi] ?? []),
            'expected' => count(voters($S, $gi))];
    if ($now !== null) $cur['remaining'] = max(0, $r['end'] - $now);   // solo per il docente
  }
  return ['cats' => $S['cats'], 'timer' => $S['timer'], 'current' => $cur,
    'groups' => array_map(fn($g) => ['name' => $g['name']], $S['groups']), 'people' => people($S)];
}

header('X-Now: ' . sprintf('%.3f', $now));

if ($action === 'state') {                          // stato pubblico: 304 se non e' cambiato
  $body = json_encode(publicState($S, null));
  flock($fp, LOCK_UN); fclose($fp);
  $etag = '"' . md5($body) . '"';
  header('ETag: ' . $etag);
  if (trim($_SERVER['HTTP_IF_NONE_MATCH'] ?? '') === $etag) { http_response_code(304); exit; }
  echo $body; exit;
}

if ($action === 'vote') {
  $gi = $S['current'];
  if ($gi === null || !isset($S['rounds'][$gi])) fail('Nessuna votazione in corso.');
  if ($now > $S['rounds'][$gi]['end'] + TOLLERANZA) fail('Tempo scaduto.');
  if (($in['group'] ?? null) !== $gi) fail('La votazione è passata a un altro gruppo.');
  $who = trim((string)($in['who'] ?? ''));
  $me = null; foreach (people($S) as $p) if ($p['name'] === $who) $me = $p;
  if (!$me) fail('Nome non trovato.');
  if ($me['group'] === $gi) fail('Non puoi votare il tuo gruppo.');
  if (isset($S['votes'][$gi][$who])) fail('Hai già votato questo gruppo.');
  $sc = $in['scores'] ?? null;
  if (!is_array($sc) || count($sc) !== count($S['cats'])) fail('Dai un voto a ogni categoria.');
  foreach ($sc as $x) if (!is_int($x) || $x < 0 || $x > 5) fail('I voti vanno da 0 a 5.');
  $S['votes'][$gi][$who] = array_values($sc);
  store($fp, $S); echo json_encode(['ok' => true]); exit;
}

// ---- azioni del docente ----
if (!hash_equals(ADMIN_PASSWORD, (string)($in['password'] ?? ''))) fail('Password errata.', 403);
$started = count($S['rounds']) > 0;

switch ($action) {
  case 'admin': break;
  case 'setGroups':
    if ($started) fail('Le votazioni sono iniziate: azzera prima di cambiare i gruppi.');
    $groups = []; $seen = [];
    foreach (($in['groups'] ?? []) as $g) {
      $name = trim((string)($g['name'] ?? ''));
      $mem = array_values(array_filter(array_map(fn($m) => trim((string)$m), $g['members'] ?? []), 'strlen'));
      if ($name === '' || !$mem) fail('Ogni gruppo ha un nome e almeno un componente.');
      if (count($mem) > 3) fail("Il gruppo $name ha più di 3 componenti.");
      foreach ($mem as $m) { $k = mb_strtolower($m); if (isset($seen[$k])) fail("$m compare in due gruppi."); $seen[$k] = 1; }
      $groups[] = ['name' => $name, 'members' => $mem];
    }
    $S['groups'] = $groups; break;
  case 'setCats':
    if ($started) fail('Le votazioni sono iniziate: azzera prima di cambiare le categorie.');
    $c = array_values(array_filter(array_map(fn($x) => trim((string)$x), $in['cats'] ?? []), 'strlen'));
    if (!$c) fail('Serve almeno una categoria.');
    $S['cats'] = $c; break;
  case 'setTimer':
    $t = (int)($in['value'] ?? 20);
    if ($t < 5 || $t > 120) fail('Il timer va da 5 a 120 secondi.');
    $S['timer'] = $t; break;
  case 'start':                                     // avvia (o ripete) il voto di un gruppo
    $gi = $in['group'] ?? null;
    if (!is_int($gi) || !isset($S['groups'][$gi])) fail('Gruppo non valido.');
    $S['rounds'][$gi] = ['start' => $now, 'end' => $now + $S['timer']];
    $S['votes'][$gi] = [];
    $S['current'] = $gi; break;
  case 'stop':                                      // chiude subito il voto in corso
    if ($S['current'] !== null) $S['rounds'][$S['current']]['end'] = min($S['rounds'][$S['current']]['end'], $now);
    break;
  case 'show':  $S['shown'] = (bool)($in['value'] ?? false); break;
  case 'resetVotes': $S['rounds'] = []; $S['votes'] = []; $S['current'] = null; $S['shown'] = false; break;
  case 'reset': $S = fresh(); break;
  default: fail('Azione sconosciuta.');
}
if ($action !== 'admin') store($fp, $S);
// JSON: rounds e votes hanno chiavi numeriche, si mandano come oggetti
echo json_encode(publicState($S, $now) + ['admin' => true, 'groupsFull' => $S['groups'], 'shown' => $S['shown'],
  'results' => results($S)]);
