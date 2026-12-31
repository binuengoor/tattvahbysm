# Tattvah by SM: website

Rebuild of https://tattvahbysm.com (Shopify) as a portfolio site: no cart, no prices, custom orders only.

| | |
|---|---|
| Site | https://binuengoor.github.io/tattvahbysm/ |
| Editor | https://binuengoor.github.io/tattvahbysm/admin/ |
| Original mock-up | https://binuengoor.github.io/tattvahbysm/mockup/ |

The Shopify site is untouched and still serves tattvahbysm.com. Until the domain moves, this site tells search engines to stay away.

## Adding or changing a piece

1. Open the editor and sign in (below).
2. Pieces, then New. Fill in the form. The preview shows the piece in its arch.
3. Save. The site rebuilds itself in a minute or two.

"Site text" holds the front page wording, email, WhatsApp, Instagram and footer. Empty WhatsApp and Instagram fields stay hidden.

### Signing in

The editor needs a GitHub account that can write to this repository, and an access token for it:
GitHub, Settings, Developer settings, Fine-grained tokens, Generate new token. Repository access: only `tattvahbysm`. Permission: Contents, read and write.
The browser remembers it. Never put a token in a file here: this repository is public.

Fine-grained tokens only work for repositories the account owns. A collaborator needs a classic token with the `public_repo` scope, or one-click GitHub sign-in, which needs a small free helper on Cloudflare ([sveltia-cms-auth](https://github.com/sveltia/sveltia-cms-auth)) and is not set up.

## How it is built

| Part | Where |
|---|---|
| Site builder: Astro | `src/` (pages, `styles/site.css`, `lib.ts`) |
| Pieces, one file each | `src/content/pieces/`, photos in `src/assets/pieces/` |
| Site text | `src/content/site/` |
| Editor: Sveltia CMS | `public/admin/` (`config.yml` lists the form fields) |
| Publishing to GitHub Pages | `.github/workflows/publish.yml`, on every push to `main` |
| Mock-up and the scripts that drew the ornament and logo | `mockup/`. They write to `mockup/img/`; copy changed drawings to `src/assets/ornament/` |
| Everything saved from the Shopify site, 2026-12-31 | `archive/`, start with `CONTENT.md` |

```
npm install
npm run dev      # http://localhost:4321/tattvahbysm/
npm run check && npm run build
```

`npm run og` redraws the picture shown when a link is shared.

## Moving to tattvahbysm.com

1. In `astro.config.mjs` set `site` to `https://tattvahbysm.com` and `base` to `/`. Change `site_url` and `display_url` in `public/admin/config.yml`.
2. Set the custom domain in the repository's Pages settings and point the domain's DNS at GitHub.
3. Cancel Shopify only after the new site answers on the domain. Check first where the domain itself is registered.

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
- No em dashes in any wording on the site (Binu, 2026-12-31).
- Wording comes from the original site, apart from its em dashes. "Ivory Reverie" became "Tattvah by SM".

## To confirm with him

- That the figures on the Onam kurta are Onathappan.
- The kurta description: the original wording is kept, but it mentions emerald threads and draping that the picture does not show.
- WhatsApp number, Instagram, phone: none were on the old site.
- Real photographs: at least some current images are marked AI-generated.
- Original vector logo, if he has one. The site uses a tracing of the picture on the old site.
