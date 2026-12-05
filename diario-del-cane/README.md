# Il Diario del Mio Cane 🐾

A digital product for the **dog niche in Italy**: an 18-page printable A4 planner in Italian, plus a sales landing page.

| File | What it is |
|---|---|
| `diario-del-cane.pdf` | **The product**: the file the customer downloads |
| `index.html` | Sales landing page in Italian (uses `assets/` previews) |
| `assets/anteprima-*.png` | Page previews for the landing page, Etsy listing photos and social posts |
| `src/` | Source: edit the content in `build_planner.py`, the style in `planner.css` |

## Rebuild the PDF after editing

```bash
python3 src/build_planner.py   # -> src/planner.html
node src/render.js             # -> diario-del-cane.pdf + assets/anteprima-*.png (needs Playwright)
```

## What's inside the planner

Cover · Welcome and index · Dog ID (microchip, *anagrafe canina*, EU passport) · Emergency contacts · Vaccination record ·
Yearly prevention calendar (fleas/ticks, *filariosi*, *leishmaniosi*, deworming) · Vet visits · Weight tracker and chart ·
Meal plan and forbidden foods · **Seasonal dangers in Italy** (*processionaria*, heat stroke, *forasacchi*, vipers, fireworks) ·
Weekly habit tracker · Grooming log · Travel checklist · Monthly budget (with a note on vet expense tax deductions) ·
Training progress · Memories · Notes · Back page with disclaimer and personal-use licence.

The localisation to Italy is the selling point: most planners on Etsy are English translations and ignore these topics.

## How to start selling (checklist)

1. **Pick a platform**:
   - **Etsy**: has buyers already searching. Search terms: "planner cane", "diario cane stampabile".
   - **Payhip** or **Gumroad**: you keep more of each sale and can send traffic from social media.
   - Both handle EU VAT on digital products for you. Check the current details in their terms.
2. **Upload** `diario-del-cane.pdf` and use the PNGs in `assets/` as listing images.
3. **Put your checkout link** in `index.html`: replace the `href="#"` on the `#acquista` button.
4. **Suggested price**: €9,90 at launch (€14,90 crossed out), then test €12–15.
5. **Before publishing, have a vet or a vet student review the health text.** It is general and cautious, but it should be checked.

## Ideas to grow the line

- **Puppy edition** (*Diario del Cucciolo*): vaccination schedule, socialisation, house training.
- **Senior dog edition**: medications, mobility, quality-of-life tracker.
- **Breed editions** for breeds popular in Italy, for example Lagotto Romagnolo, Maltese, Bracco Italiano, Cane Corso.
- **Bundle**: planner + "Vacanze con il cane" guide + 30 healthy homemade treat recipes, at €19,90.
- **Editable version** for GoodNotes/Notability with hyperlinked tabs (sells well to tablet users).
- **Instagram/TikTok content**: one seasonal danger per post (processionaria in spring, heat in summer), with a link to the shop.
  Hashtags: #canidiinstagram #canefelice #amicaniitalia #veterinario #processionaria.
