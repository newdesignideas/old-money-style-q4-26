# Old Money Style

Old Money Style (oldmoney.style) is a curated guide to heritage dressing. It explains the look, then points readers to the pieces worth buying from the brands that make them well. The site earns affiliate commission on those links. A private label may follow once the audience trusts the edit.

The brand looks like a black and white photograph in a good frame. It is quiet and assured. It never shouts, never hurries the reader, and never pretends to be something it is not.

## Who we write for

US readers aged 25 to 45 who want to dress with restraint. Some already buy Ralph Lauren, Drake's, J.Press and Loro Piana. Many are aspiring and want the look on a sensible budget. Treat both with the same respect.

## Content fundamentals

**Voice.** Calm, knowledgeable, a little dry. We sound like a tailor who has read history, not an influencer.

- Do: write short, complete sentences. Name the cloth, the maker and the reason. "Shetland wool softens with wear. Buy it a size true."
- Do: explain why a piece is right, then where to buy it.
- Do: give budget and investment options side by side.
- Don't: use em dashes. Use a full stop or a comma instead.
- Don't: use hype words. No "must-have", "obsessed", "slay", "luxe", "elevate your look", "dive into", "delve".
- Don't: use urgency tricks. No countdown timers, no "only 2 left", no exclamation marks.
- Don't: mock "new money" or any reader's budget. The style is about care, not class.

**Casing.** Sentence case for headlines and buttons: "Shop the loafers". There are no eyebrows or kicker labels anywhere. A section introduces itself with its headline alone.

**Honesty rules.** Every page with affiliate links carries a one-line disclosure above the first link: "We earn a commission if you buy through our links. It never changes what we recommend." Prices show the retailer name and the date checked. Never invent reviews, ratings or "as seen in" logos.

**Examples.**

- Headline: "The navy blazer, *explained*"
- Product line: "Brooks Brothers · Regent fit hopsack blazer · $698"
- Button: "View at Mr Porter"

## Visual foundations

**Colour.** The base is greyscale: paper (`surface`), rich black (`black`) and graphite. On top sits one colour family, taken by sampling the brand photographs: a scale from blue-grey down to rich black. `hansa-sky` and `spire` come from the copper spire and evening sky of the canal photo, `marble-vein` and `deep-water` from the blue marble, `north-sea` and `baltic` from the coast photo's water. Read it as one gradient of cold northern water and stone: `hansa-sky`, `spire`, `marble-vein`, `north-sea`, `baltic`, `deep-water`, `black`. Accent is rare: on a typical page one italic headline word, a few hairlines, one deep-water band. `baltic` is the only accent allowed as text on paper. No purple, no gold, no yellow.

For print, rich black is C50 M40 Y40 K100, a neutral black that does not lean blue or brown. Proof on the actual paper before any run.

**Type.** Anglecia Pro Display for headlines, product names and numerals. Anglecia Pro Text for everything else, body, labels, buttons and captions. Both come in regular and italic only, so there is no bold anywhere. Emphasis is italic: one or two words of a headline set in Display italic is the brand's signature move. Large display sizes get letter spacing of -0.01em. Body text is 18px with 30px leading, kept between 60 and 72 characters a line.

**Space and grid.** A 12 column grid with 32px gutters, but content rarely fills it evenly. Grids are offset: alternate columns drop by `space-16` or more, images span odd column counts (5, 7), text blocks start a column in from the image above them, and one image per section may break the margin. Sections sit 240 to 360px apart on desktop, page margins are 80px, and the content column is at most 1360px. Inside a section, give every group at least `space-16` of air. When in doubt, remove an element rather than tighten the spacing: four category tiles, three picks, one button plus one underlined text link. Square corners everywhere. Filter chips are the only pills.

**Lines, not shadows.** Separate things with a 1px `line` hairline. No drop shadows, no gradients as decoration, no glassmorphism panels.

**Photography.** Brand photographs are used exactly as shot. No filters, no toning, no desaturating, no colour grading: the colour of the photo is the colour of the brand, which is why the accent palette was sampled from the pictures and not the other way round. Choose photos whose own light is cool, northern and quiet: stone, marble, dark Baltic and North Sea water, Hanseatic towns at dusk, close portraits. Credit Unsplash photographers in the caption.

**Headlines as architecture.** Without eyebrows, the headline does the work of a section label. Each section sets its headline in one of a few treatments, and no two neighbouring sections use the same one:

- Monumental: one or two words at 160 to 220px, cropped by the section edge or the photo frame, sitting on marble.
- Split: the roman half of a line on one side of the grid, the italic half dropping two rows lower on the other.
- Stacked: one word per line, each line indented further, like a staircase.
- Knocked out: the headline sits on an opaque panel laid over marble, so the stone shows around the panel and never behind the letters.
- Vertical: a short word set rotated 90 degrees in the margin beside a photo.

**Seaside backgrounds.** Section backgrounds are photographs of northern coasts: Baltic and North Sea water, mossy boulders on sand, mist over rocks, dune grass, a Hanseatic harbour at dusk. They replace the earlier marble. Like every brand photo they are used as shot, and always sit under a flat opaque overlay so text stays legible: rich black at 78 to 86% over dark or busy scenes (waves, mist, harbour), paper at 72 to 84% over pale ones (dunes, sand, boulders). One section in three may let the photo show more, at 55 to 65%, when the only text on it is a headline at 68px or larger. Text sits on the overlay, or on a solid panel cut into it.

**Reeded glass.** Every editorial photo carries the brand's one effect: a panel of reeded glass laid over part of the image. Inside the panel the photo is cut into 12 to 18 vertical reeds. Each reed shows the same picture shifted sideways and slightly stretched, with a soft highlight down its edge, so the subject refracts as if seen through fluted glass. The panel covers between a third and a half of the frame, placed off centre, and never covers a face's eyes. Product images from retailers do not get the effect; they sit on `surface-raised` with equal padding.

**Motion.** Slow and once. Elements rise 24px and fade in over 1.1s with a soft ease (cubic-bezier 0.22, 1, 0.36, 1), cascading 90ms apart in reading order. On a photo, the reeds start flat (the image reads clear) and refract into place over 1.6s, each reed 40ms after the last. Where the browser supports scroll timelines, both run as the element enters the view. Nothing loops, bounces or follows the cursor. Respect reduced motion: everything appears in its final state.

## Iconography

There is no icon set yet. Use thin line icons (1.25px stroke, square caps) only where a word will not do: search, bag, close, arrow. Never use emoji.

## Logo

There is no logo file yet. Until one is drawn, set the wordmark as "Old Money Style" in Anglecia Pro Display regular, letter spacing 0.01em, with "Style" in italic, in `ink` or `on-black`.

## Using this system

Colors are semantic tokens with a Paper (light) and a Rich Black (dark) theme. Paper is the default. Every text token's usage note names the grounds it is legible on. Text on `black` or `graphite`, and on a dark seaside photo under its overlay, is `on-black`, or `on-black-muted` for captions. Keyboard focus is a 1px `ink` outline offset by 3px (on black, `on-black`).

The primary button is an `ink` fill with `surface` text, square, used once per view. The secondary button is a 1px `ink` border on transparent. Text links are `ink` with a 1px underline offset by 4px. Fonts are licensed webfonts; see the Fonts section for the licence text every stylesheet must carry.
