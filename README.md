# oldmoney.style

Old Money Style is an independent guide to heritage dressing. It explains the old money look and links readers to the pieces worth buying. The business starts on affiliate commission, with an own label to follow. Published by Cosmic Doggo OÜ, Tallinn.

This repository holds everything made so far: the page designs, the design system, the written content, brand assets, research and the scripts that generated the designs. The Next.js and Supabase build will live here too.

## What is where

| Folder | Contents |
|---|---|
| `design/canvas/` | Every page design as a `.dc.html` artboard, plus `canvas.json` (the layout of the design canvas). Images in these files point at `/_blob/...` URLs that only resolve inside the Claude design canvas. The matching photos are in `brand/photos/`. |
| `design/design-system/` | The design system: `README.md` brand book, `tokens.json` (colours, type, spacing, radii), textures list, cover. Font files are in `brand/fonts/`. |
| `brand/photos/` | Brand photographs, used exactly as shot. Unsplash credits are in `design/design-system/assets/Textures/README.md`. |
| `brand/fonts/` | Anglecia Pro Display and Text webfonts by Mint Type, with their original licence CSS. Licensed to Veebidisainer OÜ. Keep this repository private. |
| `content/` | Page copy as Markdown and JSON: legal pages, guides, brands, journal, search sections (`geo.json`), shop samples. The build should read from here. |
| `docs/` | Decisions, content plan, SEO and AI-answer spec. |
| `research/` | The original keyword exports and planning documents. |
| `agent/` | The agent layer: public API spec, MCP tool definitions, product feed sample, UCP profile template, and the files served from the site root in `agent/public/` (llms.txt, robots.txt, AGENTS.md, ai-instructions, entity-map). See `docs/agentic-commerce.md`. |
| `supabase/` | Database migrations: catalog, offers, guides, clicks and agent queries, with row level security. |
| `scripts/` | Python scripts that generated the canvas artboards from `content/`. Paths inside point at the original workspace and need adjusting before reuse. |

## Pages designed

- **Core:** home, category (men's loafers), product page, brands A to Z, about, privacy, terms.
- **Content:** pillar page (the old money aesthetic), men's guide, outfits lookbook, names, hairstyles, watches buying guide, journal, one-column blog post (summer outfits).
- **Landing and components:** capsule wardrobe landing page, slideshow, panel accordion, FAQ, reeded glass photo, component library.
- **Shop:** bag, checkout, order confirmation, wishlist, account, returns, delivery, order tracking, size guide, search results, help and contact, 404.

## Status

- Designs: in progress on the Claude design canvas.
- Build: Next.js on Vercel with Supabase, not started. A new Supabase project costs $10 a month and needs confirming first.
- Legal pages are drafts and need a lawyer's review before launch.
- Prices, retailers, editor names and product photos in the designs are placeholders.
