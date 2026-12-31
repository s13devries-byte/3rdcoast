# 3rd Coast Solutions | Search-ready website concept

This static site keeps the dark navigation, established brand, locally hosted fonts and public-safe case study edition. It collects no inquiries, runs no analytics or remote scripts, and requires no API keys. Build with Python 3.9+.

## Preview (default)

```sh
python3 src/build.py
python3 -m http.server 8080 --directory dist
```

The 10 content pages include two buyer-facing service pages and a decision guide. The old `/work/case-study/` URL redirects **exactly** to `/work/` on Netlify, with a portable HTML redirect for static hosts; `/work/case-study/read/` is still a separate reader and download. The generic PDF, page art and matching selectable HTML are for review. Do not replace them with unapproved client claims.

Every default build sets page robots metadata and a global Netlify `X-Robots-Tag` to noindex, nofollow, noarchive. Crawling is allowed so robots can see the directives. Preview has no sitemap, canonical URLs or search submission. **Noindex is not access control**; keep confidential material elsewhere. Open Graph uses a branded 1200×630 social image. No third-party beacon or speculative schema.

### Optional Austin homepage preview

Open http://localhost:8080/austin-preview/ to compare the same original homepage with a faint, desaturated waterfront photo behind the animated brand marks. The original homepage HTML and shared styles remain unchanged. This alternate is intentionally unlinked from the navigation and noindex. It uses a single variant-only CSS file, omitted along with the route from production builds even when reusing a previously built preview output.

## Approved production build (never automatic)

Only after the real corporate host and inquiry destination are verified by the owner and ready for the cutover, run **locally** with a separate output directory. Set the placeholders to the exact approved production hostname (apex or www) and verified external intake URL. This build command performs no DNS changes, deployment, Search Console submission or inquiry submission:

```sh
export VERIFIED_HOST='<verified corporate hostname>'
export VERIFIED_INTAKE='<verified HTTPS intake URL on a distinct host>'
python3 src/build.py --production \
  --canonical-origin "https://$VERIFIED_HOST" --verified-domain "$VERIFIED_HOST" \
  --contact-url "$VERIFIED_INTAKE" --verified-contact-url "$VERIFIED_INTAKE" \
  --output-dir /tmp/3cs-production-review
```

These flags record the operator’s prior verification, not automatic ownership verification. The build rejects the old homepage contact anchor, same-domain self-links, wrong domains, incomplete verification, Netlify non-production contexts, and production output to preview `dist/`. Test the real intake funnel before publishing. If there is a genuine new in-site form, implement and test it separately rather than bypassing the guard.

Production emits self-canonicals, Open Graph URLs, Organization/WebSite and breadcrumb data and an HTTPS sitemap for indexable pages. The case-study preview, reader, PDF and preview art remain excluded until client release is cleared. In Netlify, set the primary domain and alternate-host redirects before launch. Verify the deployed redirects, canonical, robots and sitemap on the final domain. Use Search Console and Bing Webmaster Tools only after ownership/approval; traffic or AI placement cannot be guaranteed.

## Source and checks

- `src/build.py`: routes, page templates and shared navigation.
- `src/search.py`: index policy, metadata, breadcrumb hierarchy, structured data, sitemap and redirect.
- `src/buyer_pages.py`: service/decision-guide content.
- `src/services_faq.html` and `src/reader_text.html`: accessible static buyer answers and case study text.
- `src/assets/`: font licenses, styles, artwork and public assets only. No trackers, credentials, reviews or invented results.
- Netlify's existing build definition continues to publish **only the preview** by default.

```sh
python3 src/build.py
python3 tests/check.py
python3 tests/search_checks.py
node tests/interactions.cjs
```

Search tests use isolated temporary directories and a mock external intake URL for a simulated production build; they do not publish it. Production approval, real intake testing, analytics/privacy decisions, additional case-study permissions and final browser QA on the deployed domain are separate launch gates.
