# 3rd Coast Solutions — website concept

A responsive, eight-page static concept for reviewing the 3rd Coast Solutions website direction. The Signature editorial design features a restrained fine-outline monogram field adapted from the printed Signature cover, subtle decorative motion, and a reduced-motion static alternative, the precisely restored, resolution-independent official brand mark, and locally hosted OFL-licensed Manrope, Inter, Space Grotesk and DM Mono fonts. No runtime services, tracking, lead collection, CDN assets, or database required.

## Preview

Python 3.9+:

```sh
python3 src/build.py
python3 -m http.server 8080 --directory dist
```

Open http://localhost:8080. The eight visitor pages are home, services, approach, case study, a compatibility URL for the editorial case study preview, hosted two-page reader, about, and contact. The case study preview contains generic process copy only; client-specific identity, results, and the full named case study are intentionally excluded pending release approval. The reader and downloadable PDF use public-safe editorial preview artwork only. The contact action links to the existing company's public contact form; the concept does not collect, send or store inquiries.

## Netlify

The included `netlify.toml` runs `python3 src/build.py` and publishes only `dist`. A manual static deploy can use the contents of the built dist folder. No keys or other configuration are required. Every page, plus the Netlify response-header file, requests no search indexing while the concept is shared for review.

## Edit and verify

- `src/build.py`: page templates, shared navigation, public-facing copy and service menu.
- `src/assets/signature.svg`: original, staggered outline monograms from the brand mark.
- `src/assets/site.css`: layout, responsive styling, motion and typography.
- `src/assets/site.js`: progressive-enhancement navigation, details expansion and whitelisted contact interest.
- Assets and font licenses are bundled in `src/assets/`.

Run `python3 tests/check.py` for the clean-build and link/privacy checks. Run `node tests/interactions.cjs` (Node 18+) for the navigation and service interaction tests. Use a real browser to review visual changes before publishing.

Before replacing a production site, approve final brand copy and service scope, verify case-study claims and usage permissions, configure the final contact route and privacy disclosures, test on multiple browsers and devices, and explicitly update indexing directives. This concept makes no changes to company hosting or DNS.

