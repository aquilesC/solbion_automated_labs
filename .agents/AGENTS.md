# Solbion Automated Labs Project Rules & Customizations

This file outlines the project guidelines, technology stack, visual design constraints, and developer conventions for the Solbion static website.

## Technical Choices
- **Static Site Generator:** Pelican (configured via `pelicanconf.py`).
- **Python Environment:** Managed via `uv` using Python 3.12 (inside `.venv` virtual environment).
- **Styling:** TailwindCSS via the Tailwind v4 CLI. **CRITICAL:** The style must always be compiled (`npm run build:css`) before committing changes, because the compiled version of the style (`style.css`) is what needs to be loaded into the template. There is no style compilation step on the cloud provider! No direct Vanilla CSS unless required for scoped overrides.
- **Core Strategy:** Data-centric, high-fidelity layouts using Tailwind utility classes, subtle animations, and semantic HTML structure.

## Visual Identity (from brand_brief.json)
- **Primary Background:** Warm Clinical Light (`#FAFAFA`) — evokes a bright, well-lit modern laboratory.
- **Secondary Background:** Light Grey Slate (`#F3F4F6`).
- **Card Surface:** Pure White (`#FFFFFF`).
- **Primary Text:** Slate Heading (`#1A202C`).
- **Secondary Text:** Charcoal Body (`#4A5568`).
- **Accent Color:** Lab Teal (`#005E7A`) — represents active interaction pathways and primary actions.
- **Secondary Highlight:** Terracotta Amber (`#E28743`) — represents discovered nodes and status badges.
- **Baseline Border:** Soft Grey (`#E2E8F0`).
- **Typography:**
  - **Headers:** `'Inter', 'Helvetica Neue', sans-serif` (clean, geometric, spacious tracking).
  - **Body:** `'Inter', 'Segoe UI', sans-serif` (highly legible sans-serif font).
  - **Technical and Code:** `'JetBrains Mono', 'Fira Code', monospace` (precise data and code blocks).

## Brand & Tone of Voice
- **Archetype:** The Collaborative Evangelist.
- **Tone:** Transparent, Educational, Empowering, Authoritative yet approachable.
- **Communication Style:** Like a senior engineer sharing a breakthrough methodology with a peer. Focuses on multiplying capabilities and building ecosystems rather than enforcing vendor lock-in.
- **Logo Concept:** "The Lattice Matrix" (Hexagonal grid representing packing in crystalline structures, with soft grey background dots, Lab Teal paths, and Terracotta Amber nodes).
- **Imagery Policy:** Macro-photography of hardware (plasma plumes, flanges, silicon wafers) and high-fidelity data visualizations. *Never* use generic stock photos of scientists in lab coats holding colored liquids.

## SEO Conventions
- **Canonical host:** `https://www.solbion.com` (www; changed from apex on 2026-12-03 at the owner's request). `CANONICAL_SITEURL` in `pelicanconf.py` drives canonical tags, Open Graph URLs, JSON-LD, `sitemap.xml` and `llms.txt`. The apex must 301 to www (Cloudflare redirect rule).
- **Internal links always end with a trailing slash** (`/hardware/`, `/contact/?intent=laas`). Slashless URLs trigger a 307 redirect on Cloudflare Pages.
- **Never link to pages that do not exist** (e.g. `/docs/...`, `/dashboard/...`). Point CTAs at `/api/` or `/contact/` until such pages are built.
- **Every new page** needs `page_settings.page_title` and `page_settings.meta_description` in its `.agents/*.json` spec (used for `<title>`, meta description, social cards and `llms.txt`), and its spec must be added to the `specs` map in `themes/solbion/templates/llms.html`.
- **Generated files:** `sitemap.xml` and `llms.txt` are Pelican direct templates (`sitemap.html`, `llms.html`); `robots.txt` lives in `content/extra/`. The social card is `content/extra/og-default.png` (1200×630).
- **Analytics:** set `GOOGLE_ANALYTICS_ID` in `publishconf.py` only, so local builds never send hits.

## Owner Decisions (2026-12-02; full log in `../DECISIONS.md`)
- **D1: not founder.** Aquiles Carattino is not publicly the founder of Solbion (it conflicts with his full-time employment).
  - Never call him founder or co-founder, and no `founder` property in the JSON-LD.
  - Linking from Solbion to `https://www.aquiles.me/` (e.g. an author or advisor mention he approves) is allowed. www.aquiles.me will **not** link back.
- **D4: AI crawlers allowed.** `content/extra/robots.txt` allows all search and training bots. In Cloudflare, keep "Block AI bots" off; if managed content signals are used, set `search=yes, ai-input=yes, ai-train=yes`.
