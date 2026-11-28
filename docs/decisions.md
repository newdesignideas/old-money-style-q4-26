# oldmoney.style: decisions and status

Updated 28 November 2026.

## Business

- Affiliate first, own label later. Revenue starts from affiliate commission (Awin, CJ, Rakuten, LTK, direct brand programmes), then sponsored features. Own label products follow once traffic and the email list exist.
- The shop pages (bag, checkout, accounts, returns) are designed for the own label phase. Affiliate products keep a "View at retailer" button and never go in the bag.
- Market: US English. Published by Veebidisainer OÜ, Estonia.
- Platform: Next.js on Vercel with Supabase. Code lives in this repository.

## Brand

- Greyscale base: paper #F2F1EF, rich black #0D0E0F (print C50 M40 Y40 K100), graphite #1F2224.
- Accent palette sampled from the brand photos, blue-grey to rich black: hansa-sky #A9BCC0, spire #8DAAAD, marble-vein #C4CEDA, north-sea #5C6F7F, baltic #384A51, deep-water #263344.
- No purple, no gold or yellow, no eyebrow labels. Headlines carry sections: monumental, split, stacked, knocked out, vertical, chapter.
- Type: Anglecia Pro Display and Anglecia Pro Text, regular and italic only. Licence header stays in every CSS file that loads them.
- Photos used exactly as shot, never toned. Section backgrounds are northern seaside photos under flat overlays.
- One image effect: reeded glass over part of each editorial photo, refracting in over 1.6 seconds. Elements rise and fade in, cascading 90ms apart.
- Generous space: sections 240 to 360px apart, 80px page margins, content up to 1360px.

## Search and AI answers

- Google ended FAQ rich results in May 2026. Visible FAQs stay for readers and AI answers.
- Key pages carry a short answer block, byline with reviewer and updated date, FAQ, sources, author box, methodology and related links. Full spec in `seo-spec.md`.

## Open

- Confirm the $10 a month Supabase project.
- Allow unsplash.com and images.unsplash.com in Claude settings to source more photos.
- Fill placeholders: editor names and bios, contact emails, email provider, prices, retailers, product photos.
- Lawyer review of privacy policy and terms.
