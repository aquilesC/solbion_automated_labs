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
- [x] Canonical tags on the apex host (`CANONICAL_SITEURL`); trailing-slash internal links.
- [x] Dead CTAs (`/docs/api`, `/docs/schemas`, `/dashboard/register`) now point to `/api/`.
- [x] `sitemap.xml`, `robots.txt` (allow all + `Sitemap:`) and `llms.txt`, all generated or shipped from the repo.
- [x] Open Graph/Twitter cards with a 1200×630 `og-default.png`; Organization, WebSite and WebPage JSON-LD.
- [x] Empty archive, tag, category and author pages and the feeds removed.

## To do

### Manual (dashboards)
- [ ] **Cloudflare:** add a 301 redirect rule `www.solbion.com/*` → `https://solbion.com/${1}`. www still returns 200; the canonicals mitigate it.
- [ ] **Cloudflare:** "Block AI bots" off; AI Crawl Control set to allow; pay-per-crawl off; Crawler Hints on (D4).
- [ ] **Search Console:** submit `https://solbion.com/sitemap.xml`.
- [ ] **Search Console / DNS:** remove `webmail.solbion.com` from the index (it's why "dreamhost webmail" appears in the queries). Deleting the DNS record is cleanest if the webmail is unused. Use GSC Removals for ghost URLs from the old WordPress site.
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
- The www and webmail duplicates gone from the index.
