# Tattvah by SM: website

Rebuild of https://tattvahbysm.com (Shopify) as a portfolio site: no cart, no prices, custom orders only.

| Folder | What |
|---|---|
| `archive/` | Everything public on the Shopify site, saved 2026-12-31. Start with `archive/CONTENT.md` |
| `mockup/` | Clickable mock-up. Run `python3 -m http.server 4387 --directory mockup`, open http://localhost:4387 |

Status: mock-up awaiting approval. The real site is not built and the Shopify site is untouched.

## Technology (proposed)

| Part | Choice | Why |
|---|---|---|
| Site builder | Astro | Open source, fast static pages, every piece page made from one template |
| Editor (CMS) | Sveltia CMS at `/admin/` | Open source, form-based, no database or server |
| Hosting | Cloudflare (Workers Static Assets), free tier | Same setup as the `bakkhusmerlot` site |
| Enquiries | Pre-written email to begin with | Nothing to run |

One piece = one small text file plus photos. Publishing in the editor saves to GitHub, and the site rebuilds itself.
The editor needs a GitHub sign-in for whoever uses it. Its real screen will be plainer than the one in the mock-up.

## Fields for a piece

name, photo (upright, with space above the head), detail photos, background colour, for (Women / Men / Children),
availability (Made to order / Coming soon / Private commission), description, details list, display order.

## Design rules

Ornate but quiet: pastel, modern, toned down (Binu, 2026-12-31).

- Pictures are shown whole inside a fine gold arch. No cut-outs: the ivory light in the pictures leaves a fringe in hair and sheer cloth.
- Pastel grounds from the garments: lilac `#e2dcec`, blush `#f1dfdc`, powder blue `#d9e3ea`, sage `#dbe4d8`. Page ivory `#fbf8f2`, ink `#3a3040`, zari gold `#b08a48`.
- Each ground has its own white tone-on-tone brocade: butterfly pea, flower round, mango, lotus. It fades out behind words and pictures.
- Gold ornament is thin lines only and stays at the edges: arch, slim zari border, divider, mandala. `mockup/tools/ornament.py` draws it.
- `ivory-art.webp` is the gold paisley artwork from the old home page, with the centre logo smoothed away.
- Red `#cf2436` is used only for the two dots in the name.
- Type: Forum for titles, Alegreya Sans for text, Pinyon Script only for "by".
- Wording comes from the original site. "Ivory Reverie" became "Tattvah by SM".
- `mockup/tools/pictures.py` lifts the printed title and logo off the picture walls and adds wall above the head.

## To confirm before building

- That the figures on the Onam kurta are Onathappan.
- The kurta description: the original wording is kept, but it mentions emerald threads and draping that the picture does not show.
- WhatsApp number, Instagram, phone: none were on the old site.
- Real photographs: at least some current images are marked AI-generated.
- Original vector logo. The one in the mock-up is a redraw.
