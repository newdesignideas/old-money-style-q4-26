import re, json, markdown
ROOT='/home/claude/oms-app/content'
OUT='/home/claude/omcanvas/project'
FONTS=open('/home/claude/fonts/_fontface.css').read().rstrip()
B={'waves':'2ac4c2a61dbbc6a349b8001044740477','mist':'ee51bc49218bdd4095017064bf030ef2','dunes':'dc51420a6841e41aceb6bef1f1349076','gdansk':'dc2bb734ce9eed9c573331415ea01606','mk':'1da5d9136546d78b83a890d9ce2ef5f6','mb':'05c7fd37e46d6e3648f68eaf8c342c3f','sea':'0dc9656a6701dc847469e44ba4593a8d','canal':'08ef767fe0a26521ff8a870248c905e8','eye':'3489e9c35ea2427070918abff0f59299'}
DISP="font-family: 'Anglecia Display', Georgia, serif; font-weight: 400"
def fm(path):
    t=open(path).read(); m=re.match(r'---\n(.*?)\n---\n(.*)',t,re.S); meta={}
    for line in m.group(1).splitlines():
        k,v=line.split(':',1); meta[k.strip()]=v.strip()
    return meta,m.group(2)
def style_md(html, dark=False):
    ink='#F2F1EF' if dark else '#0D0E0F'; soft='#C9C9C6' if dark else '#2A2C2E'; line='#2C2F32' if dark else '#CFCECB'
    rep=[('<h2>',f'<h2 style="margin: 96px 0 0; {DISP}; font-size: 40px; line-height: 46px; color: {ink}">'),
         ('<h3>',f'<h3 style="margin: 40px 0 0; {DISP}; font-size: 26px; line-height: 32px">'),
         ('<p>',f'<p style="margin: 20px 0 0; color: {soft}">'),
         ('<ul>','<ul style="margin: 20px 0 0; padding-left: 20px; color: '+soft+'">'),
         ('<li>','<li style="margin: 10px 0 0">'),
         ('<strong>',f'<strong style="font-weight: 400; font-style: italic; color: {ink}">'),
         ('<table>',f'<div style="overflow-x: auto; margin-top: 32px"><table style="width: 100%; border-collapse: collapse; font-size: 15px; line-height: 24px">'),
         ('</table>','</table></div>'),
         ('<th>',f'<th style="text-align: left; font-weight: 400; font-style: italic; padding: 12px 16px 12px 0; border-bottom: 1px solid {ink}; color: {ink}">'),
         ('<td>',f'<td style="padding: 14px 16px 14px 0; border-bottom: 1px solid {line}; vertical-align: top; color: {soft}">'),
        ]
    for a,b in rep: html=html.replace(a,b)
    return html
def head(title, extra_css=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
{FONTS}
body{{margin:0;background:#F2F1EF}}
a{{color:#0D0E0F}}a:hover{{color:#384A51}}
a:focus-visible,button:focus-visible,input:focus-visible{{outline:1px solid currentColor;outline-offset:3px}}
.bg-waves{{background:#0D0E0F url('/_blob/{B['waves']}') center 60%/cover}}
.bg-mist{{background:#0D0E0F url('/_blob/{B['mist']}') center 70%/cover}}
.bg-dunes{{background:#E4E3E0 url('/_blob/{B['dunes']}') center 75%/cover}}
.bg-gdansk{{background:#0D0E0F url('/_blob/{B['gdansk']}') center 40%/cover}}
.bg-sea{{background:#263344 url('/_blob/{B['sea']}') center 45%/cover}}
@keyframes omsRise{{from{{opacity:0;transform:translateY(24px)}}}}
@keyframes omsReed{{from{{transform:translateX(0) scaleX(1)}}}}
.rv{{animation:omsRise 1.1s cubic-bezier(.22,1,.36,1) both;animation-delay:calc(var(--d,0)*90ms)}}
.oms-reed{{animation:omsReed 1.6s cubic-bezier(.22,1,.36,1) both;animation-delay:calc(var(--b,0ms) + var(--d,0)*40ms)}}
.sc .rv,.sc .oms-reed{{animation-timeline:view();animation-range:entry 0% cover 28%;animation-delay:0s}}
@media (prefers-reduced-motion:reduce){{.rv,.oms-reed{{animation:none}}}}
{extra_css}
</style>
</helmet>
<div class="{{{{rootClass}}}}" style="font-family: 'Anglecia Text', Georgia, serif; color: #0D0E0F; background: #F2F1EF; font-size: 17px; line-height: 32px; overflow-x: hidden">
'''
def header(current=''):
    def a(lbl):
        if lbl==current: return f'<a href="#" aria-current="page" style="color: #A9BCC0; font-style: italic; text-decoration: none">{lbl}</a>'
        return f'<a href="#" style="color: #F2F1EF; text-decoration: none">{lbl}</a>'
    return f'''<header style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); align-items: center; gap: 16px; padding: 40px 0; border-bottom: 1px solid rgba(242,241,239,.14)">
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 6px 28px; font-size: 14px; letter-spacing: .06em">{a('Men')}{a('Women')}{a('Brands')}{a('Guides')}</nav>
<a href="Main.dc.html" style="justify-self: center; {DISP}; font-size: 34px; line-height: 40px; letter-spacing: .01em; color: #F2F1EF; text-decoration: none; white-space: nowrap">Old Money <i>Style</i></a>
<a href="Main.dc.html#letter" style="justify-self: end; color: #A9BCC0; font-style: italic; font-size: 15px; letter-spacing: .02em; text-decoration: none; border-bottom: 1px solid rgba(169,188,192,.4); padding-bottom: 2px">The Sunday letter</a>
</header>'''
FOOT=f'''<footer style="background: #0D0E0F; color: #F2F1EF; margin-top: 240px; overflow: hidden">
<div style="max-width: 1360px; margin: 0 auto; padding: 140px 80px 0">
<div style="display: flex; flex-wrap: wrap; gap: 32px 64px; justify-content: space-between">
<p style="flex: 1 1 320px; margin: 0; max-width: 420px; font-size: 16px; line-height: 26px; color: #C9C9C6">An independent guide to heritage dressing. We earn a commission on some links. It never changes what we recommend.</p>
<nav aria-label="Footer" style="display: flex; flex-wrap: wrap; gap: 12px 40px; font-size: 16px">
<a href="About.dc.html" style="color: #F2F1EF">About</a><a href="About.dc.html#how" style="color: #F2F1EF">How we choose</a><a href="Terms.dc.html#how-we-make-money" style="color: #F2F1EF">Affiliate disclosure</a><a href="Privacy.dc.html" style="color: #F2F1EF">Privacy</a><a href="Terms.dc.html" style="color: #F2F1EF">Terms</a>
</nav>
</div>
<p aria-hidden="true" style="margin: 120px 0 0; {DISP}; font-size: clamp(72px, 13vw, 190px); line-height: .78; letter-spacing: -.02em; white-space: nowrap">Old Money <i style="color: #8DAAAD">Style</i></p>
</div>
<p style="margin: 0; padding: 28px 80px 36px; text-align: center; font-size: 13px; letter-spacing: .04em; color: #9FA1A3; border-top: 1px solid #2C2F32">© 2026 Veebidisainer OÜ · oldmoney.style</p>
</footer>
</div>
</x-dc>'''
def tail(h, extra_js=''):
    return FOOT+f'''
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>
class Component extends DCLogic {{
constructor(p) {{ super(p); this.state = {{ scroll: false }}; }}
componentDidMount() {{
try {{
const el = document.scrollingElement || document.documentElement;
if (el.scrollHeight > window.innerHeight + 200 && window.CSS && CSS.supports('animation-timeline: view()')) this.setState({{ scroll: true }});
}} catch (e) {{}}
}}
renderVals() {{ return {{ rootClass: this.state.scroll ? 'sc' : '' }}; }}
}}
</script>
</body>
</html>
'''
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')

# ---------- Legal pages ----------
def legal(fname, out, title_html, h):
    meta,body=fm(f'{ROOT}/legal/{fname}')
    html=markdown.markdown(body, extensions=['tables'])
    heads=re.findall(r'<h2>(.*?)</h2>',html)
    for t in heads: html=html.replace(f'<h2>{t}</h2>',f'<h2 id="{slug(t)}">{t}</h2>',1)
    html=style_md(html).replace('<h2 id=','<h2 style="margin: 96px 0 0; '+DISP+'; font-size: 40px; line-height: 46px; scroll-margin-top: 40px" id=')
    html=re.sub(r'<h2 style="margin: 96px 0 0; [^"]*" id="([^"]+)"><h2 style="[^"]*">','<h2 id="\\1">',html)
    toc=''.join(f'<li style="border-top: 1px solid #CFCECB"><a href="#{slug(t)}" style="display: block; padding: 10px 0; font-size: 15px; line-height: 22px; text-decoration: none">{t}</a></li>' for t in heads)
    s=head(meta['title']+', Old Money Style')+f'''
<section class="bg-waves" style="position: relative; color: #F2F1EF">
<div style="position: absolute; inset: 0; background: rgba(13,14,15,.84)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 0 80px">
{header()}
<div style="padding: 160px 0 140px; display: flex; flex-wrap: wrap; gap: 32px 80px; align-items: flex-end; justify-content: space-between">
<h1 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(64px, 9vw, 132px); line-height: .92; letter-spacing: -.01em">{title_html}</h1>
<p class="rv" style="--d: 1; margin: 0; font-size: 15px; font-style: italic; color: #9FA1A3">Last updated {meta['updated']}</p>
</div>
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 0 80px; display: flex; flex-wrap: wrap; gap: 80px; align-items: flex-start">
<nav aria-label="On this page" class="rv" style="--d: 2; flex: 0 1 280px; min-width: 0; padding-top: 128px">
<ol style="list-style: none; margin: 0; padding: 0; border-bottom: 1px solid #CFCECB">{toc}</ol>
</nav>
<article style="flex: 1 1 560px; min-width: 0; max-width: 720px; padding-top: 32px">
{html}
</article>
</section>
'''+tail(h)
    open(f'{OUT}/{out}','w').write(s); return s
legal('privacy.md','Privacy.dc.html','Privacy <i style="color: #8DAAAD">policy</i>',6100)
legal('terms.md','Terms.dc.html','Terms <i style="color: #8DAAAD">of use</i>',5800)
print('legal ok')

# ---------- Guide ----------
def guide(h):
    meta,body=fm(f'{ROOT}/guides/old-money-style-men.md')
    parts=re.split(r'\n## ',('\n'+body).strip('\n'))
    intro=parts[0]; secs=[p for p in parts[1:]]
    def para(t): return ''.join(f'<p style="margin: 20px 0 0; color: #2A2C2E">{x.strip()}</p>' for x in t.strip().split('\n\n') if x.strip())
    first=secs[0].split('\n',1); last=secs[-1].split('\n',1)
    pieces=[s.split('\n',1) for s in secs[1:-1]]
    budgets={'07':[('First buy','G.H. Bass Weejuns Larson'),('Step up','Morjas classic penny loafer'),('Investment','Alden leisure handsewn in shell cordovan')]}
    items=''
    for i,(t,txt) in enumerate(pieces):
        num,name=t.split(' ',1)
        offset='0' if i%2==0 else '12%'
        bud=''
        if num in budgets:
            rows=''.join(f'<li style="display: flex; justify-content: space-between; gap: 16px; padding: 12px 0; border-top: 1px solid #CFCECB; font-size: 15px; line-height: 22px"><span style="font-style: italic; color: #5D5F61">{a}</span><a href="#" style="text-underline-offset: 4px">{b} · [PRICE]</a></li>' for a,b in budgets[num])
            bud=f'<ul style="list-style: none; margin: 28px 0 0; padding: 0; border-bottom: 1px solid #CFCECB">{rows}</ul>'
        items+=f'''<div class="rv" style="--d: 0; display: flex; gap: 48px; align-items: flex-start; margin-top: 128px; padding-left: {offset}">
<p aria-hidden="true" style="margin: 0; flex: 0 0 auto; {DISP}; font-size: 96px; line-height: 80px; color: #5C6F7F; width: 140px">{num}</p>
<div style="flex: 1 1 auto; min-width: 0; max-width: 620px">
<h2 id="piece-{num}" style="margin: 0; {DISP}; font-size: 40px; line-height: 46px">{name}</h2>
{para(txt)}{bud}
</div>
</div>'''
        if num=='06':
            items+=f'''<figure class="rv" style="--d: 0; margin: 160px -80px 0; position: relative">
<dc-import name="Glass" src="/_blob/{B['canal']}" alt="A river at dusk below a copper-green spire" label="Photograph: Lera Ginzburg, Unsplash" h="720px" from="{{{{9}}}}" to="{{{{16}}}}" delay="{{{{200}}}}" hint-size="100%,720px"></dc-import>
</figure>'''
    toc=''.join(f'<li style="border-top: 1px solid #CFCECB"><a href="#piece-{t.split(" ",1)[0]}" style="display: flex; gap: 14px; padding: 9px 0; font-size: 15px; line-height: 22px; text-decoration: none"><span style="{DISP}; color: #5C6F7F">{t.split(" ",1)[0]}</span>{t.split(" ",1)[1]}</a></li>' for t,_ in pieces)
    s=head(meta['title']+', Old Money Style')+f'''
<section class="bg-mist" style="position: relative; color: #F2F1EF">
<div style="position: absolute; inset: 0; background: rgba(13,14,15,.8)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 0 80px">
{header('Guides')}
<div style="display: flex; flex-wrap: wrap; gap: 64px; padding-top: 160px; align-items: flex-start">
<div style="flex: 7 1 560px; min-width: 0; padding-bottom: 200px">
<p class="rv" style="--d: 0; margin: 0 0 40px; font-size: 15px; font-style: italic; color: #9FA1A3"><a href="#" style="color: #9FA1A3">Guides</a> / <a href="#" style="color: #9FA1A3">Menswear</a></p>
<h1 style="margin: 0; {DISP}; letter-spacing: -.01em">
<span class="rv" style="--d: 1; display: block; font-size: clamp(56px, 7.6vw, 112px); line-height: .96">{meta['title']},</span>
<span class="rv" style="--d: 2; display: block; font-size: clamp(56px, 7.6vw, 112px); line-height: .96; font-style: italic; color: #8DAAAD; padding-left: 10%">{meta['subtitle']}</span>
</h1>
<p class="rv" style="--d: 3; margin: 56px 0 0 10%; max-width: 460px; font-size: 19px; line-height: 32px; color: #C9C9C6">{meta['dek']}</p>
<p class="rv" style="--d: 4; margin: 40px 0 0 10%; font-size: 14px; line-height: 22px; color: #9FA1A3; font-style: italic">Updated {meta['updated']} · 8 minute read<br>We earn a commission if you buy through our links. It never changes what we recommend.</p>
</div>
<div class="rv" style="--d: 3; flex: 4 1 340px; min-width: 0; margin-top: 40px; margin-bottom: -200px; position: relative">
<dc-import name="Glass" src="/_blob/{B['eye']}" alt="Close-up of a green-blue eye in warm light" label="Photograph: Taylor Smith, Unsplash" h="620px" from="{{{{10}}}}" to="{{{{16}}}}" delay="{{{{500}}}}" hint-size="100%,620px"></dc-import>
</div>
</div>
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 0 80px; display: flex; flex-wrap: wrap; gap: 80px; align-items: flex-start">
<nav aria-label="The twelve pieces" class="rv" style="--d: 1; flex: 0 1 260px; min-width: 0; padding-top: 320px">
<ol style="list-style: none; margin: 0; padding: 0; border-bottom: 1px solid #CFCECB">{toc}</ol>
</nav>
<article style="flex: 1 1 640px; min-width: 0; padding-top: 280px">
<div class="rv" style="--d: 0; max-width: 680px">
<h2 style="margin: 0; {DISP}; font-size: 46px; line-height: 52px">{first[0]}</h2>
{para(first[1])}
</div>
{items}
<div class="rv" style="--d: 0; margin-top: 160px; background: #263344; color: #F2F1EF; padding: 80px 72px">
<h2 style="margin: 0; {DISP}; font-size: 46px; line-height: 52px">{last[0].split(' ',1)[0]} {last[0].split(' ',1)[1].split(' ',1)[0]} <i style="color: #8DAAAD">{last[0].split(' ',2)[2]}</i></h2>
<p style="margin: 24px 0 0; color: #C4CEDA; max-width: 620px">{last[1].strip()}</p>
<a href="Main.dc.html#letter" style="display: inline-block; margin-top: 40px; background: #8DAAAD; color: #0D0E0F; padding: 18px 36px; text-decoration: none; font-size: 15px; letter-spacing: .04em">Get the capsule wardrobe checklist</a>
</div>
</article>
</section>
'''+tail(h)
    open(f'{OUT}/Guide.dc.html','w').write(s)
guide(8200)
print('guide ok')

# ---------- Brands ----------
def brands(h):
    data=json.load(open(f'{ROOT}/brands.json'))
    groups={}
    for b in data:
        groups.setdefault(b['name'][0].upper(),[]).append(b)
    letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    idx=''.join((f'<a href="#letter-{L}" style="{DISP}; font-size: 22px; text-decoration: none; color: #F2F1EF">{L}</a>' if L in groups else f'<span aria-hidden="true" style="{DISP}; font-size: 22px; color: #5C6F7F">{L}</span>') for L in letters)
    cats=['All','Tailoring','Shirts','Knitwear','Shoes','Outerwear','Accessories']
    chips=''.join(f'<a href="#" style="display: inline-flex; align-items: center; height: 44px; padding: 0 20px; border-radius: 999px; text-decoration: none; font-size: 15px; {"background: #263344; color: #F2F1EF; font-style: italic; border: 1px solid #263344" if c=="All" else "border: 1px solid #0D0E0F; color: #0D0E0F"}">{c}</a>' for c in cats)
    rows=''
    for i,(L,bs) in enumerate(sorted(groups.items())):
        items=''.join(f'''<li style="display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 4fr) minmax(0, 2fr); gap: 24px; align-items: baseline; padding: 22px 0; border-bottom: 1px solid #CFCECB">
<a href="#" style="{DISP}; font-size: 30px; line-height: 36px; text-decoration: none">{b["name"]}</a>
<span style="font-size: 15px; line-height: 22px; font-style: italic; color: #2A2C2E">{b["known"]}</span>
<span style="font-size: 14px; line-height: 22px; color: #5D5F61; text-align: right">{b["country"]}{", "+str(b["founded"]) if b["founded"] else ""}</span>
</li>''' for b in bs)
        rows+=f'''<div id="letter-{L}" class="rv" style="--d: 0; display: flex; flex-wrap: wrap; gap: 32px 80px; margin-top: {"0" if i==0 else "120px"}; align-items: flex-start">
<p aria-hidden="true" style="margin: 0; flex: 0 0 200px; {DISP}; font-style: italic; font-size: 160px; line-height: 128px; color: #A9BCC0">{L}</p>
<ul style="flex: 1 1 560px; min-width: 0; list-style: none; margin: 0; padding: 0; border-top: 1px solid #0D0E0F">{items}</ul>
</div>'''
    s=head('Old money brands, A to Z')+f'''
<section class="bg-sea" style="position: relative; color: #F2F1EF; overflow: hidden">
<div style="position: absolute; inset: 0; background: rgba(38,51,68,.62)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 0 80px">
{header('Brands')}
<h1 aria-label="Old money brands, A to Z" style="margin: 0; padding-top: 160px; {DISP}; letter-spacing: -.02em; line-height: .82">
<span class="rv" style="--d: 0; display: block; font-size: clamp(96px, 15vw, 220px); margin-left: -8px">Brands</span>
<span class="rv" style="--d: 1; display: block; font-size: clamp(72px, 11vw, 160px); font-style: italic; color: #8DAAAD; text-align: right">A to Z</span>
</h1>
<div style="display: flex; flex-wrap: wrap; gap: 40px 80px; justify-content: space-between; align-items: flex-end; padding: 96px 0 120px">
<p class="rv" style="--d: 2; flex: 1 1 360px; min-width: 0; margin: 0; max-width: 460px; font-size: 19px; line-height: 32px; color: #C4CEDA">The houses behind the look, what each does best, and which pieces to skip. {len(data)} makers so far, from Jermyn Street to New Haven.</p>
<nav aria-label="Jump to letter" class="rv" style="--d: 3; flex: 1 1 520px; min-width: 0; display: flex; flex-wrap: wrap; gap: 8px 18px; justify-content: flex-end">{idx}</nav>
</div>
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0">
<nav aria-label="Filter by category" style="display: flex; flex-wrap: wrap; gap: 10px; padding-bottom: 96px">{chips}</nav>
{rows}
</section>
'''+tail(h)
    open(f'{OUT}/Brands.dc.html','w').write(s)
brands(5700)
print('brands ok')

# ---------- About ----------
def about(h):
    meta,body=fm(f'{ROOT}/pages/how-we-choose.md')
    secs=[p.split('\n',1) for p in re.split(r'\n## ',('\n'+body)) if p.strip()]
    def md(t):
        html=markdown.markdown(t)
        return html.replace('<p>','<p style="margin: 20px 0 0; color: #2A2C2E">').replace('<strong>','<strong style="font-weight: 400; font-style: italic; color: #0D0E0F">')
    why,how,money,prices,who=secs
    # principles as an offset grid
    prin=[p for p in how[1].strip().split('\n\n')]
    cards=''
    for i,p in enumerate(prin):
        m=re.match(r'\*\*(.*?)\*\*\s*(.*)',p,re.S)
        cards+=f'''<div class="rv" style="--d: {i}; flex: 1 1 300px; min-width: 0; margin-top: {["0","160px","64px","224px","96px"][i]}; border-top: 1px solid #0D0E0F; padding-top: 28px">
<p aria-hidden="true" style="margin: 0; {DISP}; font-size: 20px; color: #5C6F7F">0{i+1}</p>
<h3 style="margin: 14px 0 0; {DISP}; font-size: 34px; line-height: 40px">{m.group(1).rstrip(".")}</h3>
<p style="margin: 16px 0 0; font-size: 16px; line-height: 28px; color: #2A2C2E">{m.group(2).strip()}</p>
</div>'''
    def split(title_html, inner, d=0, anchor=''):
        return f'''<section {anchor} style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<h2 class="rv" style="--d: 0; flex: 4 1 320px; min-width: 0; margin: 0; {DISP}; font-size: clamp(48px, 5vw, 72px); line-height: 1">{title_html}</h2>
<div class="rv" style="--d: 1; flex: 6 1 480px; min-width: 0; max-width: 640px; padding-top: 12px">{inner}</div>
</section>'''
    s=head('About Old Money Style')+f'''
<section class="bg-dunes" style="position: relative">
<div style="position: absolute; inset: 0; background: rgba(242,241,239,.82)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 0 80px">
<header style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); align-items: center; gap: 16px; padding: 40px 0; border-bottom: 1px solid #CFCECB">
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 6px 28px; font-size: 14px; letter-spacing: .06em"><a href="#" style="text-decoration: none">Men</a><a href="#" style="text-decoration: none">Women</a><a href="Brands.dc.html" style="text-decoration: none">Brands</a><a href="Guide.dc.html" style="text-decoration: none">Guides</a></nav>
<a href="Main.dc.html" style="justify-self: center; {DISP}; font-size: 34px; line-height: 40px; letter-spacing: .01em; text-decoration: none; white-space: nowrap">Old Money <i>Style</i></a>
<a href="Main.dc.html#letter" style="justify-self: end; color: #384A51; font-style: italic; font-size: 15px; text-decoration: none; border-bottom: 1px solid #384A51; padding-bottom: 2px">The Sunday letter</a>
</header>
<div style="display: flex; flex-wrap: wrap; gap: 64px; padding: 176px 0 0; align-items: flex-start">
<h1 style="flex: 7 1 560px; min-width: 0; margin: 0; padding-bottom: 200px; {DISP}; letter-spacing: -.01em; font-size: clamp(60px, 8.6vw, 124px); line-height: .96">
<span class="rv" style="--d: 0; display: block">Quiet clothes,</span>
<span class="rv" style="--d: 1; display: block; padding-left: 14%; font-style: italic; color: #263344">honestly</span>
<span class="rv" style="--d: 2; display: block; padding-left: 28%; font-style: italic; color: #263344">chosen.</span>
</h1>
<div class="rv" style="--d: 2; flex: 4 1 340px; min-width: 0; margin-bottom: -200px; position: relative">
<dc-import name="Glass" src="/_blob/{B['sea']}" alt="A rock in a dark sea seen through pine branches" label="Photograph: Kellen Riggin, Unsplash" h="640px" from="{{{{0}}}}" to="{{{{6}}}}" delay="{{{{400}}}}" hint-size="100%,640px"></dc-import>
</div>
</div>
</div>
</section>
{split('Why this <i style="color: #384A51">exists</i>', md(why[1]))}
<section id="how" style="max-width: 1360px; margin: 0 auto; padding: 280px 80px 0">
<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(64px, 9vw, 128px); line-height: .9; letter-spacing: -.01em; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0 32px"><span>How we</span><span style="font-style: italic; color: #384A51; margin-top: .9em">choose</span></h2>
<div style="display: flex; flex-wrap: wrap; gap: 0 56px; margin-top: 96px; align-items: flex-start">{cards}</div>
</section>
<section class="bg-gdansk" style="position: relative; margin-top: 280px; color: #F2F1EF">
<div style="position: absolute; inset: 0; background: rgba(13,14,15,.8)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 200px 80px; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<h2 class="rv" style="--d: 0; flex: 4 1 320px; min-width: 0; margin: 0; {DISP}; font-size: clamp(56px, 6vw, 88px); line-height: .96">How we make <i style="color: #8DAAAD">money</i></h2>
<div class="rv" style="--d: 1; flex: 6 1 480px; min-width: 0; max-width: 640px">{md(money[1]).replace('color: #2A2C2E','color: #C9C9C6')}</div>
</div>
</section>
{split('Prices and <i style="color: #384A51">corrections</i>', md(prices[1]))}
{split('Who is <i style="color: #384A51">behind it</i>', md(who[1]))}
'''+tail(h)
    open(f'{OUT}/About.dc.html','w').write(s)
about(5700)
print('about ok')
