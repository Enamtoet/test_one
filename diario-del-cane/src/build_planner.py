#!/usr/bin/env python3
"""Genera l'HTML del planner stampabile "Il Diario del Mio Cane" (A4, in italiano).

Uso:  python3 src/build_planner.py   ->  src/planner.html
Poi:  node src/render.js            ->  diario-del-cane.pdf + anteprime PNG
"""
from pathlib import Path

OUT = Path(__file__).with_name("planner.html")

PAW = (
    '<svg class="paw" viewBox="0 0 64 64" aria-hidden="true">'
    '<ellipse cx="32" cy="42" rx="14" ry="12"/>'
    '<ellipse cx="14" cy="26" rx="6" ry="8"/><ellipse cx="25" cy="15" rx="6" ry="8"/>'
    '<ellipse cx="39" cy="15" rx="6" ry="8"/><ellipse cx="50" cy="26" rx="6" ry="8"/></svg>'
)

MESI = ["Gen", "Feb", "Mar", "Apr", "Mag", "Giu", "Lug", "Ago", "Set", "Ott", "Nov", "Dic"]
GIORNI = ["Lun", "Mar", "Mer", "Gio", "Ven", "Sab", "Dom"]

pages: list[str] = []
page_no = 1  # la copertina è la pagina 1


def page(title: str, subtitle: str, body: str, cls: str = "") -> None:
    global page_no
    page_no += 1
    pages.append(
        f'<section class="page {cls}">'
        f'<header><div class="ptitle">{PAW}<div><h1>{title}</h1><p class="sub">{subtitle}</p></div></div></header>'
        f'<main>{body}</main>'
        f'<footer><span>Il Diario del Mio Cane</span><span>{page_no}</span></footer>'
        f"</section>"
    )


def fields(labels: list[str], cols: int = 1) -> str:
    items = "".join(f'<div class="field"><label>{l}</label><span class="line"></span></div>' for l in labels)
    return f'<div class="fields cols{cols}">{items}</div>'


def table(headers: list[str], rows: int, widths: list[int] | None = None, cls: str = "") -> str:
    cols = "".join(f'<col style="width:{w}%">' for w in widths) if widths else ""
    head = "".join(f"<th>{h}</th>" for h in headers)
    body = "".join("<tr>" + "<td></td>" * len(headers) + "</tr>" for _ in range(rows))
    return f'<table class="{cls}"><colgroup>{cols}</colgroup><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def checklist(items: list[str], cols: int = 1) -> str:
    li = "".join(f'<li><span class="box"></span>{i}</li>' for i in items)
    return f'<ul class="check cols{cols}">{li}</ul>'


def tip(text: str, title: str = "Consiglio") -> str:
    return f'<div class="tip"><strong>{title}</strong><p>{text}</p></div>'


# ---------------------------------------------------------------- copertina
pages.append(
    '<section class="page cover">'
    '<div class="cover-inner">'
    f'<div class="cover-paw">{PAW}</div>'
    '<p class="kicker">Planner stampabile · Salute · Abitudini · Ricordi</p>'
    '<h1 class="cover-title">Il Diario<br>del Mio Cane</h1>'
    '<p class="cover-sub">Tutto quello che serve per prenderti cura del tuo migliore amico,<br>'
    "pensato per chi vive con un cane in Italia.</p>"
    '<div class="cover-name"><span>Questo diario appartiene a</span><span class="line"></span></div>'
    "</div></section>"
)

# ---------------------------------------------------------------- come usarlo + indice
indice = [
    ("Carta d'identità", "microchip, anagrafe canina, passaporto"),
    ("Contatti utili", "veterinario, pronto soccorso, pet sitter"),
    ("Libretto vaccinale", "vaccini e richiami"),
    ("Prevenzione dell'anno", "pulci, zecche, filariosi, leishmaniosi, vermifugo"),
    ("Visite veterinarie", "diario di visite, esami e terapie"),
    ("Peso e crescita", "controllo del peso nel tempo"),
    ("Alimentazione", "piano pasti e cibi vietati"),
    ("Pericoli stagionali in Italia", "processionaria, caldo, forasacchi, botti"),
    ("Settimana a quattro zampe", "passeggiate, pasti, medicine"),
    ("Toelettatura e igiene", "bagno, unghie, denti, orecchie"),
    ("In viaggio con il cane", "regole e checklist bagaglio"),
    ("Spese del mese", "budget e uscite"),
    ("Educazione e comandi", "progressi dell'addestramento"),
    ("Ricordi e prime volte", "momenti da non dimenticare"),
]
rows = "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in indice)
page(
    "Benvenuto",
    "Come usare questo diario",
    "<p class='lead'>Questo diario raccoglie in un solo posto la salute, le abitudini e i ricordi del tuo cane. "
    "Stampa le pagine che ti servono (anche più copie di quelle da compilare spesso), tienile in un raccoglitore "
    "e portale con te dal veterinario.</p>"
    "<ol class='steps'><li>Compila subito la <b>carta d'identità</b> e i <b>contatti utili</b>.</li>"
    "<li>Riporta i vaccini e i trattamenti già fatti, guardando il libretto sanitario.</li>"
    "<li>Usa il calendario di prevenzione per non dimenticare antiparassitari e richiami.</li>"
    "<li>Aggiorna peso e visite: il veterinario apprezzerà uno storico preciso.</li></ol>"
    f"<h2>Cosa trovi dentro</h2><ol class='toc'>{rows}</ol>"
    + tip("Il formato è A4: stampa in scala 100% oppure “adatta alla pagina”. Per le pagine che userai ogni mese, "
          "stampa più copie o usa una cartellina trasparente e un pennarello cancellabile."),
)

# ---------------------------------------------------------------- carta d'identità
page(
    "Carta d'identità",
    "I dati da avere sempre a portata di mano",
    '<div class="id-wrap"><div class="photo">Incolla qui<br>una foto</div>'
    + fields(["Nome", "Razza / incrocio", "Data di nascita", "Sesso", "Colore / segni particolari", "Taglia"])
    + "</div><h2>Documenti e registrazioni</h2>"
    + fields([
        "Numero microchip", "Data di applicazione",
        "Iscrizione all'anagrafe canina (regione)", "Codice / n. iscrizione",
        "Passaporto europeo n.", "Data di rilascio",
        "Sterilizzato/a (sì/no, data)", "Gruppo sanguigno",
        "Assicurazione RC (compagnia)", "N. polizza",
    ], cols=2)
    + "<h2>Salute in breve</h2>"
    + fields(["Allergie / intolleranze", "Patologie note", "Terapie in corso", "Alimento abituale"], cols=1)
    + tip("In Italia il microchip e l'iscrizione all'anagrafe canina sono obbligatori. Se cambi indirizzo, "
          "cedi il cane o lo smarrisci, comunicalo al servizio veterinario della tua ASL o al tuo veterinario, "
          "secondo le regole della tua regione.", "Da sapere"),
)

# ---------------------------------------------------------------- contatti
contatti = [
    "Veterinario di fiducia", "Clinica / pronto soccorso veterinario 24h", "Servizio veterinario ASL",
    "Centro antiveleni", "Pet sitter / dog sitter", "Toelettatore", "Educatore cinofilo",
    "Pensione per cani", "Persona di fiducia (se non sono raggiungibile)",
]
cards = "".join(
    f'<div class="contact"><h3>{c}</h3>{fields(["Nome", "Telefono", "Indirizzo / note"])}</div>' for c in contatti
)
page("Contatti utili", "In caso di bisogno, ogni minuto conta", f'<div class="contacts">{cards}</div>')

# ---------------------------------------------------------------- vaccini
page(
    "Libretto vaccinale",
    "Vaccini, richiami e date da ricordare",
    table(["Data", "Vaccino (contro…)", "Etichetta / lotto", "Veterinario", "Prossimo richiamo"], 16,
          [14, 26, 20, 20, 20])
    + tip("I vaccini di base più comuni proteggono da cimurro, epatite infettiva, parvovirosi e leptospirosi. "
          "L'antirabbica è richiesta per viaggiare all'estero con il passaporto europeo. Il piano vaccinale "
          "giusto per il tuo cane lo decide il veterinario."),
)

# ---------------------------------------------------------------- prevenzione annuale
prev_rows = [
    "Pulci e zecche", "Filariosi (cuore)", "Leishmaniosi (pappataci)", "Vermifugo intestinale", "Altro: ________",
]
grid_head = "<th>Trattamento</th>" + "".join(f"<th>{m}</th>" for m in MESI)
grid_body = "".join(
    f"<tr><td class='rowlabel'>{r}</td>" + "<td><span class='box'></span></td>" * 12 + "</tr>" for r in prev_rows
)
page(
    "Prevenzione dell'anno",
    "Anno: __________ · Spunta ogni mese il trattamento fatto",
    f'<table class="grid prev"><thead><tr>{grid_head}</tr></thead><tbody>{grid_body}</tbody></table>'
    + "<h2>Prodotti usati</h2>"
    + table(["Trattamento", "Prodotto", "Dose / peso", "Ogni quanto", "Note"], 6, [22, 24, 16, 16, 22])
    + '<div class="two">'
    + tip("La filariosi cardiopolmonare è trasmessa dalle zanzare ed è diffusa in molte zone d'Italia, "
          "soprattutto nella Pianura Padana. La prevenzione si fa di solito nei mesi caldi: chiedi al "
          "veterinario quando iniziare e quando finire.", "Filariosi")
    + tip("La leishmaniosi è trasmessa dai pappataci, attivi soprattutto da primavera ad autunno, al tramonto "
          "e di notte. Collari e prodotti repellenti, insieme al test annuale, aiutano a proteggere il cane.",
          "Leishmaniosi")
    + "</div>",
)

# ---------------------------------------------------------------- visite
page(
    "Visite veterinarie",
    "Motivo della visita, diagnosi, esami e terapie",
    table(["Data", "Motivo", "Diagnosi / esito", "Terapia prescritta", "Costo"], 14, [12, 22, 26, 28, 12],
          cls="tall"),
)

# ---------------------------------------------------------------- peso
chart_rows = "".join("<tr>" + "<td></td>" * 12 + "</tr>" for _ in range(10))
page(
    "Peso e crescita",
    "Pesa il cane sempre nelle stesse condizioni (es. al mattino, prima del pasto)",
    '<div class="two weight">'
    + table(["Data", "Peso (kg)", "Note"], 18, [30, 25, 45])
    + '<div><h3 class="center">Grafico del peso</h3><p class="hint">Segna i kg sull\'asse verticale e i mesi in basso.</p>'
    + f'<table class="chart"><tbody>{chart_rows}</tbody><tfoot><tr>'
    + "".join(f"<td>{m}</td>" for m in MESI) + "</tr></tfoot></table>"
    + fields(["Peso ideale indicato dal veterinario", "Obiettivo"]) + "</div></div>",
)

# ---------------------------------------------------------------- alimentazione
vietati = [
    "Cioccolato e cacao", "Uva e uvetta", "Cipolla, aglio, porro (anche nei sughi)", "Xilitolo (gomme, dolci senza zucchero)",
    "Ossa cotte (si scheggiano)", "Alcol e caffè", "Avocado", "Noci di macadamia",
    "Cibi molto salati (salumi, formaggi stagionati)", "Impasti crudi con lievito",
]
page(
    "Alimentazione",
    "Il piano pasti del tuo cane",
    fields(["Alimento principale (marca / tipo)", "Quantità giornaliera", "Numero di pasti", "Orari"], cols=2)
    + "<h2>Piano settimanale</h2>"
    + table(["Giorno", "Colazione", "Cena", "Snack / premi", "Acqua e note"], 7, [12, 22, 22, 22, 22])
    + '<div class="two"><div class="danger"><h3>Mai dare al cane</h3>' + checklist(vietati) + "</div>"
    + tip("Le ricette di casa italiane spesso contengono aglio, cipolla o sale in abbondanza: evita di dare avanzi "
          "di sughi, ragù e salumi. Un pezzetto di carota, mela senza semi o zucchina lessa è un premio più sano.",
          "A tavola")
    + "</div>",
)

# ---------------------------------------------------------------- pericoli stagionali
pericoli = [
    ("Processionaria", "Fine inverno – primavera",
     "I bruchi scendono dai pini e dalle querce in fila. I peli urticanti possono causare gravi lesioni alla lingua. "
     "Evita pinete infestate; se il cane li tocca, vai subito dal veterinario."),
    ("Caldo e colpo di calore", "Estate",
     "Mai lasciare il cane in auto, nemmeno per pochi minuti. Esci all'alba e alla sera; prova l'asfalto con il "
     "dorso della mano: se scotta per te, scotta per le sue zampe."),
    ("Forasacchi", "Tarda primavera – estate",
     "Le spighe secche si infilano tra le dita, nelle orecchie e nel naso. Controlla il cane dopo ogni passeggiata nei prati."),
    ("Zecche, zanzare, pappataci", "Primavera – autunno",
     "Mantieni costante la prevenzione e controlla il pelo dopo le uscite in campagna."),
    ("Vipere", "Primavera – estate, in montagna e collina",
     "Tieni il cane al guinzaglio sui sentieri sassosi. In caso di morso, mantienilo calmo e corri dal veterinario."),
    ("Botti e fuochi d'artificio", "Capodanno e feste di paese",
     "Prepara un rifugio tranquillo, chiudi le finestre e controlla che la medaglietta e il microchip siano aggiornati."),
]
cards = "".join(
    f'<div class="hazard"><h3>{t}</h3><p class="when">{w}</p><p>{d}</p></div>' for t, w, d in pericoli
)
page(
    "Pericoli stagionali in Italia",
    "Un promemoria per ogni stagione",
    f'<div class="hazards">{cards}</div>'
    + '<p class="disclaimer">Queste informazioni sono generali e non sostituiscono il parere del veterinario. '
      "In caso di dubbio o emergenza, contatta subito il tuo veterinario o il pronto soccorso veterinario.</p>",
)

# ---------------------------------------------------------------- settimana
attivita = ["Passeggiata mattina", "Passeggiata sera", "Pasto mattina", "Pasto sera", "Medicine / integratori",
            "Gioco / addestramento", "Spazzolatura"]
head = "<th>Settimana dal ______</th>" + "".join(f"<th>{g}</th>" for g in GIORNI)
body = "".join(
    f"<tr><td class='rowlabel'>{a}</td>" + "<td><span class='box'></span></td>" * 7 + "</tr>" for a in attivita
)
page(
    "Settimana a quattro zampe",
    "Stampa una copia per ogni settimana",
    f'<table class="grid week"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'
    + '<div class="two">'
    + '<div class="notebox"><h3>Umore ed energia</h3><div class="lines"></div></div>'
    + '<div class="notebox"><h3>Da ricordare</h3><div class="lines"></div></div>'
    + "</div>",
)

# ---------------------------------------------------------------- toelettatura
page(
    "Toelettatura e igiene",
    "Cura del pelo, delle unghie, dei denti e delle orecchie",
    table(["Data", "Bagno", "Unghie", "Denti", "Orecchie", "Occhi", "Note / toelettatore"], 18,
          [13, 10, 10, 10, 11, 10, 36])
    + tip("Spazzola i denti più volte a settimana con un dentifricio per cani (mai quello umano). "
          "Le razze con orecchie lunghe vanno controllate spesso, soprattutto dopo un bagno al mare o al lago."),
)

# ---------------------------------------------------------------- viaggio
bagaglio = [
    "Libretto sanitario / passaporto", "Guinzaglio e pettorina", "Museruola (per i mezzi pubblici)",
    "Ciotole pieghevoli", "Acqua fresca", "Cibo per tutto il viaggio", "Sacchetti igienici", "Medicine abituali",
    "Kit primo soccorso", "Asciugamano", "Cuccia o coperta di casa", "Gioco preferito", "Trasportino / cintura per auto",
    "Medaglietta con il numero di telefono",
]
page(
    "In viaggio con il cane",
    "Al mare, in montagna o all'estero",
    "<h2>Checklist del bagaglio</h2>" + checklist(bagaglio, cols=2)
    + "<h2>Prima di partire</h2>"
    + checklist([
        "Ho verificato che alloggio, spiaggia e ristoranti accettino cani",
        "Ho controllato le regole del treno, traghetto o aereo (trasportino, museruola, biglietto)",
        "Per l'estero: passaporto europeo, microchip e antirabbica in regola",
        "Ho cercato un veterinario vicino alla destinazione",
    ])
    + fields(["Destinazione", "Date", "Veterinario in zona (nome e telefono)"], cols=1)
    + tip("In auto il cane non deve disturbare la guida: usa un trasportino fissato, una rete divisoria o una cintura "
          "apposita. Fai una sosta ogni 2 ore per acqua e bisogni.", "Viaggio in auto"),
)

# ---------------------------------------------------------------- spese
voci = ["Cibo", "Snack e premi", "Veterinario", "Farmaci e antiparassitari", "Toelettatura", "Accessori e giochi",
        "Assicurazione", "Pensione / pet sitter", "Educatore", "Altro"]
body = "".join(f"<tr><td class='rowlabel'>{v}</td><td></td><td></td><td></td></tr>" for v in voci)
page(
    "Spese del mese",
    "Mese: ______________ Anno: ________",
    '<table class="budget"><colgroup><col style="width:34%"><col style="width:22%"><col style="width:22%">'
    '<col style="width:22%"></colgroup><thead><tr><th>Voce</th><th>Previsto (€)</th><th>Speso (€)</th>'
    f"<th>Differenza</th></tr></thead><tbody>{body}</tbody><tfoot><tr><td>Totale</td><td></td><td></td><td></td>"
    "</tr></tfoot></table>"
    + "<h2>Dettaglio acquisti</h2>"
    + table(["Data", "Cosa", "Dove", "Importo (€)"], 7, [14, 44, 26, 16])
    + tip("Conserva le fatture del veterinario e dei farmaci veterinari: in Italia alcune spese veterinarie possono "
          "essere detraibili nella dichiarazione dei redditi, entro i limiti previsti. Verifica con il tuo CAF o "
          "commercialista.", "Detrazioni"),
)

# ---------------------------------------------------------------- comandi
comandi = ["Seduto", "Terra", "Resta", "Vieni (richiamo)", "Piede / al passo", "Lascia", "Aspetta (alla porta)",
           "Posto (in cuccia)", "Guinzaglio senza tirare", "Calma con altri cani", "", ""]
body = "".join(
    f"<tr><td class='rowlabel'>{c}</td><td></td><td><span class='box'></span></td><td><span class='box'></span></td>"
    f"<td><span class='box'></span></td><td></td></tr>" for c in comandi
)
page(
    "Educazione e comandi",
    "Piccoli passi, tanta pazienza e molti premi",
    '<table class="grid train"><colgroup><col style="width:28%"><col style="width:14%"><col style="width:11%">'
    '<col style="width:11%"><col style="width:11%"><col style="width:25%"></colgroup><thead><tr><th>Comando</th>'
    "<th>Iniziato il</th><th>In casa</th><th>Fuori</th><th>Con distrazioni</th><th>Note</th></tr></thead>"
    f"<tbody>{body}</tbody></table>"
    + tip("Sessioni brevi (5 minuti) e frequenti funzionano meglio di una lunga. Chiudi sempre con un esercizio "
          "che il cane sa fare bene, così finisce con un successo."),
)

# ---------------------------------------------------------------- ricordi
prime = ["Il giorno in cui sei arrivato a casa", "La prima passeggiata", "Il primo bagno al mare (o al lago)",
         "Il primo comando imparato", "Il gioco preferito", "Il soprannome che ti abbiamo dato"]
cards = "".join(f'<div class="memory"><h3>{p}</h3><p class="date">Data: ________</p><div class="lines short"></div></div>'
                for p in prime)
page(
    "Ricordi e prime volte",
    "Le pagine più belle del diario",
    '<div class="memories">' + cards + "</div>"
    + '<div class="photo wide">Spazio per una foto ricordo</div>',
)

# ---------------------------------------------------------------- note
page("Note", "Appunti, domande per il veterinario, idee", '<div class="lines full"></div>')

# ---------------------------------------------------------------- retro
pages.append(
    '<section class="page back"><div class="back-inner">'
    f'<div class="cover-paw small">{PAW}</div>'
    "<h2>Grazie per aver scelto Il Diario del Mio Cane</h2>"
    "<p>Le informazioni contenute in questo diario hanno carattere generale e non sostituiscono in alcun modo "
    "il parere del medico veterinario. Le regole su anagrafe, trasporto e viaggi possono cambiare e variare da "
    "regione a regione: verifica sempre le fonti ufficiali.</p>"
    "<p>Licenza per uso personale: puoi stampare questo file tutte le volte che vuoi per i tuoi cani. "
    "Non è consentito rivenderlo, condividerlo o distribuirlo.</p>"
    "<p class='copy'>© 2026 · Il Diario del Mio Cane</p>"
    "</div></section>"
)

CSS = Path(__file__).with_name("planner.css").read_text(encoding="utf-8")
html = (
    '<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><title>Il Diario del Mio Cane</title>'
    f"<style>{CSS}</style></head><body>{''.join(pages)}</body></html>"
)
OUT.write_text(html, encoding="utf-8")
print(f"Scritto {OUT} ({len(pages)} pagine)")
