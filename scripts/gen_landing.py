import json
src = open('/home/claude/scripts/gen_content.py').read()
exec(src.split('# =====================================================================\n# 1. Pillar')[0])
B6 = lambda k: f'/_blob/{X[k]}'
def imp(name, attrs, h):
    a = ' '.join(f'{k}="{v}"' for k, v in attrs.items())
    return f'<dc-import name="{name}" {a} hint-size="100%,{h}px"></dc-import>'
def form(fid, dark=True, cta='Send me the checklist'):
    fg = '#F2F1EF' if dark else '#0D0E0F'
    return f'''<form style="display: flex; flex-wrap: wrap; gap: 10px; max-width: 520px">
<label for="{fid}" style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Email address</label>
<input id="{fid}" type="email" placeholder="you@example.com" style="flex: 1 1 240px; min-width: 0; height: 56px; padding: 0 20px; border: 1px solid {fg}; background: #F2F1EF; color: #0D0E0F; font: inherit; font-size: 16px; box-sizing: border-box">
<button type="button" style="height: 56px; padding: 0 30px; border: 0; background: #8DAAAD; color: #0D0E0F; font: inherit; font-size: 15px; letter-spacing: .04em; cursor: pointer">{cta}</button>
</form>'''

# =====================================================================
# Landing page: the old money capsule wardrobe
# =====================================================================
LOOKS = [{'img': B6('gdansk'), 'meta': 'Look 01 · Town at dusk', 'title': 'Blazer, flannels, loafers', 'text': 'The one outfit that covers most occasions, from the office to a late supper by the water.', 'href': 'Outfits.dc.html'},
 {'img': B6('sea'), 'meta': 'Look 02 · The coast', 'title': 'Linen, navy and a sweater', 'text': 'Walk off a boat and into a restaurant without changing.', 'href': 'Summer.dc.html'},
 {'img': B6('dunes'), 'meta': 'Look 03 · The country', 'title': 'Waxed cotton and cable knit', 'text': 'Muddy lanes, a long lunch, and a fire at the end of it.', 'href': 'Outfits.dc.html'}]
SEASONS = None  # the accordion's own defaults are the seasons
CAP_FAQ = None  # the FAQ's own defaults are written for this page
def landing(h):
    nums = [['30', 'pieces', 'The whole wardrobe, men’s and women’s, on one page each.'], ['3', 'budgets', 'A first buy, a step up and an investment for every piece.'], ['1', 'page', 'Print it, pin it, tick things off. No app, no account.']]
    numhtml = ''.join(f'''<div class="rv" style="--d: {i}; flex: 1 1 280px; min-width: 0; margin-top: {[0, 140, 60][i]}px">
<p style="margin: 0; {DISP}; font-size: clamp(120px, 14vw, 220px); line-height: .8; letter-spacing: -.04em; color: {['#0D0E0F', '#384A51', '#0D0E0F'][i]}">{n}</p>
<p style="margin: 20px 0 0; {DISP}; font-style: italic; font-size: 32px; line-height: 36px">{w}</p>
<p style="margin: 12px 0 0; font-size: 16px; line-height: 27px; color: #2A2C2E; max-width: 300px">{d}</p></div>''' for i, (n, w, d) in enumerate(nums))
    budgets = [['First buy', 'Sensible, well made, easy to find', 'G.H. Bass Weejuns', 'The original American penny loafer. A fair price for real leather.'],
               ['Step up', 'Better leather, better construction', 'Morjas classic penny', 'Blake stitched, lighter and more flexible, and a sole that can be replaced.'],
               ['Investment', 'Decades of wear, built to resole', 'Alden in shell cordovan', 'Ages for decades. Buy once, look after it, and pass it on.']]
    bud = ''.join(f'''<div class="rv" style="--d: {i}; flex: 1 1 300px; min-width: 0; background: {['#FAFAF9', '#E4E3E0', '#0D0E0F'][i]}; color: {['#0D0E0F', '#0D0E0F', '#F2F1EF'][i]}; padding: 56px 44px 48px; margin-top: {[96, 48, 0][i]}px; display: flex; flex-direction: column; min-height: 460px; box-sizing: border-box">
<p style="margin: 0; {DISP}; font-size: 40px; line-height: 44px">{a}</p>
<p style="margin: 10px 0 0; font-size: 15px; font-style: italic; color: {['#5D5F61', '#5D5F61', '#A9BCC0'][i]}">{b}</p>
<div style="flex: 1"></div>
<p style="margin: 48px 0 0; padding-top: 20px; border-top: 1px solid {['#CFCECB', '#CFCECB', '#2C2F32'][i]}; font-size: 14px; font-style: italic; color: {['#5D5F61', '#5D5F61', '#9FA1A3'][i]}">For example, the penny loafer</p>
<p style="margin: 6px 0 0; {DISP}; font-size: 26px; line-height: 32px">{c}</p>
<p style="margin: 8px 0 0; font-size: 15px; line-height: 24px; color: {['#2A2C2E', '#2A2C2E', '#C9C9C6'][i]}">{d}</p></div>''' for i, (a, b, c, d) in enumerate(budgets))
    steps = [['Get the checklist', 'Join the Sunday letter and the one-page checklist arrives straight away.'], ['Audit what you own', 'Tick off what you already have. Most people own half of it.'], ['Buy the gaps, slowly', 'One good piece a month. In a year, the wardrobe is done.']]
    st = ''.join(f'''<li class="rv" style="--d: {i}; flex: 1 1 260px; min-width: 0; position: relative; padding-top: 40px">
<span aria-hidden="true" style="position: absolute; top: 0; left: 0; right: -48px; height: 1px; background: #CFCECB"></span>
<span aria-hidden="true" style="position: absolute; top: -8px; left: 0; width: 17px; height: 17px; border-radius: 999px; background: {['#0D0E0F', '#384A51', '#8DAAAD'][i]}"></span>
<p style="margin: 0; {DISP}; font-size: 20px; color: #5C6F7F">Step {i+1}</p>
<h3 style="margin: 10px 0 0; {DISP}; font-size: 34px; line-height: 40px">{a}</h3>
<p style="margin: 12px 0 0; font-size: 16px; line-height: 27px; color: #2A2C2E">{b}</p></li>''' for i, (a, b) in enumerate(steps))
    js = 'const vals = { looks: ' + json.dumps(LOOKS) + ' };'
    s = head('The old money capsule wardrobe checklist', EXTRA) + dark_hero('bg-waves', 'rgba(13,14,15,.56)', '', f'''
<div style="padding: 220px 0 0; text-align: center">
<h1 style="margin: 0; {DISP}; letter-spacing: -.02em; line-height: .88">
<span class="rv" style="--d: 0; display: block; font-size: clamp(64px, 10vw, 150px)">Thirty pieces.</span>
<span class="rv" style="--d: 1; display: block; font-size: clamp(64px, 10vw, 150px); font-style: italic; color: #A9BCC0">A lifetime of wear.</span></h1>
<p class="rv" style="--d: 2; margin: 48px auto 0; max-width: 520px; font-size: 20px; line-height: 32px; color: #E4E3E0">The old money capsule wardrobe on one page, for men and for women, with a good option at three budgets for every piece.</p>
<div class="rv" style="--d: 3; display: flex; justify-content: center; margin-top: 48px">{form('hero-email')}</div>
<p class="rv" style="--d: 4; margin: 20px 0 0; font-size: 14px; font-style: italic; color: #C9C9C6">Free with the Sunday letter. Unsubscribe in one click.</p>
</div>
<div style="height: 200px"></div>''') + f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0">
<div style="display: flex; flex-wrap: wrap; gap: 0 64px; align-items: flex-start">{numhtml}</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0" class="rv">
{imp('Slideshow', {'slides': '{{null}}', 'heading': 'The pieces,', 'italic': 'one by one', 'variant': 'cards'}, 700)}
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: center">
<div class="rv" style="--d: 0; flex: 6 1 460px; min-width: 0">{glass('canal', 'A river at dusk below a copper-green spire', 'Lera Ginzburg', 720, 9, 16, 200)}</div>
<div class="rv" style="--d: 1; flex: 4 1 340px; min-width: 0">
<h2 style="margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">Why a <i style="color: #384A51">capsule</i></h2>
<p style="margin: 28px 0 0; color: #2A2C2E">Old families never had big wardrobes. They had good ones. A short list of pieces in natural cloth, all of which go together, bought slowly and worn for years.</p>
<p style="margin: 20px 0 0; color: #2A2C2E">A capsule is the same idea written down. It saves money, it saves mornings, and it is the fastest way to look as though you have always dressed like this.</p>
<a href="Aesthetic.dc.html" style="display: inline-block; margin-top: 36px; font-size: 15px; letter-spacing: .04em; text-decoration: none; border-bottom: 1px solid #0D0E0F; padding-bottom: 3px">Read about the old money aesthetic</a>
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0" class="rv">
{imp('Accordion', {'items': '{{null}}', 'heading': 'Four seasons', 'italic': 'of the capsule'}, 1100)}
</section>
<section style="margin-top: 240px" class="rv">
{imp('Slideshow', {'slides': '{{looks}}', 'heading': 'Three looks,', 'italic': 'from the same thirty', 'variant': 'full', 'dark': '{{true}}'}, 900)}
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(56px, 7vw, 104px); line-height: .92; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0 32px"><span>Three</span><span style="font-style: italic; color: #384A51; margin-top: .9em">budgets</span></h2>
<div style="display: flex; flex-wrap: wrap; gap: 32px; margin-top: 64px; align-items: flex-start">{bud}</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
<h2 class="rv" style="--d: 0; margin: 0 0 96px; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">How it <i style="color: #384A51">works</i></h2>
<ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 64px 48px; overflow: hidden">{st}</ol>
</section>
<section class="bg-mist" style="position: relative; margin-top: 240px; color: #F2F1EF">
<div style="position: absolute; inset: 0; background: rgba(13,14,15,.7)"></div>
<figure class="rv" style="--d: 0; position: relative; max-width: 1000px; margin: 0 auto; padding: 220px 80px; text-align: center">
<blockquote style="margin: 0; {DISP}; font-style: italic; font-size: clamp(36px, 4.6vw, 64px); line-height: 1.16">Buy fewer things. Buy them in natural cloth. Have them altered to fit. Then wear them until they look like yours.</blockquote>
<figcaption style="margin-top: 40px; font-size: 15px; color: #A9BCC0">From the Old Money Style guide for men</figcaption>
</figure>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0" class="rv">
{imp('Faq', {'items': '{{null}}', 'heading': 'Questions,', 'italic': 'answered'}, 760)}
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
<div class="rv" style="--d: 0; background: #263344; color: #F2F1EF; padding: 120px 8%; text-align: center">
<h2 style="margin: 0; {DISP}; font-size: clamp(48px, 6vw, 88px); line-height: .96">Start with <i style="color: #8DAAAD">the list</i></h2>
<p style="margin: 28px auto 0; max-width: 480px; color: #C4CEDA">One page, thirty pieces, three budgets. Free with the Sunday letter.</p>
<div style="display: flex; justify-content: center; margin-top: 40px">{form('end-email')}</div>
</div>
</section>
''' + simple_tail(h, js)
    open(f'{OUT}/Capsule.dc.html', 'w').write(s)

# =====================================================================
# Product page (PDP): sticky gallery, scrolling details
# =====================================================================
PROD = {'brand': 'G.H. Bass', 'name': 'Weejuns Larson penny loafer', 'verdict': 'The loafer that started it, and still the most sensible first pair. Not the finest leather on our list, but honest, recognisable and easy to find in every size. Buy a half size down and let it soften for a month.',
 'gallery': [['Side profile', None], ['Top down, showing the strap', None], ['Heel and sole', None], ['Worn on the coast', B6('path')], ['On the foot, with chinos', None]],
 'colours': [['Brown', '#5A3E2B'], ['Burgundy', '#5C1F24'], ['Black', '#0D0E0F']],
 'retailers': [['[Retailer one]', 'In stock'], ['[Retailer two]', 'Most sizes'], ['[Retailer three]', 'Limited sizes'], ['[Retailer four]', 'Check stock']],
 'why': ['The original penny loafer design, made since the 1930s.', 'Works with flannels, chinos and shorts alike.', 'The best price to quality ratio among the classic names.'],
 'details': [['Materials and construction', 'Smooth leather upper with a moccasin construction and the classic penny strap. Check the retailer listing for the sole and lining of the current version.'],
  ['Sizing and fit', 'Most readers find these run large. Try a half size down from your usual size. They should feel snug across the instep at first and soften with wear.'],
  ['Care', 'Polish with a neutral or matching cream every few weeks. Use cedar shoe trees. Let them rest a day between wears.'],
  ['Shipping and returns', 'You buy from the retailer, so their delivery and returns terms apply. We show the retailer’s name next to every price.']],
 'alts': [['Step up', 'Morjas classic penny loafer'], ['Investment', 'Alden leisure handsewn in shell cordovan']]}
WEAR = [{'img': B6('mist'), 'meta': 'Tailoring', 'title': 'The navy blazer', 'text': 'Hopsack, natural shoulders.', 'href': '#'},
 {'img': B6('dunes'), 'meta': 'Trousers', 'title': 'Grey flannels', 'text': 'Mid-grey, no break at the hem.', 'href': '#'},
 {'img': B6('gull'), 'meta': 'Shirts', 'title': 'The oxford button-down', 'text': 'White or pale blue.', 'href': '#'},
 {'img': B6('boulders'), 'meta': 'Knitwear', 'title': 'The Shetland crewneck', 'text': 'Navy, bottle green or camel.', 'href': '#'},
 {'img': B6('waves'), 'meta': 'Trousers', 'title': 'Stone chinos', 'text': 'Flat front, rolled once in summer.', 'href': '#'}]
PFAQ = [{'q': 'Do penny loafers stretch?', 'a': 'Leather loafers soften and mould to your foot over the first few weeks, mostly across the instep. They do not get longer, so get the length right from the start.'},
 {'q': 'Should I size down in loafers?', 'a': 'Often, yes. Loafers have no laces to tighten, so a snug fit matters. Many readers go a half size down, but check each retailer’s size guide.'},
 {'q': 'Can I wear loafers with a suit?', 'a': 'Black or dark burgundy loafers can work with a casual suit. For formal suits, a lace-up oxford is still the better choice.'},
 {'q': 'Where does the price come from?', 'a': 'We check retailer prices and show the date of the last check. The price on the retailer’s site when you buy is the one that counts.'}]
def pdp(h):
    P_ = PROD
    rows = ''.join(f'''<li style="display: grid; grid-template-columns: minmax(0, 1fr) auto auto; gap: 16px; align-items: center; padding: 16px 0; border-top: 1px solid #CFCECB">
<span><span style="display: block; font-size: 16px">{r}</span><span style="display: block; font-size: 13px; font-style: italic; color: #5D5F61">{st}</span></span>
<span style="{DISP}; font-size: 22px">[PRICE]</span>
<a href="#" style="font-size: 14px; text-underline-offset: 4px">View</a></li>''' for r, st in P_['retailers'])
    why = ''.join(f'<li style="display: flex; gap: 14px; padding: 10px 0"><span aria-hidden="true" style="flex: 0 0 auto; width: 6px; height: 6px; border-radius: 999px; background: #384A51; margin-top: 12px"></span><span>{w}</span></li>' for w in P_['why'])
    det = ''.join(f'<details style="border-top: 1px solid #CFCECB; padding: 20px 0"{" open" if i == 0 else ""}><summary style="cursor: pointer; list-style: none; display: flex; justify-content: space-between; gap: 16px; {DISP}; font-size: 24px; line-height: 30px">{t}<span aria-hidden="true" style="font-family: \'Anglecia Text\', Georgia, serif; font-size: 22px; color: #5C6F7F">+</span></summary><p style="margin: 14px 0 0; font-size: 16px; line-height: 27px; color: #2A2C2E">{d}</p></details>' for i, (t, d) in enumerate(P_['details']))
    alts = ''.join(f'<a href="#" style="display: flex; justify-content: space-between; gap: 16px; padding: 16px 0; border-top: 1px solid #CFCECB; text-decoration: none"><span style="font-size: 14px; font-style: italic; color: #5D5F61">{a}</span><span style="{DISP}; font-size: 20px; text-align: right">{b}</span></a>' for a, b in P_['alts'])
    js = 'const vals = (() => { const G = ' + json.dumps([{'label': l, 'img': im} for l, im in P_['gallery']]) + '; const C = ' + json.dumps(P_['colours']) + ''';
const gi = this.state.gi, ci = this.state.ci, n = G.length;
const pad = (x) => String(x).padStart(2, '0');
return {
slide: G[gi], hasImg: !!G[gi].img, noImg: !G[gi].img, counter: pad(gi + 1) + ' / ' + pad(n),
prevImg: () => this.setState({ gi: (gi - 1 + n) % n }), nextImg: () => this.setState({ gi: (gi + 1) % n }),
thumbs: G.map((g, i) => ({ label: 'Show image ' + (i + 1) + ': ' + g.label, img: g.img, hasImg: !!g.img, n: pad(i + 1), pick: () => this.setState({ gi: i }), style: 'flex: 1 1 0; min-width: 0; height: 92px; padding: 0; border: 1px solid ' + (i === gi ? '#0D0E0F' : '#CFCECB') + '; background: #E4E3E0; cursor: pointer; overflow: hidden; opacity: ' + (i === gi ? '1' : '.62') + '; transition: opacity .4s' })),
colours: C.map((c, i) => ({ name: c[0], pressed: i === ci ? 'true' : 'false', pick: () => this.setState({ ci: i }), style: 'width: 44px; height: 44px; border-radius: 999px; cursor: pointer; background: ' + c[1] + '; border: 1px solid #F2F1EF; box-shadow: 0 0 0 1px ' + (i === ci ? '#0D0E0F' : '#CFCECB') })),
colourName: C[ci][0],
wear: ''' + json.dumps(WEAR) + ''', faq: ''' + json.dumps(PFAQ) + '''
}; })();'''
    css = EXTRA + '''
.pdp-gal{position:relative}
@media (min-width:960px){.pdp-gal{position:sticky;top:24px}.buybar{display:none!important}}'''
    s = head(f"{P_['brand']} {P_['name']}, reviewed", css) + f'''
<section style="background: #0D0E0F; color: #F2F1EF">
<div style="max-width: 1360px; margin: 0 auto; padding: 0 80px">{header('Men')}</div>
</section>
<div style="max-width: 1360px; margin: 0 auto; padding: 32px 80px 0">
<nav aria-label="Breadcrumb" style="font-size: 14px; font-style: italic; color: #5D5F61"><a href="Main.dc.html" style="color: #5D5F61">Home</a> / <a href="#" style="color: #5D5F61">Men</a> / <a href="Category.dc.html" style="color: #5D5F61">Loafers</a> / <span style="color: #0D0E0F">{P_['name']}</span></nav>
</div>
<section style="max-width: 1360px; margin: 0 auto; padding: 40px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 80px; align-items: flex-start">
<div class="pdp-gal" style="flex: 7 1 560px; min-width: 0; align-self: flex-start">
<div style="position: relative; height: min(820px, 78vh); min-height: 460px; background: #E4E3E0; overflow: hidden">
<sc-if value="{{{{hasImg}}}}" hint-placeholder-val="{{{{false}}}}"><img src="{{{{slide.img}}}}" alt="{{{{slide.label}}}}" style="width: 100%; height: 100%; object-fit: cover; display: block"></sc-if>
<sc-if value="{{{{noImg}}}}" hint-placeholder-val="{{{{true}}}}"><div style="position: absolute; inset: 0; display: flex; align-items: flex-end; padding: 28px"><span style="font-size: 15px; font-style: italic; color: #5D5F61">Product photograph: {{{{slide.label}}}}</span></div></sc-if>
<div style="position: absolute; right: 20px; bottom: 20px; display: flex; align-items: center; gap: 10px">
<span style="{DISP}; font-size: 18px; color: #0D0E0F; background: rgba(242,241,239,.86); padding: 10px 14px">{{{{counter}}}}</span>
<button type="button" onClick="{{{{prevImg}}}}" aria-label="Previous image" style="width: 48px; height: 48px; border: 0; background: #F2F1EF; cursor: pointer; display: flex; align-items: center; justify-content: center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#0D0E0F" stroke-width="1.25" stroke-linecap="square" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
<button type="button" onClick="{{{{nextImg}}}}" aria-label="Next image" style="width: 48px; height: 48px; border: 0; background: #F2F1EF; cursor: pointer; display: flex; align-items: center; justify-content: center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#0D0E0F" stroke-width="1.25" stroke-linecap="square" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>
</div>
</div>
<div style="display: flex; gap: 10px; margin-top: 10px">
<sc-for list="{{{{thumbs}}}}" as="t" hint-placeholder-count="5"><button type="button" onClick="{{{{t.pick}}}}" aria-label="{{{{t.label}}}}" style="{{{{t.style}}}}"><sc-if value="{{{{t.hasImg}}}}" hint-placeholder-val="{{{{false}}}}"><img src="{{{{t.img}}}}" alt="" style="width: 100%; height: 100%; object-fit: cover; display: block"></sc-if></button></sc-for>
</div>
</div>
<div style="flex: 5 1 380px; min-width: 0; max-width: 520px">
<a href="Brands.dc.html" class="rv" style="--d: 0; font-size: 15px; font-style: italic; color: #5D5F61">{P_['brand']}</a>
<h1 class="rv" style="--d: 1; margin: 12px 0 0; {DISP}; font-size: clamp(40px, 4.4vw, 60px); line-height: 1.02">{P_['name']}</h1>
<p class="rv" style="--d: 2; margin: 20px 0 0; display: flex; align-items: baseline; gap: 14px"><span style="{DISP}; font-size: 34px">From [PRICE]</span><span style="font-size: 14px; font-style: italic; color: #5D5F61">at 4 retailers · checked [DATE]</span></p>
<div class="rv" style="--d: 3; margin-top: 36px">
<p style="margin: 0; font-size: 15px">Colour <i style="color: #5D5F61">{{{{colourName}}}}</i></p>
<div role="group" aria-label="Colour" style="display: flex; gap: 14px; margin-top: 12px"><sc-for list="{{{{colours}}}}" as="c" hint-placeholder-count="3"><button type="button" onClick="{{{{c.pick}}}}" aria-label="{{{{c.name}}}}" aria-pressed="{{{{c.pressed}}}}" style="{{{{c.style}}}}"></button></sc-for></div>
</div>
<a href="#" class="rv" style="--d: 4; display: block; margin-top: 36px; background: #0D0E0F; color: #F2F1EF; text-align: center; padding: 20px; text-decoration: none; font-size: 15px; letter-spacing: .04em">View the best price at [RETAILER]</a>
<p class="rv" style="--d: 4; margin: 12px 0 0; font-size: 13px; line-height: 20px; font-style: italic; color: #5D5F61">We earn a commission if you buy through our links. It never changes what we recommend.</p>
<div class="rv" style="--d: 5; margin-top: 56px; padding: 32px; background: #FAFAF9; border-top: 1px solid #0D0E0F">
<h2 style="margin: 0; {DISP}; font-size: 28px; line-height: 34px">Our <i style="color: #384A51">verdict</i></h2>
<p style="margin: 14px 0 0; font-size: 16px; line-height: 28px; color: #2A2C2E">{P_['verdict']}</p>
<ul style="list-style: none; margin: 16px 0 0; padding: 0; font-size: 16px; line-height: 26px">{why}</ul>
</div>
<h2 class="rv" style="--d: 0; margin: 64px 0 0; {DISP}; font-size: 28px; line-height: 34px">Where to <i style="color: #384A51">buy</i></h2>
<ul class="rv" style="--d: 1; list-style: none; margin: 16px 0 0; padding: 0; border-bottom: 1px solid #CFCECB">{rows}</ul>
<div class="rv" style="--d: 0; margin-top: 56px; border-bottom: 1px solid #CFCECB">{det}</div>
<h2 class="rv" style="--d: 0; margin: 64px 0 0; {DISP}; font-size: 28px; line-height: 34px">At other <i style="color: #384A51">budgets</i></h2>
<div class="rv" style="--d: 1; margin-top: 12px; border-bottom: 1px solid #CFCECB">{alts}</div>
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0" class="rv">
{imp('Slideshow', {'slides': '{{wear}}', 'heading': 'Wear it', 'italic': 'with', 'variant': 'cards'}, 700)}
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0" class="rv">
{imp('Faq', {'items': '{{faq}}', 'heading': 'About', 'italic': 'loafers', 'intro': 'Sizing, wear and what to pair them with.'}, 700)}
</section>
<div class="buybar" style="position: fixed; left: 0; right: 0; bottom: 0; z-index: 5; display: flex; align-items: center; justify-content: space-between; gap: 16px; padding: 12px 20px; background: #F2F1EF; border-top: 1px solid #0D0E0F">
<span style="{DISP}; font-size: 22px">From [PRICE]</span>
<a href="#" style="background: #0D0E0F; color: #F2F1EF; padding: 14px 22px; text-decoration: none; font-size: 15px">View best price</a>
</div>
''' + simple_tail(h, js, ', gi: 0, ci: 0')
    open(f'{OUT}/Product.dc.html', 'w').write(s)

landing(11300)
pdp(4800)
json.dump({'product': PROD, 'faq': PFAQ}, open('/home/claude/oms-app/content/pages/product-example.json', 'w'), indent=1, ensure_ascii=False)
print('landing and pdp ok')
