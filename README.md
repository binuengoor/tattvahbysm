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

name, photo (ordinary or cut-out), detail photos, background colour, for (Women / Men / Children),
availability (Made to order / Coming soon / Private commission), description, details list, display order.

## Design rules

- Ground colours: emerald `#0b3d2e`, madder `#5a1631`, turmeric `#d3a13c`, butterfly pea `#2b1b62`, indigo `#17365c`, sand `#e6d8bd`. Page ivory `#faf6ec`, zari gold `#b88a35`.
- Red `#d3122a` is used only for the two dots of the visarga in the name.
- The gold band with two fine lines (kasavu border) separates sections.
- Type: Forum for titles, Alegreya Sans for text, Pinyon Script only for "by".

## To confirm before building

- Meaning and Malayalam spelling (തത്ത്വഃ) of the name, and the visarga text.
- That the figures on the Onam kurta are Onathappan.
- The rewritten kurta description (the Shopify one described a different garment).
- Custom order steps, and which details customers may change.
- WhatsApp number, Instagram, phone: none were on the old site.
- Real photographs: at least some current images are marked AI-generated.
- Original vector logo. The one in the mock-up is a redraw.
