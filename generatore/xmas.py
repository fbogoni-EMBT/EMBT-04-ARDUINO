# Project  : Corso Programmazione Arduino - slide delle lezioni
# File     : xmas.py
# Title    : Generatore slide Christmas Arduino Contest
# Author   : Fabrizio Bogoni (Bosmart)
# Date     : 2026-12-17
# Revision : 00
# Hardware : nessuno (script Python 3 + python-pptx)
# Notes    : lib.py deve stare in /tmp/gen; template = deck della lezione 2; output in /tmp/w

import sys
sys.path.insert(0, "/tmp/gen")
from lib import *

RED = "C62828"; OFF = "E3E3E3"; DARK = "2B2B2B"

d = Deck("/tmp/w/tpl.pptx", "Christmas Arduino Contest",
         "Fabrizio Bogoni, Andrea Faccio")
d.cover_notes("Lezione speciale prima di Natale. Gruppi di massimo 3 persone animano la matrice LED della UNO R4 WiFi "
              "a ritmo di un brano natalizio, partendo da uno sketch comune che acquisisce il segnale del microfono. "
              "Gli ultimi 15 minuti sono dedicati al Kahoot sul corso.")


def matrix(s, x, y, rows, cell=0.24, title=None):
    """disegna la matrice 8x12; rows = 8 stringhe da 12 caratteri ('#' acceso)"""
    d.box(s, x - 0.12, y - 0.12, 12 * cell + 0.24, 8 * cell + 0.24, DARK, adj=0.05)
    for r, line in enumerate(rows):
        for c, ch in enumerate(line):
            sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + c * cell + 0.03), Inches(y + r * cell + 0.03),
                                    Inches(cell - 0.06), Inches(cell - 0.06))
            sh.fill.solid(); sh.fill.fore_color.rgb = rgb(RED if ch == "#" else "4A4A4A")
            sh.line.fill.background(); sh.shadow.inherit = False
    if title:
        d.text(s, x - 0.12, y + 8 * cell + 0.18, 12 * cell + 0.24, 0.4,
               [{"t": title, "size": 15, "bold": True, "color": NAVY, "align": "c"}])


# ---------------------------------------------------------------- percorso
s = d.new("Il percorso della lezione: 4 ore", notes=
    "TEMPI INDICATIVI (solo per il docente)\n"
    "Presentazione della sfida e formazione dei gruppi 15' · Come funziona lo sketch 25' · Montaggio e taratura 30' · "
    "PAUSA 10' · Sviluppo degli effetti 100' · Esibizioni 25' · Consegna su Moodle 10' · Kahoot 15'.\n"
    "Se la lezione è più corta, ridurre lo sviluppo degli effetti: le altre fasi restano.")
d.table(s, 1.31, 1.95, 7.3, [
    ["Fase", "Attività", "Tempo"],
    ["1", "La sfida, le regole, i gruppi", "15'"],
    ["2", "Come funziona lo sketch", "25'"],
    ["3", "Montaggio del microfono e taratura", "30'"],
    ["", "Pausa", "10'"],
    ["4", "Sviluppo degli effetti in gruppo", "100'"],
    ["5", "Esibizioni: il contest", "25'"],
    ["6", "Consegna su Moodle: sketch e appunti", "10'"],
    ["7", "Kahoot sul corso", "15'"],
], colw=[0.8, 5.3, 1.2], size=15, row_h=0.47, align="clc")
d.card(s, 8.9, 1.95, 3.95, 4.25, "green", "Al termine ogni gruppo ha…", [
    "una matrice LED che segue la musica",
    "almeno un effetto natalizio scritto dal gruppo",
    "i parametri tarati sul proprio microfono",
    "una pagina di appunti su Moodle"], size=15, head_size=17)

# ---------------------------------------------------------------- la sfida
s = d.new("La sfida", notes=
    "Formare i gruppi (massimo 3 persone) e assegnare a ciascuno un brano: Jingle Bells, Let It Snow, Feliz Navidad, "
    "All I Want for Christmas Is You, Rockin' Around the Christmas Tree, Last Christmas. Il brano si riproduce dal telefono o dal PC vicino al microfono. "
    "Il lavoro non è valutato: lo sketch e gli appunti servono come spunto per le attività future.")
d.tag(s, "CONTEST", "orange", w=1.73)
d.card(s, 1.31, 1.95, 5.57, 2.2, "blue", "Obiettivo", [
    "animare la matrice LED della UNO R4 WiFi a ritmo di un brano natalizio",
    "lo sketch comune ascolta il microfono: voi create gli effetti"], size=16)
d.card(s, 7.28, 1.95, 5.57, 2.2, "orange", "Regole", [
    "gruppi di massimo 3 persone",
    "un brano natalizio per gruppo (Jingle Bells & co.)",
    "si parte dallo sketch XMAS_christmas_contest"], size=16)
d.card(s, 1.31, 4.4, 5.57, 2.2, "purple", "Intelligenza artificiale", [
    "solo per creare effetti video sulla matrice",
    "acquisizione e taratura si fanno a mano",
    "i prompt usati vanno negli appunti"], size=16)
d.card(s, 7.28, 4.4, 5.57, 2.2, "green", "Consegna (non valutata)", [
    "sketch e una pagina di appunti su Moodle",
    "nessuna relazione",
    "il materiale servirà come spunto per le attività future"], size=16)

# ---------------------------------------------------------------- hardware
s = d.new("Materiale e collegamenti", notes=
    "Microfono: Adafruit MAX4466 (Electret Microphone Amplifier with Adjustable Gain, prodotto 1063). "
    "Ha tre pin: OUT, GND, VCC. Si alimenta dal pin 3.3V della scheda, che Adafruit indica come l'alimentazione meno rumorosa; "
    "funziona anche a 5 V. Nessun componente esterno: l'uscita va direttamente su A0.")
d.block(s, 1.31, 2.3, 2.6, 1.4, "orange", ["Microfono", "Adafruit MAX4466", "uscita OUT"])
d.arrow(s, 3.91, 3.0, 5.11, 3.0)
d.text(s, 3.85, 2.55, 1.35, 0.4, [{"t": "A0", "size": 15, "bold": True, "align": "c", "color": NAVY}])
d.block(s, 5.11, 2.3, 2.9, 1.4, "blue", ["Arduino UNO R4 WiFi", "ADC a 10 bit", "sketch XMAS"])
d.arrow(s, 8.01, 3.0, 9.21, 3.0)
d.block(s, 9.21, 2.3, 3.64, 1.4, "green", ["Matrice LED 12 × 8", "96 LED rossi", "+ LED di bordo D13"])
d.table(s, 1.31, 4.2, 6.6, [
    ["MAX4466", "Arduino"],
    ["VCC", "3.3V (consigliato) o 5V"],
    ["GND", "GND"],
    ["OUT", "A0"],
], size=15, row_h=0.45)
d.card(s, 8.3, 4.2, 4.55, 1.8, "orange", "Materiale", [
    "Arduino UNO R4 WiFi e cavo USB",
    "Adafruit MAX4466 e 3 cavetti",
    "telefono o PC per il brano"], size=15, head_size=17)

# ---------------------------------------------------------------- MAX4466
s = d.new("Il microfono: Adafruit MAX4466", notes=
    "Il modulo unisce una capsula electret e l'amplificatore operazionale MAX4466. Il guadagno si regola con il trimmer "
    "sul retro della scheda, da 25x a 125x, con un piccolo cacciavite a taglio. Ruotare di poco alla volta e guardare l'effetto "
    "sul Serial Plotter. Prima si regola il guadagno in hardware, poi si rifiniscono OFFSET_RUMORE e AMP_MAX (o LOG_MAX) nello sketch. "
    "Uscita rail-to-rail: con guadagno troppo alto il segnale tocca 0 e il fondo scala e la barra resta sempre piena. "
    "Fonte: Adafruit, Microphone Amplifier Breakout (learn.adafruit.com).")
d.tag(s, "HARDWARE", "orange", w=1.89)
# scheda disegnata: capsula, trimmer, tre pin
d.box(s, 1.31, 2.0, 3.3, 3.9, "1F3A93", adj=0.06)
cap = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(2.11), Inches(2.3), Inches(1.7), Inches(1.7))
cap.fill.solid(); cap.fill.fore_color.rgb = rgb("B8B8B8"); cap.line.color.rgb = rgb("6B6B6B"); cap.shadow.inherit = False
d.text(s, 1.31, 4.05, 3.3, 0.35, [{"t": "capsula electret", "size": 12, "color": WHITE, "align": "c"}])
for i, pin in enumerate(["OUT", "GND", "VCC"]):
    x = 1.71 + i * 0.95
    d.box(s, x, 4.6, 0.6, 0.6, "D4AF37", adj=0.5)
    d.text(s, x - 0.2, 5.25, 1.0, 0.4, [{"t": pin, "size": 14, "bold": True, "color": WHITE, "align": "c"}])
d.text(s, 1.31, 6.0, 3.3, 0.4, [{"t": "trimmer del guadagno: sul retro", "size": 13, "color": GREY, "align": "c"}])
d.card(s, 4.95, 2.0, 3.85, 3.9, "blue", "Caratteristiche", [
    "alimentazione da 2,4 V a 5 V",
    "a riposo l'uscita sta a VCC/2: ≈ 1,65 V a 3,3 V (≈ 338 sull'ADC)",
    "uscita rail-to-rail, fino a VCC picco-picco",
    "guadagno regolabile da 25x a 125x"], size=15, head_size=17)
d.card(s, 9.05, 2.0, 3.8, 3.9, "green", "Regolare il guadagno", [
    {"t": "trimmer a metà corsa, brano al volume dell'esibizione", "bullet": "num"},
    {"t": "guardare l'ampiezza sul Serial Plotter", "bullet": "num"},
    {"t": "barra sempre piena o segnale che tocca 0 e 1023: ridurre", "bullet": "num"},
    {"t": "barra quasi ferma: aumentare", "bullet": "num"},
    {"t": "poi rifinire OFFSET_RUMORE e AMP_MAX", "bullet": "num"}], size=14, head_size=17)
d.text(s, 4.95, 6.05, 7.9, 0.4, [{"t": "Piccolo cacciavite a taglio, pochi gradi alla volta: il trimmer è delicato.", "size": 14, "color": GREY}])

# ---------------------------------------------------------------- segnale
s = d.new("Il segnale del microfono", notes=
    "Il microfono non restituisce il volume: restituisce l'onda sonora, che oscilla attorno a un valore centrale "
    "(metà alimentazione: circa 338 a 3,3 V, circa 512 a 5 V, con l'ADC a 10 bit). Più il suono è forte, più l'onda si allarga. "
    "Per avere il volume si misura l'ampiezza picco-picco in una finestra breve: 50 ms sono 20 misure al secondo, "
    "abbastanza per seguire il ritmo e per l'occhio (che percepisce variazioni fino a circa 20 Hz).")
d.card(s, 1.31, 1.95, 5.57, 4.3, "blue", "Cosa arriva su A0", [
    "un'onda che oscilla attorno a VCC/2 (≈ 338 a 3,3 V)",
    "suono forte → oscillazione ampia",
    "silenzio → solo rumore di fondo",
    "un singolo campione non dice quanto è forte il suono"], size=16)
d.card(s, 7.28, 1.95, 5.57, 4.3, "green", "Come si misura il volume", [
    "per FINESTRA_MS = 50 ms si legge A0 il più velocemente possibile",
    "si tengono il valore massimo e il valore minimo",
    "ampiezza = massimo − minimo − OFFSET_RUMORE",
    "20 misure al secondo: si segue il ritmo del brano"], size=16)

# ---------------------------------------------------------------- 6 passi
s = d.new("Lo sketch in sei passi", notes=
    "Mostrare lo sketch nell'IDE e ritrovare i sei commenti numerati nel loop(). "
    "I passi 1-4 non si toccano: si regolano solo i parametri. Il passo 5 è il punto di ingresso dei gruppi.")
steps = [("Acquisizione", "min e max per 50 ms", "blue"),
         ("Ampiezza", "picco-picco − rumore", "blue"),
         ("Livello", "0…96 LED, lineare o log", "blue"),
         ("Colpo", "battuta: ampiezza ≫ media", "blue"),
         ("Effetto", "disegnaEffetto()", "orange"),
         ("Uscita", "matrice e LED D13", "green")]
for i, (h, b, k) in enumerate(steps):
    x = 1.31 + i * 1.95
    d.block(s, x, 2.3, 1.75, 1.6, k, [h, b], size=15, line=(k == "orange"))
    d.circle(s, x + 0.6, 1.75, 0.5, str(i + 1), fill=PAL[k][0], size=16)
    if i < 5:
        d.arrow(s, x + 1.75, 3.1, x + 1.95, 3.1)
d.card(s, 1.31, 4.4, 7.4, 1.9, "blue", "Passi 1–4 e 6: non si modificano", [
    "si regolano solo i parametri in cima allo sketch",
    "il Serial Plotter mostra ampiezza, media, livello e colpo"], size=15, head_size=17)
d.card(s, 8.95, 4.4, 3.9, 1.9, "orange", "Passo 5: qui lavorate voi", [
    "ingressi: livello, colpo, passo",
    "uscita: frame[riga][colonna]"], size=15, head_size=17)

# ---------------------------------------------------------------- acquisizione codice
s = d.new("Passi 1 e 2: acquisizione e ampiezza", notes=
    "Rispetto agli sketch dell'anno scorso: il minimo e il massimo si controllano con due if separati (con else if un campione "
    "poteva non aggiornare il minimo) e l'ampiezza si calcola con un int con segno e si limita a zero, invece di usare un unsigned "
    "e scartare i valori oltre 5000.")
d.code(s, 1.31, 1.95, 7.0, 4.4, [
    "int segnaleMax = 0;",
    "int segnaleMin = 1023;",
    "unsigned long inizio = millis();",
    "while (millis() - inizio < FINESTRA_MS) {",
    "  int campione = analogRead(PIN_MIC);",
    "  if (campione > segnaleMax) segnaleMax = campione;",
    "  if (campione < segnaleMin) segnaleMin = campione;",
    "}",
    "",
    "int ampiezza = segnaleMax - segnaleMin",
    "               - OFFSET_RUMORE;",
    "if (ampiezza < 0) ampiezza = 0;"], size=14)
d.card(s, 8.6, 1.95, 4.25, 4.4, "blue", "Da notare", [
    "millis() conta il tempo senza fermare la scheda (niente delay)",
    "massimo e minimo partono dagli estremi opposti",
    "OFFSET_RUMORE toglie il rumore di fondo",
    "in silenzio l'ampiezza deve stare vicino a 0"], size=15, head_size=17)

# ---------------------------------------------------------------- scala
s = d.new("Passo 3: scala lineare o logaritmica", notes=
    "L'orecchio percepisce il volume in modo logaritmico (per questo si usano i decibel). Con la scala lineare i passaggi deboli "
    "accendono pochi LED e quelli forti saturano subito; con la scala logaritmica la barra si muove anche sui suoni deboli. "
    "Valori della tabella calcolati con i parametri predefiniti (AMP_MIN 20, AMP_MAX 400, LOG_MIN 1,3, LOG_MAX 2,6). "
    "Far provare le due scale con lo stesso brano e annotare quale funziona meglio.")
d.code(s, 1.31, 1.95, 6.3, 2.55, [
    "#define SCALA 0   // 0 lineare, 1 logaritmica",
    "",
    "// lineare",
    "livello = map(ampiezza, AMP_MIN, AMP_MAX, 0, 96);",
    "// logaritmica",
    "livello = (log10(ampiezza) - LOG_MIN)",
    "          * 96 / (LOG_MAX - LOG_MIN);"], size=13)
d.table(s, 7.9, 1.95, 4.95, [
    ["Ampiezza", "LED lineare", "LED log"],
    ["20", "0", "0"],
    ["50", "7", "29"],
    ["100", "20", "51"],
    ["200", "45", "73"],
    ["400", "96", "96"],
], size=15, row_h=0.43)
d.card(s, 1.31, 4.75, 11.54, 1.55, "green", "Quale scegliere?", [
    "lineare: semplice, ma i passaggi deboli si vedono poco",
    "logaritmica: segue meglio come l'orecchio sente il volume; provatele entrambe sul vostro brano"], size=15, head_size=17)

# ---------------------------------------------------------------- parametri
s = d.new("I parametri da regolare", notes=
    "Tutti i parametri sono nella sezione PARAMETRI DA REGOLARE in cima allo sketch. Cambiarne uno alla volta e annotare "
    "valore e risultato negli appunti di gruppo.")
d.table(s, 1.31, 1.9, 11.54, [
    ["Parametro", "Predefinito", "Cosa cambia", "Se lo aumento…"],
    ["FINESTRA_MS", "50", "durata di ogni misura [ms]", "più stabile, meno reattivo"],
    ["OFFSET_RUMORE", "100", "rumore di fondo tolto all'ampiezza", "ignora più rumore, meno sensibile"],
    ["AMP_MIN / AMP_MAX", "20 / 400", "ampiezze per 0 e 96 LED (lineare)", "AMP_MAX più alto: meno sensibile"],
    ["LOG_MIN / LOG_MAX", "1,3 / 2,6", "log10 dell'ampiezza per 0 e 96 LED", "LOG_MAX più alto: meno sensibile"],
    ["LED_MIN / LED_MAX", "50 / 200", "soglia di silenzio e sensibilità del LED D13", "LED più spento"],
    ["FATTORE_COLPO", "1,6", "quanto sopra la media serve per un colpo", "meno colpi, solo i più netti"],
    ["AMP_MIN_COLPO", "40", "ampiezza minima per un colpo", "niente colpi sui passaggi deboli"],
    ["PESO_MEDIA", "0,05", "velocità con cui la media segue la musica", "media più nervosa"],
    ["SCALA · EFFETTO", "0 · 0", "scala del livello · effetto mostrato", "—"],
], colw=[2.3, 1.4, 4.4, 3.4], size=14, row_h=0.45, align="lcll", bold_first_col=True)

# ---------------------------------------------------------------- taratura
s = d.new("Taratura con il Serial Plotter", notes=
    "Strumenti → Serial Plotter, 115200 baud. Le quattro curve hanno un'etichetta: ampiezza, media, livello, colpo (0 o 100). "
    "Prima il silenzio, poi il brano al volume che si userà nell'esibizione. Annotare i valori scelti.")
d.tag(s, "TARATURA", "green", w=1.89)
for i, (h, b) in enumerate([
        ("Silenzio", "alzare OFFSET_RUMORE finché l'ampiezza resta vicino a 0"),
        ("Brano", "riprodurre il brano e regolare il trimmer del MAX4466"),
        ("Livello", "regolare AMP_MAX (o LOG_MAX) finché nei punti forti si arriva a 96 senza restarci"),
        ("Colpo", "regolare FATTORE_COLPO finché il colpo segue la battuta"),
        ("Annotare", "scrivere i valori scelti negli appunti di gruppo")]):
    y = 1.95 + i * 0.86
    d.circle(s, 1.31, y, 0.55, str(i + 1), fill=GREEN, size=17)
    d.text(s, 2.05, y - 0.02, 7.2, 0.62, [{"t": [(h + ": ", True), (b, False)], "size": 16}], anchor="m")
d.card(s, 9.5, 1.95, 3.35, 4.2, "blue", "Sul plotter", [
    "ampiezza: il volume",
    "media: il volume recente",
    "livello: LED accesi",
    "colpo: 100 sulla battuta"], size=15, head_size=17)

# ---------------------------------------------------------------- punto di ingresso
s = d.new("Passo 5: il punto di ingresso degli effetti", notes=
    "La matrice è frame[8][12]: riga 0 in alto, colonna 0 a sinistra. Prima di ogni effetto il frame viene svuotato. "
    "La funzione accendi(riga, colonna) ignora i punti fuori dalla matrice, quindi non serve controllare i bordi. "
    "La variabile passo cresce di 1 a ogni loop (circa 20 al secondo): serve per le animazioni, per esempio la neve che cade.")
d.code(s, 1.31, 1.95, 6.6, 3.0, [
    "#define EFFETTO 0   // 0 barra, 1 albero, 2 stella",
    "",
    "void disegnaEffetto(int livello, bool colpo) {",
    "#if EFFETTO == 0",
    "  effettoBarra(livello);",
    "#elif EFFETTO == 1",
    "  effettoAlbero(livello, colpo);",
    "...",
    "}"], size=13)
d.card(s, 8.2, 1.95, 4.65, 3.0, "orange", "Cosa avete a disposizione", [
    [("livello", True), (": 0…96, il volume", False)],
    [("colpo", True), (": true sulla battuta", False)],
    [("passo", True), (": contatore dei loop", False)],
    [("accendi(r, c)", True), (": accende un LED", False)],
    [("frame[r][c] = 1", True), (": stessa cosa", False)]], size=15, head_size=17)
matrix(s, 1.55, 5.3, ["#..........."] + ["............"] * 6 + ["...........#"], cell=0.16)
d.text(s, 3.75, 5.3, 9.1, 1.3, [
    {"t": "frame[riga][colonna]: 8 righe × 12 colonne", "size": 16, "bold": True, "color": NAVY},
    {"t": "accendi(0, 0) → in alto a sinistra · accendi(7, 11) → in basso a destra", "size": 15}])

# ---------------------------------------------------------------- effetti di esempio
bar = ['########....', '########....', '########....', '########....', '#######.....', '#######.....', '#######.....', '#######.....']
tree = [".....##.....", "....####....", "....####....", "...######...", "...######...", "..########..", "..########..", ".....##....."]
star = ["#.#..##..#.#", "...#.##.#...", "....####....", "############", "############", "....####....", "...#.##.#...", "#.#..##..#.#"]
s = d.new("Gli effetti di esempio", notes=
    "Tre effetti pronti: si scelgono con EFFETTO 0, 1, 2. Servono come modello: la barra è il codice dell'anno scorso, "
    "l'albero cresce dal basso col volume e accende il puntale sul colpo, la stella si allarga col volume e accende gli angoli sul colpo. "
    "Le immagini sono state ottenute simulando lo sketch con volume alto.")
for i, (rows, t) in enumerate([(bar, "0 · BARRA"), (tree, "1 · ALBERO"), (star, "2 · STELLA")]):
    matrix(s, 1.55 + i * 3.95, 2.1, rows, cell=0.26, title=t)
d.text(s, 1.31, 5.25, 11.54, 1.2, [
    {"t": "barra: si riempie colonna per colonna · albero: cresce col volume, puntale sul colpo · stella: si allarga col volume, angoli sul colpo", "size": 15}])

# ---------------------------------------------------------------- nuovo effetto
s = d.new("Scrivere un nuovo effetto", notes=
    "Ogni gruppo aggiunge almeno un effetto suo. L'AI può essere usata qui: il prompt deve indicare la matrice 8x12, "
    "il frame, gli ingressi livello/colpo/passo e la funzione accendi. Il gruppo deve saper spiegare il codice ottenuto.")
d.card(s, 1.31, 1.95, 5.57, 4.35, "blue", "Come si fa", [
    {"t": "copiare effettoBarra() e rinominarla, es. effettoNeve()", "bullet": "num"},
    {"t": "aggiungere #elif EFFETTO == 3 in disegnaEffetto()", "bullet": "num"},
    {"t": "impostare #define EFFETTO 3", "bullet": "num"},
    {"t": "caricare, provare col brano, correggere", "bullet": "num"},
    {"t": "annotare cosa fa e come risponde alla musica", "bullet": "num"}], size=15)
d.card(s, 7.28, 1.95, 5.57, 4.35, "green", "Idee natalizie", [
    "neve che cade, più veloce col volume (usa passo)",
    "campana che oscilla a ogni colpo",
    "pacco regalo che si apre sul ritornello",
    "renna o slitta che attraversa la matrice",
    "scritta AUGURI con ArduinoGraphics",
    "cambio effetto automatico ogni N colpi"], size=15)

# ---------------------------------------------------------------- AI
s = d.new("Uso dell'intelligenza artificiale", notes=
    "La regola serve a mantenere il lavoro di acquisizione e taratura in mano agli studenti: è la parte che si collega al corso. "
    "Gli effetti grafici sono invece il terreno dove l'AI può aiutare.")
d.tag(s, "AI", "purple", w=1.0)
d.card(s, 1.31, 1.95, 5.57, 2.6, "green", "Sì", [
    "creare o modificare funzioni effetto…()",
    "disegnare forme e animazioni sulla matrice",
    "spiegare una riga di codice che non è chiara"], size=16)
d.card(s, 7.28, 1.95, 5.57, 2.6, "orange", "No", [
    "acquisizione, ampiezza, livello e colpo",
    "taratura dei parametri",
    "riscrivere lo sketch da zero"], size=16)
d.card(s, 1.31, 4.75, 11.54, 1.6, "purple", "Prompt di partenza", [
    {"t": "\"Arduino UNO R4 WiFi, matrice frame[8][12] (riga 0 in alto). Scrivi la funzione effettoNeve(int livello, bool colpo) "
          "che usa accendi(r, c) e la variabile passo: …\"", "bullet": None, "italic": True}], size=15, head_size=17)

# ---------------------------------------------------------------- appunti e consegna
s = d.new("Appunti di gruppo e consegna su Moodle", notes=
    "Niente relazione: una pagina di appunti per gruppo, caricata nella cartella Moodle insieme allo sketch. "
    "Non viene valutata; il materiale servirà come spunto per le attività future.")
d.card(s, 1.31, 1.95, 5.57, 4.4, "blue", "Una pagina di appunti", [
    "componenti del gruppo e brano scelto",
    "scala scelta e valori dei parametri",
    "effetti creati: cosa fanno",
    "cosa ha funzionato e cosa no",
    "prompt usati con l'AI"], size=16)
d.card(s, 7.28, 1.95, 5.57, 4.4, "green", "Cosa caricare su Moodle", [
    "lo sketch, con l'intestazione compilata",
    {"t": "nome: GRUPPOnn_XMAS_REV00.ino", "bold": True},
    "la pagina di appunti (PDF o foto)",
    "facoltativo: un breve video della matrice"], size=16)

# ---------------------------------------------------------------- contest
s = d.new("Le esibizioni: il contest", notes=
    "Ogni gruppo ha circa 2 minuti: una strofa e il ritornello del brano. Subito dopo il docente avvia il voto del gruppo dalla pagina docente: "
    "gli altri studenti, dal telefono o dal PC, danno un voto da 0 a 5 per ogni categoria entro 20 secondi. I componenti del gruppo non votano. "
    "La classifica (somma delle medie delle categorie, massimo 20) si mostra dopo l'ultima esibizione. "
    "Il contest serve a chiudere la lezione in modo leggero: non entra nella valutazione.")
d.tag(s, "CONTEST", "orange", w=1.73)
d.card(s, 1.31, 1.95, 5.57, 4.3, "orange", "Come si svolge", [
    "un gruppo alla volta, circa 2 minuti",
    "una strofa e il ritornello del brano",
    "il gruppo racconta in 30 secondi l'effetto",
    "subito dopo: voto da 0 a 5 per categoria, dal telefono, in 20 secondi",
    "il proprio gruppo non si vota",
    "classifica finale dopo l'ultima esibizione"], size=16)
d.card(s, 7.28, 1.95, 5.57, 4.3, "green", "Categorie", [
    "🎄 effetto più natalizio",
    "🥁 più a tempo con la musica",
    "✨ effetto più creativo",
    "🔧 taratura migliore"], size=16)

# ---------------------------------------------------------------- link per votare
VOTE_URL = "https://www.bosmart.it/ITS/EMBT04/XMAS/votazione_server/index.html"
s = d.new("Vota dal tuo telefono", notes=
    "Mostrare questa slide prima della prima esibizione: ogni studente apre il link, sceglie il proprio nome una volta sola "
    "e lascia la pagina aperta. Dopo ogni esibizione il docente avvia il voto dalla pagina docente.")
d.tag(s, "VOTO", "green", w=1.3)
d.box(s, 1.31, 1.9, 4.6, 4.6, WHITE, line="C9D6E2", adj=0.04)
d.fit_image(s, "/tmp/w/qr_voto.png", 1.46, 2.05, 4.3, 4.3)
d.card(s, 6.3, 1.9, 6.55, 3.3, "green", "Come si vota", [
    {"t": "inquadra il QR code o apri il link", "bullet": "num"},
    {"t": "scegli il tuo nome (una volta sola)", "bullet": "num"},
    {"t": "dopo ogni esibizione: voto da 0 a 5 per categoria", "bullet": "num"},
    {"t": "hai 20 secondi; il tuo gruppo non si vota", "bullet": "num"}], size=17, head_size=19)
d.text(s, 6.3, 5.45, 6.55, 1.0, [
    {"t": "www.bosmart.it/ITS/EMBT04/XMAS/votazione_server", "size": 18, "bold": True, "color": NAVY},
    {"t": "index.html", "size": 15, "color": GREY}])

# ---------------------------------------------------------------- kahoot
s = d.new("Kahoot: ripassiamo il corso", notes=
    "Ultimi 15 minuti. Domande sul corso di elettronica e su quanto fatto con Arduino (lezioni 1 e 2 e matrice LED). "
    "Collegarsi a kahoot.it con il PIN mostrato a schermo.")
d.box(s, 1.31, 2.0, 11.54, 3.4, LPURPLE)
d.text(s, 1.81, 2.35, 10.54, 3.0, [
    {"t": "Kahoot · 15 minuti", "size": 32, "bold": True, "color": PURPLE, "after": 18},
    {"t": "kahoot.it e il PIN a schermo", "size": 21, "bullet": "dot", "after": 10},
    {"t": "domande sul corso di elettronica e sulle lezioni di Arduino", "size": 21, "bullet": "dot", "after": 10},
    {"t": "Buon Natale! 🎄", "size": 21, "bullet": "dot", "after": 10}])

d.save("/tmp/w/Arduino_XMAS_Christmas_Arduino_Contest.pptx")
print("slides", d.n)
