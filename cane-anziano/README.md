# Ancora Insieme 🐾: ebook for senior-dog owners in Italy (€20)

An emotional and practical guide in Italian for people living with an old dog, sold as a premium bundle.

| File | What it is |
|---|---|
| `ancora-insieme-ebook.pdf` | **Ebook**, 42 pages, book format (170×240 mm), 12 chapters, clickable chapter bookmarks, cited sources |
| `i-giorni-d-argento-quaderno.pdf` | **Printable workbook**, 13 A4 pages (quality-of-life scale, good-day calendar, medication log, wish list, memories, letter) |
| `index.html` | Sales page in Italian at €20 (desktop + mobile) |
| `assets/*.png` | Cover and page previews for the sales page, listing photos and social posts |
| `src/` | Source: text in `ebook.html`, workbook in `build_workbook.py`. Rebuild with `python3 src/build_workbook.py && node src/render.js` |

## Why it can sell at €20 when other Italian ebooks sell for €7–15

- **Two products in one:** a guide to read and a workbook to use every day.
- **It covers the whole journey**, from the first grey hairs to grief. Competing books stop at health or diet.
- **Made for Italy:** FNOVI code on euthanasia, dog registry, cremation and burial rules, the 19% vet-expense tax deduction.
- **Credible:** based on the 2023 AAHA senior care guidelines, published studies and the MSD Vet Manual, all cited.
- **Emotional hook:** the letter "from the dog" that opens the book (also used on the sales page), the wish list, and the letter to your dog.

## Before you publish: must do

1. **Have a vet review it** (a vet you know, or one you pay for an hour). Then you can write *"Rivisto da un medico veterinario"* on the sales page. It's the strongest trust signal there is and justifies the price.
2. **Add the author/brand name** you want on the cover and the sales page.
3. **Put the payment link** in the two `href` placeholders marked `SOSTITUISCI` in `index.html`.
4. **Don't invent reviews.** Add real testimonials once your first buyers send them; a 20% discount in exchange for an honest review works well.
5. Decide whether to offer a refund guarantee. Under EU rules, buyers of digital downloads can waive the 14-day withdrawal right at checkout. Payhip and Gumroad have a setting for this.

## Where to sell

- **Payhip** (recommended to start): handles EU VAT for you, supports bundles of two files and discount codes.
- **Etsy**: good for buyers already searching ("cane anziano", "regalo per chi ha perso il cane").
- **Amazon KDP**: you'd need an EPUB version, and the €20 price is harder to hold there. Better to use it later for a cheaper paperback.

## Listing copy (ready to paste)

**Title:** Ancora Insieme · Guida per il cane anziano + quaderno stampabile (ebook PDF in italiano)

**Description:**
> Il tuo cane sta invecchiando. Tu non devi farlo da solo.
> «Ancora Insieme» è la guida in italiano per chi ama un cane anziano: 12 capitoli per capire il suo dolore, adattare la casa e l'alimentazione, riconoscere la demenza senile, misurare la qualità della vita e, quando sarà il momento, dirgli addio con amore.
> Incluso: il quaderno stampabile «I giorni d'argento», con la scala della qualità della vita, il calendario dei giorni buoni, il diario dei farmaci, la lista dei desideri e le pagine dei ricordi.
> ✓ 42 + 13 pagine in PDF ✓ Basato su linee guida veterinarie ✓ Con le regole italiane (anagrafe, eutanasia, cremazione, detrazioni) ✓ Download immediato

**Tags:** cane anziano, cane senior, eutanasia cane, demenza senile cane, perdita del cane, lutto animale, regalo amante cani, cura del cane.

## Marketing plan (first 30 days)

- **Instagram / TikTok / Facebook:** emotional posts work best in this niche. Ideas: read the opening letter aloud over photos of grey-muzzled dogs; "9 segnali che il tuo cane anziano ha dolore"; "la lista dei desideri per il tuo cane". Every post points to the sales page.
- **Facebook groups** for senior dogs, specific breeds and adoption of old dogs. Share the free "9 segnali del dolore" checklist (chapter 2) as a lead magnet, not just links.
- **Partnerships:** vet clinics, pet groomers, dog physiotherapy centres and pet cremation services can recommend it. Offer them a discount code or a commission.
- **Charity angle:** donating €1 per copy to a shelter for senior dogs ("adotta un cane anziano") builds trust and gives content to share.
- **Gift angle:** the guide works as a gift for a friend going through this ("È un buon regalo?" in the FAQ).

## Ideas to raise the average order

- Upsell at €27: the bundle + "Il Diario del Mio Cane" (`../diario-del-cane/`).
- Personalised memorial print (dog's name and dates) as an add-on for €9.
- Audio version of the ebook, read by a warm Italian voice.
