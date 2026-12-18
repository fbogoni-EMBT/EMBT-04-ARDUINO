<?php
/*
 * Project  : Corso Programmazione Arduino - Christmas Arduino Contest
 * File     : api.php
 * Title    : Server della votazione (gruppi, voti, classifica)
 * Author   : Fabrizio Bogoni (Bosmart)
 * Date     : 2026-12-17
 * Revision : 00
 * Hardware : web server con PHP 7.4 o successivo
 * Notes    : cambiare ADMIN_PASSWORD prima dell'uso.
 *            I dati stanno in data/voti.json.php: la cartella data deve essere scrivibile dal server.
 */

const ADMIN_PASSWORD = 'natale2026';
const DATA_DIR  = __DIR__ . '/data';
const DATA_FILE = DATA_DIR . '/voti.json.php';          // .php: se aperto dal browser non mostra nulla
const GUARD     = "<?php http_response_code(403); exit; ?>\n";
const DEF_CATS  = ['Effetto più natalizio', 'Più a tempo con la musica', 'Effetto più creativo', 'Taratura migliore'];

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function fail($msg, $code = 400) { http_response_code($code); echo json_encode(['error' => $msg]); exit; }

if (!is_dir(DATA_DIR) && !@mkdir(DATA_DIR, 0775, true)) fail('Impossibile creare la cartella data', 500);
$fp = @fopen(DATA_FILE, 'c+');
if (!$fp) fail('Impossibile scrivere in data/voti.json.php', 500);
flock($fp, LOCK_EX);
$raw = stream_get_contents($fp);
if (strpos($raw, GUARD) === 0) $raw = substr($raw, strlen(GUARD));
$S = $raw ? json_decode($raw, true) : null;
if (!is_array($S)) $S = ['groups' => [], 'cats' => DEF_CATS, 'votes' => [], 'open' => false, 'shown' => false];

function store($fp, $S) { ftruncate($fp, 0); rewind($fp); fwrite($fp, GUARD . json_encode($S, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT)); fflush($fp); }
function people($S) { $p = []; foreach ($S['groups'] as $gi => $g) foreach ($g['members'] as $m) $p[] = ['name' => $m, 'group' => $gi]; return $p; }
function hasVoted($S, $who) { foreach ($S['votes'] as $v) if (mb_strtolower($v['who']) === mb_strtolower($who)) return true; return false; }
function results($S) {
  $out = [];
  foreach ($S['groups'] as $gi => $g) {
    $per = array_fill(0, count($S['cats']), 0);
    foreach ($S['votes'] as $v) foreach ($v['picks'] as $ci => $pg) if ($pg === $gi && isset($per[$ci])) $per[$ci]++;
    $voters = 0; foreach ($S['votes'] as $v) if (!in_array($v['who'], $g['members'], true)) $voters++;
    $tot = array_sum($per);
    $out[] = ['name' => $g['name'], 'per' => $per, 'tot' => $tot, 'pct' => $voters ? $tot / ($voters * count($S['cats'])) : 0];
  }
  return $out;
}
function publicState($S) {
  return ['open' => $S['open'], 'cats' => $S['cats'],
    'groups' => array_map(fn($g) => ['name' => $g['name']], $S['groups']),
    'people' => array_map(fn($p) => $p + ['voted' => hasVoted($S, $p['name'])], people($S)),
    'count' => count($S['votes'])];
}

$in = json_decode(file_get_contents('php://input'), true) ?: [];
$action = $_GET['action'] ?? ($in['action'] ?? 'state');

if ($action === 'state') { echo json_encode(publicState($S)); exit; }

if ($action === 'vote') {
  if (!$S['open']) fail('La votazione è chiusa.');
  $who = trim((string)($in['who'] ?? ''));
  $me = null; foreach (people($S) as $p) if ($p['name'] === $who) $me = $p;
  if (!$me) fail('Nome non trovato.');
  if (hasVoted($S, $who)) fail('Hai già votato.');
  $picks = $in['picks'] ?? null;
  if (!is_array($picks) || count($picks) !== count($S['cats'])) fail('Scegli un gruppo in ogni categoria.');
  foreach ($picks as $pg) {
    if (!is_int($pg) || !isset($S['groups'][$pg])) fail('Gruppo non valido.');
    if ($pg === $me['group']) fail('Non puoi votare il tuo gruppo.');
  }
  $S['votes'][] = ['who' => $who, 'picks' => array_values($picks), 'at' => date('c')];
  store($fp, $S); echo json_encode(['ok' => true]); exit;
}

// ---- azioni del docente ----
if (!hash_equals(ADMIN_PASSWORD, (string)($in['password'] ?? ''))) fail('Password errata.', 403);

switch ($action) {
  case 'admin':
    break;
  case 'setGroups':
    if ($S['votes']) fail('Ci sono già voti: azzera prima di cambiare i gruppi.');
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
    if ($S['votes']) fail('Ci sono già voti: azzera prima di cambiare le categorie.');
    $c = array_values(array_filter(array_map(fn($x) => trim((string)$x), $in['cats'] ?? []), 'strlen'));
    if (!$c) fail('Serve almeno una categoria.');
    $S['cats'] = $c; break;
  case 'open':  $S['open'] = (bool)($in['value'] ?? false); break;
  case 'show':  $S['shown'] = (bool)($in['value'] ?? false); break;
  case 'undo':  array_pop($S['votes']); break;
  case 'reset': $S = ['groups' => [], 'cats' => DEF_CATS, 'votes' => [], 'open' => false, 'shown' => false]; break;
  default: fail('Azione sconosciuta.');
}
if ($action !== 'admin') store($fp, $S);
echo json_encode(publicState($S) + ['admin' => true, 'groupsFull' => $S['groups'], 'shown' => $S['shown'],
  'votes' => array_map(fn($v) => ['who' => $v['who'], 'at' => $v['at'] ?? ''], $S['votes']), 'results' => results($S)]);
