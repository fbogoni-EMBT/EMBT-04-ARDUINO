# Project  : Corso Programmazione Arduino - Christmas Arduino Contest
# File     : kahoot.py
# Title    : Domande Kahoot su Arduino (formato di importazione Kahoot)
# Author   : Fabrizio Bogoni (Bosmart)
# Date     : 2026-12-17
# Revision : 00
# Hardware : nessuno (script Python 3 + openpyxl)
# Notes    : righe 1-7 intestazione, riga 8 titoli colonne, domande dalla riga 9
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill

Q = [
 ("Che cosa distingue un microcontrollore da un microprocessore?",
  ["Ha più core di calcolo", "Integra CPU, memorie e periferiche in un chip", "Funziona solo con Linux", "Non ha memoria Flash"], 20, 2),
 ("Quali due funzioni sono sempre presenti in uno sketch Arduino?",
  ["main() e run()", "start() e stop()", "setup() e loop()", "init() e while()"], 20, 3),
 ("ADC a 10 bit, riferimento 5 V: quanto restituisce analogRead() con 2,5 V sul pin?",
  ["circa 512", "circa 250", "1023", "2500"], 30, 1),
 ("Nella lezione 2, quali blocchi del sensore di distanza ha sostituito Arduino?",
  ["Sensore HC-SR04 e trigger", "Barra LED con LM3914", "Transistor Q2 e buzzer", "Comparatore e oscillatore dell'allarme"], 30, 4),
 ("Perché l'allarme in firmware (AR04) usa due soglie, V_ON e V_OFF?",
  ["Per avere isteresi: niente commutazioni continue vicino alla soglia", "Per comandare due buzzer", "Per misurare due distanze insieme", "Per risparmiare memoria"], 30, 1),
 ("Perché il pin D8 comanda il buzzer attraverso il transistor Q2?",
  ["Il pin D8 può solo leggere", "Il pin dà pochi mA: Q2 fa da interruttore per il buzzer", "Per raddoppiare la frequenza", "Per invertire la logica"], 30, 2),
 ("Quanti LED ha la matrice integrata della UNO R4 WiFi?",
  ["64 (8 × 8)", "128 (16 × 8)", "96 (12 × 8)", "80 (10 × 8)"], 20, 3),
]
for q, a, t, c in Q:
    assert len(q) <= 120, q
    assert all(len(x) <= 75 for x in a), a

wb = Workbook(); ws = wb.active; ws.title = "Sheet1"
ws["B2"] = "Christmas Arduino Contest – domande su Arduino"
ws["B2"].font = Font(bold=True, size=14)
ws["B4"] = "Formato del modello di importazione Kahoot (Crea → Aggiungi domanda → Importa foglio di calcolo)."
heads = ["Question - max 120 characters", "Answer 1 - max 75 characters", "Answer 2 - max 75 characters",
         "Answer 3 - max 75 characters", "Answer 4 - max 75 characters",
         "Time limit (sec) – 5, 10, 20, 30, 60, 90, 120, or 240 secs", "Correct answer(s) - choose at least one"]
for i, h in enumerate(heads):
    cell = ws.cell(row=8, column=2 + i, value=h)
    cell.font = Font(bold=True, color="FFFFFF"); cell.fill = PatternFill("solid", fgColor="46178F")
    cell.alignment = Alignment(wrap_text=True, vertical="center")
for n, (q, a, t, c) in enumerate(Q, start=1):
    r = 8 + n
    ws.cell(row=r, column=1, value=n)
    ws.cell(row=r, column=2, value=q)
    for i, x in enumerate(a):
        ws.cell(row=r, column=3 + i, value=x)
    ws.cell(row=r, column=7, value=t)
    ws.cell(row=r, column=8, value=c)
    for col in range(2, 9):
        ws.cell(row=r, column=col).alignment = Alignment(wrap_text=True, vertical="top")
for col, w in zip("ABCDEFGH", [4, 45, 30, 30, 30, 30, 14, 14]):
    ws.column_dimensions[col].width = w
wb.save("/tmp/w/out/Kahoot_Arduino_domande.xlsx")

md = ["# Kahoot – domande su Arduino (Christmas Arduino Contest)", "",
      "Da aggiungere al Kahoot sul corso di elettronica. La risposta corretta è in **grassetto**.", ""]
for n, (q, a, t, c) in enumerate(Q, start=1):
    md.append(f"**{n}. {q}** ({t} s)")
    md.append("")
    for i, x in enumerate(a, start=1):
        md.append(f"- {'**' + x + '**' if i == c else x}")
    md.append("")
open("/tmp/w/out/Kahoot_Arduino_domande.md", "w").write("\n".join(md))
