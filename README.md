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

name, photo (upright, with space above the head), detail photos, for (Women / Men / Children),
availability (Made to order / Coming soon / Private commission), description, details list, display order.

## Mock-up link

https://binuengoor.github.io/tattvahbysm/ is served from the `gh-pages` branch, which holds only the contents of `mockup/` (`index.html` and `img/`). Pushing to `main` does not change it: copy those files to `gh-pages` and push that branch.

## Design rules

Ornate but quiet, in one kasavu scheme (Binu, 2026-12-31): ivory cloth, one gold, a few jewel accents. No change of background colour from section to section.

- Ivory `#fcf8ee` and deeper ivory `#f6eedc` for every background. Text `#33261a`.
- One gold for logo, lines and borders: gradient `#a87823` to `#dfb95f`. Small gold text uses `#85601c` so it stays readable.
- Accents: green `#14493a` (main buttons, palakka stones in the border) and red `#c8102e` (logo dots, tiny centres in the ornament). Nothing else.
- Pictures are shown whole inside a fine gold arch. No cut-outs: they leave a fringe in hair and sheer cloth.
- Ornament stays at the edges and fades behind words: arch, kasavu border, lotus and mango brocade, divider, mandala. `mockup/tools/ornament.py` draws it.
- The front page background is the gold artwork from the old home page (`mockup/tools/pictures.py` removes its centre logo).
- The logo is traced from the original artwork by `mockup/tools/logo.py`: `mark.svg`, `name.svg`, `name-short.svg`.
- Type: Forum for titles, Alegreya Sans for text.
- Wording comes from the original site. "Ivory Reverie" became "Tattvah by SM".

## To confirm before building

- That the figures on the Onam kurta are Onathappan.
- The kurta description: the original wording is kept, but it mentions emerald threads and draping that the picture does not show.
- WhatsApp number, Instagram, phone: none were on the old site.
- Real photographs: at least some current images are marked AI-generated.
- Original vector logo, if he has one. The mock-up uses a tracing of the picture on the old site.
