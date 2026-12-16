# Project  : Corso Programmazione Arduino - slide delle lezioni
# File     : l1.py
# Title    : Generatore slide Lezione 1 - Sistemi embedded e Arduino
# Author   : Fabrizio Bogoni (Bosmart)
# Date     : 2026-12-14
# Revision : 00
# Hardware : nessuno (script Python 3 + python-pptx)
# Notes    : lib.py deve stare in /tmp/gen; output in /tmp/w

import sys
sys.path.insert(0, "/tmp/gen")
from lib import *

IMG = "/tmp/w/img/"
d = Deck("/tmp/w/l4.pptx", "Lezione 1 – Sistemi embedded e Arduino",
         "Fabrizio Bogoni, Andrea Faccio")
d.cover_notes("Lezione 1 del modulo Programmazione Arduino. Gli studenti arrivano dal corso di elettronica (sensore di distanza con barra LED e allarme). "
              "Oggi: cos'è un sistema embedded, la scheda UNO R4 WiFi, la catena dal sorgente al firmware, il metodo di lavoro con Git e AI. "
              "In laboratorio il primo caricamento e la prima misura con l'oscilloscopio.")

# 2 percorso
s = d.new("Il percorso della lezione: 4 ore", notes=
    "TEMPI INDICATIVI (solo per il docente)\n"
    "Teoria (2 h): 1.1 Sistemi embedded 20' · 1.2 Arduino 10' · 1.3 UNO R4 WiFi 25' · PAUSA 10' · 1.4 Periferiche e datasheet 20' · "
    "1.5 Dal sorgente al firmware 20' · 1.6 Metodo di lavoro 15'.\n"
    "Laboratorio (2 h): installazione e primo caricamento 25' · AR01 Blink 40' · AR02 velocità di un'uscita 30' · primo commit 25'.")
d.card(s, 1.31, 2.0, 5.57, 3.1, "blue", "Teoria · 2 ore", [
    [("1.1 ", True), ("Sistemi embedded e microcontrollori", False)],
    [("1.2 ", True), ("Arduino: piattaforma ed ecosistema", False)],
    [("1.3 ", True), ("Architettura della UNO R4 WiFi", False)],
    [("1.4 ", True), ("Periferiche e lettura del datasheet", False)],
    [("1.5 ", True), ("Dal sorgente al firmware", False)],
    [("1.6 ", True), ("Metodo di lavoro: Git, GitHub e AI", False)]], head_size=19)
d.card(s, 7.28, 2.0, 5.57, 3.1, "green", "Laboratorio · 2 ore", [
    "Installazione dell'IDE e primo caricamento",
    [("AR01", True), (" – Blink: prevedo, misuro, spiego", False)],
    [("AR02", True), (" – Quanto è veloce un'uscita digitale?", False)],
    "Primo repository e primo commit su GitHub"], head_size=19)
d.text(s, 1.31, 5.35, 11.54, 1.2, [
    {"t": [("Risultato: ", False), ("scheda programmata e verificata con l'oscilloscopio", True),
           (", primo sketch e misure salvati nel repository personale.", False)], "size": 17},
    {"t": "Nelle esercitazioni lo sketch si può scrivere con l'AI: si valutano la previsione, la misura e la spiegazione.", "size": 14, "color": GREY}])

# 3 obiettivi
d.objectives([
    ("Definire un sistema embedded", "vincoli di tempo, memoria, energia e interfaccia con il mondo fisico"),
    ("Distinguere MCU e CPU", "microcontrollore e microprocessore: cosa è integrato nel chip e cosa no"),
    ("Descrivere la UNO R4 WiFi", "RA4M1 ed ESP32-S3, memorie, alimentazione, limiti dei pin"),
    ("Orientarsi nel datasheet", "periferiche, valori massimi assoluti, caratteristiche elettriche"),
    ("Caricare un firmware", "compilazione, link, caricamento; struttura setup e loop"),
    ("Lavorare con metodo", "prevedo, misuro, spiego; Git, GitHub e registro dei prompt"),
], notes="Riprendere questa slide alla fine come lista di autovalutazione.")

# 4 filo conduttore
s = d.new("Dal corso di elettronica ad Arduino", title_w=9.0, notes=
    "Il sensore di distanza del corso di elettronica resta montato. Nella lezione 2 Arduino legge V_dist su A1 e prende il posto del comparatore e dell'oscillatore dell'allarme. "
    "Più avanti potrà generare anche il trigger e misurare direttamente l'eco.")
d.tag(s, "PROGETTO", "orange", w=1.73)
d.block(s, 1.31, 2.15, 2.05, 1.3, "blue", ["ES06 · Trigger", "555 + BJT"])
d.block(s, 3.68, 2.15, 2.05, 1.3, "navy", ["HC-SR04", "sensore a ultrasuoni"])
d.block(s, 6.05, 2.15, 2.05, 1.3, "blue", ["ES09 · Eco → V", "RC + LM358"])
d.block(s, 9.02, 1.95, 3.83, 0.95, "green", ["ES10 · Barra LED", "LM3914"], line=True)
d.block(s, 9.02, 3.05, 3.83, 0.95, "green", ["ES11 · Allarme", "comparatore + oscillatore + buzzer"], line=True)
d.arrow(s, 3.36, 2.8, 3.68, 2.8); d.arrow(s, 5.73, 2.8, 6.05, 2.8)
d.arrow(s, 8.1, 2.6, 9.02, 2.42); d.arrow(s, 8.1, 3.0, 9.02, 3.52)
d.text(s, 8.1, 2.62, 0.9, 0.35, [{"t": "V_dist", "size": 12, "bold": True, "color": GREY, "align": "c"}])
d.card(s, 1.31, 4.35, 5.57, 2.3, "orange", "Lezione 2 · Arduino entra nel progetto", [
    "legge V_dist sul pin A1 con l'ADC",
    "sostituisce comparatore e oscillatore dell'allarme",
    "pilota il buzzer attraverso Q2"], size=15)
d.card(s, 7.28, 4.35, 5.57, 2.3, "blue", "Perché partire da qui", [
    "un circuito che conoscete e avete misurato",
    "stesse grandezze: tensioni, soglie, tempi",
    "si confrontano hardware e firmware con misure reali"], size=15)

# 1.1
d.section("1.1 · Sistemi embedded e microcontrollori", "Sistemi embedded e microcontrollori",
          ["Cos'è un sistema embedded", "Microcontrollore e microprocessore", "Dentro un microcontrollore"])

s = d.new("Cos'è un sistema embedded", notes=
    "Un sistema embedded è un sistema di elaborazione progettato per una funzione specifica, inserito (embedded) nel prodotto che controlla. "
    "Esempi: centralina ABS, lavatrice, termostato, contatore elettrico, azionamento di un motore, sensore industriale. "
    "I quattro vincoli guidano tutte le scelte di progetto e torneranno in ogni lezione.")
d.text(s, 1.31, 1.9, 11.54, 0.9, [{"t": [("Un sistema di elaborazione ", False), ("dedicato a una funzione specifica", True),
        (", integrato nel prodotto che controlla e collegato al mondo fisico tramite sensori e attuatori.", False)], "size": 17}])
cards = [("blue", "Tempo", "risponde entro un tempo definito: un allarme in ritardo è un guasto"),
         ("orange", "Memoria", "kB, non GB: il programma deve stare nella Flash del chip"),
         ("green", "Energia", "spesso alimentato a batteria o con potenza limitata"),
         ("purple", "Mondo fisico", "legge sensori e comanda attuatori: tensioni, correnti, segnali")]
for i, (k, h, b) in enumerate(cards):
    d.card(s, 1.31 + i * 2.935, 2.95, 2.7, 2.2, k, h, [{"t": b, "bullet": None}], size=15)
d.text(s, 1.31, 5.4, 11.54, 1.0, [{"t": [("Esempi: ", True), ("centralina ABS, lavatrice, termostato, contatore elettrico, azionamento di un motore, sensore industriale con uscita di rete.", False)], "size": 16}])

s = d.new("Microcontrollore e microprocessore", notes=
    "Il microcontrollore integra in un solo chip CPU, memorie e periferiche: interagisce direttamente con il mondo esterno e ha un programma residente (firmware). "
    "Il microprocessore integra solo la logica di elaborazione e richiede memorie e periferiche esterne. "
    "Nei corsi successivi: microcontrollori (registri, interrupt) e Linux embedded (microprocessori).")
d.table(s, 1.31, 2.0, 11.54, [
    ["", "Microcontrollore (MCU)", "Microprocessore (µP / CPU)"],
    ["Cosa integra", "CPU, Flash, RAM, periferiche di I/O", "solo l'unità di elaborazione"],
    ["Programma", "firmware residente nella Flash interna", "caricato da memoria esterna"],
    ["Interfaccia", "pin collegati direttamente a sensori e attuatori", "tramite chip esterni"],
    ["Sistema operativo", "spesso nessuno (ciclo infinito)", "di solito sì (Linux, Windows)"],
    ["Consumo e costo", "mW, pochi euro", "W, decine di euro e più"],
    ["Esempi", "Renesas RA4M1, ATmega328P, STM32", "processori di PC e Raspberry Pi"],
], colw=[2.2, 4.7, 4.6], size=14, row_h=0.5, align="lll", bold_first_col=True)
d.text(s, 1.31, 5.75, 11.54, 0.8, [{"t": [("Classificazione per ampiezza del bus dati: ", True),
        ("8 bit (ATmega328P della UNO R3), 32 bit (RA4M1 della UNO R4).", False)], "size": 16}])

# dentro un MCU
s = d.new("Dentro un microcontrollore", notes=
    "Schema a blocchi semplificato. La CPU esegue le istruzioni lette dalla Flash, usa la RAM per le variabili e comunica con le periferiche attraverso il bus interno. "
    "Le periferiche lavorano in hardware, in parallelo alla CPU: un timer conta, un ADC converte, una UART trasmette mentre la CPU fa altro.")
d.box(s, 1.31, 2.0, 11.54, 4.6, None, line="C9D6E2", adj=0.03)
d.text(s, 1.45, 2.05, 4, 0.4, [{"t": "MCU · un solo chip", "size": 13, "bold": True, "color": GREY}])
d.block(s, 1.7, 2.6, 2.4, 1.2, "blue", ["CPU", "Cortex-M4, 48 MHz"])
d.block(s, 4.5, 2.6, 2.4, 1.2, "orange", ["Flash", "programma · 256 kB"])
d.block(s, 7.3, 2.6, 2.4, 1.2, "orange", ["RAM", "variabili · 32 kB"])
d.block(s, 10.1, 2.6, 2.4, 1.2, "navy", ["Clock e reset", "oscillatore"])
bus = d.box(s, 1.7, 4.15, 10.8, 0.42, "C9D6E2", shape=MSO_SHAPE.RECTANGLE)
d.text(s, 1.7, 4.15, 10.8, 0.42, [{"t": "bus interno", "size": 13, "bold": True, "color": NAVY, "align": "c"}], anchor="m")
for x in (2.9, 5.7, 8.5, 11.3):
    d.arrow(s, x, 3.8, x, 4.15, head=False)
per = [("GPIO", "pin digitali"), ("ADC", "tensione → numero"), ("Timer e PWM", "tempi e impulsi"), ("UART · I2C · SPI", "comunicazione")]
for i, (a, b) in enumerate(per):
    x = 1.7 + i * 2.8
    d.block(s, x, 4.9, 2.4, 1.2, "green", [a, b])
    d.arrow(s, x + 1.2, 4.57, x + 1.2, 4.9, head=False)

# 1.2 arduino
d.section("1.2 · Arduino: piattaforma ed ecosistema", "Arduino: piattaforma ed ecosistema",
          ["Hardware aperto, software aperto, comunità", "Le origini e l'uso nel corso"])

s = d.new("Arduino: hardware, software e comunità", notes=
    "Arduino nasce nel 2005 all'Interaction Design Institute di Ivrea (il nome viene dal bar dove si incontravano i fondatori, intitolato ad Arduino d'Ivrea, re d'Italia nel 1002). "
    "Hardware e software sono open source: schemi e codice sono pubblici; il marchio è registrato. "
    "Per noi è uno strumento didattico: la stessa scheda nasconde molti dettagli (librerie), e nel corso impareremo a guardare dentro.")
d.card(s, 1.31, 2.0, 3.65, 2.8, "blue", "Hardware aperto", [
    "schemi e progetti pubblici", "schede ufficiali e compatibili", "connettori standard (shield)"])
d.card(s, 5.26, 2.0, 3.65, 2.8, "orange", "Software aperto", [
    "IDE e librerie gratuiti", "linguaggio C++ con funzioni semplificate", "migliaia di esempi"])
d.card(s, 9.21, 2.0, 3.65, 2.8, "green", "Comunità", [
    "documentazione su docs.arduino.cc", "forum e progetti condivisi", "molto codice disponibile, anche per l'AI"])
d.text(s, 1.31, 5.1, 11.54, 1.3, [
    {"t": [("2005, Ivrea: ", True), ("nasce all'Interaction Design Institute come scheda per prototipare in fretta.", False)], "size": 16},
    {"t": [("Attenzione: ", True), ("le librerie nascondono i dettagli. In questo corso impariamo a misurare e a guardare cosa c'è sotto.", False)], "size": 16}])

# 1.3
d.section("1.3 · Architettura della UNO R4 WiFi", "Architettura della UNO R4 WiFi",
          ["La scheda e i suoi componenti", "UNO R3 e UNO R4 WiFi a confronto", "Piedinatura e limiti elettrici", "Alimentazione e collegamento a circuiti esterni"])

s = d.new("La scheda UNO R4 WiFi", notes=
    "Indicare sulla scheda: MCU Renesas RA4M1 (quadrato nero vicino ai pin digitali), modulo ESP32-S3-MINI-1 (WiFi e BLE, programma anche l'RA4M1 via USB), "
    "connettore USB-C, jack di alimentazione, matrice LED 12 × 8, connettore Qwiic (I2C a 3,3 V), pulsante di reset, LED di alimentazione, TX/RX e LED su D13.")
d.fit_image(s, IMG + "board.jpg", 1.31, 1.95, 5.6, 4.75)
d.card(s, 7.28, 1.95, 5.57, 4.75, "blue", "Componenti principali", [
    [("RA4M1", True), (": il microcontrollore che esegue lo sketch", False)],
    [("ESP32-S3", True), (": WiFi e Bluetooth, ponte USB", False)],
    [("USB-C", True), (": alimentazione, caricamento, seriale", False)],
    [("Jack VIN", True), (": alimentazione esterna 6…24 V", False)],
    [("Matrice LED 12 × 8", True), (" sulla scheda", False)],
    [("Qwiic", True), (": I2C a 3,3 V per moduli esterni", False)],
    [("LED", True), (": alimentazione, TX/RX, LED su D13", False)]], size=15)

s = d.new("UNO R3 e UNO R4 WiFi a confronto", notes=
    "Dati dal datasheet ABX00087 (UNO R4 WiFi) e dalla scheda tecnica della UNO R3. "
    "Attenzione alla corrente per pin: sulla R4 il datasheet indica 8 mA, molto meno dei 20 mA tipici della R3. Un LED va dimensionato di conseguenza.")
d.table(s, 1.31, 2.0, 11.54, [
    ["Caratteristica", "UNO R3", "UNO R4 WiFi"],
    ["Microcontrollore", "ATmega328P, 8 bit", "Renesas RA4M1, 32 bit (Cortex-M4)"],
    ["Clock", "16 MHz", "48 MHz"],
    ["Flash / RAM", "32 kB / 2 kB", "256 kB / 32 kB"],
    ["ADC", "10 bit", "fino a 14 bit"],
    ["DAC", "no", "12 bit su A0"],
    ["Tensione dei pin", "5 V", "5 V"],
    ["Corrente per pin", "20 mA", "8 mA"],
    ["Connettività", "no", "WiFi e Bluetooth LE (ESP32-S3)"],
], colw=[3.0, 3.6, 4.9], size=14, row_h=0.46, bold_first_col=True)
d.text(s, 1.31, 6.3, 11.54, 0.5, [{"t": "Fonte: datasheet ABX00087 (UNO R4 WiFi), docs.arduino.cc", "size": 12, "color": GREY}])

s = d.new("Piedinatura e limiti elettrici", notes=
    "La piedinatura completa è nel documento ABX00087-full-pinout.pdf su docs.arduino.cc. "
    "Punti da ricordare: pin a 5 V; 8 mA per pin; i pin PWM sono segnati con ~; A0 ha anche il DAC; A1–A3 sono collegati anche all'operazionale interno; "
    "Qwiic ed header dell'ESP32 sono a 3,3 V e non tollerano 5 V.")
d.fit_image(s, IMG + "pinout.png", 1.31, 1.95, 6.6, 4.6)
d.card(s, 8.2, 1.95, 4.65, 2.95, "blue", "Da ricordare", [
    "14 pin digitali (D0…D13), 6 analogici (A0…A5)",
    "PWM su D3, D5, D6, D9, D10, D11",
    "DAC su A0",
    "LED interno su D13"], size=15)
d.card(s, 8.2, 5.1, 4.65, 1.45, "orange", "Limiti", [
    "livelli a 5 V, massimo 8 mA per pin",
    "Qwiic ed ESP header: solo 3,3 V"], size=15, head_size=17)
d.text(s, 1.31, 6.6, 6.6, 0.4, [{"t": "docs.arduino.cc/resources/pinouts/ABX00087-full-pinout.pdf", "size": 11, "color": GREY}])

s = d.new("Alimentazione e collegamento a circuiti esterni", notes=
    "La scheda si alimenta da USB-C (5 V) oppure da VIN/jack (6…24 V). I pin 5V e 3V3 sono uscite per piccoli carichi. "
    "Nella lezione 2 la scheda resta alimentata da USB e il progetto dal modulo MB102: si collegano solo i segnali e la massa. "
    "Senza massa comune la tensione letta da A1 non ha riferimento e la lettura è casuale.")
d.card(s, 1.31, 2.0, 3.65, 2.7, "blue", "Alimentare la scheda", [
    "USB-C: 5 V dal PC",
    "VIN o jack: 6…24 V",
    "mai le due tensioni da fonti diverse sul pin 5V"])
d.card(s, 5.26, 2.0, 3.65, 2.7, "green", "Massa comune", [
    "GND di Arduino collegato al GND del circuito",
    "ogni tensione è misurata rispetto a GND"])
d.card(s, 9.21, 2.0, 3.65, 2.7, "orange", "Segnali entro i limiti", [
    "ingressi tra 0 e 5 V",
    "uscite: al massimo 8 mA",
    "carichi maggiori tramite transistor"])
d.text(s, 1.31, 5.0, 11.54, 1.3, [{"t": [("Nel progetto: ", True),
    ("tutto il sensore di distanza lavora a 5 V con il modulo MB102. Arduino si collega con due fili (segnale e GND) senza protezioni aggiuntive.", False)], "size": 17}])

# 1.4
d.section("1.4 · Periferiche e lettura del datasheet", "Periferiche e lettura del datasheet",
          ["Le periferiche del microcontrollore", "Cosa cercare in un datasheet"])

s = d.new("Le periferiche del microcontrollore", notes=
    "Panoramica: ogni periferica sarà ripresa nella lezione indicata. La numerazione segue la microprogettazione a 12 lezioni.")
d.table(s, 1.31, 2.0, 11.54, [
    ["Periferica", "Cosa fa", "Nel corso"],
    ["GPIO", "legge e scrive livelli logici sui pin", "lezioni 1, 3"],
    ["ADC", "converte una tensione in un numero", "lezioni 2, 3, 5"],
    ["DAC", "converte un numero in una tensione", "lezione 3"],
    ["Timer e PWM", "misura tempi, genera impulsi e onde quadre", "lezioni 3, 4, 10"],
    ["UART", "comunicazione seriale con il PC", "lezioni 1, 6"],
    ["I2C e SPI", "bus per sensori e moduli", "lezioni 6, 8"],
    ["WiFi (ESP32-S3)", "comunicazione in rete", "lezione 11"],
], colw=[2.6, 6.2, 2.7], size=14, row_h=0.48, align="llc", bold_first_col=True)

s = d.new("Cosa cercare in un datasheet", notes=
    "Esercizio guidato: un LED rosso con Vf ≈ 2 V su un pin a 5 V, corrente massima 8 mA. R ≥ (5 − 2) / 0,008 = 375 Ω → valore E12 superiore 390 Ω, scelta prudente 470 Ω → I ≈ 6,4 mA. "
    "Collegare al dimensionamento del LED fatto nella lezione 1 del corso di elettronica, dove la corrente era 10…20 mA.")
d.card(s, 1.31, 2.0, 5.57, 3.0, "blue", "Le sezioni utili", [
    [("Absolute maximum ratings", True), (": valori da non superare mai", False)],
    [("Electrical characteristics", True), (": valori garantiti di funzionamento", False)],
    [("Pinout", True), (": funzione di ogni pin", False)],
    [("Block diagram", True), (": periferiche disponibili", False)]], size=15)
d.card(s, 7.28, 2.0, 5.57, 3.0, "orange", "Esempio: LED su un pin", [
    {"t": "pin a 5 V, massimo 8 mA, LED rosso Vf ≈ 2 V", "bullet": None},
    {"t": [("R ≥ (5 − 2) V / 8 mA = 375 Ω", True)], "bullet": None},
    {"t": "valore scelto 470 Ω → I ≈ 6,4 mA", "bullet": None}], size=15)
d.text(s, 1.31, 5.3, 11.54, 1.2, [
    {"t": [("Documenti della scheda: ", True), ("datasheet ABX00087 e piedinatura su docs.arduino.cc; manuale RA4M1 sul sito Renesas.", False)], "size": 16},
    {"t": "Prima di chiedere all'AI, cercare il dato nel datasheet: l'AI può confondere UNO R3 e UNO R4.", "size": 16}])

# 1.5
d.section("1.5 · Dal sorgente al firmware", "Dal sorgente al firmware",
          ["La catena di compilazione", "L'IDE Arduino", "La struttura dello sketch"])

s = d.new("La catena di compilazione", notes=
    "Lo sketch .ino è C++. L'IDE aggiunge le dichiarazioni mancanti, il compilatore produce codice macchina per il Cortex-M4, il linker unisce sketch, core Arduino e librerie in un unico file binario. "
    "Il caricamento passa dall'USB al modulo ESP32-S3, che scrive la Flash dell'RA4M1. Il messaggio finale dell'IDE riporta l'occupazione di Flash e RAM: collegarlo alla tabella delle memorie.")
steps = [("blue", ["Sketch", ".ino (C++)"]), ("blue", ["Compilatore", "codice macchina"]),
         ("navy", ["Linker", "+ core e librerie"]), ("orange", ["File binario", "firmware"]),
         ("green", ["Caricamento", "USB → Flash"])]
for i, (k, l) in enumerate(steps):
    x = 1.31 + i * 2.36
    d.block(s, x, 2.2, 2.0, 1.3, k, l)
    if i < 4:
        d.arrow(s, x + 2.0, 2.85, x + 2.36, 2.85)
d.card(s, 1.31, 4.0, 5.57, 2.6, "blue", "Cosa dice l'IDE", [
    "Verifica: compila senza caricare",
    "Carica: compila e scrive la Flash",
    "occupazione di Flash e RAM in byte"], size=15)
d.card(s, 7.28, 4.0, 5.57, 2.6, "green", "Il firmware resta", [
    "è nella Flash: riparte a ogni accensione",
    "il reset riavvia il programma da capo",
    "un nuovo caricamento lo sostituisce"], size=15)

s = d.new("L'IDE Arduino", notes=
    "IDE 2.x da www.arduino.cc/en/software. Per la UNO R4 serve il pacchetto 'Arduino UNO R4 Boards' dal Boards Manager. "
    "Prima di caricare: Strumenti → Scheda → Arduino UNO R4 WiFi e la porta corretta. Le preferenze (Sketchbook location) si impostano sulla cartella di lavoro del corso.")
d.fit_image(s, IMG + "ide_menu.jpg", 1.31, 1.95, 6.6, 4.6)
d.card(s, 8.2, 1.95, 4.65, 4.6, "blue", "Prima di caricare", [
    "IDE 2.x da arduino.cc/en/software",
    "Boards Manager: Arduino UNO R4 Boards",
    "Strumenti → Scheda: UNO R4 WiFi",
    "Strumenti → Porta: quella della scheda",
    "File → Esempi → 01.Basics → Blink"], size=15, bullet="num")

s = d.new("La struttura dello sketch", notes=
    "setup() viene eseguita una sola volta dopo il reset; loop() viene ripetuta all'infinito. Senza sistema operativo, questo ciclo infinito (super loop) è la struttura tipica di un firmware embedded. "
    "delay() ferma la CPU: durante l'attesa la scheda non fa altro. Lo vedremo nella lezione 4.")
d.code(s, 1.31, 2.0, 6.3, 4.4, [
    "void setup() {",
    "  pinMode(LED_BUILTIN, OUTPUT);",
    "}",
    "",
    "void loop() {",
    "  digitalWrite(LED_BUILTIN, HIGH);",
    "  delay(1000);",
    "  digitalWrite(LED_BUILTIN, LOW);",
    "  delay(1000);",
    "}"], size=15)
d.card(s, 7.9, 2.0, 4.95, 2.05, "blue", "setup()", [
    "eseguita una volta dopo il reset",
    "configura i pin e le periferiche"], size=15)
d.card(s, 7.9, 4.35, 4.95, 2.05, "green", "loop()", [
    "ripetuta all'infinito",
    "delay() ferma la CPU per il tempo indicato"], size=15)

# 1.6
d.section("1.6 · Metodo di lavoro: Git, GitHub e AI", "Metodo di lavoro: Git, GitHub e AI",
          ["Controllo di versione con Git e GitHub", "Regole per l'uso dell'AI nel corso", "Prevedo, misuro, spiego"])

s = d.new("Controllo di versione con Git e GitHub", notes=
    "Git è lo strumento locale: salva la storia del progetto (commit). GitHub è il servizio online che ospita il repository: backup, condivisione, consegna. "
    "Ogni studente crea un repository per il modulo; ogni esercitazione è una cartella con sketch, registro dei prompt e tabella delle misure.")
d.table(s, 1.31, 2.0, 6.2, [
    ["", "Git", "GitHub"],
    ["Cos'è", "programma sul PC", "servizio online"],
    ["Serve per", "salvare la storia (commit)", "backup, condivisione, consegna"],
    ["Account", "non serve", "serve (gratuito)"],
], colw=[1.4, 2.4, 2.4], size=14, row_h=0.6, bold_first_col=True)
d.code(s, 7.8, 2.0, 5.05, 2.4, [
    "git init",
    "git add .",
    "git commit -m \"AR01 Blink\"",
    "git push"], size=15)
d.card(s, 1.31, 4.75, 11.54, 1.8, "green", "Struttura del repository", [
    [("una cartella per esercitazione", True), (": sketch commentato, registro dei prompt, tabella delle misure, conclusioni", False)],
    [("un commit per ogni passo significativo", True), (", con un messaggio che dice cosa è cambiato", False)]], size=15)

s = d.new("Regole per l'uso dell'AI nel corso", notes=
    "L'AI è ammessa e va dichiarata. Il registro dei prompt è un file di testo nella cartella dell'esercitazione: prompt, risposta sintetica, cosa è stato modificato e perché. "
    "Il codice consegnato deve essere commentato dallo studente riga per riga: se non lo sa spiegare, non è suo. La valutazione si basa sulla spiegazione e sulle misure.")
rules = [("blue", "Dichiarata", "si indica sempre quando e come è stata usata"),
         ("orange", "Registro dei prompt", "prompt, risposta, modifiche fatte e motivo"),
         ("green", "Codice spiegato", "ogni riga commentata con parole proprie"),
         ("purple", "Verificata con misure", "il codice funziona solo se lo conferma lo strumento")]
for i, (k, h, b) in enumerate(rules):
    col, row = i % 2, i // 2
    d.card(s, 1.31 + col * 5.92, 2.0 + row * 1.7, 5.62, 1.45, k, h, [{"t": b, "bullet": None}], size=15)
d.text(s, 1.31, 5.6, 11.54, 0.6, [{"t": [("Si valutano la spiegazione e le misure, ", True), ("non il fatto che lo sketch funzioni.", False)], "size": 16}])

s = d.new("Prevedo, misuro, spiego", notes=
    "È lo schema di tutte le esercitazioni del modulo. La previsione va scritta prima di caricare il codice, con numeri e unità di misura. "
    "La differenza tra previsto e misurato è il punto più interessante: va spiegata, non nascosta.")
ph = [("blue", "1 · Prevedo", "prima di caricare: tempi, tensioni, valori attesi, scritti con l'unità di misura"),
      ("orange", "2 · Misuro", "oscilloscopio, multimetro, monitor seriale: valori riportati in tabella"),
      ("green", "3 · Spiego", "da dove viene la differenza? è un errore, un limite o un effetto atteso?")]
for i, (k, h, b) in enumerate(ph):
    x = 1.31 + i * 3.945
    d.card(s, x, 2.0, 3.65, 2.1, k, h, [{"t": b, "bullet": None}], size=15, head_size=20)
    if i < 2:
        d.arrow(s, x + 3.65, 3.05, x + 3.945, 3.05)
d.card(s, 1.31, 4.45, 11.54, 1.4, "navy", "Esempio con Blink", [
    {"t": "prevedo: periodo 2,000 s → misuro con l'oscilloscopio su D13 → spiego lo scarto (tempo di esecuzione delle istruzioni, precisione del clock)", "bullet": None}], size=15)

# LAB
s = d.new("Installazione e primo caricamento", title_w=9.0, notes=
    "Tempo 25'. Se la porta non compare: provare un altro cavo (alcuni cavi USB-C sono solo di alimentazione), un'altra porta USB, riavviare l'IDE. "
    "Su Windows la porta è COMx, su Linux /dev/ttyACMx, su macOS /dev/cu.usbmodemxxxx.")
d.tag(s, "LAB · 25'", "green")
d.card(s, 1.31, 1.9, 5.94, 4.8, "green", "Consegna", [
    "installare l'IDE Arduino 2.x",
    "installare il pacchetto Arduino UNO R4 Boards",
    "collegare la scheda con il cavo USB-C",
    "selezionare scheda e porta",
    "aprire l'esempio Blink e caricarlo",
    "verificare: LED su D13 lampeggiante, TX/RX durante il caricamento"], size=15, bullet="num", head_size=17)
d.table(s, 7.55, 1.9, 5.3, [
    ["Sintomo", "Prima verifica"],
    ["porta non visibile", "cavo dati, altra porta USB"],
    ["errore di caricamento", "scheda e porta selezionate"],
    ["LED fermo", "sketch caricato senza errori"],
], colw=[2.3, 3.0], size=14, row_h=0.55, align="ll")
d.text(s, 7.55, 4.3, 5.3, 1.6, [{"t": "Annotare l'occupazione di Flash e RAM indicata dall'IDE: servirà per il confronto con le memorie della scheda.", "size": 14, "color": GREY}])

s = d.new("AR01 – Blink: prevedo, misuro, spiego", title_w=9.0, notes=
    "Tempo 40'. Oscilloscopio sul pin D13 (sonda x10, massa sul GND della scheda). Con delay(1000) il periodo misurato è molto vicino a 2 s; riducendo il ritardo diventa visibile il tempo di esecuzione di digitalWrite e del ciclo loop. "
    "Chiedere di spiegare perché lo scarto relativo cresce al diminuire del ritardo. Non dare i valori: vanno misurati.")
d.tag(s, "LAB · 40'", "green")
d.card(s, 1.31, 1.9, 5.3, 4.8, "green", "Consegna", [
    "scrivere nella tabella il periodo previsto per ogni valore di delay",
    "misurare il periodo su D13 con l'oscilloscopio",
    "ripetere con 100, 10 e 1 ms",
    "calcolare lo scarto e spiegarlo in tre righe",
    "salvare sketch, tabella e spiegazione nel repository"], size=15, bullet="num", head_size=17)
d.table(s, 6.91, 1.9, 5.94, [
    ["delay [ms]", "T previsto", "T misurato", "Scarto"],
    ["1000", "", "", ""],
    ["100", "", "", ""],
    ["10", "", "", ""],
    ["1", "", "", ""],
], colw=[1.4, 1.5, 1.5, 1.4], size=14, row_h=0.55)
d.text(s, 6.91, 4.85, 5.94, 1.6, [{"t": [("Domanda: ", True), ("perché lo scarto in percentuale cresce quando il ritardo diminuisce?", False)], "size": 16}])

s = d.new("AR02 – Quanto è veloce un'uscita digitale?", title_w=9.0, notes=
    "Tempo 30'. Loop con sole due istruzioni digitalWrite(HIGH) e digitalWrite(LOW), senza delay. Si misura la frequenza dell'onda su un pin libero (es. D8). "
    "L'onda non è simmetrica: il tempo a livello basso include il ritorno all'inizio del loop. Nella lezione 3 si confronta con l'accesso diretto ai registri.")
d.tag(s, "LAB · 30'", "green")
d.code(s, 1.31, 1.9, 5.3, 2.3, [
    "void loop() {",
    "  digitalWrite(8, HIGH);",
    "  digitalWrite(8, LOW);",
    "}"], size=15)
d.card(s, 1.31, 4.45, 5.3, 2.25, "orange", "Prevedo", [
    "clock 48 MHz: quanto può durare un'istruzione?",
    "l'onda su D8 sarà simmetrica?"], size=15, head_size=17)
d.card(s, 6.91, 1.9, 5.94, 4.8, "green", "Consegna", [
    "scrivere la previsione prima di caricare",
    "misurare frequenza, tempo alto e tempo basso",
    "confrontare con la previsione",
    "spiegare perché il tempo basso è più lungo",
    "salvare misure e spiegazione nel repository"], size=15, bullet="num", head_size=17)

s = d.new("Primo repository e consegna", title_w=9.0, notes=
    "Tempo 25'. Ogni studente crea il repository del modulo e carica AR01 e AR02. Il registro dei prompt è obbligatorio anche se l'AI non è stata usata (si scrive 'non usata').")
d.tag(s, "LAB · 25'", "green")
d.card(s, 1.31, 1.9, 5.94, 4.8, "green", "Consegna", [
    "creare l'account GitHub e il repository del modulo",
    "configurare Git: nome ed e-mail",
    "una cartella per AR01 e una per AR02",
    "aggiungere sketch commentato, tabella, spiegazione e registro dei prompt",
    "commit e push; verificare i file su GitHub"], size=15, bullet="num", head_size=17)
d.code(s, 7.55, 1.9, 5.3, 2.6, [
    "arduino-modulo/",
    "  AR01_blink/",
    "    AR01_blink.ino",
    "    misure.md",
    "    prompt.md",
    "  AR02_velocita_uscita/"], size=14)
d.card(s, 7.55, 4.75, 5.3, 1.95, "blue", "Prossima lezione", [
    "si completa il sensore di distanza",
    "Arduino legge V_dist e gestisce l'allarme"], size=15, head_size=17)

d.autoverifica([
    ("Termostato di casa", "Quali vincoli di sistema embedded ha?"),
    ("MCU o microprocessore?", "Che cosa integra il chip in ciascun caso?"),
    ("LED su un pin della UNO R4", "Quale resistenza minima, e perché?"),
    ("Sketch caricato, scheda riaccesa", "Il programma c'è ancora? Dove si trova?"),
    ("Blink con delay(1)", "Perché il periodo misurato non è 2 ms esatti?"),
    ("Codice scritto con l'AI", "Cosa deve contenere la consegna?"),
], notes="Soluzioni: 1) tempo di risposta, memoria ridotta, consumo, interfaccia con sensore e relè. 2) MCU: CPU, memorie e periferiche; µP: solo CPU. "
         "3) (5 − Vf)/8 mA, circa 375 Ω con LED rosso; si sceglie 470 Ω. 4) Sì, nella Flash. 5) tempo di esecuzione di digitalWrite e del loop. "
         "6) sketch commentato riga per riga, registro dei prompt, misure e spiegazione.")

out = sys.argv[1]
d.save(out)
print("ok", d.n)
