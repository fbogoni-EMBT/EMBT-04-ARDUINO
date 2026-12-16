/*
 * Project  : Corso Programmazione Arduino - Lezione 2
 * File     : AR03_lettura_vdist.ino
 * Title    : Arduino legge V_dist
 * Author   : Fabrizio Bogoni (Bosmart)
 * Date     : 2026-12-14
 * Revision : 00
 * Hardware : Arduino UNO R4 WiFi
 * Notes    : Collegamenti (Arduino alimentata da USB, progetto dal modulo MB102):
 *              A1   <- V_dist (uscita di U2A, pin 1, esercitazione ES09)
 *              GND  <-> GND del progetto (binario - della breadboard)
 *              NON collegare il pin 5V di Arduino al +5 V del MB102.
 *
 *            Ogni 200 ms stampa sul monitor seriale (115200 baud):
 *              N  = valore letto dall'ADC
 *              V  = tensione calcolata da N
 *              d  = distanza stimata dalla taratura di ES09 (2,60 V a 100 cm)
 *
 *            Prima della prova misurare con il multimetro la tensione sul pin 5V
 *            e scriverla in V_REF: e' il riferimento dell'ADC.
 */

const int   PIN_VDIST       = A1;
const int   BIT_ADC         = 10;       // 10 (predefinito) oppure 14
const float V_REF           = 5.00;     // [V] sostituire con il valore misurato sul pin 5V
const float V_FONDO_SCALA   = 2.60;     // [V] V_dist a 100 cm (taratura di ES09)
const float D_FONDO_SCALA   = 100.0;    // [cm]
const unsigned long PERIODO_STAMPA_MS = 200;

const long N_MAX = (1L << BIT_ADC);     // 2^n: 1024 a 10 bit, 16384 a 14 bit

void setup() {
  Serial.begin(115200);
  analogReadResolution(BIT_ADC);        // risoluzione dell'ADC della RA4M1
  Serial.println("N\tV [V]\td [cm]");   // intestazione: si importa in un foglio di calcolo
}

void loop() {
  int n = analogRead(PIN_VDIST);                      // tensione -> numero
  float v = n * V_REF / N_MAX;                        // numero -> tensione
  float d = v * D_FONDO_SCALA / V_FONDO_SCALA;        // tensione -> distanza (relazione lineare)

  Serial.print(n);
  Serial.print('\t');
  Serial.print(v, 3);                                 // 3 decimali: risoluzione al mV
  Serial.print('\t');
  Serial.println(d, 1);

  delay(PERIODO_STAMPA_MS);
}
