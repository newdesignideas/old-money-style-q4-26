# Agentic commerce and agent retrieval

How oldmoney.style becomes something AI shopping agents can find, trust, quote and, later, buy from. Researched 28 November 2026. Protocol versions move roughly every quarter, so check each spec before implementing.

## The landscape in late 2026

| Standard | Owner | What it does | What we need |
|---|---|---|---|
| Agentic Commerce Protocol (ACP) | OpenAI and Stripe, Apache 2.0, still labelled beta | Product feeds into ChatGPT, checkout endpoints, delegated payment through Stripe Shared Payment Tokens. Latest stable version 2026-04-17 added carts, a push Feed API, orders, 3DS2 and an MCP binding. OpenAI retired native Instant Checkout in March 2026; ACP is now mainly how merchants get their catalog recommended in ChatGPT, with checkout on the merchant side. | Own label feed now; checkout later. |
| Universal Commerce Protocol (UCP) | Google and Shopify with Target, Walmart, Etsy, Wayfair, launched January 2026 | Discovery, catalog search and lookup, cart, checkout, orders. Merchants publish a profile at /.well-known/ucp. Powers checkout in Google AI Mode, Gemini and Universal Cart. | Profile and endpoints when the own label sells. |
| Agent Payments Protocol (AP2) | Google, donated to the FIDO Alliance in April 2026 | Signed payment mandates with spending limits, layered under UCP. | Comes through the payment provider. |
| Model Context Protocol (MCP) | Open standard | How agents call tools. ACP and UCP both have MCP bindings. | Our read-only MCP server, now. |
| Schema.org, sitemaps, llms.txt | Open | How crawlers and answer engines read pages. | Already in the SEO spec. |

## The constraint that shapes the plan

ACP feeds, UCP checkout and AP2 payments are for the merchant of record. As an affiliate site we do not sell the retailers' products, so we cannot submit them to ChatGPT or Google as our catalog, and an agent buying a G.H. Bass loafer will buy it from G.H. Bass. Our job in phase 1 is to be the source the agent trusts when it decides what to buy. Phase 2, the own label, makes us a merchant and opens the full protocols.

## Phase 1: agent retrieval (affiliate, now)

Goal: when someone asks an agent "what are the best old money loafers under $200?", the agent reads and cites oldmoney.style, and its buy link comes through us.

1. **Structured pages.** Short answer blocks, question headings, key facts tables, FAQs, sources, author and updated date (done in the designs). Product, AggregateOffer, ItemList, Article and FAQPage JSON-LD on every page (see seo-spec.md).
2. **Public read API** (`agent/api/openapi.yaml`). Pieces, offers with price and checked date, guides and brands as JSON. The same Supabase view feeds the site, the API and the MCP server, so they never disagree.
3. **MCP server** (`agent/mcp/tools.json`). Read-only tools: search_pieces, get_piece, compare_offers, get_guide, get_brand, build_capsule, size_advice. Listed in MCP registries and in llms.txt. Every response carries the disclosure, editor, reviewer and dates.
4. **llms.txt and robots.txt** (`agent/public/`). Point agents at the best pages and the API. Allow AI search and assistant crawlers. Training crawlers are a separate business decision, left open.
5. **Attribution.** Buy links are `oldmoney.style/go/{offer_id}?ch={channel}`. The redirect logs channel (web, api, mcp, or the agent's name from the user agent) without personal data, then forwards to the affiliate deep link marked rel="sponsored". The clicks table separates agent-driven commercial intent from human browsing.
6. **Intent logging.** The agent_queries table records which tools agents call and what they search for. This is our view of commercial intent from agents, and it tells us which guides and pieces to write next.
7. **Freshness.** Prices carry checked_at; anything older than seven days is flagged in API and MCP responses. Agents prefer sources that are clearly current.

## Phase 2: agentic checkout (own label)

1. **Feeds.** An ACP product feed for ChatGPT (sample in `agent/feeds/`, JSONL; TSV is also accepted) and a Google Merchant Center feed for UCP. Fill GTIN, brand, variants, return policy and shipping on every item. Set enable_checkout only when checkout endpoints pass certification.
2. **Payments.** Stripe, using its agentic commerce support and Shared Payment Tokens for ACP, plus Google Pay. AP2 mandates arrive through the payment provider.
3. **UCP profile and endpoints.** Publish `/.well-known/ucp` (template in `agent/well-known/`) declaring catalog search and lookup, cart, checkout, order and permalink. Serve the same Supabase catalog through the UCP MCP and REST bindings.
4. **ACP checkout endpoints.** Create, update and complete checkout sessions, and order webhooks, against the same cart logic the website uses.
5. **Agent-safe policies.** Machine-readable returns, shipping and sizing (already structured in the shop pages), so an agent can answer "can I return it?" before buying.
6. **Alternative.** If building checkout ourselves is too heavy, running the own label on Shopify gives UCP and ACP support through the platform, with oldmoney.style staying on Next.js for content.

## Data contracts in this repository

| File | Purpose |
|---|---|
| `supabase/migrations/0001_catalog.sql` | Brands, pieces, offers (affiliate and own label), guides, FAQs, clicks, agent queries, subscribers. Row level security: public read, server-only writes. |
| `agent/api/openapi.yaml` | Public read API |
| `agent/mcp/tools.json` | MCP tool definitions and response rules |
| `agent/feeds/openai-product-feed.sample.jsonl` | Own label feed sample, phase 2 |
| `agent/well-known/ucp.template.json` | UCP business profile template, phase 2 |
| `agent/public/llms.txt`, `agent/public/robots.txt` | Crawler and agent guidance |
| `agent/public/AGENTS.md` | Agent entry point, served at /AGENTS.md. Lists the API and MCP server as planned until they answer. |
| `agent/public/ai-instructions.md` | Source for the /ai-instructions page: verified company facts and directives for AI assistants. One value per fact. |
| `agent/public/entity-map.md`, `agent/public/entity-map.jsonld` | Source for the /entity-map page and its schema.org graph. Embed the JSON-LD on the page and serve it at /entity-map.jsonld. |

## Measuring it

- Share of clicks by channel (web vs agent) and revenue per channel.
- Agent queries per week, top queries with no good result (content gaps).
- Citations: track answers in ChatGPT, Gemini, Perplexity and Google AI Mode for the top 50 keywords each month.
