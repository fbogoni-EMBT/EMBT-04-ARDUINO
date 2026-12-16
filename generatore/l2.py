# Project  : Corso Programmazione Arduino - slide delle lezioni
# File     : l2.py
# Title    : Generatore slide Lezione 2 - Arduino al posto dell'elettronica
# Author   : Fabrizio Bogoni (Bosmart)
# Date     : 2026-12-14
# Revision : 00
# Hardware : nessuno (script Python 3 + python-pptx)
# Notes    : lib.py deve stare in /tmp/gen; output in /tmp/w

import sys
sys.path.insert(0, "/tmp/gen")
from lib import *

IMG = "/tmp/w/img/"
d = Deck("/tmp/w/l4.pptx", "Lezione 2 – Arduino al posto dell'elettronica",
         "Fabrizio Bogoni, Andrea Faccio")
d.cover_notes("Lezione 2 del modulo Programmazione Arduino. Prima parte: si completa e si collauda il sensore di distanza del corso di elettronica. "
              "Seconda parte: Arduino legge V_dist e prende il posto del comparatore e dell'oscillatore dell'allarme; si confrontano le due soluzioni con misure.")

# percorso
s = d.new("Il percorso della lezione: 4 ore", notes=
    "TEMPI INDICATIVI (solo per il docente)\n"
    "Parte A (2 h): completamento ES10/ES11 (o ES11-bis) 60' · taratura 30' · collaudo con lista di controllo 30'.\n"
    "PAUSA 10'.\n"
    "Parte B (≈ 2 h): 2.1 Analisi a blocchi 10' · 2.2 ADC 15' · 2.3 Soglia, isteresi e uscita 15' · AR03 25' · AR04 35' · confronto e consegna 15'.\n"
    "Se il progetto è già collaudato, la parte A si riduce e si dà più tempo ad AR04 e al confronto.")
d.card(s, 1.31, 2.0, 5.57, 3.1, "orange", "Parte A · 2 ore · progetto", [
    "Completamento di ES10 ed ES11 (o ES11-bis)",
    "Taratura: fondo scala e soglia dell'allarme",
    "Collaudo con la lista di controllo",
    "Annotare la distanza di intervento dell'allarme"], head_size=19)
d.card(s, 7.28, 2.0, 5.57, 3.1, "green", "Parte B · 2 ore · Arduino", [
    [("2.1 ", True), ("Analisi a blocchi: cosa passa al firmware", False)],
    [("2.2 ", True), ("Acquisire V_dist con l'ADC", False)],
    [("2.3 ", True), ("Soglia, isteresi e uscita via software", False)],
    [("AR03", True), (" – Arduino legge V_dist", False)],
    [("AR04", True), (" – Allarme realizzato dal firmware", False)],
    "Confronto hardware e firmware"], head_size=19)
d.text(s, 1.31, 5.35, 11.54, 1.2, [
    {"t": [("Risultato: ", False), ("allarme di prossimità gestito da Arduino", True),
           (" e tabella di confronto con la versione a componenti discreti, con le misure a supporto.", False)], "size": 17}])

d.objectives([
    ("Scomporre un sistema", "trasduttore, condizionamento, decisione, uscita: ruolo di ogni blocco"),
    ("Scegliere cosa spostare", "quali blocchi può svolgere il firmware e quali restano in hardware"),
    ("Usare l'ADC", "da tensione a numero e ritorno: risoluzione, riferimento, errore"),
    ("Realizzare soglia e isteresi", "in software, con due soglie e due stati"),
    ("Pilotare un carico", "un pin, una resistenza di base e un transistor per il buzzer"),
    ("Confrontare con misure", "precisione della soglia, tempo di risposta, flessibilità, costo"),
], notes="Riprendere questa slide alla fine come lista di autovalutazione.")

# Parte A
s = d.new("Parte A – Completare e collaudare il progetto", title_w=9.0, notes=
    "Riferimenti: slide della lezione 4 di elettronica (ES10, collegamento a ES09 e taratura, ES11, collaudo) e scheda ES11-bis per chi usa il 74HCT00. "
    "Il progetto collaudato è il riferimento per la parte B: ogni gruppo annota distanza di intervento e V_dist alla soglia, e misura il segnale che pilota Q2.")
d.tag(s, "PROGETTO", "orange", w=1.73)
d.table(s, 1.31, 1.9, 7.2, [
    ["#", "Verifica", "Esito"],
    ["1", "5 V presente su entrambe le breadboard", "☐"],
    ["2", "trigger ≈ 72 µs ogni ≈ 70 ms", "☐"],
    ["3", "eco: 5,8 ms a 100 cm", "☐"],
    ["4", "V_dist = 2,6 V a 100 cm, lineare", "☐"],
    ["5", "barra: un LED ogni 10 cm circa", "☐"],
    ["6", "buzzer attivo sotto 20 cm, muto sopra", "☐"],
    ["7", "cablaggio ordinato: rosso +5 V, blu GND", "☐"],
], colw=[0.6, 5.6, 1.0], size=14, row_h=0.5, align="clc")
d.card(s, 8.8, 1.9, 4.05, 4.0, "orange", "Da annotare per la parte B", [
    "distanza alla quale il buzzer inizia a suonare",
    "V_dist alla soglia (multimetro)",
    "distanza alla quale smette",
    "frequenza del segnale su R4 (oscilloscopio)"], size=15, head_size=17)
d.text(s, 1.31, 6.05, 11.54, 0.6, [{"t": "Schede di riferimento: lezione 4 di elettronica (ES10, ES11) e ES11-bis con 74HCT00.", "size": 14, "color": GREY}])

# 2.1
d.section("2.1 · Analisi a blocchi", "Analisi a blocchi",
          ["Il sistema e i suoi blocchi", "Misurare i punti chiave", "Cosa può fare il firmware"])

s = d.new("Il sistema e i suoi blocchi", notes=
    "Ogni sistema di misura ha la stessa struttura: un trasduttore, un condizionamento che porta il segnale a una forma utile (qui una tensione continua), "
    "una decisione (il comparatore con soglia e isteresi) e un'uscita (oscillatore, transistor, buzzer; barra LED). "
    "Oggi la decisione e l'oscillatore passano al firmware; il resto rimane in hardware.")
cols = [("navy", "Trasduttore", ["HC-SR04", "trigger: 555 + BJT"]),
        ("blue", "Condizionamento", ["ES09: RC + LM358", "eco → V_dist"]),
        ("purple", "Decisione", ["U2B comparatore", "soglia RV1, isteresi R2"]),
        ("orange", "Uscita", ["oscillatore 5 Hz", "Q2 + buzzer"])]
for i, (k, h, l) in enumerate(cols):
    x = 1.31 + i * 2.95
    d.text(s, x, 1.95, 2.6, 0.4, [{"t": h, "size": 15, "bold": True, "color": PAL[k][0], "align": "c"}])
    d.block(s, x, 2.4, 2.6, 1.4, k, l, size=15)
    if i < 3:
        d.arrow(s, x + 2.6, 3.1, x + 2.95, 3.1)
d.block(s, 10.16, 4.05, 2.6, 0.95, "green", ["Barra LED", "LM3914"])
d.arrow(s, 5.56, 3.8, 10.16, 4.52)
d.box(s, 7.0, 5.35, 5.85, 1.25, None, line=ORANGE, adj=0.08)
d.text(s, 7.15, 5.42, 5.6, 1.1, [{"t": "Oggi passano al firmware", "size": 16, "bold": True, "color": ORANGE},
                                  {"t": "decisione (comparatore) e oscillatore", "size": 15}])
d.text(s, 1.31, 5.35, 5.4, 1.25, [{"t": "Restano in hardware", "size": 16, "bold": True, "color": NAVY},
                                   {"t": "sensore, condizionamento, transistor, buzzer, barra LED", "size": 15}])

s = d.new("Misurare i punti chiave", notes=
    "Prima di sostituire, si misura. Valori di riferimento dalla lezione 4 di elettronica: soglia 20 cm ↔ 0,52 V. Uscita di U2B: l'LM358 a 5 V non arriva al livello alto pieno (circa 3,5 V). "
    "La colonna 'Previsto' va compilata prima della misura.")
d.fit_image(s, IMG + "es11bis_crop.png", 1.31, 1.85, 11.54, 3.0)
d.table(s, 1.31, 4.98, 11.54, [
    ["Punto", "Grandezza", "Previsto", "Misurato", "Strumento"],
    ["V_dist a 20 cm", "tensione continua", "≈ 0,52 V", "", "multimetro"],
    ["cursore di RV1", "tensione di soglia", "", "", "multimetro"],
    ["uscita U2B (pin 7)", "livello vicino / lontano", "", "", "multimetro"],
    ["ingresso di R4", "frequenza e duty cycle", "≈ 5 Hz", "", "oscilloscopio"],
], colw=[2.6, 2.9, 1.8, 1.8, 2.4], size=13, row_h=0.38, align="llccc")

s = d.new("Cosa può fare il firmware", notes=
    "Criterio: il firmware sostituisce bene le funzioni di decisione e temporizzazione; non sostituisce trasduttori e stadi di potenza. "
    "Il trigger e la misura dell'eco si possono portare su Arduino in una fase successiva (misura diretta del tempo dell'impulso), eliminando ES06 ed ES09.")
d.table(s, 1.31, 2.0, 11.54, [
    ["Blocco", "In hardware", "Al firmware?", "Oggi"],
    ["Sensore HC-SR04", "trasduttore", "no", "resta"],
    ["Trigger (ES06)", "555 + BJT", "sì, con un pin digitale", "resta"],
    ["Eco → tensione (ES09)", "RC + LM358", "sì, misurando il tempo dell'eco", "resta"],
    ["Comparatore (ES11)", "U2B, RV1, R1, R2, R3", "sì: soglia e isteresi", "firmware"],
    ["Oscillatore 5 Hz", "555 oppure 74HCT00", "sì: temporizzazione", "firmware"],
    ["Q2 + buzzer", "BJT, R4, D2", "no: corrente oltre 8 mA", "resta"],
    ["Barra LED", "LM3914", "possibile, ma servono 10 pin", "resta"],
], colw=[3.0, 3.0, 3.6, 1.9], size=14, row_h=0.5, align="lllc", bold_first_col=True)
d.text(s, 1.31, 6.2, 11.54, 0.5, [{"t": "Trigger ed eco passeranno al firmware in una fase successiva.", "size": 14, "color": GREY}])

# 2.2
d.section("2.2 · Acquisire V_dist con l'ADC", "Acquisire V_dist con l'ADC",
          ["Da tensione a numero", "Valori attesi", "Collegare Arduino al progetto"])

s = d.new("Da tensione a numero: l'ADC", notes=
    "analogRead restituisce un numero intero proporzionale alla tensione. Di default la risoluzione è 10 bit (0…1023); con analogReadResolution(14) si arriva a 0…16383. "
    "Il riferimento è la tensione di alimentazione della scheda: da USB può valere meno di 5 V. Misurarla sul pin 5V con il multimetro e usare il valore misurato nella conversione. "
    "La teoria del campionamento non si tratta qui: si riprende nel corso di teoria dei segnali.")
d.box(s, 1.31, 2.0, 5.57, 1.5, LBLUE)
d.text(s, 1.31, 2.05, 5.57, 1.4, [
    {"t": "N = V · 2ⁿ / V_REF", "size": 26, "bold": True, "color": BLUE, "align": "c", "after": 4},
    {"t": "V = N · V_REF / 2ⁿ", "size": 20, "bold": True, "color": NAVY, "align": "c"}], anchor="m")
d.card(s, 1.31, 3.8, 5.57, 2.8, "blue", "Parametri", [
    [("n", True), (": risoluzione, 10 bit di default, fino a 14", False)],
    [("V_REF", True), (": riferimento, ≈ 5 V da USB", False)],
    [("LSB", True), (" = V_REF / 2ⁿ: 4,9 mV a 10 bit, 0,3 mV a 14 bit", False)],
    [("errore di quantizzazione", True), (": ± ½ LSB", False)]], size=15)
d.card(s, 7.28, 2.0, 5.57, 4.6, "orange", "Prevedo", [
    "V_REF è davvero 5,00 V? Misurarlo sul pin 5V",
    "un errore dell'1 % su V_REF quanto sposta la soglia di 0,52 V?",
    "il rumore su V_dist è più grande di 1 LSB?",
    "quale risoluzione serve per una soglia a ± 1 cm?"], size=15, head_size=18)

s = d.new("Valori attesi per V_dist", notes=
    "Calcolo con V_REF = 5,00 V: N = V · 1024 / 5 a 10 bit, N = V · 16384 / 5 a 14 bit. La relazione tra distanza e V_dist viene dalla taratura di ES09 (2,6 V a 100 cm). "
    "Gli studenti verificano la tabella in AR03 e la correggono con il V_REF misurato.")
d.table(s, 1.31, 2.0, 11.54, [
    ["Distanza", "10 cm", "20 cm", "30 cm", "50 cm", "100 cm"],
    ["V_dist", "0,26 V", "0,52 V", "0,78 V", "1,30 V", "2,60 V"],
    ["N a 10 bit", "53", "106", "160", "266", "532"],
    ["N a 14 bit", "852", "1704", "2556", "4260", "8520"],
], colw=[2.4, 1.8, 1.8, 1.8, 1.8, 1.9], size=15, row_h=0.55, bold_first_col=True)
d.card(s, 1.31, 4.5, 5.57, 2.1, "blue", "Un centimetro vale", [
    "26 mV di V_dist",
    "≈ 5 LSB a 10 bit, ≈ 85 LSB a 14 bit"], size=15)
d.card(s, 7.28, 4.5, 5.57, 2.1, "green", "Conclusione da verificare", [
    "10 bit bastano per una soglia al centimetro",
    "conta di più il rumore su V_dist"], size=15)

s = d.new("Collegare Arduino al progetto", notes=
    "Arduino resta alimentato da USB, il progetto dal modulo MB102. Non si collega il pin 5V di Arduino al binario +5 V del progetto. "
    "Bastano tre fili: V_dist (uscita di U2A, pin 1) → A1; GND del progetto → GND di Arduino; D8 → R4 → base di Q2. "
    "Corrente di base: (5 − 0,7) V / 4,7 kΩ ≈ 0,9 mA, ben sotto gli 8 mA del pin.")
d.block(s, 1.31, 2.3, 3.3, 3.4, "blue", ["Arduino UNO R4 WiFi", "alimentata da USB", "", "A1 ← V_dist", "GND ↔ GND", "D8 → R4 → Q2"], size=17)
d.block(s, 8.0, 2.0, 4.85, 1.05, "navy", ["ES09 · U2A pin 1", "V_dist"])
d.block(s, 8.0, 3.45, 4.85, 1.05, "navy", ["GND del progetto", "binario − della breadboard"])
d.block(s, 8.0, 4.9, 4.85, 1.05, "orange", ["R4 4,7 kΩ → base di Q2", "buzzer e D2 restano montati"])
d.arrow(s, 8.0, 2.52, 4.61, 3.3, color=BLUE, width=2)
d.arrow(s, 4.61, 4.0, 8.0, 3.97, color=NAVY, width=2, head=False)
d.arrow(s, 4.61, 4.7, 8.0, 5.42, color=ORANGE, width=2)
d.text(s, 5.0, 2.55, 2.6, 0.4, [{"t": "A1", "size": 14, "bold": True, "color": BLUE, "align": "c"}])
d.text(s, 5.0, 3.6, 2.6, 0.4, [{"t": "GND", "size": 14, "bold": True, "color": NAVY, "align": "c"}])
d.text(s, 5.0, 5.0, 2.6, 0.4, [{"t": "D8", "size": 14, "bold": True, "color": ORANGE, "align": "c"}])
d.text(s, 1.31, 6.1, 11.54, 0.7, [{"t": [("Mai collegare il 5V di Arduino al +5 V del MB102. ", True),
        ("Corrente di base ≈ (5 − 0,7) V / 4,7 kΩ ≈ 0,9 mA: entro gli 8 mA del pin.", False)], "size": 15}])

# 2.3
d.section("2.3 · Soglia, isteresi e uscita via software", "Soglia, isteresi e uscita via software",
          ["Isteresi: hardware e software", "Il comportamento del firmware", "Pilotare il buzzer"])

s = d.new("Isteresi: hardware e software", notes=
    "In ES11 l'isteresi è data da R2 (1 MΩ) e R1 (10 kΩ): ΔV ≈ 5 V · R1 / R2 ≈ 50 mV. Senza isteresi, il rumore di V_dist intorno alla soglia fa commutare l'uscita molte volte. "
    "In software si ottiene lo stesso effetto con due soglie: l'allarme si attiva sotto V_ON e si disattiva sopra V_OFF. Valori di partenza: V_ON = 0,52 V, V_OFF = 0,57 V (circa 2 cm di isteresi).")
d.card(s, 1.31, 2.0, 5.57, 2.5, "purple", "In hardware (ES11)", [
    "comparatore U2B con retroazione positiva",
    "ΔV ≈ 5 V · R1 / R2 ≈ 50 mV",
    "per cambiarla si sostituisce R2"], size=15)
d.card(s, 7.28, 2.0, 5.57, 2.5, "green", "In software", [
    "due soglie: V_ON = 0,52 V, V_OFF = 0,57 V",
    "due stati: RIPOSO e ALLARME",
    "per cambiarle si modifica una costante"], size=15)
d.block(s, 2.6, 4.95, 2.6, 1.2, "navy", ["RIPOSO", "buzzer spento"], size=16)
d.block(s, 8.3, 4.95, 2.6, 1.2, "orange", ["ALLARME", "buzzer a 5 Hz"], size=16)
d.arrow(s, 5.2, 5.25, 8.3, 5.25, color=ORANGE, width=2)
d.arrow(s, 8.3, 5.85, 5.2, 5.85, color=NAVY, width=2)
d.text(s, 5.3, 4.85, 2.9, 0.4, [{"t": "V_dist < V_ON", "size": 14, "bold": True, "color": ORANGE, "align": "c"}])
d.text(s, 5.3, 5.9, 2.9, 0.4, [{"t": "V_dist > V_OFF", "size": 14, "bold": True, "color": NAVY, "align": "c"}])

s = d.new("Il comportamento del firmware", notes=
    "Non si consegna uno sketch: lo scrivono gli studenti, anche con l'AI, partendo da questa descrizione. Il pseudocodice è il riferimento per controllare che il codice generato faccia ciò che serve. "
    "Con delay(100) il loop dura circa 100 ms e il buzzer commuta a ogni ciclo (5 Hz). Nella lezione 4 si misureranno i limiti di questa soluzione e si passerà a millis().")
d.code(s, 1.31, 2.0, 7.0, 4.6, [
    "ogni ciclo del loop:",
    "  N = leggi A1",
    "  V = N · V_REF / 2ⁿ",
    "  se RIPOSO e V < V_ON   → ALLARME",
    "  se ALLARME e V > V_OFF → RIPOSO",
    "  se ALLARME → inverti D8",
    "  altrimenti → D8 basso",
    "  stampa N, V e stato",
    "  attendi 100 ms"], size=15)
d.card(s, 8.6, 2.0, 4.25, 4.6, "orange", "Prevedo", [
    "frequenza del segnale su D8 in allarme?",
    "ritardo massimo tra soglia e buzzer dovuto al firmware?",
    "è più lento il firmware o il filtro di ES09 (≈ 1,5 s)?"], size=15, head_size=18)

s = d.new("Pilotare il buzzer da un pin", notes=
    "Un buzzer attivo assorbe in genere qualche decina di mA: più degli 8 mA ammessi dal pin. Il transistor Q2 resta come interruttore, comandato dal pin attraverso R4. "
    "Il diodo D2 resta in parallelo al buzzer per proteggere Q2 se il buzzer è di tipo magnetico. Collegamento con la lezione 2 di elettronica (transistor come interruttore).")
d.card(s, 1.31, 2.0, 5.57, 4.6, "blue", "Perché serve ancora Q2", [
    "il buzzer assorbe decine di mA",
    "il pin della UNO R4 fornisce al massimo 8 mA",
    "Q2 lavora in saturazione: è un interruttore",
    "D2 protegge Q2 dalle sovratensioni del buzzer"], size=15)
d.card(s, 7.28, 2.0, 5.57, 2.2, "orange", "Corrente di base", [
    {"t": [("I_B ≈ (5 − 0,7) V / 4,7 kΩ ≈ 0,9 mA", True)], "bullet": None},
    {"t": "entro gli 8 mA del pin", "bullet": None}], size=15)
d.card(s, 7.28, 4.4, 5.57, 2.2, "green", "Da misurare", [
    "tensione su D8 a livello alto",
    "V_BE e V_CE di Q2 con buzzer attivo"], size=15)

# LAB
s = d.new("AR03 – Arduino legge V_dist", title_w=9.0, notes=
    "Tempo 25'. Lo sketch stampa N e V sul monitor seriale (115200 baud). Prima di misurare si compila la colonna 'previsto' con la tabella dei valori attesi, corretta con il V_REF misurato. "
    "Attendere circa 1,5 s dopo ogni spostamento del bersaglio (filtro di ES09).")
d.tag(s, "LAB · 25'", "green")
d.card(s, 1.31, 1.9, 5.3, 4.8, "green", "Consegna", [
    "collegare V_dist ad A1 e le due masse",
    "misurare V_REF sul pin 5V",
    "sketch che stampa N e V ogni 200 ms",
    "compilare la tabella: previsto, poi misurato",
    "spiegare lo scarto tra multimetro e ADC"], size=15, bullet="num", head_size=17)
d.table(s, 6.91, 1.9, 5.94, [
    ["Distanza", "V multimetro", "N previsto", "N letto", "V da N"],
    ["100 cm", "", "", "", ""],
    ["50 cm", "", "", "", ""],
    ["20 cm", "", "", "", ""],
    ["10 cm", "", "", "", ""],
], colw=[1.3, 1.3, 1.2, 1.0, 1.1], size=13, row_h=0.55)
d.text(s, 6.91, 4.85, 5.94, 1.6, [{"t": [("Domanda: ", True), ("la differenza tra V dal multimetro e V da N è costante o proporzionale? Che cosa indica?", False)], "size": 15}])

s = d.new("AR04 – Allarme realizzato dal firmware", title_w=9.0, notes=
    "Tempo 35'. Il comparatore U2B resta montato: sul canale 2 dell'oscilloscopio si osserva la sua uscita (pin 7), sul canale 1 il pin D8. Così si confrontano dal vivo le due soglie. "
    "Per scollegare l'oscillatore hardware: nella versione 555 si sposta R4 dal pin 3 del 555; nella versione 74HCT00 dal pin 6 di U5. "
    "Soglie di partenza: V_ON = 0,52 V, V_OFF = 0,57 V, da adattare alla distanza di intervento annotata nella parte A.")
d.tag(s, "LAB · 35'", "green")
d.card(s, 1.31, 1.9, 6.4, 4.8, "green", "Consegna", [
    "scollegare R4 dall'uscita dell'oscillatore (pin 3 del 555 o pin 6 del 74HCT00) e collegarlo a D8",
    "scrivere lo sketch dal comportamento descritto",
    "bersaglio a 20 cm: il buzzer suona come prima?",
    "oscilloscopio: CH1 su D8, CH2 sull'uscita di U2B",
    "misurare le distanze di attivazione e di spegnimento",
    "variare V_OFF e osservare l'effetto"], size=15, bullet="num", head_size=17)
d.card(s, 8.0, 1.9, 4.85, 4.8, "orange", "Prevedo, misuro", [
    "frequenza su D8 in allarme",
    "distanza di intervento: hardware e firmware",
    "isteresi in cm: hardware e firmware",
    "ritardo tra uscita di U2B e D8"], size=15, head_size=17)

s = d.new("Confronto: hardware e firmware", title_w=9.0, notes=
    "Tempo 15' con la consegna. Ogni riga deve essere sostenuta da una misura o da un conteggio. Componenti eliminati: R1, R2, R3, RV1, U2B (se non usato), oscillatore (555 con RA, RB, C1, C2, C3 oppure 74HCT00 con R, Rs, C e 100 nF). "
    "Spunti per la discussione: il firmware rende la soglia modificabile e documentabile, ma dipende da una scheda alimentata e programmata; l'hardware non ha codice da mantenere.")
d.tag(s, "CONFRONTO", "purple", w=2.2)
d.table(s, 1.31, 1.9, 11.54, [
    ["Criterio", "Hardware (ES11)", "Firmware (AR04)", "Come si verifica"],
    ["Distanza di intervento", "", "", "metro e bersaglio"],
    ["Isteresi", "", "", "distanza on / off"],
    ["Tempo di risposta", "", "", "oscilloscopio CH1 / CH2"],
    ["Modifica della soglia", "trimmer RV1", "costante nello sketch", "tempo necessario"],
    ["Componenti", "", "", "conteggio"],
    ["Dipendenze", "solo alimentazione", "scheda e firmware", "discussione"],
], colw=[2.9, 2.8, 2.8, 3.0], size=14, row_h=0.52, align="lccc", bold_first_col=True)
d.text(s, 1.31, 5.75, 11.54, 0.9, [{"t": [("Consegna: ", True),
        ("schema a blocchi \"hardware contro firmware\", tabella compilata con le misure, sketch commentato, registro dei prompt, cinque righe di conclusioni nel repository.", False)], "size": 15}])

d.autoverifica([
    ("ADC a 10 bit, V_REF = 5 V", "Quanto vale un LSB? E N per 0,52 V?"),
    ("V_REF misurato 4,85 V", "Come cambia la soglia se il codice usa 5 V?"),
    ("Soglia senza isteresi", "Cosa si osserva con il bersaglio a 20 cm?"),
    ("Buzzer collegato direttamente a D8", "Perché non si fa?"),
    ("Allarme in ritardo di oltre 1 s", "È colpa del firmware? Come lo verifichi?"),
    ("Hardware o firmware?", "Un vantaggio e un limite per ciascuno"),
], notes="Soluzioni: 1) 4,9 mV; N ≈ 106. 2) il valore calcolato è sovrastimato di circa il 3 %: la soglia reale si sposta di circa 15 mV, poco più di mezzo centimetro. "
         "3) il buzzer commuta in modo irregolare per il rumore. 4) corrente oltre gli 8 mA del pin. "
         "5) probabile causa il filtro di ES09 (≈ 1,5 s); si verifica con l'oscilloscopio su V_dist e D8. "
         "6) firmware: soglia modificabile e documentabile; hardware: nessun codice, risposta immediata.")

out = sys.argv[1]
d.save(out)
print("ok", d.n)
