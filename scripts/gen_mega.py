"""Adds the deep interlinking footer above the brand footer on every page. Run after all page generators."""
import glob, os, re
DISP = "font-family: 'Anglecia Display', Georgia, serif; font-weight: 400"
OUT = os.environ.get('CANVAS', '/home/claude/omcanvas/project')
SKIP = {'Glass.dc.html', 'Slideshow.dc.html', 'Accordion.dc.html', 'Faq.dc.html', 'Checkout.dc.html'}
COLS = [
 ('Style guides', [('The old money aesthetic', 'Aesthetic.dc.html'), ('Old money style for men', 'Guide.dc.html'), ('Old money style for women', '#'), ('Old money outfits', 'Outfits.dc.html'), ('Summer outfits', 'Summer.dc.html'), ('The capsule wardrobe', 'Capsule.dc.html'), ('Old money hairstyles', 'Hair.dc.html'), ('Old money names', 'Names.dc.html')]),
 ('Shop by category', [('Tailoring', '#'), ('Knitwear', '#'), ('Shirts', '#'), ('Trousers', '#'), ('Loafers and shoes', 'Category.dc.html'), ('Outerwear', '#'), ('Watches', 'Watches.dc.html'), ('Accessories', '#')]),
 ('Brands', [('Brooks Brothers', 'Brands.dc.html'), ('J.Press', 'Brands.dc.html'), ('Ralph Lauren', 'Brands.dc.html'), ('Barbour', 'Brands.dc.html'), ('Alden', 'Brands.dc.html'), ("Drake's", 'Brands.dc.html'), ('Loro Piana', 'Brands.dc.html'), ('All brands, A to Z', 'Brands.dc.html')]),
 ('Questions', [('What is old money style?', 'Main.dc.html'), ('Old money or quiet luxury?', 'Aesthetic.dc.html#ch-IV'), ('Old money on a budget', 'Aesthetic.dc.html'), ('Which brands are old money?', 'Brands.dc.html'), ('What shoes are old money?', 'Category.dc.html'), ('What watch is old money?', 'Watches.dc.html')]),
 ('Customer care', [('Help and contact', 'Help.dc.html'), ('Delivery', 'Shipping.dc.html'), ('Returns and exchanges', 'Returns.dc.html'), ('Track an order', 'Track.dc.html'), ('Size guide', 'SizeGuide.dc.html'), ('Your account', 'Account.dc.html'), ('Wishlist', 'Wishlist.dc.html')]),
 ('Old Money Style', [('About us', 'About.dc.html'), ('How we choose', 'About.dc.html#how'), ('Affiliate disclosure', 'Terms.dc.html#how-we-make-money'), ('The journal', 'Journal.dc.html'), ('The Sunday letter', 'Capsule.dc.html'), ('Privacy policy', 'Privacy.dc.html'), ('Terms of use', 'Terms.dc.html')])]
SEARCHES = [('old money aesthetic', 'Aesthetic.dc.html'), ('old money outfits', 'Outfits.dc.html'), ('old money style men', 'Guide.dc.html'), ('old money brands', 'Brands.dc.html'), ('penny loafers', 'Category.dc.html'), ('old money summer outfits', 'Summer.dc.html'), ('old money hairstyles', 'Hair.dc.html'), ('old money names', 'Names.dc.html'), ('old money watches', 'Watches.dc.html'), ('capsule wardrobe', 'Capsule.dc.html')]

def mega():
    cols = ''.join(f'''<div style="min-width: 0">
<h2 style="margin: 0; {DISP}; font-style: italic; font-size: 22px; line-height: 28px; color: #8DAAAD">{t}</h2>
<ul style="list-style: none; margin: 20px 0 0; padding: 0">{''.join(f'<li style="margin: 0; padding: 7px 0"><a href="{u}" style="color: #C9C9C6; text-decoration: none; font-size: 15px; line-height: 22px">{l}</a></li>' for l, u in links)}</ul>
</div>''' for t, links in COLS)
    chips = ''.join(f'<a href="{u}" style="display: inline-flex; align-items: center; height: 40px; padding: 0 18px; border: 1px solid #2C2F32; border-radius: 999px; color: #F2F1EF; text-decoration: none; font-size: 14px">{l}</a>' for l, u in SEARCHES)
    return f'''<nav data-mega="1" aria-label="Site map" style="background: #0D0E0F; color: #F2F1EF; margin-top: 240px">
<div style="max-width: 1360px; margin: 0 auto; padding: 160px 80px 120px">
<div style="display: flex; flex-wrap: wrap; gap: 32px 96px; justify-content: space-between; align-items: flex-end; padding-bottom: 72px; border-bottom: 1px solid #2C2F32">
<p style="margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">Everything on <i style="color: #A9BCC0">Old Money Style</i></p>
<p style="margin: 0; max-width: 360px; font-size: 15px; line-height: 25px; color: #9FA1A3">Guides, brands and pieces, all linked back to the old money aesthetic. Start anywhere.</p>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 56px 32px; padding-top: 72px">{cols}</div>
<div style="margin-top: 96px; padding-top: 40px; border-top: 1px solid #2C2F32">
<p style="margin: 0 0 18px; font-size: 14px; font-style: italic; color: #9FA1A3">Popular searches</p>
<div style="display: flex; flex-wrap: wrap; gap: 10px">{chips}</div>
</div>
</div>
</nav>
'''
MEGA = mega()
done = []
for p in sorted(glob.glob(f'{OUT}/*.dc.html')):
    name = os.path.basename(p)
    if name in SKIP: continue
    s = open(p).read()
    if 'data-mega="1"' in s or '<footer' not in s: continue
    i = s.index('<footer')
    head_part, foot = s[:i], s[i:]
    foot = re.sub(r'^(<footer style="background: #0D0E0F; color: #F2F1EF;) margin-top: \d+px;', r'\1', foot, count=1)
    s = head_part + MEGA + foot.replace('<div style="max-width: 1360px; margin: 0 auto; padding: 140px 80px 0">', '<div style="max-width: 1360px; margin: 0 auto; padding: 80px 80px 0">', 1).replace('<div style="max-width: 1360px; margin: 0 auto; padding: 64px 80px 0; display: flex', '<div style="max-width: 1360px; margin: 0 auto; padding: 56px 80px 0; display: flex', 1)
    # grow the frame height to fit the new section
    s = re.sub(r'"\$preview":\{"width":1440,"height":(\d+)\}', lambda m: '"$preview":{"width":1440,"height":%d}' % (int(m.group(1)) + 1250), s, count=1)
    open(p, 'w').write(s); done.append(name)
print(len(done), 'pages:', ' '.join(done))
