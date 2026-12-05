#!/usr/bin/env python3
"""Unisce copertina + corpo dell'ebook, aggiunge metadati e segnalibri per capitolo."""
import sys
from pypdf import PdfReader, PdfWriter

cover, body, out = sys.argv[1:4]
w = PdfWriter()
for p in PdfReader(cover).pages[:1]:
    w.add_page(p)
body_reader = PdfReader(body)
for p in body_reader.pages:
    w.add_page(p)

w.add_metadata({"/Title": "Ancora Insieme · Guida per accompagnare il tuo cane negli anni d'argento",
                "/Author": "Ancora Insieme", "/Subject": "Cura del cane anziano", "/Language": "it-IT"})

# Segnalibri: cerca i titoli dei capitoli nel testo delle pagine
marks = [("Cosa troverai", "Indice"), ("Quando un cane diventa anziano", "01 · Il tempo d'argento"),
         ("Il dolore che non si vede", "02 · I segnali da non ignorare"), ("Controlli, esami e domande", "03 · Il veterinario"),
         ("Una casa a misura di zampe", "04 · Articolazioni e movimento"), ("Alimentazione, peso e denti", "05 · A tavola"),
         ("La demenza senile del cane", "06 · La mente che invecchia"), ("Cani che sentono e vedono", "07 · I sensi"),
         ("La lista dei desideri", "08 · Le piccole felicità"), ("La scala dei sette punti", "09 · Qualità della vita"),
         ("Lasciarlo andare, con amore", "10 · La decisione più difficile"), ("Cosa fare, passo dopo passo", "11 · Dopo"),
         ("Il dolore che merita rispetto", "12 · Il lutto"), ("Lettera al mio cane", "Lettera al mio cane"), ("Fonti", "Fonti")]
texts = [p.extract_text() or "" for p in w.pages]
start = 1
for needle, label in marks:
    for i in range(start, len(texts)):
        if needle in texts[i]:
            w.add_outline_item(label, i)
            start = i + 1
            break
    else:
        print("segnalibro non trovato:", needle)
w.page_mode = "/UseOutlines"
with open(out, "wb") as f:
    w.write(f)
print(f"{out}: {len(w.pages)} pagine")
