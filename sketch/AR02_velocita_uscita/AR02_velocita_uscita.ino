/*
 * Project  : Corso Programmazione Arduino - Lezione 1
 * File     : AR02_velocita_uscita.ino
 * Title    : Quanto e' veloce un'uscita digitale?
 * Author   : Fabrizio Bogoni (Bosmart)
 * Date     : 2026-12-14
 * Revision : 00
 * Hardware : Arduino UNO R4 WiFi
 * Notes    : Il pin D8 viene commutato alla massima velocita' consentita da digitalWrite,
 *            senza ritardi. Con l'oscilloscopio su D8 si misurano frequenza, tempo alto
 *            e tempo basso.
 *            Il tempo basso risulta piu' lungo: include il ritorno all'inizio di loop().
 *            Nella lezione 3 si confronta con l'accesso diretto ai registri della porta.
 */

const int PIN_USCITA = 8;

void setup() {
  pinMode(PIN_USCITA, OUTPUT);
}

void loop() {
  digitalWrite(PIN_USCITA, HIGH);
  digitalWrite(PIN_USCITA, LOW);
}
