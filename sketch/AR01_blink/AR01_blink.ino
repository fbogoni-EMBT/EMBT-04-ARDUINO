/*
 * Project  : Corso Programmazione Arduino - Lezione 1
 * File     : AR01_blink.ino
 * Title    : Blink: prevedo, misuro, spiego
 * Author   : Fabrizio Bogoni (Bosmart)
 * Date     : 2026-12-14
 * Revision : 00
 * Hardware : Arduino UNO R4 WiFi
 * Notes    : Il LED interno (LED_BUILTIN, pin D13) si accende e si spegne.
 *            Periodo previsto: 2 * RITARDO_MS.
 *            Misura: oscilloscopio sul pin D13, massa sul GND della scheda.
 *            Ripetere la misura con RITARDO_MS = 1000, 100, 10, 1.
 */

const unsigned long RITARDO_MS = 1000;  // da modificare a ogni misura

void setup() {
  pinMode(LED_BUILTIN, OUTPUT);         // D13 come uscita
}

void loop() {
  digitalWrite(LED_BUILTIN, HIGH);      // livello alto: LED acceso
  delay(RITARDO_MS);                    // la CPU resta ferma per RITARDO_MS
  digitalWrite(LED_BUILTIN, LOW);       // livello basso: LED spento
  delay(RITARDO_MS);
}
