# SEO recommendations: solbion.com

*From the December 2026 portfolio audit. Evidence: [`../seo-reports/crosssite.md`](../seo-reports/crosssite.md) §2–3. Owner decisions: [`../DECISIONS.md`](../DECISIONS.md). Repo rules: [`.agents/AGENTS.md`](.agents/AGENTS.md).*

## Where it stands

- **3–6 clicks a month** from ~300–470 impressions. The site ranks ~5.6 for its own name, "solbion".
- **Analytics only started on 2 Dec 2026.** Before that, GA4 recorded nothing for 16 months because there was no tag.

## Decisions that apply

- **D1: not founder.** Never describe Aquiles as Solbion's founder, and no `founder` in the schema. A link from Solbion to `https://www.aquiles.me/` is allowed if he approves the mention; www.aquiles.me won't link back.
- **D4:** allow all AI search and training bots.

## Done (deployed 2 Dec 2026, commit `fcdbc78`)

- [x] GA4 tag `G-VZ2ZE0EPVG`, confirmed in GA realtime (production builds only).
- [x] Canonical tags (`CANONICAL_SITEURL`, apex on 2 Dec, **www since 3 Dec**); trailing-slash internal links.
- [x] Dead CTAs (`/docs/api`, `/docs/schemas`, `/dashboard/register`) now point to `/api/`.
- [x] `sitemap.xml`, `robots.txt` (allow all + `Sitemap:`) and `llms.txt`, all generated or shipped from the repo.
- [x] Open Graph/Twitter cards with a 1200×630 `og-default.png`; Organization, WebSite and WebPage JSON-LD.
- [x] Empty archive, tag, category and author pages and the feeds removed.

## Live check (3 Dec 2026)

Checked the live site, Search Console (URL Inspection, sitemaps, last 28 days) and GA4.

- **Working:** all 7 pages return 200 with an apex canonical, og:url, og:image (`/og-default.png`, 200), valid Organization/WebSite/WebPage JSON-LD and the GA tag. `sitemap.xml` (7 apex URLs), `robots.txt` and `llms.txt` are live. `http://` 301s to https. The dead CTAs and `/cookie-policy-eu/` now return 404.
- **GA4 is recording:** 2 sessions so far (2 and 3 Dec). One landed on `www.solbion.com`, so www still serves real visitors.
- **Google hasn't recrawled since the fix.** The last crawls were 6–28 Nov, so every page is still "Duplicate without user-selected canonical". Google keeps `www.solbion.com/` for the home page and the slashless apex URLs (`/about`, `/services`…) for the inner pages. This fixes itself after a recrawl. Use Request indexing on the home page and /about/ to speed it up.
- **Canonical host switched to www (3 Dec, owner's request):** `CANONICAL_SITEURL`/`SITEURL` are now `https://www.solbion.com`, which matches the host Google already chose for the home page. The sitemap already submitted in GSC (`https://www.solbion.com/sitemap.xml`) is therefore the right one now.
- **Apex and www both return 200:** the apex → www 301 below is still open.
- **webmail.solbion.com is still indexed** and now goes through the Cloudflare proxy (orange cloud) in front of DreamHost webmail. Because of that, a Cloudflare Transform Rule (response header `X-Robots-Tag: noindex` for host `webmail.solbion.com`) can de-index it without dropping the DNS record. Follow up with GSC Removals.
- **Code fix (uncommitted):** the /data/ pricing CTAs linked `/contact?intent=…` (no slash → 307 hop). Fixed in `themes/solbion/templates/data.html`. Rebuild and deploy.
- **Brand query "solbion":** 3 clicks / 203 impressions, position 5.2 (28 days). That's the baseline for measuring the fixes.

## To do

### Manual (dashboards)
- [ ] **Cloudflare:** add a 301 redirect rule `solbion.com/*` → `https://www.solbion.com/${1}` (apex → www, keep the query string). Until then both hosts return 200; the canonicals mitigate it.
- [ ] **Cloudflare:** "Block AI bots" off; AI Crawl Control set to allow; pay-per-crawl off; Crawler Hints on (D4).
- [ ] **Search Console:** keep the submitted `https://www.solbion.com/sitemap.xml` (resubmit it after the deploy). Then Request indexing on `https://www.solbion.com/` and `https://www.solbion.com/about/`.
- [ ] **Search Console / DNS:** remove `webmail.solbion.com` from the index (it's why "dreamhost webmail" appears in the queries). Deleting the DNS record is cleanest if the webmail is unused. Otherwise, since it is now proxied, add a Transform Rule `X-Robots-Tag: noindex` for that host. Use GSC Removals for ghost URLs from the old WordPress site.
- [ ] **Bing Webmaster Tools:** import from GSC and submit the sitemap.
- [ ] **GA4:** check in a week that sessions are arriving. Mark the Formspree contact-form submission as a key event.

### Code (this repo)
- [ ] **Page-specific social images:** generate one OG image per page (hardware, services, data) instead of the single default. *S, L.*
- [ ] **FAQ / Service schema:** add `Service` nodes on `/services/` and `/hardware/`. *S, L–M.*
- [ ] **Real content assets:** add a short technical article or case study per offering (with no unsupported claims), so the site can rank beyond its brand name. *M, M.*

### Backlinks
- [ ] Self-driving-lab and lab-automation awesome-lists (GitHub PRs).
- [ ] An open sample dataset on Zenodo or Materials Cloud linking back to the "Data Consortium" page.
- [ ] Set the GitHub repo's homepage field to `https://solbion.com/`.

## Success measures

- Brand query "solbion" at position 1–3.
- GA4 recording real sessions.
- The apex and webmail duplicates gone from the index.
