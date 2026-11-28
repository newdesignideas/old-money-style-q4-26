# oldmoney.style: search and AI answer spec

For the Next.js build. Updated 28 November 2026.

## What changed in search

- Google ended FAQ rich results in May 2026, after limiting them to government and health sites in 2023. FAQPage markup is still valid schema.org and still helps machines read a page, but it no longer earns a special listing. Keep visible FAQs for readers and AI answers, not for rich results.
- AI Overviews and assistants (Google AI Mode, ChatGPT, Perplexity, Gemini) cite pages that answer first, use question-style headings, and put facts in lists and tables. Classic SEO (crawlable, fast, well linked, ranking organically) is still the base.
- Trust signals matter more: a named author with a bio, a second reviewer, a visible updated date, sources, and a clear statement of how the site makes money.

## Page sections (already in the designs)

| Section | What it does | Where |
|---|---|---|
| Short answer | A 40 to 60 word direct answer to the page's main question, then 4 bullet facts | Home, pillar, guides, category, brands, watches |
| Byline | Author, reviewer, updated date, link to how we choose | Every guide, article and product page |
| Question headings | H2s phrased as the question people search | Guides and articles |
| FAQ | 4 to 6 short, self-contained answers | Home, guides, brands, watches, product, landing |
| Key facts table | Structured product facts | Product pages |
| Methodology | How the picks were chosen | Category, brands, buying guides |
| Sources | Books and maker pages behind historical claims | Pillar, guides, buying guides |
| Author box | Bio and links to about, how we choose, how we make money | End of every guide |
| Topic hub and related links | Internal links that tie each cluster together | Home and the end of every page |

## Structured data (JSON-LD, server rendered)

| Page | Types |
|---|---|
| Every page | Organization (name, url, logo, sameAs), WebSite (with SearchAction once search exists), BreadcrumbList |
| Home | Organization, WebSite, FAQPage |
| Pillar, guides, articles | Article (headline, author as Person with url, reviewedBy, datePublished, dateModified, image, publisher), FAQPage when there is an FAQ, ItemList for numbered pieces |
| Category | CollectionPage plus ItemList of products |
| Brands | CollectionPage plus ItemList of Brand entities |
| Product | Product (brand, name, image, description, sku if known) with AggregateOffer (lowPrice, highPrice, priceCurrency USD, offerCount) built from the retailer table. No Review or AggregateRating until there are real reviews. |
| Buying guide | Article plus ItemList of Products |
| About | AboutPage, Organization, Person for each editor |

## Metadata

- One title per page: the main search phrase first, then "Old Money Style". Under 60 characters.
- Meta description of 140 to 160 characters that answers the question.
- Canonical URL on every page. Language en-US.
- Open Graph and Twitter card images at 1200 by 630, using the brand photos.
- Descriptive alt text on every image. Photographer credits stay visible.

## Technical

- Server render all content and JSON-LD (Next.js App Router, static where possible, revalidated when prices change).
- XML sitemap with lastmod from dateModified. Submit to Google Search Console and Bing Webmaster Tools.
- robots.txt allows search crawlers and the main AI crawlers (Googlebot, Bingbot, OAI-SearchBot, PerplexityBot). Decide separately whether to allow training crawlers such as GPTBot and Google-Extended.
- An llms.txt file listing the pillar, hubs and guides with one-line summaries. Cheap to add, though no major engine has confirmed using it.
- Core Web Vitals: hero images under 200 KB in AVIF or WebP, fonts preloaded with font-display swap, no layout shift from the glass effect (reserve the image box).
- Affiliate links marked rel="sponsored nofollow" and routed through /go/ redirects that log clicks without personal data.

## Internal linking rules

- Every page links up to the pillar page, /old-money-aesthetic.
- The pillar links down to every hub.
- Product mentions link to the product page and the brand.
- Every long page ends with related links and the Sunday letter.
