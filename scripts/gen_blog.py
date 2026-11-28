import re, markdown
src = open('/home/claude/scripts/gen_content.py').read()
exec(src.split('# =====================================================================\n# 1. Pillar')[0])
meta, body = fm('/home/claude/oms-app/content/guides/old-money-summer-outfits.md')
html = markdown.markdown(body)
# one-column article styling
STYLES = [
 ('<h2>', f'<h2 class="rv" style="--d: 0; margin: 96px 0 0; {DISP}; font-size: 40px; line-height: 46px">'),
 ('<p>', '<p style="margin: 24px 0 0; color: #2A2C2E">'),
 ('<ul>', '<ul style="margin: 24px 0 0; padding: 0; list-style: none; border-bottom: 1px solid #CFCECB">'),
 ('<ol>', '<ol style="margin: 32px 0 0; padding: 0; list-style: none; counter-reset: n; border-bottom: 1px solid #CFCECB">'),
 ('<li>', '<li style="padding: 14px 0; border-top: 1px solid #CFCECB">'),
 ('<strong>', '<strong style="font-weight: 400; font-style: italic; color: #0D0E0F">'),
 ('<blockquote>', f'<blockquote class="rv" style="--d: 0; margin: 96px -120px 0; padding: 56px 0; border-top: 1px solid #0D0E0F; border-bottom: 1px solid #0D0E0F; text-align: center">'),
]
for a, b in STYLES: html = html.replace(a, b)
html = html.replace('<blockquote class="rv" style="--d: 0; margin: 96px -120px 0; padding: 56px 0; border-top: 1px solid #0D0E0F; border-bottom: 1px solid #0D0E0F; text-align: center">\n<p style="margin: 24px 0 0; color: #2A2C2E">',
                    f'<blockquote class="rv" style="--d: 0; margin: 96px -120px 0; padding: 56px 0; border-top: 1px solid #0D0E0F; border-bottom: 1px solid #0D0E0F; text-align: center">\n<p style="margin: 0; {DISP}; font-style: italic; font-size: clamp(30px, 3.4vw, 44px); line-height: 1.25; color: #263344">')
# number the packing list
i = 0
def num(m):
    global i; i += 1
    return f'<li style="display: flex; gap: 24px; padding: 14px 0; border-top: 1px solid #CFCECB"><span style="{DISP}; color: #5C6F7F; min-width: 28px">{i:02d}</span>'
olpart = html[html.index('<ol'):html.index('</ol>')]
html = html.replace(olpart, re.sub(r'<li style="padding: 14px 0; border-top: 1px solid #CFCECB">', num, olpart))
# drop cap on the first paragraph
first = '<p style="margin: 24px 0 0; color: #2A2C2E">Most'
html = html.replace(first, f'<p style="margin: 0; font-size: 21px; line-height: 36px; color: #2A2C2E"><span style="float: left; {DISP}; font-size: 108px; line-height: 84px; padding: 8px 14px 0 0; color: #263344">M</span>ost', 1)
# inline photo breaks, wider than the column
def wide(key, alt, credit, h, frm, to):
    return f'<figure class="rv" style="--d: 0; margin: 96px -200px 0">{glass(key, alt, credit, h, frm, to, 200)}</figure>'
html = html.replace(f'<h2 class="rv" style="--d: 0; margin: 96px 0 0; {DISP}; font-size: 40px; line-height: 46px">The evening layer',
                    wide('gull', 'A gull over a pebble shore', 'Maren Wilczek', 560, 0, 6) + f'\n<h2 class="rv" style="--d: 0; margin: 96px 0 0; {DISP}; font-size: 40px; line-height: 46px">The evening layer')
html = html.replace(f'<h2 class="rv" style="--d: 0; margin: 96px 0 0; {DISP}; font-size: 40px; line-height: 46px">What to leave at home',
                    wide('boulders', 'Mossy boulders on a sandy shore', 'Guna Matusevska', 520, 10, 16) + f'\n<h2 class="rv" style="--d: 0; margin: 96px 0 0; {DISP}; font-size: 40px; line-height: 46px">What to leave at home')
# shoppable picks block inside the column, after the base list
picks = [('Linen shirt', 'Pale blue, a little loose'), ('Stone chinos', 'Cotton twill, flat front'), ('Navy Shetland crewneck', 'For the evening wind'), ('Leather boat shoes', 'Brown, no socks')]
cards = ''.join(f'<li style="display: grid; grid-template-columns: 96px minmax(0, 1fr) auto; gap: 20px; align-items: center; padding: 16px 0; border-top: 1px solid #CFCECB"><div style="height: 96px; background: #FAFAF9; border: 1px solid #CFCECB"></div><div><p style="margin: 0; {DISP}; font-size: 22px; line-height: 28px">{a}</p><p style="margin: 4px 0 0; font-size: 14px; font-style: italic; color: #5D5F61">{b}</p></div><a href="#" style="font-size: 14px; white-space: nowrap; text-underline-offset: 4px">[PRICE] at [RETAILER]</a></li>' for a, b in picks)
pickblock = f'<aside class="rv" style="--d: 0; margin: 56px 0 0; background: #FFFFFF00"><p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61">Our picks for the base. We earn a commission if you buy through these links.</p><ul style="list-style: none; margin: 16px 0 0; padding: 0; border-bottom: 1px solid #CFCECB">{cards}</ul></aside>'
html = html.replace('<blockquote', pickblock + '\n<blockquote', 1)
toc = [t for t in re.findall(r'<h2[^>]*>(.*?)</h2>', html)]
s = head(f"{meta['title']} {meta['subtitle']}", EXTRA) + f'''
<section style="background: #0D0E0F; color: #F2F1EF">
<div style="max-width: 1360px; margin: 0 auto; padding: 0 80px">{header('Guides')}</div>
</section>
<article>
<header style="max-width: 760px; margin: 0 auto; padding: 160px 40px 0; text-align: center">
<p class="rv" style="--d: 0; margin: 0; font-size: 15px; font-style: italic; color: #5D5F61"><a href="Journal.dc.html" style="color: #5D5F61">The journal</a> / {meta['topic']}</p>
<h1 style="margin: 40px 0 0; {DISP}; letter-spacing: -.01em; line-height: .96">
<span class="rv" style="--d: 1; display: block; font-size: clamp(52px, 7vw, 96px)">{meta['title']}</span>
<span class="rv" style="--d: 2; display: block; font-size: clamp(52px, 7vw, 96px); font-style: italic; color: #384A51">{meta['subtitle']}</span></h1>
<p class="rv" style="--d: 3; margin: 40px auto 0; max-width: 520px; font-size: 20px; line-height: 32px; color: #2A2C2E">{meta['dek']}</p>
<div class="rv" style="--d: 4; display: flex; justify-content: center; align-items: center; gap: 16px; margin-top: 48px; font-size: 14px; line-height: 20px; color: #5D5F61">
<span style="width: 40px; height: 40px; border-radius: 999px; background: #E4E3E0; display: inline-block"></span>
<span style="text-align: left">By [Editor name]<br><i>{meta['updated']} · {meta['minutes']} minute read</i></span>
</div>
</header>
<figure class="rv" style="--d: 3; max-width: 1200px; margin: 96px auto 0; padding: 0 40px">{glass('path', 'A sandy path through the dunes to a blue sea', 'Tom Jur', 680, 11, 16, 500)}</figure>
<div style="max-width: 680px; margin: 0 auto; padding: 120px 40px 0; font-size: 18px; line-height: 32px">
{html}
<div class="rv" style="--d: 0; margin-top: 96px; padding-top: 32px; border-top: 1px solid #0D0E0F; display: flex; flex-wrap: wrap; gap: 8px 12px; font-size: 14px">
<span style="font-style: italic; color: #5D5F61">Filed under</span>
<a href="Aesthetic.dc.html">Old money aesthetic</a><span style="color: #CFCECB">·</span><a href="Outfits.dc.html">Outfits</a><span style="color: #CFCECB">·</span><a href="#">Summer</a>
</div>
</div>
</article>
<section style="max-width: 680px; margin: 0 auto; padding: 160px 40px 0">
<div class="rv" style="--d: 0; background: #263344; color: #F2F1EF; padding: 64px 56px; text-align: center">
<h2 style="margin: 0; {DISP}; font-size: 48px; line-height: 52px">The Sunday <i style="color: #8DAAAD">letter</i></h2>
<p style="margin: 20px auto 0; max-width: 420px; color: #C4CEDA">Start with the capsule wardrobe checklist, then one short letter each Sunday.</p>
<form style="margin: 32px auto 0; max-width: 460px; display: flex; flex-wrap: wrap; gap: 10px">
<label for="blog-email" style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Email address</label>
<input id="blog-email" type="email" placeholder="you@example.com" style="flex: 1 1 220px; min-width: 0; height: 52px; padding: 0 18px; border: 0; background: #F2F1EF; color: #0D0E0F; font: inherit; font-size: 16px">
<button type="button" style="height: 52px; padding: 0 26px; border: 0; background: #8DAAAD; color: #0D0E0F; font: inherit; font-size: 15px; cursor: pointer">Send it</button>
</form>
</div>
</section>
<section style="max-width: 680px; margin: 0 auto; padding: 160px 40px 0">
<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: 36px; line-height: 42px">Read <i style="color: #384A51">next</i></h2>
<ul style="list-style: none; margin: 32px 0 0; padding: 0; border-bottom: 1px solid #CFCECB">
<li class="rv" style="--d: 1; border-top: 1px solid #CFCECB"><a href="Outfits.dc.html" style="display: flex; justify-content: space-between; gap: 24px; padding: 22px 0; text-decoration: none"><span style="{DISP}; font-size: 26px; line-height: 32px">Old money outfits: six occasions, dressed twice</span><i style="font-size: 14px; color: #5D5F61; white-space: nowrap">7 min</i></a></li>
<li class="rv" style="--d: 2; border-top: 1px solid #CFCECB"><a href="Guide.dc.html" style="display: flex; justify-content: space-between; gap: 24px; padding: 22px 0; text-decoration: none"><span style="{DISP}; font-size: 26px; line-height: 32px">Old money style for men: the twelve pieces</span><i style="font-size: 14px; color: #5D5F61; white-space: nowrap">8 min</i></a></li>
<li class="rv" style="--d: 3; border-top: 1px solid #CFCECB"><a href="Hair.dc.html" style="display: flex; justify-content: space-between; gap: 24px; padding: 22px 0; text-decoration: none"><span style="{DISP}; font-size: 26px; line-height: 32px">Old money hairstyles for men and women</span><i style="font-size: 14px; color: #5D5F61; white-space: nowrap">6 min</i></a></li>
</ul>
</section>
''' + simple_tail(10100)
s = s.replace('background: #FFFFFF00', 'background: transparent')
open(f'{OUT}/Summer.dc.html', 'w').write(s)
print('blog ok', len(s))
