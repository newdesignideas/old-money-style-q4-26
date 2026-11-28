import json, re
src = open('/home/claude/scripts/gen_pages.py').read().split('# ---------- Legal pages')[0]
exec(src)
OUT = '/home/claude/omcanvas/project'
X = {'waves': '2ac4c2a61dbbc6a349b8001044740477', 'mist': 'ee51bc49218bdd4095017064bf030ef2', 'gdansk': 'dc2bb734ce9eed9c573331415ea01606',
     'gull': '5a7b8c3412c016111107742baedae463', 'path': '61be071e14520bcfa5843ee36da5e876', 'dunes': 'dc51420a6841e41aceb6bef1f1349076',
     'boulders': 'e4ed97295551c0ad5335772fd95c4270', 'sea': '0dc9656a6701dc847469e44ba4593a8d', 'canal': '08ef767fe0a26521ff8a870248c905e8',
     'eye': '3489e9c35ea2427070918abff0f59299'}
EXTRA = f""".bg-gull{{background:#A9BCC0 url('/_blob/{X['gull']}') center/cover}}
.bg-path{{background:#263344 url('/_blob/{X['path']}') center 60%/cover}}
.bg-boulders{{background:#E4E3E0 url('/_blob/{X['boulders']}') center 70%/cover}}"""
CONTENT = '/home/claude/oms-app/content/pages'
def save(name, data): json.dump(data, open(f'{CONTENT}/{name}.json', 'w'), indent=1, ensure_ascii=False)
def glass(key, alt, credit, h, frm, to, delay=300):
    return f'<dc-import name="Glass" src="/_blob/{X[key]}" alt="{alt}" label="Photograph: {credit}, Unsplash" h="{h}px" from="{{{{{frm}}}}}" to="{{{{{to}}}}}" delay="{{{{{delay}}}}}" hint-size="100%,{h}px"></dc-import>'
def frame(label, h):
    return f'<div style="height: {h}px; background: #E4E3E0; border: 1px solid #CFCECB; display: flex; align-items: flex-end; padding: 20px; box-sizing: border-box"><span style="font-size: 14px; line-height: 20px; font-style: italic; color: #5D5F61">{label}</span></div>'
LETTER = f'''<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
<div class="rv" style="--d: 0; background: #263344; color: #F2F1EF; padding: 96px 80px; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-end">
<h2 style="flex: 5 1 380px; min-width: 0; margin: 0; {DISP}; font-size: clamp(48px, 6vw, 84px); line-height: .96">The Sunday <i style="color: #8DAAAD">letter</i></h2>
<div style="flex: 5 1 380px; min-width: 0">
<p style="margin: 0; color: #C4CEDA">Start with the capsule wardrobe checklist: thirty pieces, three budgets, one page. Then one short letter each Sunday.</p>
<a href="Main.dc.html#letter" style="display: inline-block; margin-top: 32px; background: #8DAAAD; color: #0D0E0F; padding: 18px 36px; text-decoration: none; font-size: 15px; letter-spacing: .04em">Get the checklist</a>
</div>
</div>
</section>'''
def dark_hero(bg, overlay, current, inner):
    return f'''<section class="{bg}" style="position: relative; color: #F2F1EF; overflow: hidden">
<div style="position: absolute; inset: 0; background: {overlay}"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 0 80px">
{header(current)}
{inner}
</div>
</section>'''
def simple_tail(h, js_vals='', state='', methods=''):
    return FOOT + f'''
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>
class Component extends DCLogic {{
constructor(p) {{ super(p); this.state = {{ scroll: false{state} }}; }}
componentDidMount() {{
try {{
const el = document.scrollingElement || document.documentElement;
if (el.scrollHeight > window.innerHeight + 200 && window.CSS && CSS.supports('animation-timeline: view()')) this.setState({{ scroll: true }});
}} catch (e) {{}}
}}
{methods}
renderVals() {{
{js_vals}
return Object.assign({{ rootClass: this.state.scroll ? 'sc' : '' }}, typeof vals === 'undefined' ? {{}} : vals);
}}
}}
</script>
</body>
</html>
'''
def P(t, c='#2A2C2E', size=''):
    return f'<p style="margin: 20px 0 0; color: {c}{size}">{t}</p>'

# =====================================================================
# 1. Pillar landing: the old money aesthetic (chaptered long read)
# =====================================================================
aes = {
 'title': 'The old money aesthetic', 'url': '/old-money-aesthetic', 'keyword': 'old money aesthetic',
 'dek': 'What it is, where it came from, and how to wear it without looking like a costume.',
 'definition': ['old money', 'noun', 'Wealth that has been in a family for generations, and the quiet habits of dress, speech and taste that grow around it. The opposite of new money, which tends to announce itself.'],
 'chapters': [
  ['I', 'What it is', ['The old money aesthetic is a way of dressing that looks inherited rather than bought. Natural cloth, muted colour, good tailoring and almost no visible branding. Nothing is new for the sake of being new, and nothing is trying to be noticed.', 'It grew out of the wardrobes of old families in New England, England and Northern Europe. Their clothes had to last, so they were made well, and because everyone already knew who they were, they had no need for logos.', 'Today the look is borrowed far beyond those families. That is fine. What matters is not where the money came from, but whether the clothes carry the same restraint.']],
  ['II', 'A short history', None],
  ['III', 'The principles', None],
  ['IV', 'Old money, quiet luxury and new money', None],
  ['V', 'Where to start', None]],
 'timeline': [['1896', 'The button-down collar', 'Brooks Brothers puts buttons on a shirt collar, borrowed from polo players. The oxford button-down becomes the uniform of the next century.'],
  ['1920s', 'Ivy campuses', 'Students at Yale, Princeton and Harvard wear tweed, flannel and white bucks, and the Ivy League look is born.'],
  ['1950s', 'Newport summers', 'Seersucker, madras, boat shoes and navy blazers at the yacht club. Summer dressing on the New England coast sets the template.'],
  ['1965', 'Take Ivy', 'A Japanese photo book of American campus style turns the Ivy look into something studied and copied around the world.'],
  ['1980', 'The Official Preppy Handbook', 'A tongue-in-cheek guide to the habits of old families becomes a bestseller, and preppy becomes a style anyone can buy.'],
  ['2023', 'Quiet luxury', 'Television and social media rediscover logo-free dressing. The old money aesthetic becomes one of the most searched styles online.']],
 'principles': [['Cloth before brand', 'Wool, cotton, linen, cashmere and leather. If it only works because of the label, leave it.'],
  ['Fit, then forget', 'Have things altered once, properly, and never think about them again.'],
  ['A narrow palette', 'Navy, grey, cream, camel, olive, white. Colour comes from texture, not from shouting.'],
  ['Wear it in', 'Faded chinos, softened knitwear, polished but creased shoes. Pristine looks new, and new is the opposite of the point.'],
  ['Repair, do not replace', 'Resole the shoes, darn the elbows, rewax the jacket.'],
  ['Say less', 'No logos, no slogans, no statement pieces. The best compliment is that nobody can quite say why you look right.']],
 'compare': {'cols': ['Old money', 'Quiet luxury', 'New money'],
  'rows': [['Where it comes from', 'Habit, inheritance, the countryside and the campus', 'A recent fashion trend inspired by old money', 'Success that wants to be seen'],
   ['Logos', 'Almost never', 'Rarely, but the price is the point', 'Often, and large'],
   ['Age of clothes', 'Years or decades, often repaired', 'Usually this season', 'Usually this season'],
   ['Typical brands', 'Brooks Brothers, J.Press, Barbour, Alden', 'Loro Piana, Brunello Cucinelli, The Row', 'Whatever is most recognisable this year'],
   ['Cost to start', 'Modest, if you buy carefully', 'Very high', 'High']]},
 'hubs': [['Old money style for men', 'The twelve pieces that matter', 'Guide.dc.html'], ['Old money outfits', 'Twelve looks for men and women', 'Outfits.dc.html'], ['Old money brands', 'The houses behind the look, A to Z', 'Brands.dc.html'],
  ['Old money hairstyles', 'Neat, natural and never fussy', 'Hair.dc.html'], ['Old money names', 'Last names, girls and boys', 'Names.dc.html'], ['Old money watches', 'Small, plain and built to last', 'Watches.dc.html']],
 'faq': [['What does old money mean?', 'Old money describes families whose wealth was inherited over several generations, and the understated style associated with them. The phrase is used in contrast to new money, meaning recently made fortunes.'],
  ['Is the old money aesthetic the same as quiet luxury?', 'They overlap but are not the same. Quiet luxury is a recent trend for very expensive, logo-free clothes. The old money aesthetic is older and cheaper to start: it values age, repair and good basics more than price.'],
  ['How can I dress old money on a budget?', 'Buy fewer, better basics in natural cloth: a navy blazer, oxford shirts, chinos, a Shetland sweater and leather loafers. Look at vintage and secondhand shops, and spend on alterations rather than new pieces.'],
  ['What colours are old money?', 'Navy, cream, white, grey, camel, olive and brown, with occasional faded red, bottle green and pale blue. Colour comes from texture and pattern, such as tweed or stripes, rather than bright shades.']]}
save('old-money-aesthetic', aes)

def page_aesthetic(h):
    chi = ''.join(f'<a href="#ch-{n}" style="display: flex; gap: 12px; align-items: baseline; color: #F2F1EF; text-decoration: none; border-top: 1px solid rgba(242,241,239,.24); padding-top: 14px; flex: 1 1 150px; min-width: 0"><span style="{DISP}; font-style: italic; color: #8DAAAD; font-size: 22px">{n}</span><span style="font-size: 14px; line-height: 20px">{t}</span></a>' for n, t, _ in aes['chapters'])
    def chap_head(n, t, light=True):
        c = '#5C6F7F' if light else '#8DAAAD'
        return f'<div class="rv" style="--d: 0; display: flex; align-items: baseline; gap: 40px"><span aria-hidden="true" style="{DISP}; font-style: italic; font-size: 128px; line-height: 100px; color: {c}">{n}</span><h2 style="margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">{t}</h2></div>'
    tl = ''.join(f'''<li class="rv" style="--d: {i}; flex: 1 1 180px; min-width: 0; border-top: 1px solid #0D0E0F; padding-top: 24px; margin-top: {[0, 96, 40, 136, 64, 168][i]}px">
<p style="margin: 0; {DISP}; font-size: 48px; line-height: 48px; color: #384A51">{y}</p>
<h3 style="margin: 16px 0 0; {DISP}; font-size: 24px; line-height: 30px">{t}</h3>
<p style="margin: 10px 0 0; font-size: 15px; line-height: 24px; color: #2A2C2E">{d}</p></li>''' for i, (y, t, d) in enumerate(aes['timeline']))
    pr = ''.join(f'''<li class="rv" style="--d: {i}; display: grid; grid-template-columns: 96px minmax(0, 1fr) minmax(0, 1fr); gap: 32px; align-items: baseline; padding: 36px 0; border-top: 1px solid rgba(242,241,239,.2)">
<span style="{DISP}; font-size: 22px; color: #8DAAAD">0{i+1}</span><span style="{DISP}; font-size: clamp(28px, 3vw, 40px); line-height: 1.1">{t}</span><span style="font-size: 16px; line-height: 28px; color: #C9C9C6">{d}</span></li>''' for i, (t, d) in enumerate(aes['principles']))
    cols = aes['compare']['cols']
    thead = '<tr><th style="padding: 0 24px 20px 0"></th>' + ''.join(f'<th scope="col" style="text-align: left; padding: 0 24px 20px 0; {DISP}; font-size: 30px; line-height: 36px{"; color: #384A51; font-style: italic" if i == 0 else ""}">{c}</th>' for i, c in enumerate(cols)) + '</tr>'
    tbody = ''.join('<tr>' + f'<th scope="row" style="text-align: left; font-weight: 400; font-style: italic; padding: 22px 24px 22px 0; border-top: 1px solid #0D0E0F; vertical-align: top; width: 18%; color: #5D5F61">{r[0]}</th>' + ''.join(f'<td style="padding: 22px 24px 22px 0; border-top: 1px solid {"#0D0E0F" if True else ""}; vertical-align: top{"; background: #FAFAF9; padding-left: 20px" if i == 0 else ""}">{c}</td>' for i, c in enumerate(r[1:])) + '</tr>' for r in aes['compare']['rows'])
    hubs = ''.join(f'''<a href="{u}" class="rv" style="--d: {i}; flex: 1 1 340px; min-width: 0; display: block; text-decoration: none; padding: 40px 0 28px; border-top: 1px solid #0D0E0F; margin-top: {[0, 72, 0, 72, 0, 72][i]}px">
<p style="margin: 0; {DISP}; font-size: 34px; line-height: 40px">{t}</p><p style="margin: 10px 0 0; font-size: 15px; font-style: italic; color: #5D5F61">{d}</p></a>''' for i, (t, d, u) in enumerate(aes['hubs']))
    faq = ''.join(f'<details class="rv" style="--d: 0; border-top: 1px solid #CFCECB; padding: 24px 0"><summary style="cursor: pointer; {DISP}; font-size: 26px; line-height: 34px">{q}</summary><p style="margin: 14px 0 0; color: #2A2C2E; max-width: 680px">{a}</p></details>' for q, a in aes['faq'])
    d = aes['definition']
    s = head('The old money aesthetic, explained', EXTRA) + dark_hero('bg-waves', 'rgba(13,14,15,.62)', 'Guides', f'''
<div style="padding: 200px 0 0; text-align: center">
<h1 style="margin: 0; {DISP}; letter-spacing: -.02em; line-height: .84">
<span class="rv" style="--d: 0; display: block; font-size: clamp(72px, 12vw, 176px)">The old money</span>
<span class="rv" style="--d: 1; display: block; font-size: clamp(88px, 15vw, 216px); font-style: italic; color: #A9BCC0">aesthetic</span></h1>
<p class="rv" style="--d: 2; margin: 56px auto 0; max-width: 460px; font-size: 19px; line-height: 32px; color: #C4CEDA">{aes['dek']}</p>
</div>
<nav aria-label="Chapters" class="rv" style="--d: 3; display: flex; flex-wrap: wrap; gap: 24px 32px; padding: 160px 0 56px">{chi}</nav>''') + f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
<figure class="rv" style="--d: 0; margin: 0 auto; max-width: 880px; border-top: 1px solid #0D0E0F; border-bottom: 1px solid #0D0E0F; padding: 56px 0; display: flex; flex-wrap: wrap; gap: 24px 64px">
<p style="flex: 0 0 auto; margin: 0; {DISP}; font-size: 40px; line-height: 44px">{d[0]}<span style="display: block; font-size: 17px; font-style: italic; color: #5D5F61; margin-top: 8px">{d[1]}</span></p>
<blockquote style="flex: 1 1 400px; min-width: 0; margin: 0; {DISP}; font-style: italic; font-size: 30px; line-height: 42px; color: #263344">{d[2]}</blockquote>
</figure>
</section>
<section id="ch-I" style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
{chap_head('I', aes['chapters'][0][1])}
<div class="rv" style="--d: 1; columns: 2 360px; column-gap: 80px; margin: 64px 0 0 168px">{''.join(f'<p style="margin: 0 0 24px; color: #2A2C2E; break-inside: avoid">{p}</p>' for p in aes['chapters'][0][2])}</div>
</section>
<section id="ch-II" style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
{chap_head('II', 'A short history')}
<ol style="list-style: none; margin: 96px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 0 40px; align-items: flex-start">{tl}</ol>
</section>
<section id="ch-III" class="bg-gdansk" style="position: relative; margin-top: 240px; color: #F2F1EF">
<div style="position: absolute; inset: 0; background: rgba(13,14,15,.82)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 200px 80px">
{chap_head('III', 'The principles', False)}
<ol style="list-style: none; margin: 96px 0 0; padding: 0; border-bottom: 1px solid rgba(242,241,239,.2)">{pr}</ol>
</div>
</section>
<section id="ch-IV" style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
{chap_head('IV', 'Old money, quiet luxury and new money')}
<div class="rv" style="--d: 1; overflow-x: auto; margin-top: 96px"><table style="width: 100%; min-width: 760px; border-collapse: collapse; font-size: 16px; line-height: 26px"><thead>{thead}</thead><tbody>{tbody}</tbody></table></div>
</section>
<section style="margin-top: 240px" class="rv">{glass('canal', 'A river at dusk below a copper-green spire', 'Lera Ginzburg', 760, 10, 16, 200)}</section>
<section id="ch-V" style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
{chap_head('V', 'Where to start')}
<div style="display: flex; flex-wrap: wrap; gap: 0 56px; margin-top: 72px; align-items: flex-start">{hubs}</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 96px">
<h2 class="rv" style="--d: 0; flex: 4 1 300px; min-width: 0; margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">Questions <i style="color: #384A51">people ask</i></h2>
<div style="flex: 7 1 520px; min-width: 0; border-bottom: 1px solid #CFCECB">{faq}</div>
</section>
{LETTER}
''' + simple_tail(h)
    open(f'{OUT}/Aesthetic.dc.html', 'w').write(s)

# =====================================================================
# 2. Lookbook: old money outfits (men and women switch)
# =====================================================================
looks = {'title': 'Old money outfits', 'url': '/outfits', 'keyword': 'old money outfits',
 'men': [['Town on a Tuesday', 'Office, lunch, a gallery after', ['Navy hopsack blazer', 'White oxford button-down', 'Grey flannel trousers', 'Burgundy penny loafers']],
  ['The country weekend', 'Walks, pubs, muddy lanes', ['Olive waxed jacket', 'Cream cable knit', 'Brown cord trousers', 'Snuff suede chukkas']],
  ['Summer on the coast', 'Harbour lunches and long evenings', ['Pale blue linen shirt', 'Stone chinos, rolled once', 'Navy Shetland over the shoulders', 'Leather boat shoes']],
  ['The regatta', 'Afternoons by the water', ['Navy blazer', 'Striped oxford shirt', 'White cotton trousers', 'Repp tie, loosely knotted']],
  ['Autumn Saturday', 'Football, market, early supper', ['Brown herringbone tweed jacket', 'Bottle green Shetland crewneck', 'Khaki chinos', 'Brown leather brogues']],
  ['Dinner at the club', 'A table booked weeks ago', ['Charcoal flannel suit', 'White poplin shirt', 'Navy grenadine tie', 'Black cap-toe oxfords']]],
 'women': [['Town on a Tuesday', 'Office, lunch, a gallery after', ['Camel wool coat', 'Cream cashmere roll neck', 'Grey wide-leg trousers', 'Brown leather loafers']],
  ['The country weekend', 'Walks, pubs, muddy lanes', ['Navy quilted jacket', 'Cream cable knit', 'Straight dark jeans', 'Brown leather riding boots']],
  ['Summer on the coast', 'Harbour lunches and long evenings', ['White linen shirt', 'Navy cotton shorts', 'Woven straw bag', 'Canvas espadrilles']],
  ['The regatta', 'Afternoons by the water', ['Navy double-breasted blazer', 'Breton striped top', 'White jeans', 'Navy leather loafers']],
  ['Autumn Saturday', 'Football, market, early supper', ['Tweed blazer', 'Blue oxford shirt', 'Pleated midi skirt', 'Burgundy loafers']],
  ['Dinner at the club', 'A table booked weeks ago', ['Navy silk midi dress', 'Cream cashmere cardigan', 'Pearl stud earrings', 'Low leather pumps']]]}
save('old-money-outfits', looks)

def page_outfits(h):
    js = 'const vals = (() => { const L = ' + json.dumps({'men': looks['men'], 'women': looks['women']}, ensure_ascii=False) + ''';
const g = this.state.g;
const on = 'height: 48px; padding: 0 28px; border: 1px solid #0D0E0F; background: #0D0E0F; color: #F2F1EF; font: inherit; font-size: 16px; font-style: italic; cursor: pointer';
const off = 'height: 48px; padding: 0 28px; border: 1px solid #0D0E0F; background: transparent; color: #0D0E0F; font: inherit; font-size: 16px; cursor: pointer';
const offs = ['0px', '160px', '40px', '200px', '80px', '120px'];
return {
menStyle: g === 'men' ? on : off, womenStyle: g === 'women' ? on : off,
menPressed: g === 'men' ? 'true' : 'false', womenPressed: g === 'women' ? 'true' : 'false',
pickMen: () => this.setState({ g: 'men' }), pickWomen: () => this.setState({ g: 'women' }),
looks: L[g].map((l, i) => ({ n: String(i + 1).padStart(2, '0'), name: l[0], when: l[1], pieces: l[2].map((p) => ({ p })), off: offs[i], flip: i % 2 === 1, photo: 'Look ' + String(i + 1).padStart(2, '0') + ' photograph to come: ' + l[2].slice(0, 2).join(', ').toLowerCase() }))
}; })();'''
    s = head('Old money outfits for men and women', EXTRA) + f'''
<section class="bg-boulders" style="position: relative">
<div style="position: absolute; inset: 0; background: rgba(242,241,239,.8)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 0 80px">
<header style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); align-items: center; gap: 16px; padding: 40px 0; border-bottom: 1px solid #CFCECB">
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 6px 28px; font-size: 14px; letter-spacing: .06em"><a href="#" style="text-decoration: none">Men</a><a href="#" style="text-decoration: none">Women</a><a href="Brands.dc.html" style="text-decoration: none">Brands</a><a href="Journal.dc.html" style="text-decoration: none">Guides</a></nav>
<a href="Main.dc.html" style="justify-self: center; {DISP}; font-size: 34px; line-height: 40px; text-decoration: none; white-space: nowrap">Old Money <i>Style</i></a>
<a href="Main.dc.html#letter" style="justify-self: end; color: #384A51; font-style: italic; font-size: 15px; text-decoration: none; border-bottom: 1px solid #384A51; padding-bottom: 2px">The Sunday letter</a>
</header>
<h1 style="margin: 0; padding: 176px 0 0; {DISP}; letter-spacing: -.02em; line-height: .86; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0 40px">
<span class="rv" style="--d: 0; font-size: clamp(80px, 13vw, 196px)">Old money</span>
<span class="rv" style="--d: 1; font-size: clamp(80px, 13vw, 196px); font-style: italic; color: #263344; margin-left: auto">outfits</span></h1>
<div style="display: flex; flex-wrap: wrap; gap: 32px 80px; justify-content: space-between; align-items: flex-end; padding: 80px 0 120px">
<p class="rv" style="--d: 2; flex: 1 1 360px; min-width: 0; margin: 0; max-width: 460px; font-size: 19px; line-height: 32px; color: #2A2C2E">Six occasions, dressed twice. Every look is built from the same short list of pieces, so nothing here needs a whole new wardrobe.</p>
<div class="rv" role="group" aria-label="Show looks for" style="--d: 3; display: flex">
<button type="button" onClick="{{{{pickMen}}}}" aria-pressed="{{{{menPressed}}}}" style="{{{{menStyle}}}}">For men</button>
<button type="button" onClick="{{{{pickWomen}}}}" aria-pressed="{{{{womenPressed}}}}" style="{{{{womenStyle}}}}">For women</button>
</div>
</div>
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0">
<p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61">We earn a commission if you buy through our links. It never changes what we recommend.</p>
<sc-for list="{{{{looks}}}}" as="l" hint-placeholder-count="6">
<article class="rv" style="--d: 0; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start; margin-top: 200px; flex-direction: row">
<sc-if value="{{{{l.flip}}}}" hint-placeholder-val="{{{{false}}}}"><div style="flex: 5 1 340px; min-width: 0; order: 2"><div style="height: 720px; background: #E4E3E0; border: 1px solid #CFCECB; display: flex; align-items: flex-end; padding: 24px; box-sizing: border-box"><span style="font-size: 14px; line-height: 20px; font-style: italic; color: #5D5F61">{{{{l.photo}}}}</span></div></div></sc-if>
<sc-if value="{{{{l.flip}}}}" hint-placeholder-val="{{{{false}}}}"><span></span></sc-if>
<div style="flex: 5 1 340px; min-width: 0; padding-top: {{{{l.off}}}}">
<p aria-hidden="true" style="margin: 0; {DISP}; font-style: italic; font-size: 120px; line-height: 96px; color: #A9BCC0">{{{{l.n}}}}</p>
<h2 style="margin: 24px 0 0; {DISP}; font-size: clamp(40px, 4.4vw, 60px); line-height: 1.04">{{{{l.name}}}}</h2>
<p style="margin: 12px 0 0; font-style: italic; color: #5D5F61">{{{{l.when}}}}</p>
<ul style="list-style: none; margin: 40px 0 0; padding: 0; border-bottom: 1px solid #CFCECB">
<sc-for list="{{{{l.pieces}}}}" as="x" hint-placeholder-count="4"><li style="display: flex; justify-content: space-between; gap: 16px; border-top: 1px solid #CFCECB; padding: 14px 0; font-size: 16px"><span>{{{{x.p}}}}</span><a href="#" style="font-size: 14px; font-style: italic; text-underline-offset: 4px">Shop</a></li></sc-for>
</ul>
</div>
<sc-if value="{{{{l.flip}}}}" hint-placeholder-val="{{{{false}}}}"><span></span></sc-if>
</article>
</sc-for>
</section>
{LETTER}
''' + simple_tail(h, js, ", g: 'men'")
    # simpler: put the photo frame inside the loop for both, use order to flip
    s = s.replace('''<sc-if value="{{l.flip}}" hint-placeholder-val="{{false}}"><div style="flex: 5 1 340px; min-width: 0; order: 2"><div''', '''<div style="flex: 6 1 400px; min-width: 0; order: {{l.order}}"><div''')
    s = s.replace('''</span></div></div></sc-if>
<sc-if value="{{l.flip}}" hint-placeholder-val="{{false}}"><span></span></sc-if>''', '''</span></div></div>''')
    s = s.replace('''</div>
<sc-if value="{{l.flip}}" hint-placeholder-val="{{false}}"><span></span></sc-if>
</article>''', '''</div>
</article>''')
    s = s.replace("flip: i % 2 === 1,", "flip: i % 2 === 1, order: i % 2 === 1 ? 2 : 0,")
    open(f'{OUT}/Outfits.dc.html', 'w').write(s)

# =====================================================================
# 3. Typographic index: old money names
# =====================================================================
names = {'title': 'Old money names', 'url': '/names', 'keyword': 'old money last names',
 'intro': ['Old families name children the way they furnish houses: with things that were already there. A grandmother’s first name, a mother’s maiden name, a surname turned into a first name. Fashion has very little to do with it.', 'These are names with that inherited quality. None of them is new, all of them age well, and most of them come with a nickname that only the family uses.'],
 'tabs': {'girls': ['Eleanor', 'Caroline', 'Charlotte', 'Margaret', 'Catherine', 'Elizabeth', 'Josephine', 'Beatrice', 'Harriet', 'Philippa', 'Victoria', 'Cordelia', 'Georgina', 'Louisa', 'Theodora', 'Adelaide', 'Imogen', 'Florence', 'Clementine', 'Henrietta', 'Constance', 'Winifred'],
  'boys': ['Charles', 'William', 'Edward', 'Henry', 'Thomas', 'George', 'Frederick', 'Theodore', 'Alexander', 'Hugh', 'Arthur', 'Nicholas', 'Augustus', 'Benedict', 'Lawrence', 'Harrison', 'Sebastian', 'Archibald', 'Winston', 'Hamilton', 'Rupert', 'Julian'],
  'last': ['Whitmore', 'Ashford', 'Pembroke', 'Sinclair', 'Winslow', 'Thornton', 'Carrington', 'Montgomery', 'Prescott', 'Ellsworth', 'Bradford', 'Ainsley', 'Harrington', 'Fairfax', 'Sterling', 'Wentworth', 'Lancaster', 'Kingsley', 'Radcliffe', 'Hollingsworth', 'Beaumont', 'Davenport']},
 'gilded': ['Astor', 'Vanderbilt', 'Rockefeller', 'Roosevelt', 'Cabot', 'Lowell', 'Du Pont', 'Whitney', 'Morgan'],
 'nicknames': [['Kip', 'often for Christopher'], ['Trip', 'for a third of the same name'], ['Kit', 'for Christopher or Katherine'], ['Bunny', 'a childhood name that stuck'], ['Biddy', 'for Bridget'], ['Teddy', 'for Edward or Theodore']],
 'how': [['Look backwards', 'Start with grandparents and great-grandparents. A family name carries more weight than a beautiful one.'], ['Surnames as first names', 'A mother’s maiden name as a first or middle name is a classic way to keep a family line.'], ['Say it in full', 'Old money names are long and formal on paper and short at home. Choose one that works both ways.'], ['Avoid the invented', 'If the spelling needs explaining, it is probably not the one.']]}
save('old-money-names', names)

def page_names(h):
    T = names['tabs']
    js = 'const vals = (() => { const T = ' + json.dumps(T) + ''';
const t = this.state.t;
const on = 'height: 48px; padding: 0 26px; border-radius: 999px; border: 1px solid #263344; background: #263344; color: #F2F1EF; font: inherit; font-size: 16px; font-style: italic; cursor: pointer';
const off = 'height: 48px; padding: 0 26px; border-radius: 999px; border: 1px solid #0D0E0F; background: transparent; color: #0D0E0F; font: inherit; font-size: 16px; cursor: pointer';
const tabs = [['last', 'Last names'], ['girls', 'Girls'], ['boys', 'Boys']].map(([k, label]) => ({ label, style: t === k ? on : off, pressed: t === k ? 'true' : 'false', pick: () => this.setState({ t: k }) }));
return { tabs, list: T[t].map((n, i) => ({ n, sep: i < T[t].length - 1, style: i % 3 === 1 ? 'font-style: italic; color: #384A51' : '' })), count: T[t].length };
})();'''
    gild = ' · '.join(names['gilded'])
    nick = ''.join(f'<li style="display: flex; justify-content: space-between; gap: 16px; padding: 14px 0; border-top: 1px solid rgba(242,241,239,.2)"><span style="{DISP}; font-size: 28px">{a}</span><span style="font-size: 15px; font-style: italic; color: #A9BCC0">{b}</span></li>' for a, b in names['nicknames'])
    how = ''.join(f'<li class="rv" style="--d: {i}; flex: 1 1 240px; min-width: 0; border-top: 1px solid #0D0E0F; padding-top: 24px"><h3 style="margin: 0; {DISP}; font-size: 26px; line-height: 32px">{a}</h3><p style="margin: 12px 0 0; font-size: 16px; line-height: 27px; color: #2A2C2E">{b}</p></li>' for i, (a, b) in enumerate(names['how']))
    s = head('Old money names: last names, girls and boys', EXTRA) + dark_hero('bg-mist', 'rgba(13,14,15,.72)', '', f'''
<div style="display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-end; padding: 200px 0 140px">
<h1 style="flex: 6 1 520px; min-width: 0; margin: 0; {DISP}; letter-spacing: -.02em; line-height: .9">
<span class="rv" style="--d: 0; display: block; font-size: clamp(72px, 10vw, 148px)">Old money</span>
<span class="rv" style="--d: 1; display: block; font-size: clamp(72px, 10vw, 148px); font-style: italic; color: #A9BCC0; padding-left: 18%">names</span></h1>
<div class="rv" style="--d: 2; flex: 4 1 320px; min-width: 0">{''.join(P(p, '#C4CEDA') for p in names['intro'])}</div>
</div>''') + f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 160px 80px 0">
<div style="display: flex; flex-wrap: wrap; gap: 16px; justify-content: space-between; align-items: center; border-bottom: 1px solid #0D0E0F; padding-bottom: 32px">
<div role="group" aria-label="Show names" style="display: flex; flex-wrap: wrap; gap: 10px">
<sc-for list="{{{{tabs}}}}" as="t" hint-placeholder-count="3"><button type="button" onClick="{{{{t.pick}}}}" aria-pressed="{{{{t.pressed}}}}" style="{{{{t.style}}}}">{{{{t.label}}}}</button></sc-for>
</div>
<p style="margin: 0; font-style: italic; color: #5D5F61">{{{{count}}}} names</p>
</div>
<p class="rv" style="--d: 0; margin: 96px 0 0; {DISP}; font-size: clamp(44px, 5.6vw, 80px); line-height: 1.16; letter-spacing: -.01em; text-wrap: balance">
<sc-for list="{{{{list}}}}" as="x" hint-placeholder-count="22"><span style="{{{{x.style}}}}">{{{{x.n}}}}</span><sc-if value="{{{{x.sep}}}}" hint-placeholder-val="{{{{true}}}}"><span aria-hidden="true" style="color: #CFCECB"> · </span></sc-if></sc-for>
</p>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(48px, 6vw, 88px); line-height: .96">How to <i style="color: #384A51">choose one</i></h2>
<ol style="list-style: none; margin: 80px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 48px">{how}</ol>
</section>
<section class="bg-sea" style="position: relative; margin-top: 240px; color: #F2F1EF">
<div style="position: absolute; inset: 0; background: rgba(38,51,68,.84)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 200px 80px; display: flex; flex-wrap: wrap; gap: 80px 120px; align-items: flex-start">
<div class="rv" style="--d: 0; flex: 5 1 400px; min-width: 0">
<h2 style="margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">The Gilded Age <i style="color: #8DAAAD">surnames</i></h2>
<p style="margin: 28px 0 0; color: #C4CEDA; max-width: 520px">The families who defined American old money in the late nineteenth century, from Fifth Avenue to Newport. Their names are now shorthand for the whole idea.</p>
<p style="margin: 40px 0 0; {DISP}; font-size: clamp(30px, 3vw, 42px); line-height: 1.4; color: #F2F1EF">{gild}</p>
</div>
<div class="rv" style="--d: 1; flex: 4 1 320px; min-width: 0">
<h2 style="margin: 0; {DISP}; font-size: 40px; line-height: 46px">Nicknames, <i style="color: #8DAAAD">used at home</i></h2>
<ul style="list-style: none; margin: 32px 0 0; padding: 0; border-bottom: 1px solid rgba(242,241,239,.2)">{nick}</ul>
</div>
</div>
</section>
{LETTER}
''' + simple_tail(h, js, ", t: 'last'")
    open(f'{OUT}/Names.dc.html', 'w').write(s)

# =====================================================================
# 4. Magazine article: hairstyles (his and hers in parallel columns)
# =====================================================================
hair = {'title': 'Old money hairstyles', 'url': '/journal/old-money-hairstyles', 'keyword': 'old money hairstyles',
 'intro': 'Old money hair looks as though it was cut three weeks ago by someone who has cut it for twenty years. It is neat without being styled, natural in colour, and never the first thing anyone notices. Here is what that means in practice, for him and for her, and exactly what to ask for.',
 'men': [['The side part', 'Short at the back and sides, longer on top, combed to one side with a clear but soft parting. The default for a century, and still the safest choice.', 'Scissor cut throughout, a natural side part, no skin fade, a little texture on top.'],
  ['The Ivy League', 'A longer crew cut with enough length at the front to push across. Clean and athletic, the haircut of every rowing team photograph.', 'Short sides with scissors or a number four, an inch or more at the front, tapered toward the crown.'],
  ['The swept back', 'Longer on top and combed back with a little cream, ends resting at the collar. For thick hair and a confident face.', 'Leave length on top and at the back, trim the sides over the ears, no visible lines.'],
  ['The summer flow', 'Grown out, salt-dried and pushed back with the fingers. The coast in August, not the office in March.', 'Trim the ends only, keep weight at the sides, ask for a soft natural neckline.']],
 'women': [['The low chignon', 'A loose knot at the nape, a few pieces left free. Works with a dress at dinner and a waxed jacket on a Sunday.', 'Keep length below the shoulders with long layers, so it twists without bulk.'],
  ['The soft blowout', 'Shoulder length or longer, smooth with gentle movement at the ends. Looks expensive because it looks effortless.', 'A blunt base with long internal layers, face-framing pieces from the cheekbone down.'],
  ['The velvet headband', 'Hair down and pushed back by a plain navy or black band. The most recognisable old money accessory there is.', 'One length or long layers, no heavy fringe, a natural parting.'],
  ['The neat bob', 'Chin to collarbone, blunt and glossy, tucked behind one ear. Sharp, practical and quietly modern.', 'A blunt bob at the jaw or just below, minimal layering, a soft side part.']],
 'rules': ['Your natural colour, or something one shade away from it.', 'A cut every five to six weeks, before it needs one.', 'No visible product. Cream, not gel. Matte, not wet.', 'Tidy, not perfect. A strand out of place is part of it.']}
save('old-money-hairstyles', hair)

def page_hair(h):
    def col(items, who, d0):
        out = ''
        for i, (t, d, ask) in enumerate(items):
            out += f'''<div class="rv" style="--d: {d0 + i}; border-top: 1px solid #0D0E0F; padding: 32px 0 56px">
<p style="margin: 0; {DISP}; font-size: 20px; color: #5C6F7F">{who} · 0{i+1}</p>
<h3 style="margin: 12px 0 0; {DISP}; font-size: 38px; line-height: 44px">{t}</h3>
<p style="margin: 16px 0 0; color: #2A2C2E">{d}</p>
<p style="margin: 24px 0 0; padding: 20px 24px; background: #FAFAF9; border-left: 0; border-top: 1px solid #CFCECB; font-size: 15px; line-height: 25px"><i style="color: #384A51">Ask for</i> {ask}</p>
</div>'''
        return out
    rules = ''.join(f'<li style="padding: 22px 0; border-top: 1px solid rgba(242,241,239,.2); {DISP}; font-size: clamp(24px, 2.6vw, 34px); line-height: 1.25">{r}</li>' for r in hair['rules'])
    first, rest = hair['intro'][0], hair['intro'][1:]
    s = head('Old money hairstyles for men and women', EXTRA) + f'''
<section style="background: #0D0E0F; color: #F2F1EF">
<div style="max-width: 1360px; margin: 0 auto; padding: 0 80px">
{header('Guides')}
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 0 80px; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<div style="flex: 6 1 520px; min-width: 0; padding-top: 176px">
<p class="rv" style="--d: 0; margin: 0; font-size: 15px; font-style: italic; color: #5D5F61"><a href="Journal.dc.html" style="color: #5D5F61">The journal</a> / Grooming · 6 minute read</p>
<h1 style="margin: 40px 0 0; {DISP}; letter-spacing: -.02em; line-height: .9">
<span class="rv" style="--d: 1; display: block; font-size: clamp(64px, 9vw, 132px)">Old money</span>
<span class="rv" style="--d: 2; display: block; font-size: clamp(64px, 9vw, 132px); font-style: italic; color: #384A51; padding-left: 12%">hairstyles</span></h1>
<p class="rv" style="--d: 3; margin: 72px 0 0; max-width: 560px; font-size: 21px; line-height: 36px; color: #2A2C2E"><span style="float: left; {DISP}; font-size: 112px; line-height: 88px; padding: 6px 14px 0 0; color: #263344">{first}</span>{rest}</p>
</div>
<div class="rv" style="--d: 2; flex: 4 1 340px; min-width: 0; margin-top: 120px">{glass('eye', 'Close-up of a green-blue eye in warm light', 'Taylor Smith', 760, 11, 16, 400)}</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
<div style="display: flex; flex-wrap: wrap; gap: 0 96px; align-items: flex-start">
<div style="flex: 1 1 420px; min-width: 0">
<h2 class="rv" style="--d: 0; margin: 0 0 56px; {DISP}; font-size: clamp(56px, 7vw, 104px); line-height: .9">For <i style="color: #384A51">him</i></h2>
{col(hair['men'], 'His', 1)}
</div>
<div style="flex: 1 1 420px; min-width: 0; padding-top: 240px">
<h2 class="rv" style="--d: 0; margin: 0 0 56px; {DISP}; font-size: clamp(56px, 7vw, 104px); line-height: .9">For <i style="color: #384A51">her</i></h2>
{col(hair['women'], 'Hers', 1)}
</div>
</div>
</section>
<section class="bg-path" style="position: relative; margin-top: 200px; color: #F2F1EF">
<div style="position: absolute; inset: 0; background: rgba(13,14,15,.78)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 200px 80px; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<h2 class="rv" style="--d: 0; flex: 4 1 300px; min-width: 0; margin: 0; {DISP}; font-size: clamp(48px, 6vw, 88px); line-height: .96">Four rules for <i style="color: #8DAAAD">either</i></h2>
<ol class="rv" style="--d: 1; flex: 6 1 480px; min-width: 0; list-style: none; margin: 0; padding: 0; border-bottom: 1px solid rgba(242,241,239,.2)">{rules}</ol>
</div>
</section>
{LETTER}
''' + simple_tail(h)
    open(f'{OUT}/Hair.dc.html', 'w').write(s)

# =====================================================================
# 5. Buying guide: watches (comparison table)
# =====================================================================
watches = {'title': 'Old money watches', 'url': '/accessories/watches', 'keyword': 'old money watches',
 'intro': 'An old money watch is small, thin and plain. It tells the time, sits under a shirt cuff, and looks better after thirty years than it did in the shop. Here is what to look for, and seven watches worth owning at every budget.',
 'rules': [['Small', 'Between 34 and 38 millimetres. If it reaches the edge of your wrist, it is too big.'], ['Thin', 'It should slide under a shirt cuff without catching.'], ['Plain', 'A white, cream or silver dial, simple hands, no extra complications.'], ['Lasting', 'Mechanical if you can, so it can be serviced and passed on.']],
 'list': [['Timex', 'Marlin hand-wound', 'First buy', 'Mechanical, hand-wound', 'Round, small', 'A faithful reissue of a 1960s dress watch, at a price that leaves room for a good strap.'],
  ['Seiko', 'Presage Cocktail Time', 'First buy', 'Automatic', 'Round', 'Beautiful dials and a proper movement for the money. Choose the quieter colours.'],
  ['Hamilton', 'Intra-Matic', 'Step up', 'Automatic', 'Round, thin', 'Clean mid-century design from an American name with Swiss making.'],
  ['Longines', 'Master Collection', 'Step up', 'Automatic', 'Round', 'Classic proportions and a long heritage, without the investment price.'],
  ['Cartier', 'Tank Must', 'Investment', 'Quartz', 'Rectangular', 'The most recognised dress watch shape in the world, on a leather strap.'],
  ['Jaeger-LeCoultre', 'Reverso Classic', 'Investment', 'Mechanical, hand-wound', 'Rectangular, reversible', 'Designed in 1931 for polo players. Flip the case to protect the glass.'],
  ['Rolex', 'Oyster Perpetual', 'Investment', 'Automatic', 'Round', 'The plainest Rolex. Everyday, waterproof, and built to be inherited.']],
 'straps': [['Leather', 'Brown or black calf, or a darker alligator for evenings. The classic choice for a dress watch.'], ['Grosgrain or canvas', 'Striped or navy fabric straps for summer and the weekend.'], ['A simple bracelet', 'A plain steel bracelet on a sports watch. Avoid anything heavy or flashy.']],
 'vintage': 'Many of the best old money watches were never bought at all. They were inherited. If you buy vintage, buy from a dealer who services what they sell, ask for the service history, and expect to pay for a full service in the first year. A watch with honest wear on the case is part of the point.'}
save('old-money-watches', watches)

def page_watches(h):
    rules = ''.join(f'<li class="rv" style="--d: {i}; flex: 1 1 220px; min-width: 0; padding: 32px 0 0; border-top: 1px solid #0D0E0F"><p style="margin: 0; {DISP}; font-style: italic; font-size: 56px; line-height: 56px; color: #263344">{a}</p><p style="margin: 18px 0 0; font-size: 16px; line-height: 27px; color: #2A2C2E">{b}</p></li>' for i, (a, b) in enumerate(watches['rules']))
    rows = ''
    for i, (brand, model, band, mv, case, why) in enumerate(watches['list']):
        rows += f'''<tr class="rv" style="--d: {i}">
<td style="padding: 28px 24px 28px 0; border-top: 1px solid #CFCECB; vertical-align: top"><span style="display: block; font-size: 14px; font-style: italic; color: #5D5F61">{brand}</span><span style="display: block; {DISP}; font-size: 28px; line-height: 34px; margin-top: 4px">{model}</span></td>
<td style="padding: 28px 24px 28px 0; border-top: 1px solid #CFCECB; vertical-align: top; font-style: italic; color: #384A51">{band}</td>
<td style="padding: 28px 24px 28px 0; border-top: 1px solid #CFCECB; vertical-align: top">{mv}</td>
<td style="padding: 28px 24px 28px 0; border-top: 1px solid #CFCECB; vertical-align: top">{case}</td>
<td style="padding: 28px 24px 28px 0; border-top: 1px solid #CFCECB; vertical-align: top; color: #2A2C2E; max-width: 360px">{why}</td>
<td style="padding: 28px 0; border-top: 1px solid #CFCECB; vertical-align: top; text-align: right; white-space: nowrap"><span style="display: block">[PRICE]</span><a href="#" style="font-size: 14px; font-style: italic; text-underline-offset: 4px">View at [RETAILER]</a></td>
</tr>'''
    th = ''.join(f'<th scope="col" style="text-align: {"right" if c == "Price" else "left"}; font-weight: 400; font-style: italic; color: #5D5F61; padding: 0 24px 16px 0">{c}</th>' for c in ['Watch', 'Budget', 'Movement', 'Case', 'Why we chose it', 'Price'])
    straps = ''.join(f'<div class="rv" style="--d: {i}; flex: 1 1 260px; min-width: 0; margin-top: {[0, 96, 48][i]}px; border-top: 1px solid rgba(242,241,239,.24); padding-top: 24px"><h3 style="margin: 0; {DISP}; font-size: 32px; line-height: 38px">{a}</h3><p style="margin: 14px 0 0; font-size: 16px; line-height: 27px; color: #C9C9C6">{b}</p></div>' for i, (a, b) in enumerate(watches['straps']))
    s = head('Old money watches: a buying guide', EXTRA) + dark_hero('bg-gull', 'rgba(13,14,15,.7)', '', f'''
<div style="padding: 200px 0 160px; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-end">
<h1 style="flex: 6 1 520px; min-width: 0; margin: 0; {DISP}; letter-spacing: -.02em; line-height: .9">
<span class="rv" style="--d: 0; display: block; font-size: clamp(72px, 10vw, 148px)">Old money</span>
<span class="rv" style="--d: 1; display: block; font-size: clamp(72px, 10vw, 148px); font-style: italic; color: #A9BCC0; padding-left: 20%">watches</span></h1>
<div class="rv" style="--d: 2; flex: 4 1 320px; min-width: 0"><p style="margin: 0; color: #C4CEDA">{watches['intro']}</p>
<p style="margin: 24px 0 0; font-size: 14px; line-height: 22px; font-style: italic; color: #9FA1A3">Updated 28 November 2026. We earn a commission if you buy through our links. It never changes what we recommend.</p></div>
</div>''') + f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0">
<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">What makes a watch <i style="color: #384A51">old money</i></h2>
<ol style="list-style: none; margin: 80px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 48px">{rules}</ol>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 24px">
<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(56px, 7vw, 104px); line-height: .92">The <i style="color: #384A51">shortlist</i></h2>
<p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61">Seven watches, three budgets. Prices checked [DATE].</p>
</div>
<div style="overflow-x: auto; margin-top: 72px"><table style="width: 100%; min-width: 980px; border-collapse: collapse; font-size: 16px; line-height: 26px"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>
</section>
<section class="bg-mist" style="position: relative; margin-top: 240px; color: #F2F1EF">
<div style="position: absolute; inset: 0; background: rgba(13,14,15,.82)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 200px 80px">
<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(48px, 6vw, 88px); line-height: .96">Strap or <i style="color: #8DAAAD">bracelet</i></h2>
<div style="display: flex; flex-wrap: wrap; gap: 0 56px; margin-top: 72px; align-items: flex-start">{straps}</div>
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<h2 class="rv" style="--d: 0; flex: 4 1 300px; min-width: 0; margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">Inherited, <i style="color: #384A51">or vintage</i></h2>
<p class="rv" style="--d: 1; flex: 6 1 480px; min-width: 0; max-width: 640px; margin: 0; padding-top: 12px; color: #2A2C2E">{watches['vintage']}</p>
</section>
{LETTER}
''' + simple_tail(h)
    open(f'{OUT}/Watches.dc.html', 'w').write(s)

# =====================================================================
# 6. Blog index: the journal (filterable, asymmetric)
# =====================================================================
journal = [
 {'t': 'The old money aesthetic, explained', 'topic': 'Style', 'min': 14, 'dek': 'What it is, where it came from, and how to wear it without looking like a costume.', 'href': 'Aesthetic.dc.html', 'img': 'canal'},
 {'t': 'Old money style for men: the twelve pieces that matter', 'topic': 'Menswear', 'min': 8, 'dek': 'A short list, bought well and worn often.', 'href': 'Guide.dc.html', 'img': 'mist'},
 {'t': 'Old money hairstyles for men and women', 'topic': 'Grooming', 'min': 6, 'dek': 'Neat, natural and never fussy, with exactly what to ask for.', 'href': 'Hair.dc.html', 'img': 'eye'},
 {'t': 'Old money outfits: six occasions, dressed twice', 'topic': 'Style', 'min': 7, 'dek': 'Town, country, coast and club, for men and women.', 'href': 'Outfits.dc.html', 'img': 'boulders'},
 {'t': 'Old money watches: small, thin and plain', 'topic': 'Accessories', 'min': 9, 'dek': 'What to look for, and seven watches at every budget.', 'href': 'Watches.dc.html', 'img': 'gull'},
 {'t': 'Old money names, from Astor to Winifred', 'topic': 'Living', 'min': 5, 'dek': 'Last names, girls and boys, and the nicknames used at home.', 'href': 'Names.dc.html', 'img': 'gdansk'},
 {'t': 'Old money summer outfits, on northern shores', 'topic': 'Style', 'min': 6, 'dek': 'Linen, navy and white, made for cold water and long evenings.', 'href': 'Summer.dc.html', 'img': 'path'},
 {'t': 'The old money house, room by room', 'topic': 'Living', 'min': 11, 'dek': 'Worn rugs, real books and nothing bought all at once.', 'href': '#', 'img': 'dunes'}]
json.dump(journal, open('/home/claude/oms-app/content/journal.json', 'w'), indent=1)

def page_journal(h):
    feat = journal[0]
    js = 'const vals = (() => { const J = ' + json.dumps([{**a, 'img': f'/_blob/{X[a["img"]]}'} for a in journal[1:]]) + ''';
const f = this.state.f;
const topics = ['All', 'Style', 'Menswear', 'Grooming', 'Accessories', 'Living'];
const on = 'height: 44px; padding: 0 22px; border-radius: 999px; border: 1px solid #263344; background: #263344; color: #F2F1EF; font: inherit; font-size: 15px; font-style: italic; cursor: pointer';
const off = 'height: 44px; padding: 0 22px; border-radius: 999px; border: 1px solid #0D0E0F; background: transparent; color: #0D0E0F; font: inherit; font-size: 15px; cursor: pointer';
const shown = J.filter((a) => f === 'All' || a.topic === f);
const shapes = [['flex: 7 1 520px', '560px', '0px'], ['flex: 4 1 320px', '400px', '200px'], ['flex: 4 1 320px', '420px', '0px'], ['flex: 7 1 520px', '520px', '120px']];
return {
chips: topics.map((t) => ({ t, style: f === t ? on : off, pressed: f === t ? 'true' : 'false', pick: () => this.setState({ f: t }) })),
items: shown.map((a, i) => { const s = shapes[i % 4]; return Object.assign({}, a, { box: s[0] + '; min-width: 0; margin-top: ' + s[2], h: s[1], meta: a.topic + ' · ' + a.min + ' minute read' }); }),
empty: shown.length === 0
}; })();'''
    s = head('The journal, Old Money Style', EXTRA) + f'''
<section style="background: #0D0E0F; color: #F2F1EF">
<div style="max-width: 1360px; margin: 0 auto; padding: 0 80px">
{header('Guides')}
<div style="display: flex; flex-wrap: wrap; gap: 32px 96px; justify-content: space-between; align-items: flex-end; padding: 176px 0 120px">
<h1 style="margin: 0; {DISP}; letter-spacing: -.02em; line-height: .86">
<span class="rv" style="--d: 0; display: block; font-size: clamp(80px, 13vw, 196px)">The</span>
<span class="rv" style="--d: 1; display: block; font-size: clamp(80px, 13vw, 196px); font-style: italic; color: #A9BCC0; padding-left: 1em">journal</span></h1>
<p class="rv" style="--d: 2; margin: 0; max-width: 380px; color: #C9C9C6">Guides, history and the occasional opinion on dressing quietly. New pieces most Sundays.</p>
</div>
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0">
<a href="{feat['href']}" class="rv" style="--d: 0; display: flex; flex-wrap: wrap; gap: 48px 80px; align-items: flex-end; text-decoration: none">
<div style="flex: 7 1 560px; min-width: 0">{glass('canal', 'A river at dusk below a copper-green spire', 'Lera Ginzburg', 640, 9, 16, 200)}</div>
<div style="flex: 4 1 320px; min-width: 0; padding-bottom: 24px">
<p style="margin: 0; font-size: 15px; font-style: italic; color: #5D5F61">{feat['topic']} · {feat['min']} minute read</p>
<h2 style="margin: 16px 0 0; {DISP}; font-size: clamp(40px, 4.4vw, 64px); line-height: 1.02">{feat['t']}</h2>
<p style="margin: 20px 0 0; color: #2A2C2E">{feat['dek']}</p>
</div>
</a>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0">
<div style="display: flex; flex-wrap: wrap; gap: 10px; border-bottom: 1px solid #0D0E0F; padding-bottom: 32px" role="group" aria-label="Filter by topic">
<sc-for list="{{{{chips}}}}" as="c" hint-placeholder-count="6"><button type="button" onClick="{{{{c.pick}}}}" aria-pressed="{{{{c.pressed}}}}" style="{{{{c.style}}}}">{{{{c.t}}}}</button></sc-for>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 0 64px; align-items: flex-start">
<sc-for list="{{{{items}}}}" as="a" hint-placeholder-count="7">
<a href="{{{{a.href}}}}" class="rv" style="{{{{a.box}}}}; display: block; text-decoration: none; padding-top: 96px">
<div style="height: {{{{a.h}}}}; overflow: hidden; background: #E4E3E0"><img src="{{{{a.img}}}}" alt="" style="width: 100%; height: 100%; object-fit: cover; display: block"></div>
<p style="margin: 20px 0 0; font-size: 14px; font-style: italic; color: #5D5F61">{{{{a.meta}}}}</p>
<h3 style="margin: 10px 0 0; {DISP}; font-size: 34px; line-height: 40px">{{{{a.t}}}}</h3>
<p style="margin: 10px 0 0; font-size: 16px; line-height: 26px; color: #2A2C2E">{{{{a.dek}}}}</p>
</a>
</sc-for>
</div>
<sc-if value="{{{{empty}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin: 96px 0 0; font-style: italic; color: #5D5F61">Nothing in this topic yet.</p></sc-if>
</section>
{LETTER}
''' + simple_tail(h, js, ", f: 'All'")
    open(f'{OUT}/Journal.dc.html', 'w').write(s)

page_aesthetic(9800)
page_outfits(7900)
page_names(4800)
page_hair(5500)
page_watches(5600)
page_journal(6400)
print('content pages ok')
