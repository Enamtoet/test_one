#!/usr/bin/env python3
"""Genera il quaderno stampabile «I giorni d'argento» (A4) -> src/workbook.html"""
from pathlib import Path

HERE = Path(__file__).parent
PAW = ('<svg class="paw" viewBox="0 0 64 64" aria-hidden="true"><ellipse cx="32" cy="42" rx="14" ry="12"/>'
       '<ellipse cx="14" cy="26" rx="6" ry="8"/><ellipse cx="25" cy="15" rx="6" ry="8"/>'
       '<ellipse cx="39" cy="15" rx="6" ry="8"/><ellipse cx="50" cy="26" rx="6" ry="8"/></svg>')
GIORNI = ["Lun", "Mar", "Mer", "Gio", "Ven", "Sab", "Dom"]
pages: list[str] = []
n = 1


def page(title, sub, body):
    global n
    n += 1
    pages.append(f'<section class="page"><header>{PAW}<div><h1>{title}</h1><p class="sub">{sub}</p></div></header>'
                 f'<main>{body}</main><footer><span>Ancora Insieme · I giorni d\'argento</span><span>{n}</span></footer></section>')


def fields(labels, cols=1):
    return (f'<div class="fields c{cols}">' + "".join(
        f'<div class="f"><label>{l}</label><span class="ln"></span></div>' for l in labels) + "</div>")


def table(heads, rows, widths=None, cls=""):
    cg = "".join(f'<col style="width:{w}%">' for w in widths) if widths else ""
    return (f'<table class="{cls}"><colgroup>{cg}</colgroup><thead><tr>' + "".join(f"<th>{h}</th>" for h in heads)
            + "</tr></thead><tbody>" + ("<tr>" + "<td></td>" * len(heads) + "</tr>") * rows + "</tbody></table>")


def note(text):
    return f'<p class="note">{text}</p>'


# copertina
pages.append(
    '<section class="page cover">' + (HERE / "cover-art-sunset.svg").read_text(encoding="utf-8") + '<div class="ci">'
    '<p class="k">Quaderno stampabile</p><h1>I giorni<br>d\'argento</h1>'
    '<p class="cs">Il diario per accompagnare il tuo cane anziano<br>con attenzione, serenità e amore.</p>'
    '<div class="owner"><span>Il quaderno di</span><span class="ln"></span></div>'
    '<p class="k small">Allegato alla guida «Ancora Insieme»</p></div></section>')

page("Il mio cane d'argento", "Le informazioni essenziali, sempre a portata di mano",
     '<div class="idw"><div class="photo">Incolla qui<br>la sua foto più bella</div>'
     + fields(["Nome", "Data di nascita / età", "Razza / taglia", "Peso attuale", "Microchip n.", "Con noi dal"]) + "</div>"
     + "<h2>Salute</h2>" + fields(["Malattie note", "Allergie", "Alimento attuale e quantità", "Terapie in corso"])
     + "<h2>Contatti</h2>" + fields(["Veterinario di fiducia", "Telefono", "Pronto soccorso veterinario 24h",
                                     "Telefono", "Veterinario a domicilio", "Telefono", "Persona di fiducia", "Telefono"], 2))

# scala qualità della vita
voci = ["Dolore", "Fame", "Sete", "Igiene", "Felicità", "Mobilità", "Più giorni buoni"]
body = "".join(f"<tr><td class='rl'>{v}</td>" + "<td></td>" * 5 + "</tr>" for v in voci)
page("Scala della qualità della vita", "Mese: ______________ · Un punteggio da 0 (molto male) a 10 (ottimo) per ogni voce, una volta a settimana",
     '<table class="qol"><colgroup><col style="width:30%">' + '<col style="width:14%">' * 5 + '</colgroup>'
     '<thead><tr><th>Aspetto</th>' + "".join(f"<th>Settimana {i}<br><span>data ____</span></th>" for i in range(1, 6))
     + f"</tr></thead><tbody>{body}<tr class='tot'><td class='rl'>Totale (su 70)</td>" + "<td></td>" * 5 + "</tr></tbody></table>"
     + '<div class="two"><div class="box"><b>Come leggerla</b><p>Secondo la scala ideata dalla dott.ssa Alice Villalobos, '
       "un totale sopra 35 indica in genere una qualità di vita ancora accettabile con le cure adeguate. "
       "Il dolore conta più di tutto: un punteggio basso nel dolore va sempre discusso con il veterinario. "
       "Guarda la tendenza, non il singolo numero.</p></div>"
     + '<div class="box"><b>Note della settimana</b><div class="lines s"></div></div></div>')

# calendario giorni buoni
cols = 6
head = "<th>Giorno</th>" + "<th>Mese<br>______</th>" * cols
body = "".join(f"<tr><td class='rl c'>{d}</td>" + "<td><span class='dot'></span></td>" * cols + "</tr>" for d in range(1, 32))
page("Il calendario dei giorni buoni", "Ogni sera colora il cerchio: verde = giornata buona · giallo = così così · rosso = giornata difficile",
     f'<table class="cal"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>')

# farmaci
page("Diario dei farmaci", "Terapie, dosi e orari: utile anche per chi si prende cura di lui al posto tuo",
     table(["Farmaco / integratore", "Per cosa", "Dose", "Orari", "Dal", "Al", "Note"], 7, [22, 16, 10, 12, 10, 10, 20])
     + "<h2>Somministrazioni della settimana</h2>"
     + '<table class="grid"><thead><tr><th>Farmaco e orario</th>' + "".join(f"<th>{g}</th>" for g in GIORNI)
     + "</tr></thead><tbody>" + ("<tr><td></td>" + "<td><span class='box'></span></td>" * 7 + "</tr>") * 8 + "</tbody></table>")

# segnali settimanali
segnali = ["Appetito", "Sete", "Mobilità", "Sonno notturno", "Bisogni / incontinenza", "Umore e interesse",
           "Respiro", "Dolore (segni)"]
page("Diario dei segnali", "Settimana dal ____________ · Valuta da 1 (molto male) a 5 (benissimo)",
     '<table class="grid sig"><thead><tr><th>Segnale</th>' + "".join(f"<th>{g}</th>" for g in GIORNI)
     + "</tr></thead><tbody>" + "".join(f"<tr><td class='rl'>{s}</td>" + "<td></td>" * 7 + "</tr>" for s in segnali)
     + "</tbody></table>"
     + '<div class="box"><b>Cosa ho notato (episodi, cambiamenti, domande)</b><div class="lines m"></div></div>')

# peso e visite
page("Peso e visite veterinarie", "Lo storico che il veterinario ti chiederà",
     '<div class="two">' + table(["Data", "Peso (kg)", "Note"], 12, [30, 25, 45])
     + '<div>' + table(["Data", "Esami fatti", "Esito"], 12, [25, 40, 35]) + "</div></div>"
     + "<h2>Domande per la prossima visita</h2>"
     + '<ul class="qs">' + "<li><span class='box'></span><span class='ln'></span></li>" * 7 + "</ul>")

# lista dei desideri
idee = ["Un'alba al mare o al lago", "Una passeggiata solo per annusare", "Un giro in passeggino per cani",
        "Rivedere un vecchio amico", "Un piatto speciale (ok del veterinario)", "Un servizio fotografico di famiglia",
        "L'impronta della sua zampa", "Una gita in auto col naso al vento", "Il posto dove ci siamo conosciuti", "", "", ""]
rows = "".join(f"<tr><td><span class='box'></span></td><td>{i}</td><td></td><td></td></tr>" for i in idee)
page("La nostra lista dei desideri", "Piccole felicità da vivere insieme, adesso",
     '<table class="wish"><colgroup><col style="width:7%"><col style="width:41%"><col style="width:14%"><col style="width:38%">'
     f"</colgroup><thead><tr><th></th><th>Desiderio</th><th>Data</th><th>Com'è andata</th></tr></thead><tbody>{rows}</tbody></table>"
     + note("Scegli cose adatte alle sue forze. Per un cane la felicità è fatta di odori, di cibo buono e della tua vicinanza."))

# spese
page("Il salvadanaio per lui", "Spese di cura e risparmi da parte",
     table(["Data", "Voce (visita, esami, farmaci…)", "Importo €", "Pagato con carta/bonifico", "Fattura conservata"], 15,
           [13, 37, 14, 18, 18])
     + note("Le spese veterinarie danno diritto a una detrazione del 19% sulla parte oltre 129,11 €, fino a 550 € l'anno "
            "per contribuente, se pagate con mezzi tracciabili. Verifica le regole aggiornate con il tuo CAF."))

# ricordi
prompts = ["Il giorno in cui sei arrivato", "Il tuo soprannome e perché", "La cosa che mi fa sempre ridere di te",
           "Il tuo posto preferito", "Il tuo modo speciale di salutarmi", "La nostra avventura più bella"]
page("Le cose che amo di te", "Scrivi adesso i ricordi che non vuoi perdere",
     '<div class="mem">' + "".join(f'<div class="mc"><b>{p}</b><div class="lines xs"></div></div>' for p in prompts) + "</div>")

page("La tua impronta", "Con inchiostro atossico per animali, oppure disegnandone il contorno",
     '<div class="print">Impronta della zampa</div>'
     + fields(["Nome", "Data", "Età", "Una parola per descriverti"], 2)
     + '<div class="photo wide">Una foto di noi due</div>')

page("Le mie scelte, con calma", "Da compilare quando ti senti pronto. Pensarci prima permette di vivere l'ultimo saluto con più serenità",
     '<div class="choices">'
     + '<div class="box"><b>Dove vorrei che accadesse</b><ul class="opt"><li><span class="box"></span>A casa, con un veterinario a domicilio</li>'
       '<li><span class="box"></span>In clinica, in un orario tranquillo</li><li><span class="box"></span>Ne parlerò con il veterinario</li></ul></div>'
     + '<div class="box"><b>Dopo</b><ul class="opt"><li><span class="box"></span>Cremazione singola (ceneri restituite)</li>'
       '<li><span class="box"></span>Cremazione collettiva</li><li><span class="box"></span>Cimitero per animali</li>'
       '<li><span class="box"></span>Altro (verificare le regole ASL/Comune)</li></ul></div>'
     + "</div>"
     + fields(["Veterinario o servizio che ho scelto", "Telefono", "Servizio di cremazione / cimitero", "Telefono",
               "Chi vorrei accanto a lui", "Il suo ultimo giorno speciale (cosa faremo)"])
     + '<div class="box"><b>Pratiche da ricordare dopo</b><ul class="opt"><li><span class="box"></span>Comunicare il decesso all\'anagrafe canina (veterinario o ASL)</li>'
       '<li><span class="box"></span>Avvisare l\'eventuale assicurazione</li><li><span class="box"></span>Conservare le fatture per la detrazione</li>'
       '<li><span class="box"></span>Riportare in farmacia i farmaci avanzati</li></ul></div>')

page("Lettera al mio cane", "Per dirgli tutto, prima o dopo",
     '<p class="dear">Caro/a ______________________,</p><div class="lines full"></div><p class="sign">Con amore, per sempre</p>')

css = (HERE / "workbook.css").read_text(encoding="utf-8")
(HERE / "workbook.html").write_text(
    f'<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><title>I giorni d\'argento</title><style>{css}</style></head>'
    f'<body>{"".join(pages)}</body></html>', encoding="utf-8")
print(f"workbook.html: {len(pages)} pagine")
