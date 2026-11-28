-- oldmoney.style catalog for people and agents.
-- One canonical "piece" (a product as we recommend it) has many "offers" (where to buy it).
-- Affiliate offers point at retailers. Own label offers are sold by us and are the only ones
-- that can go in our bag or into agentic checkout feeds.

create extension if not exists pg_trgm;

create table brands (
  id            uuid primary key default gen_random_uuid(),
  slug          text unique not null,
  name          text not null,
  country       text,
  founded       int,
  known_for     text,
  category      text,
  summary       text,             -- one sentence, written for people and agents
  website       text,
  updated_at    timestamptz not null default now()
);

create type budget_band as enum ('first_buy', 'step_up', 'investment');
create type seller_kind as enum ('affiliate', 'own_label');
create type stock_state as enum ('in_stock', 'limited', 'out_of_stock', 'preorder', 'unknown');

create table pieces (
  id            uuid primary key default gen_random_uuid(),
  slug          text unique not null,
  brand_id      uuid not null references brands(id),
  name          text not null,
  category      text not null,      -- e.g. shoes/loafers, knitwear/crewneck
  gender        text check (gender in ('men', 'women', 'unisex')),
  budget        budget_band,
  verdict       text,               -- our editor's verdict, plain text
  why           text[],             -- short reasons we chose it
  materials     text,
  construction  text,
  fit_notes     text,               -- sizing advice in plain words
  colours       text[],
  gtin          text,               -- when the maker publishes one
  mpn           text,
  image_url     text,
  editor        text,
  reviewed_by   text,
  published_at  timestamptz,
  updated_at    timestamptz not null default now(),
  search        tsvector generated always as (
                  to_tsvector('english', coalesce(name,'') || ' ' || coalesce(category,'') || ' ' || coalesce(verdict,'') || ' ' || coalesce(materials,''))
                ) stored
);
create index pieces_search_idx on pieces using gin (search);
create index pieces_category_idx on pieces (category);

create table offers (
  id             uuid primary key default gen_random_uuid(),
  piece_id       uuid not null references pieces(id) on delete cascade,
  seller         seller_kind not null,
  retailer       text not null,            -- 'Old Money Style' for own label
  product_url    text not null,            -- retailer page, never shown raw
  affiliate_url  text,                     -- network deep link, used by /go/{offer_id}
  price_cents    int,
  currency       text not null default 'USD',
  stock          stock_state not null default 'unknown',
  sizes_in_stock text[],
  checked_at     timestamptz not null,     -- shown to people and agents
  sku            text,                     -- own label only
  enable_agent_checkout boolean not null default false,  -- own label only, once live
  constraint own_label_sku check (seller <> 'own_label' or sku is not null)
);
create index offers_piece_idx on offers (piece_id);

create table guides (
  id            uuid primary key default gen_random_uuid(),
  slug          text unique not null,
  title         text not null,
  kind          text not null,             -- pillar, guide, article, buying_guide, lookbook
  short_answer  text,                      -- the 40 to 60 word answer block
  key_facts     text[],
  keyword       text,
  editor        text,
  reviewed_by   text,
  published_at  timestamptz,
  updated_at    timestamptz not null default now()
);
create table guide_pieces (
  guide_id  uuid references guides(id) on delete cascade,
  piece_id  uuid references pieces(id) on delete cascade,
  position  int,
  note      text,
  primary key (guide_id, piece_id)
);
create table faqs (
  id         uuid primary key default gen_random_uuid(),
  guide_id   uuid references guides(id) on delete cascade,
  piece_id   uuid references pieces(id) on delete cascade,
  question   text not null,
  answer     text not null,
  position   int
);

-- Outbound clicks, with no personal data. channel tells us whether a person or an agent sent it.
create table clicks (
  id         bigint generated always as identity primary key,
  offer_id   uuid references offers(id),
  page       text,
  channel    text not null default 'web',  -- web, mcp, api, chatgpt, gemini, perplexity, claude, other_agent
  agent_name text,
  created_at timestamptz not null default now()
);

-- Agent and API calls, aggregated per day, to see which questions agents ask.
create table agent_queries (
  id         bigint generated always as identity primary key,
  tool       text not null,                -- search_pieces, get_piece, compare_offers...
  query      text,
  channel    text,
  results    int,
  created_at timestamptz not null default now()
);

create table subscribers (
  id           uuid primary key default gen_random_uuid(),
  email        text unique not null,
  preferences  text[],
  source_page  text,
  confirmed_at timestamptz,
  unsubscribed_at timestamptz,
  created_at   timestamptz not null default now()
);

-- Read model that the public API, the MCP server and the feeds all use.
create view piece_offers with (security_invoker = true) as
select p.slug as piece_slug, p.name, b.name as brand, p.category, p.gender, p.budget, p.verdict, p.why,
       p.materials, p.fit_notes, p.colours, p.gtin, p.mpn, p.image_url, p.updated_at,
       o.id as offer_id, o.seller, o.retailer, o.price_cents, o.currency, o.stock, o.checked_at,
       o.enable_agent_checkout, o.sku
from pieces p join brands b on b.id = p.brand_id left join offers o on o.piece_id = p.id
where p.published_at is not null;

-- Row level security: the catalog is public to read, nothing is public to write.
alter table brands enable row level security;
alter table pieces enable row level security;
alter table offers enable row level security;
alter table guides enable row level security;
alter table guide_pieces enable row level security;
alter table faqs enable row level security;
alter table clicks enable row level security;
alter table agent_queries enable row level security;
alter table subscribers enable row level security;

create policy "public read brands" on brands for select using (true);
create policy "public read published pieces" on pieces for select using (published_at is not null);
create policy "public read offers" on offers for select using (true);
create policy "public read published guides" on guides for select using (published_at is not null);
create policy "public read guide pieces" on guide_pieces for select using (true);
create policy "public read faqs" on faqs for select using (true);
-- clicks, agent_queries and subscribers are written only by server routes using the service role.
