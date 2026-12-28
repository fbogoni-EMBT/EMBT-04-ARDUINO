/*
 * Project  : Corso Programmazione Arduino - Lezione 2
 * File     : AR04_allarme_firmware.ino
 * Title    : Allarme di prossimita' realizzato dal firmware
 * Author   : Fabrizio Bogoni (Bosmart)
 * Date     : 2026-12-14
 * Revision : 00
 * Hardware : Arduino UNO R4 WiFi
 * Notes    : Sostituisce il comparatore U2B (soglia RV1, isteresi R2) e l'oscillatore
 *            a 5 Hz (555 di ES11 oppure 74HCT00 di ES11-bis). Restano in hardware:
 *            sensore HC-SR04, trigger (ES06), eco -> tensione (ES09), barra LED (ES10),
 *            transistor Q2, R4, diodo D2 e buzzer.
 *
 *            Collegamenti (Arduino alimentata da USB, progetto dal modulo MB102):
 *              A1   <- V_dist (uscita di U2A, pin 1)
 *              GND  <-> GND del progetto
 *              D8   -> R4 4,7 kOhm -> base di Q2
 *                     (R4 va scollegata dall'uscita dell'oscillatore:
 *                      pin 3 del 555 oppure pin 6 del 74HCT00)
 *              NON collegare il pin 5V di Arduino al +5 V del MB102.
 *              Corrente di base: (5 - 0,7) V / 4,7 kOhm = 0,9 mA, entro gli 8 mA del pin.
 *
 *            Comportamento (due stati, isteresi con due soglie):
 *              RIPOSO  -> ALLARME  quando V_dist < V_ON   (oggetto vicino)
 *              ALLARME -> RIPOSO   quando V_dist > V_OFF  (oggetto lontano)
 *              In ALLARME il pin D8 si inverte a ogni ciclo: con un ciclo di 100 ms
 *              il buzzer suona a 5 Hz, come nella versione hardware.
 *
 *            Verifica con l'oscilloscopio: CH1 su D8, CH2 sull'uscita di U2B (pin 7),
 *            che resta montato per il confronto.
 *
 *            Nota: il ciclo usa delay(), quindi la scheda e' ferma per 100 ms a ogni
 *            passaggio. I limiti di questa scelta si misurano nella lezione 4.
 */

// ---------------- parametri ----------------
const int   PIN_VDIST   = A1;
const int   PIN_BUZZER  = 8;
const int   BIT_ADC     = 10;
const float V_REF       = 5.00;   // [V] sostituire con il valore misurato sul pin 5V
const float V_ON        = 0.52;   // [V] soglia di attivazione  (circa 20 cm)
const float V_OFF       = 0.57;   // [V] soglia di spegnimento  (circa 22 cm)
const unsigned long CICLO_MS = 100;  // semiperiodo del buzzer: 100 ms -> 5 Hz

const long N_MAX = (1L << BIT_ADC);

// ---------------- stato ----------------
const int  RIPOSO = 0;
const int  ALLARME = 1;
int stato = RIPOSO;
bool livelloBuzzer = LOW;

void setup() {
  Serial.begin(115200);
  analogReadResolution(BIT_ADC);
  pinMode(PIN_BUZZER, OUTPUT);
  digitalWrite(PIN_BUZZER, LOW);        // all'avvio buzzer spento
  Serial.println("N\tV [V]\tstato");
}

void loop() {
  // 1. acquisizione
  int n = analogRead(PIN_VDIST);
  float v = n * V_REF / N_MAX;

  // 2. decisione: soglia con isteresi
  if (stato == RIPOSO && v < V_ON) {
    stato = ALLARME;
  } else if (stato == ALLARME && v > V_OFF) {
    stato = RIPOSO;
  }

  // 3. uscita: intermittenza a 5 Hz solo in allarme
  if (stato == ALLARME) {
    livelloBuzzer = !livelloBuzzer;     // inverte a ogni ciclo
  } else {
    livelloBuzzer = LOW;
  }
  digitalWrite(PIN_BUZZER, livelloBuzzer);

  // 4. diagnostica sul monitor seriale
  Serial.print(n);
  Serial.print('\t');
  Serial.print(v, 3);
  Serial.print('\t');
  Serial.println(stato == ALLARME ? "ALLARME" : "RIPOSO");

  delay(CICLO_MS);
}
