"""Adds search and AI-answer sections (GEO) to the key pages. Run after the page generators."""
import json, re
DISP = "font-family: 'Anglecia Display', Georgia, serif; font-weight: 400"
OUT = '/home/claude/omcanvas/project'
GEO = json.load(open('/home/claude/oms-app/content/geo.json'))
UPDATED = '28 November 2026'

def wrap(inner, pad='200px 80px 0', mw=1360, extra=''):
    return f'<section data-geo="1" style="max-width: {mw}px; margin: 0 auto; padding: {pad}{extra}">{inner}</section>'

def byline(updated=UPDATED, dark=False, center=False):
    c = '#9FA1A3' if dark else '#5D5F61'; fg = '#F2F1EF' if dark else '#0D0E0F'
    j = 'center' if center else 'flex-start'
    return f'''<div class="rv" style="--d: 0; display: flex; flex-wrap: wrap; align-items: center; justify-content: {j}; gap: 12px 20px; font-size: 14px; line-height: 20px; color: {c}">
<span aria-hidden="true" style="width: 40px; height: 40px; border-radius: 999px; background: {'#2C2F32' if dark else '#E4E3E0'}; flex: 0 0 auto"></span>
<span>Written by <a href="About.dc.html" style="color: {fg}">[Editor name]</a> · Reviewed by <a href="About.dc.html" style="color: {fg}">[Second editor]</a><br><i>Updated {updated} · <a href="About.dc.html#how" style="color: {c}">How we choose</a></i></span>
</div>'''

def short_answer(q, a, bullets, link=None, dark=False):
    fg = '#F2F1EF' if dark else '#0D0E0F'; soft = '#C9C9C6' if dark else '#2A2C2E'; line = 'rgba(242,241,239,.24)' if dark else '#0D0E0F'
    acc = '#8DAAAD' if dark else '#384A51'
    lis = ''.join(f'<li style="display: flex; gap: 14px; padding: 12px 0; border-top: 1px solid {"rgba(242,241,239,.16)" if dark else "#CFCECB"}"><span aria-hidden="true" style="{DISP}; color: {acc}; min-width: 22px">{i+1:02d}</span><span>{b}</span></li>' for i, b in enumerate(bullets))
    lk = f'<a href="{link[1]}" style="display: inline-block; margin-top: 28px; color: {fg}; text-decoration: none; border-bottom: 1px solid {fg}; padding-bottom: 3px; font-size: 15px; letter-spacing: .04em">{link[0]}</a>' if link else ''
    return f'''<div class="rv" style="--d: 0; display: flex; flex-wrap: wrap; gap: 32px 96px; padding: 56px 0; border-top: 1px solid {line}; border-bottom: 1px solid {line}; color: {fg}">
<h2 style="flex: 4 1 300px; min-width: 0; margin: 0; {DISP}; font-size: clamp(36px, 4vw, 56px); line-height: 1.04">{q}</h2>
<div style="flex: 6 1 460px; min-width: 0">
<p style="margin: 0; font-size: 21px; line-height: 34px; color: {fg}">{a}</p>
<ul style="list-style: none; margin: 28px 0 0; padding: 0; font-size: 16px; line-height: 26px; color: {soft}; border-bottom: 1px solid {"rgba(242,241,239,.16)" if dark else "#CFCECB"}">{lis}</ul>
{lk}
</div>
</div>'''

def faq(items, heading='Questions,', italic='answered', intro='Short answers to what people ask most.', dark=False):
    fg = '#F2F1EF' if dark else '#0D0E0F'; soft = '#C9C9C6' if dark else '#2A2C2E'; line = 'rgba(242,241,239,.24)' if dark else '#CFCECB'
    acc = '#8DAAAD' if dark else '#384A51'
    qs = ''.join(f'''<details{" open" if i == 0 else ""} style="border-top: 1px solid {line}; padding: 26px 0">
<summary style="cursor: pointer; list-style: none; display: flex; justify-content: space-between; align-items: center; gap: 24px"><h3 style="margin: 0; {DISP}; font-size: 26px; line-height: 34px">{q}</h3><span aria-hidden="true" style="flex: 0 0 auto; font-size: 26px; line-height: 1; color: {acc}">+</span></summary>
<p style="margin: 16px 0 0; padding-right: 64px; color: {soft}">{a}</p>
</details>''' for i, (q, a) in enumerate(items))
    return f'''<div style="display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start; color: {fg}">
<div class="rv" style="--d: 0; flex: 4 1 300px; min-width: 0">
<h2 style="margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">{heading} <i style="color: {acc}">{italic}</i></h2>
<p style="margin: 24px 0 0; color: {soft}; max-width: 360px">{intro}</p>
</div>
<div class="rv" style="--d: 1; flex: 7 1 520px; min-width: 0; border-bottom: 1px solid {line}">{qs}</div>
</div>'''

def sources(items):
    lis = ''.join(f'<li style="display: grid; grid-template-columns: 40px minmax(0, 1fr); gap: 16px; padding: 16px 0; border-top: 1px solid #CFCECB; font-size: 15px; line-height: 24px"><span style="{DISP}; color: #5C6F7F">{i+1:02d}</span><span><i>{t}</i>, {d}</span></li>' for i, (t, d) in enumerate(items))
    return f'''<div style="display: flex; flex-wrap: wrap; gap: 32px 96px; align-items: flex-start">
<h2 class="rv" style="--d: 0; flex: 4 1 300px; min-width: 0; margin: 0; {DISP}; font-size: 40px; line-height: 46px">Sources and <i style="color: #384A51">further reading</i></h2>
<ol class="rv" style="--d: 1; flex: 7 1 520px; min-width: 0; list-style: none; margin: 0; padding: 0; border-bottom: 1px solid #CFCECB">{lis}</ol>
</div>'''

def author_box():
    return f'''<div class="rv" style="--d: 0; display: flex; flex-wrap: wrap; gap: 32px 56px; align-items: flex-start; padding: 56px; background: #FAFAF9; border-top: 1px solid #0D0E0F">
<span aria-hidden="true" style="width: 112px; height: 112px; border-radius: 999px; background: #E4E3E0; flex: 0 0 auto"></span>
<div style="flex: 1 1 420px; min-width: 0">
<p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61">About the author</p>
<h2 style="margin: 6px 0 0; {DISP}; font-size: 34px; line-height: 40px">[Editor name]</h2>
<p style="margin: 14px 0 0; color: #2A2C2E; max-width: 640px">[Two sentences on the editor’s experience with menswear, tailoring or style writing, and where their work has appeared.] Every guide on Old Money Style is checked by a second editor and updated when prices or products change.</p>
<p style="margin: 18px 0 0; display: flex; flex-wrap: wrap; gap: 8px 24px; font-size: 15px"><a href="About.dc.html">About Old Money Style</a><a href="About.dc.html#how">How we choose</a><a href="Terms.dc.html#how-we-make-money">How we make money</a></p>
</div>
</div>'''

def related(items, heading='Keep', italic='reading'):
    cards = ''.join(f'<a href="{u}" class="rv" style="--d: {i}; flex: 1 1 260px; min-width: 0; display: block; text-decoration: none; border-top: 1px solid #0D0E0F; padding-top: 22px; margin-top: {[0, 56, 16, 72][i % 4]}px"><p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61">{k}</p><p style="margin: 8px 0 0; {DISP}; font-size: 28px; line-height: 34px">{t}</p></a>' for i, (k, t, u) in enumerate(items))
    return f'''<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(40px, 4.4vw, 64px); line-height: 1">{heading} <i style="color: #384A51">{italic}</i></h2>
<div style="display: flex; flex-wrap: wrap; gap: 0 48px; margin-top: 56px; align-items: flex-start">{cards}</div>'''

def topics(items):
    rows = ''.join(f'''<a href="{u}" class="rv" style="--d: {i % 4}; display: grid; grid-template-columns: 56px minmax(0, 1fr) minmax(0, 1fr) 24px; gap: 24px; align-items: baseline; padding: 26px 0; border-top: 1px solid #0D0E0F; text-decoration: none">
<span style="{DISP}; font-size: 20px; color: #5C6F7F">{i+1:02d}</span><span style="{DISP}; font-size: clamp(28px, 3vw, 40px); line-height: 1.1">{t}</span><span style="font-size: 15px; font-style: italic; color: #5D5F61">{d}</span><span aria-hidden="true" style="color: #384A51">→</span></a>''' for i, (t, d, u) in enumerate(items))
    return f'''<div style="display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<div class="rv" style="--d: 0; flex: 3 1 280px; min-width: 0">
<h2 style="margin: 0; {DISP}; font-size: clamp(48px, 6vw, 88px); line-height: .94">Explore <i style="color: #384A51">by topic</i></h2>
<p style="margin: 24px 0 0; color: #2A2C2E; max-width: 320px">Every guide links back to the old money aesthetic, and every product links to its maker. Start anywhere.</p>
</div>
<nav aria-label="Topics" style="flex: 7 1 560px; min-width: 0; border-bottom: 1px solid #0D0E0F">{rows}</nav>
</div>'''

def trust(items):
    cells = ''.join(f'<div class="rv" style="--d: {i}; flex: 1 1 220px; min-width: 0; border-top: 1px solid rgba(242,241,239,.24); padding-top: 24px; margin-top: {[0, 64, 24, 88][i]}px"><p style="margin: 0; {DISP}; font-size: 30px; line-height: 36px">{t}</p><p style="margin: 12px 0 0; font-size: 15px; line-height: 25px; color: #C9C9C6">{d}</p></div>' for i, (t, d) in enumerate(items))
    return f'''<section data-geo="1" class="bg-sea" style="position: relative; margin-top: 320px; color: #F2F1EF"><div style="position: absolute; inset: 0; background: rgba(13,14,15,.86)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 200px 80px">
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 32px">
<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(48px, 6vw, 88px); line-height: .94">Why trust <i style="color: #8DAAAD">this guide</i></h2>
<a href="About.dc.html#how" style="color: #F2F1EF; text-decoration: none; border-bottom: 1px solid rgba(242,241,239,.4); padding-bottom: 3px; font-size: 15px; letter-spacing: .04em">How we choose</a>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 0 48px; margin-top: 80px; align-items: flex-start">{cells}</div>
</div></section>'''

def keyfacts(rows):
    r = ''.join(f'<tr><th scope="row" style="text-align: left; font-weight: 400; font-style: italic; color: #5D5F61; padding: 12px 16px 12px 0; border-top: 1px solid #CFCECB; width: 40%">{a}</th><td style="padding: 12px 0; border-top: 1px solid #CFCECB">{b}</td></tr>' for a, b in rows)
    return f'''<h2 class="rv" style="--d: 0; margin: 64px 0 0; {DISP}; font-size: 28px; line-height: 34px">Key <i style="color: #384A51">facts</i></h2>
<table class="rv" style="--d: 1; width: 100%; margin-top: 16px; border-collapse: collapse; font-size: 15px; line-height: 24px; border-bottom: 1px solid #CFCECB"><tbody>{r}</tbody></table>'''

def method(items, heading='How we', italic='chose these'):
    li = ''.join(f'<li style="flex: 1 1 220px; min-width: 0; border-top: 1px solid #0D0E0F; padding-top: 20px"><p style="margin: 0; {DISP}; font-size: 24px; line-height: 30px">{a}</p><p style="margin: 10px 0 0; font-size: 15px; line-height: 25px; color: #2A2C2E">{b}</p></li>' for a, b in items)
    return f'''<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(36px, 4vw, 56px); line-height: 1">{heading} <i style="color: #384A51">{italic}</i></h2>
<ol class="rv" style="--d: 1; list-style: none; margin: 48px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 40px">{li}</ol>'''

def patch(fname, edits):
    p = f'{OUT}/{fname}'; s = open(p).read()
    if 'data-geo="1"' in s:
        print('skip (already patched)', fname); return
    for anchor, new, where in edits:
        assert anchor in s, (fname, anchor[:80])
        s = s.replace(anchor, new + anchor if where == 'before' else anchor + new, 1)
    open(p, 'w').write(s); print('patched', fname)

G = GEO
# ---------------- Homepage
patch('Main.dc.html', [
 ('<section style="max-width: 1360px; margin: 0 auto; padding: 360px 80px 0; display: flex; flex-wrap: wrap; gap: 80px">',
  wrap(short_answer(*G['home']['short'][:3], link=('Read the full guide', 'Aesthetic.dc.html'))) , 'before'),
 ('<section id="letter"', wrap(topics(G['home']['topics']), '320px 80px 0') + trust(G['home']['trust']) + wrap(faq(G['home']['faq'], 'Old money style,', 'answered', 'The questions people ask most about the look, the brands and this site.'), '320px 80px 0'), 'before'),
])
s = open(f'{OUT}/Main.dc.html').read()
s = s.replace('<section style="max-width: 1360px; margin: 0 auto; padding: 360px 80px 0; display: flex; flex-wrap: wrap; gap: 80px">', '<section style="max-width: 1360px; margin: 0 auto; padding: 280px 80px 0; display: flex; flex-wrap: wrap; gap: 80px">', 1)
s = s.replace('<section data-geo="1" style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0">', '<section data-geo="1" style="max-width: 1360px; margin: 0 auto; padding: 360px 80px 0">', 1)
open(f'{OUT}/Main.dc.html', 'w').write(s)

# ---------------- Pillar
A = G['aesthetic']
patch('Aesthetic.dc.html', [
 ('<section id="ch-I"', wrap(byline() + '<div style="height: 48px"></div>' + short_answer(*A['short'][:3]), '160px 80px 0'), 'before'),
 ('<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">\n<div class="rv" style="--d: 0; background: #263344', wrap(sources(A['sources']), '240px 80px 0') + wrap(author_box(), '160px 80px 0') + wrap(related(A['related']), '200px 80px 0'), 'before'),
])

# ---------------- Men's guide
M = G['guide']
patch('Guide.dc.html', [
 ('<div class="rv" style="--d: 0; max-width: 680px">\n<h2', f'<div style="max-width: 760px; margin-bottom: 120px">{byline()}<div style="height: 40px"></div>{short_answer(*M["short"][:3])}</div>\n', 'before'),
 ('<footer', wrap(faq(M['faq'], 'Questions', 'men ask'), '240px 80px 0') + wrap(sources(M['sources']), '200px 80px 0') + wrap(author_box(), '160px 80px 0') + wrap(related(M['related']), '200px 80px 0'), 'before'),
])

# ---------------- Category (also widen to the new spacing)
C = G['category']
s = open(f'{OUT}/Category.dc.html').read()
if 'data-geo="1"' not in s:
    s = s.replace('max-width: 1280px', 'max-width: 1360px').replace('padding: 0 32px">', 'padding: 0 80px">')
    s = s.replace('padding: 48px 32px 0">', 'padding: 64px 80px 0">').replace('padding: 32px 32px 0; display: flex; flex-wrap: wrap; gap: 32px;', 'padding: 40px 80px 0; display: flex; flex-wrap: wrap; gap: 48px;')
    s = s.replace('padding: 140px 32px 0; display: flex; flex-wrap: wrap; gap: 64px">', 'padding: 240px 80px 0; display: flex; flex-wrap: wrap; gap: 80px">')
    s = s.replace('margin: 0 auto; padding: 120px 32px; display: flex', 'margin: 0 auto; padding: 200px 80px; display: flex')
    open(f'{OUT}/Category.dc.html', 'w').write(s)
patch('Category.dc.html', [
 ('<section style="max-width: 1360px; margin: 0 auto; padding: 64px 80px 0">', wrap(short_answer(*C['short'][:3]), '160px 80px 0') + wrap(method(C['method']), '160px 80px 0'), 'before'),
 ('<footer', wrap(author_box(), '240px 80px 0') + wrap(related(C['related']), '200px 80px 0'), 'before'),
])
s = open(f'{OUT}/Category.dc.html').read()
s = s.replace('<section data-geo="1" style="max-width: 1360px; margin: 0 auto; padding: 160px 80px 0">', '<section data-geo="1" style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0">', 1)
s = s.replace('<section style="max-width: 1360px; margin: 0 auto; padding: 64px 80px 0">', '<section style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0">', 1)
open(f'{OUT}/Category.dc.html', 'w').write(s)

# ---------------- Product page
Pd = G['product']
patch('Product.dc.html', [
 (f'<div class="rv" style="--d: 5; margin-top: 56px; padding: 32px; background: #FAFAF9', f'<div class="rv" style="--d: 4; margin-top: 28px">{byline()}</div>\n', 'before'),
 (f'<h2 class="rv" style="--d: 0; margin: 64px 0 0; {DISP}; font-size: 28px; line-height: 34px">Where to <i', keyfacts(Pd['facts']) + '\n', 'before'),
 ('<footer', wrap(related(Pd['related'], 'More', 'loafers and guides'), '240px 80px 0'), 'before'),
])

# ---------------- Brands
Br = G['brands']
patch('Brands.dc.html', [
 ('<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0">', wrap(short_answer(*Br['short'][:3]), '160px 80px 0') + wrap(method(Br['method'], 'How we', 'choose a brand'), '160px 80px 0'), 'before'),
 ('<footer', wrap(faq(Br['faq'], 'Questions', 'about brands'), '240px 80px 0') + wrap(author_box(), '160px 80px 0'), 'before'),
])

# ---------------- Watches
W = G['watches']
patch('Watches.dc.html', [
 ('<section style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0">', wrap(byline() + '<div style="height: 48px"></div>' + short_answer(*W['short'][:3]), '160px 80px 0'), 'before'),
 ('<section style="max-width: 1360px; margin: 0 auto; padding: 240px 80px 0">\n<div class="rv" style="--d: 0; background: #263344', wrap(faq(W['faq'], 'Questions', 'about watches'), '240px 80px 0') + wrap(sources(W['sources']), '200px 80px 0') + wrap(author_box(), '160px 80px 0'), 'before'),
])
print('geo done')
