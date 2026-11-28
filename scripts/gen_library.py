import json
src = open('/home/claude/scripts/gen_landing.py').read()
exec(src.split('landing(11300)')[0])
I = "font-style: italic; color: #384A51"
def entry(n, name, use, where, demo):
    return f'''<section style="display: flex; flex-wrap: wrap; gap: 32px 80px; padding: 96px 0; border-top: 1px solid #0D0E0F; align-items: flex-start">
<div style="flex: 0 1 300px; min-width: 0">
<p style="margin: 0; {DISP}; font-size: 20px; color: #5C6F7F">{n:02d}</p>
<h2 style="margin: 10px 0 0; {DISP}; font-size: 34px; line-height: 40px">{name}</h2>
<p style="margin: 14px 0 0; font-size: 15px; line-height: 25px; color: #2A2C2E">{use}</p>
<p style="margin: 14px 0 0; font-size: 13px; line-height: 20px; font-style: italic; color: #5D5F61">Used on {where}</p>
</div>
<div style="flex: 1 1 640px; min-width: 0">{demo}</div>
</section>'''
E = []
E.append(('Type scale', 'Anglecia Pro Display for headlines and numerals, Anglecia Pro Text for everything else. Regular and italic only.', 'every page', f'''
<p style="margin: 0; {DISP}; font-size: 104px; line-height: 100px; letter-spacing: -.01em">Display <i style="{I}">104</i></p>
<p style="margin: 24px 0 0; {DISP}; font-size: 68px; line-height: 70px">Headline one <i style="{I}">68</i></p>
<p style="margin: 20px 0 0; {DISP}; font-size: 46px; line-height: 52px">Headline two <i style="{I}">46</i></p>
<p style="margin: 16px 0 0; {DISP}; font-size: 28px; line-height: 34px">Headline three, 28</p>
<p style="margin: 24px 0 0; font-size: 22px; line-height: 34px">Lead text, 22. One or two sentences under a headline.</p>
<p style="margin: 12px 0 0; font-size: 18px; line-height: 30px; color: #2A2C2E">Body text, 18 on 30. Kept to 60 to 72 characters a line, never bold, with <i>italic</i> for emphasis.</p>
<p style="margin: 12px 0 0; font-size: 15px; line-height: 22px; color: #5D5F61; font-style: italic">Caption and meta, 15 italic.</p>'''))
E.append(('Buttons, links and chips', 'One solid button per view for the main action. Everything else is an underlined text link. Pills only for filters.', 'every page', f'''
<div style="display: flex; flex-wrap: wrap; gap: 20px 32px; align-items: center">
<a href="#" style="background: #0D0E0F; color: #F2F1EF; padding: 18px 36px; text-decoration: none; font-size: 15px; letter-spacing: .04em">Primary on paper</a>
<a href="#" style="color: #0D0E0F; text-decoration: none; font-size: 15px; letter-spacing: .04em; border-bottom: 1px solid #0D0E0F; padding-bottom: 3px">Text link</a>
<a href="#" style="border: 1px solid #0D0E0F; padding: 17px 35px; text-decoration: none; font-size: 15px; letter-spacing: .04em">Secondary</a>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 20px 32px; align-items: center; margin-top: 24px; background: #0D0E0F; padding: 32px">
<a href="#" style="background: #F2F1EF; color: #0D0E0F; padding: 18px 36px; text-decoration: none; font-size: 15px; letter-spacing: .04em">Primary on black</a>
<a href="#" style="background: #8DAAAD; color: #0D0E0F; padding: 18px 36px; text-decoration: none; font-size: 15px; letter-spacing: .04em">Subscribe</a>
<a href="#" style="color: #F2F1EF; text-decoration: none; font-size: 15px; letter-spacing: .04em; border-bottom: 1px solid rgba(242,241,239,.4); padding-bottom: 3px">Text link on black</a>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 24px">
<span style="display: inline-flex; align-items: center; height: 44px; padding: 0 22px; border-radius: 999px; background: #263344; color: #F2F1EF; font-style: italic; font-size: 15px">Selected</span>
<span style="display: inline-flex; align-items: center; height: 44px; padding: 0 22px; border-radius: 999px; border: 1px solid #0D0E0F; font-size: 15px">Filter</span>
<span style="display: inline-flex; align-items: center; height: 44px; padding: 0 22px; border-radius: 999px; border: 1px solid #0D0E0F; font-size: 15px">Filter</span>
</div>'''))
E.append(('Headline treatments', 'Sections introduce themselves with the headline alone. Pick a different treatment from the section before.', 'every page', f'''
<div style="display: flex; flex-wrap: wrap; gap: 32px">
<div style="flex: 1 1 300px; min-width: 0; background: #0D0E0F; color: #F2F1EF; padding: 32px; overflow: hidden"><p style="margin: 0 0 12px; font-size: 13px; font-style: italic; color: #9FA1A3">Monumental</p><p style="margin: 0 0 0 -6px; {DISP}; font-size: 120px; line-height: .8; letter-spacing: -.02em">Brands</p><p style="margin: 0; {DISP}; font-size: 80px; line-height: .9; font-style: italic; color: #8DAAAD; text-align: right">A to Z</p></div>
<div style="flex: 1 1 300px; min-width: 0; padding: 32px; border: 1px solid #CFCECB"><p style="margin: 0 0 12px; font-size: 13px; font-style: italic; color: #5D5F61">Split</p><p style="margin: 0; {DISP}; font-size: 72px; line-height: .9; display: flex; justify-content: space-between; flex-wrap: wrap"><span>Editor's</span><span style="{I}; margin-top: 1em">picks</span></p></div>
<div style="flex: 1 1 300px; min-width: 0; padding: 32px; border: 1px solid #CFCECB"><p style="margin: 0 0 12px; font-size: 13px; font-style: italic; color: #5D5F61">Stacked</p><p style="margin: 0; {DISP}; font-size: 64px; line-height: .98"><span style="display: block">Shop</span><span style="display: block; padding-left: 48px">by the</span><span style="display: block; padding-left: 96px; {I}">wardrobe</span></p></div>
<div style="flex: 1 1 300px; min-width: 0; position: relative; padding: 48px 32px" class="bg-dunes"><div style="position: absolute; inset: 0; background: rgba(242,241,239,.5)"></div><p style="position: relative; margin: 0 0 12px; font-size: 13px; font-style: italic; color: #2A2C2E">Knocked out</p><div style="position: relative; background: #0D0E0F; color: #F2F1EF; padding: 28px 32px; max-width: 360px"><p style="margin: 0; {DISP}; font-size: 40px; line-height: 44px">The twelve pieces <i style="color: #8DAAAD">that matter</i></p></div></div>
<div style="flex: 1 1 300px; min-width: 0; padding: 32px; border: 1px solid #CFCECB; display: flex; gap: 24px; align-items: flex-start"><p style="margin: 0; writing-mode: vertical-rl; transform: rotate(180deg); {DISP}; font-size: 64px; line-height: 1; {I}">Journal</p><div><p style="margin: 0 0 12px; font-size: 13px; font-style: italic; color: #5D5F61">Vertical</p><p style="margin: 0; font-size: 15px; line-height: 24px; color: #2A2C2E">A short word turned into the margin beside a photo or list.</p></div></div>
<div style="flex: 1 1 300px; min-width: 0; padding: 32px; border: 1px solid #CFCECB"><p style="margin: 0 0 12px; font-size: 13px; font-style: italic; color: #5D5F61">Chapter</p><div style="display: flex; align-items: baseline; gap: 24px"><span style="{DISP}; font-style: italic; font-size: 96px; line-height: 80px; color: #5C6F7F">III</span><span style="{DISP}; font-size: 40px; line-height: 1">The principles</span></div></div>
</div>'''))
E.append(('Reeded glass photo', 'The brand’s one image effect. A panel of glass reeds over part of the photo, refracting in over 1.6 seconds. Set which reeds are glass so it never covers an eye.', 'home, guides, articles', glass('sea', 'A rock in a dark sea seen through pine branches', 'Kellen Riggin', 520, 0, 6, 200)))
E.append(('Slideshow, cards', 'Horizontal cards that swipe on a phone and snap into place. Buttons, a counter and a progress line on desktop. For pieces, products and related articles.', 'landing page, product page', imp('Slideshow', {'slides': '{{null}}', 'variant': 'cards', 'heading': 'The pieces,', 'italic': 'one by one'}, 700)))
E.append(('Slideshow, full width', 'One full photo per slide with the text on it. For looks, stories and seasonal edits. Works on black.', 'landing page', imp('Slideshow', {'slides': '{{looks}}', 'variant': 'full', 'dark': '{{true}}', 'heading': 'Three looks,', 'italic': 'from the same thirty'}, 900)))
E.append(('Panel accordion', 'Large numbered rows that open one at a time, revealing a photo and a short list. For seasons, rooms, chapters and categories.', 'landing page', imp('Accordion', {'items': '{{null}}', 'heading': 'Four seasons', 'italic': 'of the capsule'}, 1100)))
E.append(('FAQ', 'Questions that open in place, several at once. Light or dark. Mark it up as an FAQ for search.', 'landing, product and pillar pages', imp('Faq', {'items': '{{null}}', 'heading': 'Questions,', 'italic': 'answered'}, 700)))
E.append(('Product card', 'Retailer image on a raised tile, never with the glass effect. Brand, name, one line of why, price and retailer.', 'home, category, articles', f'''
<div style="display: flex; flex-wrap: wrap; gap: 48px">{''.join(f"""<article style="flex: 1 1 240px; min-width: 0; margin-top: {o}px"><div style="height: 320px; background: #FAFAF9; border: 1px solid #CFCECB; display: flex; align-items: center; justify-content: center"><span style="font-size: 14px; font-style: italic; color: #5D5F61">Retailer product image</span></div><p style="margin: 18px 0 0; {DISP}; font-size: 18px; color: #5D5F61">0{i+1} · {b}</p><h3 style="margin: 4px 0 0; {DISP}; font-weight: 400; font-size: 26px; line-height: 32px">{n}</h3><p style="margin: 8px 0 0; font-size: 15px; line-height: 22px; color: #2A2C2E">{w}</p><p style="margin: 14px 0 0; display: flex; justify-content: space-between; font-size: 15px; border-top: 1px solid #CFCECB; padding-top: 12px"><span>[PRICE]</span><a href="Product.dc.html" style="text-underline-offset: 4px">View at {b}</a></p></article>""" for i, (b, n, w, o) in enumerate([('G.H. Bass', 'Weejuns Larson penny loafer', 'The loafer that started it.', 0), ('Barbour', 'Bedale waxed jacket', 'Rewax it once a year.', 120), ('Sunspel', 'Merino crewneck', 'Fine gauge, layers well.', 40)]))}</div>'''))
E.append(('Where to buy', 'Retailer price list for product pages and guides. Always show the date prices were checked.', 'product page', f'''
<ul style="list-style: none; margin: 0; padding: 0; max-width: 520px; border-bottom: 1px solid #CFCECB">{''.join(f'<li style="display: grid; grid-template-columns: minmax(0, 1fr) auto auto; gap: 16px; align-items: center; padding: 16px 0; border-top: 1px solid #CFCECB"><span><span style="display: block">[Retailer {k}]</span><span style="display: block; font-size: 13px; font-style: italic; color: #5D5F61">{s}</span></span><span style="{DISP}; font-size: 22px">[PRICE]</span><a href="#" style="font-size: 14px">View</a></li>' for k, s in [('one', 'In stock'), ('two', 'Most sizes'), ('three', 'Limited sizes')])}</ul>'''))
E.append(('Three budgets', 'Three tiles stepping up in tone and height: first buy, step up, investment. For any piece.', 'landing page, guides', f'''
<div style="display: flex; flex-wrap: wrap; gap: 24px; align-items: flex-start">{''.join(f'<div style="flex: 1 1 220px; min-width: 0; background: {bg}; color: {fg}; padding: 40px 32px; margin-top: {m}px; min-height: 260px; box-sizing: border-box"><p style="margin: 0; {DISP}; font-size: 32px">{t}</p><p style="margin: 8px 0 0; font-size: 14px; font-style: italic; opacity: .8">{d}</p></div>' for t, d, bg, fg, m in [('First buy', 'Sensible and easy to find', '#FAFAF9', '#0D0E0F', 64), ('Step up', 'Better leather and making', '#E4E3E0', '#0D0E0F', 32), ('Investment', 'Decades of wear', '#0D0E0F', '#F2F1EF', 0)])}</div>'''))
E.append(('Big numbers', 'Oversized numerals with a short label, staggered. Only for real counts, never invented statistics.', 'landing page', f'''
<div style="display: flex; flex-wrap: wrap; gap: 0 48px; align-items: flex-start">{''.join(f'<div style="flex: 1 1 180px; margin-top: {m}px"><p style="margin: 0; {DISP}; font-size: 160px; line-height: .8; letter-spacing: -.04em; color: {c}">{n}</p><p style="margin: 16px 0 0; {DISP}; font-style: italic; font-size: 28px">{w}</p></div>' for n, w, m, c in [('30', 'pieces', 0, '#0D0E0F'), ('3', 'budgets', 100, '#384A51'), ('1', 'page', 40, '#0D0E0F')])}</div>'''))
E.append(('Steps', 'A numbered row joined by a hairline. For how something works, in three or four steps.', 'landing page', f'''
<ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 48px; overflow: hidden">{''.join(f'<li style="flex: 1 1 200px; position: relative; padding-top: 36px"><span aria-hidden="true" style="position: absolute; top: 0; left: 0; right: -48px; height: 1px; background: #CFCECB"></span><span aria-hidden="true" style="position: absolute; top: -8px; left: 0; width: 17px; height: 17px; border-radius: 999px; background: {c}"></span><p style="margin: 0; {DISP}; font-size: 18px; color: #5C6F7F">Step {i+1}</p><p style="margin: 8px 0 0; {DISP}; font-size: 28px; line-height: 34px">{t}</p></li>' for i, (t, c) in enumerate([('Get the checklist', '#0D0E0F'), ('Audit what you own', '#384A51'), ('Buy the gaps, slowly', '#8DAAAD')]))}</ol>'''))
E.append(('Timeline', 'Years in large numerals on a staggered row. For history and brand stories.', 'pillar page', f'''
<ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 0 32px; align-items: flex-start">{''.join(f'<li style="flex: 1 1 160px; border-top: 1px solid #0D0E0F; padding-top: 20px; margin-top: {m}px"><p style="margin: 0; {DISP}; font-size: 44px; line-height: 44px; color: #384A51">{y}</p><p style="margin: 12px 0 0; {DISP}; font-size: 22px; line-height: 28px">{t}</p></li>' for y, t, m in [('1896', 'The button-down collar', 0), ('1965', 'Take Ivy', 80), ('1980', 'The Preppy Handbook', 30), ('2023', 'Quiet luxury', 110)])}</ol>'''))
E.append(('Comparison table', 'Rows with an italic label column and the brand’s own column shaded. Scrolls sideways on a phone.', 'pillar page, buying guides', f'''
<div style="overflow-x: auto"><table style="width: 100%; min-width: 560px; border-collapse: collapse; font-size: 16px; line-height: 26px"><thead><tr><th></th><th scope="col" style="text-align: left; padding: 0 20px 16px 20px; {DISP}; font-size: 26px; {I}">Old money</th><th scope="col" style="text-align: left; padding: 0 20px 16px 0; {DISP}; font-size: 26px">Quiet luxury</th></tr></thead><tbody>{''.join(f'<tr><th scope="row" style="text-align: left; font-weight: 400; font-style: italic; color: #5D5F61; padding: 18px 20px 18px 0; border-top: 1px solid #0D0E0F">{a}</th><td style="padding: 18px 20px; border-top: 1px solid #0D0E0F; background: #FAFAF9">{b}</td><td style="padding: 18px 20px 18px 0; border-top: 1px solid #0D0E0F">{c}</td></tr>' for a, b, c in [('Logos', 'Almost never', 'Rarely'), ('Age of clothes', 'Years, often repaired', 'This season')])}</tbody></table></div>'''))
E.append(('Pull quote', 'A single italic line between two rules, wider than the text column. One per article at most.', 'blog posts, landing pages', f'''
<blockquote style="margin: 0; padding: 48px 0; border-top: 1px solid #0D0E0F; border-bottom: 1px solid #0D0E0F; text-align: center; {DISP}; font-style: italic; font-size: 40px; line-height: 50px; color: #263344">The test of a summer outfit is whether you can walk off a boat and into a restaurant without changing.</blockquote>'''))
E.append(('Letter signup', 'The one email form. Deep-water panel, paper field, spire button. Inline in heroes, at the end of every long page.', 'every long page', f'''
<div style="background: #263344; color: #F2F1EF; padding: 64px 56px"><p style="margin: 0; {DISP}; font-size: 48px; line-height: 52px">The Sunday <i style="color: #8DAAAD">letter</i></p><p style="margin: 16px 0 28px; color: #C4CEDA">Start with the capsule wardrobe checklist.</p>{form('lib-email')}</div>'''))
E.append(('Breadcrumb and disclosure', 'Italic, quiet, always above the first affiliate link.', 'category, product and guide pages', f'''
<p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61"><a href="#" style="color: #5D5F61">Home</a> / <a href="#" style="color: #5D5F61">Men</a> / <span style="color: #0D0E0F">Loafers</span></p>
<p style="margin: 20px 0 0; font-size: 14px; font-style: italic; color: #5D5F61; border-left: 1px solid #5C6F7F; padding-left: 14px">We earn a commission if you buy through our links. It never changes what we recommend.</p>'''))

def library(h):
    body = ''.join(entry(i + 1, *e) for i, e in enumerate(E))
    js = 'const vals = { looks: ' + json.dumps(LOOKS) + ' };'
    s = head('Old Money Style components', EXTRA) + f'''
<section style="background: #0D0E0F; color: #F2F1EF">
<div style="max-width: 1360px; margin: 0 auto; padding: 0 80px">{header('')}
<div style="display: flex; flex-wrap: wrap; gap: 32px 96px; justify-content: space-between; align-items: flex-end; padding: 160px 0 120px">
<h1 style="margin: 0; {DISP}; font-size: clamp(72px, 11vw, 160px); line-height: .86; letter-spacing: -.02em">The <i style="color: #A9BCC0">components</i></h1>
<p style="margin: 0; max-width: 380px; color: #C9C9C6">Every section and element we use, with when to use it. Pick and combine them to build new landing pages. The slideshow, accordion, FAQ and glass photo are live components with their own artboards.</p>
</div>
</div>
</section>
<div style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0">{body}</div>
''' + simple_tail(h, js)
    open(f'{OUT}/Library.dc.html', 'w').write(s)
library(14300)
print('library ok')
