/*
 * Project  : Corso Programmazione Arduino - Christmas Arduino Contest
 * File     : XMAS_christmas_contest.ino
 * Title    : Matrice LED a ritmo di musica (scala lineare o logaritmica)
 * Author   : Fabrizio Bogoni (Bosmart)
 * Date     : 2026-12-17
 * Revision : 02
 * Hardware : Arduino UNO R4 WiFi + microfono Adafruit MAX4466 (guadagno regolabile)
 * Notes    : unisce CHRISTMAS_MATRIX_LED e CHRISTMAS_LOGARITMIC_MATRIX_LED (2025).
 *            REV01: PIN_LED rinominata PIN_LED_VOLUME (PIN_LED e' una macro del core R4).
 *            REV02: microfono MAX4466 alimentato a 3,3 V.
 *
 *            Collegamenti:
 *              MAX4466 VCC -> 3.3V (meno rumore; funziona anche a 5V)
 *              MAX4466 GND -> GND     MAX4466 OUT -> A0
 *              Guadagno 25x...125x: trimmer sul retro, si regola prima dei parametri.
 *
 *            Funzionamento (si ripete a ogni loop, circa 20 volte al secondo):
 *              1. ACQUISIZIONE : per FINESTRA_MS si legge A0 e si tengono minimo e massimo
 *              2. AMPIEZZA     : picco-picco = massimo - minimo - OFFSET_RUMORE
 *              3. LIVELLO      : l'ampiezza diventa un numero da 0 a 96 (LED della matrice),
 *                                con scala LINEARE oppure LOGARITMICA (vedi SCALA)
 *              4. COLPO        : se l'ampiezza supera di FATTORE_COLPO volte la media
 *                                recente, e' un "colpo" (battuta, campanella, cassa)
 *              5. EFFETTO      : disegnaEffetto() riempie frame[][] a partire da
 *                                livello e colpo           <-- QUI LAVORANO I GRUPPI
 *              6. USCITA       : il frame va sulla matrice, il LED di bordo segue il volume
 *
 *            Taratura: aprire il Serial Plotter (115200 baud) e regolare i parametri
 *            della sezione "PARAMETRI DA REGOLARE" guardando ampiezza, media e livello.
 *
 *            Regola del contest: l'AI si usa solo per creare nuovi effetti dentro
 *            disegnaEffetto(); acquisizione e taratura si fanno a mano.
 */

#include "Arduino_LED_Matrix.h"

// =====================================================================
//  PARAMETRI DA REGOLARE
// =====================================================================
const int PIN_MIC   = A0;           // uscita OUT del MAX4466
const int PIN_LED_VOLUME   = LED_BUILTIN;  // LED di bordo (D13), luminosita' = volume

const unsigned long FINESTRA_MS = 50;  // durata di ogni acquisizione [ms]
                                       //   piu' corta = piu' reattiva, piu' lunga = piu' stabile

const int OFFSET_RUMORE = 100;      // si toglie al picco-picco: elimina il rumore di fondo
                                    //   in silenzio l'ampiezza deve stare vicino a 0

// Scala della barra: 0 = LINEARE, 1 = LOGARITMICA
#define SCALA 0

// Scala LINEARE: ampiezza AMP_MIN -> 0 LED, AMP_MAX -> 96 LED
const int AMP_MIN = 20;             // sotto questo valore la matrice e' spenta
const int AMP_MAX = 400;            // da questo valore in su la matrice e' piena
                                    //   piu' basso = piu' sensibile

// Scala LOGARITMICA: log10(ampiezza) da LOG_MIN -> 0 LED a LOG_MAX -> 96 LED
//   log10(10) = 1, log10(100) = 2, log10(1000) = 3
const float LOG_MIN = 1.3;          // circa ampiezza 20
const float LOG_MAX = 2.6;          // circa ampiezza 400

// LED di bordo: ampiezza LED_MIN -> spento, LED_MAX -> massima luminosita'
const int LED_MIN = 50;             // soglia di silenzio
const int LED_MAX = 200;            // sensibilita'

// Rilevazione del colpo (battuta)
const float FATTORE_COLPO = 1.6;    // colpo se ampiezza > media * FATTORE_COLPO
                                    //   piu' basso = piu' colpi rilevati
const int   AMP_MIN_COLPO = 40;     // sotto questa ampiezza non si rilevano colpi
const float PESO_MEDIA    = 0.05;   // quanto in fretta la media segue la musica (0..1)

// Effetto mostrato: 0 = BARRA, 1 = ALBERO, 2 = STELLA; i gruppi aggiungono 3, 4, ...
#define EFFETTO 0

// =====================================================================
//  VARIABILI GLOBALI
// =====================================================================
ArduinoLEDMatrix matrix;

const int RIGHE   = 8;
const int COLONNE = 12;
uint8_t frame[RIGHE][COLONNE];      // frame[riga][colonna], riga 0 in alto, colonna 0 a sinistra

float mediaAmpiezza = 0;            // media mobile dell'ampiezza
unsigned long passo = 0;            // contatore dei loop: utile per animazioni

// =====================================================================
//  SETUP
// =====================================================================
void setup() {
  Serial.begin(115200);
  matrix.begin();
  pinMode(PIN_LED_VOLUME, OUTPUT);
}

// =====================================================================
//  LOOP
// =====================================================================
void loop() {
  // 1. ACQUISIZIONE: minimo e massimo in una finestra di FINESTRA_MS
  int segnaleMax = 0;
  int segnaleMin = 1023;
  unsigned long inizio = millis();
  while (millis() - inizio < FINESTRA_MS) {
    int campione = analogRead(PIN_MIC);
    if (campione > segnaleMax) segnaleMax = campione;
    if (campione < segnaleMin) segnaleMin = campione;
  }

  // 2. AMPIEZZA: picco-picco meno il rumore di fondo, mai negativa
  int ampiezza = segnaleMax - segnaleMin - OFFSET_RUMORE;
  if (ampiezza < 0) ampiezza = 0;

  // 3. LIVELLO: da 0 a 96 LED
  int livello = calcolaLivello(ampiezza);

  // 4. COLPO: ampiezza molto sopra la media recente
  bool colpo = (ampiezza > AMP_MIN_COLPO) && (ampiezza > mediaAmpiezza * FATTORE_COLPO);
  mediaAmpiezza = mediaAmpiezza + PESO_MEDIA * (ampiezza - mediaAmpiezza);

  // 5. EFFETTO: riempie frame[][]
  svuotaFrame();
  disegnaEffetto(livello, colpo);

  // 6. USCITA: matrice e LED di bordo
  matrix.renderBitmap(frame, RIGHE, COLONNE);
  int luminosita = constrain(map(ampiezza, LED_MIN, LED_MAX, 0, 255), 0, 255);
  analogWrite(PIN_LED_VOLUME, luminosita);

  // diagnostica per il Serial Plotter
  Serial.print("ampiezza:");  Serial.print(ampiezza);
  Serial.print(",media:");    Serial.print(mediaAmpiezza);
  Serial.print(",livello:");  Serial.print(livello);
  Serial.print(",colpo:");    Serial.println(colpo ? 100 : 0);

  passo++;
}

// =====================================================================
//  LIVELLO: ampiezza -> numero di LED da 0 a 96
// =====================================================================
int calcolaLivello(int ampiezza) {
  int livello = 0;
#if SCALA == 1
  // LOGARITMICA: l'orecchio percepisce il volume in modo logaritmico,
  // quindi i suoni deboli accendono gia' qualche LED e i forti non saturano subito
  if (ampiezza > 1) {                       // log10(0) non esiste
    float logVal = log10((float)ampiezza);
    livello = (int)((logVal - LOG_MIN) * 96.0 / (LOG_MAX - LOG_MIN));
  }
#else
  // LINEARE: LED accesi proporzionali all'ampiezza
  livello = map(ampiezza, AMP_MIN, AMP_MAX, 0, 96);
#endif
  return constrain(livello, 0, 96);
}

// =====================================================================
//  FUNZIONI DI DISEGNO (si possono usare negli effetti)
// =====================================================================
void svuotaFrame() {
  for (int r = 0; r < RIGHE; r++)
    for (int c = 0; c < COLONNE; c++)
      frame[r][c] = 0;
}

void accendi(int riga, int colonna) {       // ignora i punti fuori dalla matrice
  if (riga >= 0 && riga < RIGHE && colonna >= 0 && colonna < COLONNE)
    frame[riga][colonna] = 1;
}

// =====================================================================
//  EFFETTI                                  <-- PUNTO DI INGRESSO DEI GRUPPI
//  Ingressi: livello (0..96), colpo (true/false), passo (contatore dei loop)
//  Uscita  : frame[riga][colonna] = 1 accende il LED
// =====================================================================
void disegnaEffetto(int livello, bool colpo) {
#if EFFETTO == 0
  effettoBarra(livello);
#elif EFFETTO == 1
  effettoAlbero(livello, colpo);
#elif EFFETTO == 2
  effettoStella(livello, colpo);
#else
  effettoBarra(livello);                    // effetto dei gruppi: sostituire questa riga
#endif
}

// 0. BARRA (codice 2025): riempie la matrice colonna per colonna, da sinistra
void effettoBarra(int livello) {
  int contatore = 0;
  for (int c = 0; c < COLONNE; c++) {
    for (int r = 0; r < RIGHE; r++) {
      if (contatore < livello) frame[r][c] = 1;
      contatore++;
    }
  }
}

// 1. ALBERO: l'albero si accende dal basso in proporzione al volume,
//    sul colpo si accende la punta
void effettoAlbero(int livello, bool colpo) {
  int righeAccese = map(livello, 0, 96, 0, 7);   // righe 7 (tronco) .. 1
  accendi(7, 5); accendi(7, 6);                  // tronco sempre acceso
  for (int i = 1; i <= righeAccese; i++) {
    int r = 7 - i;                               // riga del ramo, dal basso
    int mezzaLarghezza = (r + 1) / 2;            // rami piu' larghi in basso
    for (int c = 5 - mezzaLarghezza; c <= 6 + mezzaLarghezza; c++) accendi(r, c);
  }
  if (colpo) { accendi(0, 5); accendi(0, 6); }   // puntale
}

// 2. STELLA: una stella al centro che si allarga col volume,
//    sul colpo si accendono i quattro angoli
void effettoStella(int livello, bool colpo) {
  int raggio = map(livello, 0, 96, 0, 5);
  for (int k = 0; k <= raggio; k++) {           // centro: righe 3-4, colonne 5-6
    accendi(3 - k, 5); accendi(3 - k, 6);        // su
    accendi(4 + k, 5); accendi(4 + k, 6);        // giu'
    accendi(3, 5 - k); accendi(4, 5 - k);        // sinistra
    accendi(3, 6 + k); accendi(4, 6 + k);        // destra
    accendi(3 - k, 5 - k); accendi(3 - k, 6 + k);// diagonali
    accendi(4 + k, 5 - k); accendi(4 + k, 6 + k);
  }
  if (colpo) { accendi(0, 0); accendi(0, 11); accendi(7, 0); accendi(7, 11); }
}
