"""Shop pages: bag, checkout, confirmation, wishlist, account, returns, shipping, tracking, size guide, search, help, 404."""
import json
src = open('/home/claude/scripts/gen_content.py').read()
exec(src.split('# =====================================================================\n# 1. Pillar')[0])
B6 = lambda k: f'/_blob/{X[k]}'
SAMPLE = [
 {'id': 'shet', 'name': 'The Shetland crewneck', 'opt': 'Navy · Size M', 'price': 185, 'label': 'Old Money Style'},
 {'id': 'oxf', 'name': 'The oxford button-down', 'opt': 'White · Collar 15.5', 'price': 120, 'label': 'Old Money Style'},
 {'id': 'tie', 'name': 'The grenadine tie', 'opt': 'Navy · One size', 'price': 95, 'label': 'Old Money Style'}]
FREE = 250
ICON = {
 'search': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 'heart': '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
 'bag': '<path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
 'lock': '<rect x="5" y="11" width="14" height="10"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 'truck': '<path d="M3 6h11v10H3z"/><path d="M14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="1.6"/><circle cx="17" cy="18" r="1.6"/>',
 'return': '<path d="M9 7L4 12l5 5"/><path d="M4 12h11a5 5 0 0 1 0 10h-3"/>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'x': '<path d="M6 6l12 12M18 6L6 18"/>'}
def ic(n, size=20, color='currentColor'):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.25" stroke-linecap="square" aria-hidden="true">{ICON[n]}</svg>'

def shop_header(count='{{bagCount}}', wish='{{wishCount}}'):
    btn = 'position: relative; width: 44px; height: 44px; display: inline-flex; align-items: center; justify-content: center; color: #0D0E0F; text-decoration: none'
    badge = 'position: absolute; top: 4px; right: 2px; min-width: 16px; height: 16px; padding: 0 4px; border-radius: 999px; background: #263344; color: #F2F1EF; font-size: 10px; line-height: 16px; text-align: center; box-sizing: border-box'
    return f'''<header style="border-bottom: 1px solid #CFCECB; background: #F2F1EF">
<div style="max-width: 1360px; margin: 0 auto; padding: 28px 80px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); align-items: center; gap: 16px">
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 6px 28px; font-size: 14px; letter-spacing: .06em"><a href="#" style="text-decoration: none">Men</a><a href="#" style="text-decoration: none">Women</a><a href="Brands.dc.html" style="text-decoration: none">Brands</a><a href="Journal.dc.html" style="text-decoration: none">Guides</a></nav>
<a href="Main.dc.html" style="justify-self: center; {DISP}; font-size: 32px; line-height: 38px; text-decoration: none; white-space: nowrap">Old Money <i>Style</i></a>
<div style="justify-self: end; display: flex; gap: 4px; align-items: center">
<a href="Search.dc.html" aria-label="Search" style="{btn}">{ic('search')}</a>
<a href="Account.dc.html" aria-label="Account" style="{btn}">{ic('user')}</a>
<a href="Wishlist.dc.html" aria-label="Wishlist, {wish} saved" style="{btn}">{ic('heart')}<span style="{badge}">{wish}</span></a>
<a href="Cart.dc.html" aria-label="Bag, {count} items" style="{btn}">{ic('bag')}<span style="{badge}">{count}</span></a>
</div>
</div>
</header>'''
SERVICE = f'''<section style="border-top: 1px solid #CFCECB; margin-top: 200px">
<div style="max-width: 1360px; margin: 0 auto; padding: 56px 80px; display: flex; flex-wrap: wrap; gap: 32px 64px; justify-content: space-between">
<div style="flex: 1 1 220px; display: flex; gap: 14px">{ic('truck', 24, '#384A51')}<p style="margin: 0; font-size: 15px; line-height: 24px"><a href="Shipping.dc.html">Free delivery over ${FREE}</a><br><i style="color: #5D5F61">[Sample threshold]</i></p></div>
<div style="flex: 1 1 220px; display: flex; gap: 14px">{ic('return', 24, '#384A51')}<p style="margin: 0; font-size: 15px; line-height: 24px"><a href="Returns.dc.html">30 day returns</a><br><i style="color: #5D5F61">Own label pieces</i></p></div>
<div style="flex: 1 1 220px; display: flex; gap: 14px">{ic('lock', 24, '#384A51')}<p style="margin: 0; font-size: 15px; line-height: 24px">Secure checkout<br><i style="color: #5D5F61">Card, Apple Pay, Google Pay</i></p></div>
<div style="flex: 1 1 220px; display: flex; gap: 14px">{ic('user', 24, '#384A51')}<p style="margin: 0; font-size: 15px; line-height: 24px"><a href="Help.dc.html">Help and contact</a><br><i style="color: #5D5F61">Replies within one working day</i></p></div>
</div>
</section>'''
def page(title, body, h, js='', state='', css='', head_html=None):
    hh = head_html if head_html is not None else shop_header()
    vals_js = js if js else 'const vals = {};'
    vals_js += '\nvals.bagCount = vals.bagCount ?? 3; vals.wishCount = vals.wishCount ?? 4;'
    return head(title, EXTRA + css) + hh + body + SERVICE + simple_tail(h, vals_js, state)
def h1(a, b, size='clamp(56px, 7vw, 104px)'):
    return f'<h1 style="margin: 0; {DISP}; font-size: {size}; line-height: .94; letter-spacing: -.01em"><span class="rv" style="--d: 0; display: inline">{a}</span> <i class="rv" style="--d: 1; display: inline-block; color: #384A51">{b}</i></h1>'
def thumb(h=120, w=96, label=''):
    return f'<div style="flex: 0 0 {w}px; width: {w}px; height: {h}px; background: #E4E3E0; border: 1px solid #CFCECB; display: flex; align-items: flex-end; padding: 6px; box-sizing: border-box"><span style="font-size: 10px; line-height: 12px; font-style: italic; color: #5D5F61">{label}</span></div>'
INPUT = 'width: 100%; height: 52px; padding: 0 16px; border: 1px solid #0D0E0F; border-radius: 0; background: #FAFAF9; color: #0D0E0F; font: inherit; font-size: 16px; box-sizing: border-box'
def field(fid, label, typ='text', ph='', auto='', half=False):
    a = f' autocomplete="{auto}"' if auto else ''
    return f'<div style="flex: {"1 1 220px" if half else "1 1 100%"}; min-width: 0"><label for="{fid}" style="display: block; font-size: 14px; margin-bottom: 6px">{label}</label><input id="{fid}" type="{typ}" placeholder="{ph}"{a} style="{INPUT}"></div>'
PRIMARY = 'display: block; width: 100%; height: 60px; border: 0; background: #0D0E0F; color: #F2F1EF; font: inherit; font-size: 16px; letter-spacing: .04em; cursor: pointer; text-align: center; line-height: 60px; text-decoration: none'

# =====================================================================
# BAG
# =====================================================================
def cart(h):
    js = 'const vals = (() => { const S = ' + json.dumps(SAMPLE) + '; const FREE = ' + str(FREE) + ''';
const st = this.state; const items = S.filter((s) => !st.removed[s.id] && !st.saved[s.id]);
const saved = S.filter((s) => st.saved[s.id] && !st.removed[s.id]);
const qty = (id) => st.q[id] || 1;
const sub = items.reduce((a, s) => a + s.price * qty(s.id), 0);
const ship = sub >= FREE || sub === 0 ? 0 : 12;
const left = Math.max(0, FREE - sub);
const money = (n) => '$' + n.toFixed(2);
const set = (o) => this.setState(o);
return {
items: items.map((s) => ({ name: s.name, opt: s.opt, label: s.label, q: qty(s.id), line: money(s.price * qty(s.id)), each: money(s.price) + ' each',
  inc: () => set({ q: Object.assign({}, st.q, { [s.id]: Math.min(9, qty(s.id) + 1) }) }),
  dec: () => set({ q: Object.assign({}, st.q, { [s.id]: Math.max(1, qty(s.id) - 1) }) }),
  remove: () => set({ removed: Object.assign({}, st.removed, { [s.id]: true }) }),
  save: () => set({ saved: Object.assign({}, st.saved, { [s.id]: true }) }) })),
saved: saved.map((s) => ({ name: s.name, opt: s.opt, price: money(s.price), back: () => set({ saved: Object.assign({}, st.saved, { [s.id]: false }) }) })),
hasItems: items.length > 0, empty: items.length === 0, hasSaved: saved.length > 0,
count: items.reduce((a, s) => a + qty(s.id), 0) + (items.length === 1 && qty(items[0].id) === 1 ? ' item' : ' items'),
bagCount: items.reduce((a, s) => a + qty(s.id), 0),
subtotal: money(sub), shipping: ship === 0 ? (sub === 0 ? 'None' : 'Free') : money(ship), total: money(sub + ship),
freeMsg: left > 0 ? 'You are ' + money(left) + ' away from free delivery.' : 'Your order has free delivery.',
bar: 'height: 100%; background: #263344; width: ' + Math.min(100, sub / FREE * 100) + '%; transition: width .8s cubic-bezier(.22,1,.36,1)',
gift: st.gift, giftLabel: st.gift ? 'true' : 'false', toggleGift: () => set({ gift: !st.gift }),
promoOpen: st.promo, togglePromo: () => set({ promo: !st.promo })
}; })();'''
    body = f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0; display: flex; flex-wrap: wrap; gap: 32px; justify-content: space-between; align-items: flex-end">
{h1('Your', 'bag')}
<p style="margin: 0; font-style: italic; color: #5D5F61">{{{{count}}}}</p>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 64px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<div style="flex: 7 1 560px; min-width: 0">
<div class="rv" style="--d: 0; padding: 24px 28px; background: #FAFAF9; border-top: 1px solid #0D0E0F">
<p style="margin: 0; display: flex; gap: 12px; align-items: center; font-size: 16px">{ic('truck', 22, '#384A51')}{{{{freeMsg}}}}</p>
<div aria-hidden="true" style="height: 3px; background: #CFCECB; margin-top: 16px"><div style="{{{{bar}}}}"></div></div>
</div>
<sc-if value="{{{{empty}}}}" hint-placeholder-val="{{{{false}}}}"><div style="padding: 96px 0; text-align: center"><p style="margin: 0; {DISP}; font-size: 40px">Your bag is empty.</p><p style="margin: 16px 0 0; color: #5D5F61">Start with the <a href="Capsule.dc.html">capsule wardrobe</a> or the <a href="Guide.dc.html">twelve pieces</a>.</p></div></sc-if>
<ul style="list-style: none; margin: 32px 0 0; padding: 0">
<sc-for list="{{{{items}}}}" as="i" hint-placeholder-count="3">
<li class="rv" style="--d: 0; display: flex; gap: 28px; padding: 32px 0; border-top: 1px solid #CFCECB">
{thumb(160, 128, 'Product photo')}
<div style="flex: 1 1 auto; min-width: 0; display: flex; flex-wrap: wrap; gap: 16px 32px; justify-content: space-between">
<div style="flex: 1 1 240px; min-width: 0">
<p style="margin: 0; font-size: 13px; font-style: italic; color: #5D5F61">{{{{i.label}}}}</p>
<h2 style="margin: 4px 0 0; {DISP}; font-size: 28px; line-height: 34px">{{{{i.name}}}}</h2>
<p style="margin: 6px 0 0; font-size: 15px; color: #2A2C2E">{{{{i.opt}}}}</p>
<div style="display: flex; gap: 20px; margin-top: 18px; font-size: 14px">
<button type="button" onClick="{{{{i.save}}}}" style="border: 0; background: transparent; padding: 0; font: inherit; color: #0D0E0F; text-decoration: underline; text-underline-offset: 4px; cursor: pointer">Save for later</button>
<button type="button" onClick="{{{{i.remove}}}}" style="border: 0; background: transparent; padding: 0; font: inherit; color: #5D5F61; text-decoration: underline; text-underline-offset: 4px; cursor: pointer">Remove</button>
</div>
</div>
<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 14px">
<p style="margin: 0; {DISP}; font-size: 24px">{{{{i.line}}}}</p>
<div role="group" aria-label="Quantity" style="display: flex; align-items: center; border: 1px solid #0D0E0F">
<button type="button" onClick="{{{{i.dec}}}}" aria-label="Decrease quantity" style="width: 44px; height: 44px; border: 0; background: transparent; font: inherit; font-size: 20px; cursor: pointer">−</button>
<span aria-live="polite" style="min-width: 32px; text-align: center">{{{{i.q}}}}</span>
<button type="button" onClick="{{{{i.inc}}}}" aria-label="Increase quantity" style="width: 44px; height: 44px; border: 0; background: transparent; font: inherit; font-size: 20px; cursor: pointer">+</button>
</div>
<p style="margin: 0; font-size: 13px; font-style: italic; color: #5D5F61">{{{{i.each}}}}</p>
</div>
</div>
</li>
</sc-for>
</ul>
<sc-if value="{{{{hasSaved}}}}" hint-placeholder-val="{{{{false}}}}"><div style="margin-top: 56px"><h2 style="margin: 0; {DISP}; font-size: 30px">Saved <i style="color: #384A51">for later</i></h2><ul style="list-style: none; margin: 16px 0 0; padding: 0; border-bottom: 1px solid #CFCECB"><sc-for list="{{{{saved}}}}" as="s" hint-placeholder-count="1"><li style="display: flex; justify-content: space-between; gap: 16px; padding: 18px 0; border-top: 1px solid #CFCECB"><span>{{{{s.name}}}} <i style="color: #5D5F61">· {{{{s.opt}}}}</i></span><button type="button" onClick="{{{{s.back}}}}" style="border: 0; background: transparent; font: inherit; text-decoration: underline; text-underline-offset: 4px; cursor: pointer">Move to bag</button></li></sc-for></ul></div></sc-if>
</div>
<aside aria-label="Order summary" style="flex: 4 1 340px; min-width: 0; background: #FAFAF9; border-top: 1px solid #0D0E0F; padding: 40px 36px; position: sticky; top: 24px">
<h2 style="margin: 0; {DISP}; font-size: 34px">Summary</h2>
<dl style="margin: 28px 0 0; font-size: 16px">
<div style="display: flex; justify-content: space-between; padding: 10px 0"><dt>Subtotal</dt><dd style="margin: 0">{{{{subtotal}}}}</dd></div>
<div style="display: flex; justify-content: space-between; padding: 10px 0"><dt>Delivery</dt><dd style="margin: 0">{{{{shipping}}}}</dd></div>
<div style="display: flex; justify-content: space-between; padding: 10px 0"><dt>Tax</dt><dd style="margin: 0; font-style: italic; color: #5D5F61">Calculated at checkout</dd></div>
<div style="display: flex; justify-content: space-between; padding: 18px 0 0; margin-top: 10px; border-top: 1px solid #0D0E0F; {DISP}; font-size: 28px"><dt>Total</dt><dd style="margin: 0">{{{{total}}}}</dd></div>
</dl>
<label style="display: flex; gap: 12px; align-items: center; margin-top: 28px; font-size: 15px; cursor: pointer"><input type="checkbox" checked="{{{{gift}}}}" onChange="{{{{toggleGift}}}}" style="width: 20px; height: 20px; accent-color: #263344"> This is a gift: hide prices and add a note</label>
<sc-if value="{{{{gift}}}}" hint-placeholder-val="{{{{false}}}}"><textarea aria-label="Gift note" placeholder="Your note, up to 200 characters" style="width: 100%; height: 96px; margin-top: 12px; padding: 12px; border: 1px solid #0D0E0F; background: #F2F1EF; font: inherit; font-size: 15px; box-sizing: border-box; resize: vertical"></textarea></sc-if>
<button type="button" onClick="{{{{togglePromo}}}}" aria-expanded="{{{{promoOpen}}}}" style="display: block; margin-top: 20px; border: 0; background: transparent; padding: 0; font: inherit; font-size: 15px; text-decoration: underline; text-underline-offset: 4px; cursor: pointer">Add a promo code</button>
<sc-if value="{{{{promoOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display: flex; gap: 8px; margin-top: 12px"><input aria-label="Promo code" placeholder="Code" style="{INPUT}; height: 48px"><button type="button" style="height: 48px; padding: 0 20px; border: 1px solid #0D0E0F; background: transparent; font: inherit; cursor: pointer">Apply</button></div></sc-if>
<a href="Checkout.dc.html" style="{PRIMARY}; margin-top: 32px">Checkout securely</a>
<p style="margin: 14px 0 0; text-align: center; font-size: 13px; font-style: italic; color: #5D5F61">Card, Apple Pay and Google Pay. Prices on this page are samples.</p>
</aside>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0" class="rv">
<dc-import name="Slideshow" slides="{{{{null}}}}" heading="Complete" italic="the look" variant="cards" hint-size="100%,700px"></dc-import>
</section>'''
    css = '\n@media (max-width:959px){aside[aria-label="Order summary"]{position:static!important}}'
    open(f'{OUT}/Cart.dc.html', 'w').write(page('Your bag, Old Money Style', body, h, js, ', q: {}, removed: {}, saved: {}, gift: false, promo: false', css))

# =====================================================================
# CHECKOUT
# =====================================================================
def checkout(h):
    js = 'const vals = (() => { const S = ' + json.dumps(SAMPLE) + ''';
const st = this.state; const sub = S.reduce((a, s) => a + s.price, 0);
const opts = [['std', 'Standard', '3 to 5 working days', 0], ['exp', 'Express', '1 to 2 working days', 18], ['day', 'Next day', 'Order by 2pm', 28]];
const o = opts.find((x) => x[0] === st.ship); const tax = Math.round(sub * 0.08 * 100) / 100;
const money = (n) => '$' + n.toFixed(2);
const step = st.step; const go = (n) => () => this.setState({ step: n });
const sec = (n) => ({ open: step === n, done: step > n, closed: step < n, num: 'Step ' + n + ' of 3', edit: go(n), headStyle: "font-family: 'Anglecia Display', Georgia, serif; font-size: 34px; line-height: 40px; " + (step === n ? '' : 'color: #5D5F61') });
return {
s1: sec(1), s2: sec(2), s3: sec(3), toStep2: go(2), toStep3: go(3),
options: opts.map((x) => ({ id: 'ship-' + x[0], name: x[1], when: x[2], cost: x[3] === 0 ? 'Free' : money(x[3]), checked: st.ship === x[0], pick: () => this.setState({ ship: x[0] }),
  style: 'display: flex; gap: 16px; align-items: center; padding: 20px; border: 1px solid ' + (st.ship === x[0] ? '#0D0E0F' : '#CFCECB') + '; background: ' + (st.ship === x[0] ? '#FAFAF9' : 'transparent') + '; cursor: pointer' })),
items: S.map((s) => ({ name: s.name, opt: s.opt, price: money(s.price) })),
subtotal: money(sub), shipping: o[3] === 0 ? 'Free' : money(o[3]), tax: money(tax), total: money(sub + o[3] + tax),
sameBilling: st.same, toggleBilling: () => this.setState({ same: !st.same }), diffBilling: !st.same,
bagCount: 3
}; })();'''
    minimal = f'''<header style="border-bottom: 1px solid #CFCECB"><div style="max-width: 1360px; margin: 0 auto; padding: 28px 80px; display: flex; justify-content: space-between; align-items: center; gap: 24px">
<a href="Cart.dc.html" style="font-size: 15px">Back to bag</a>
<a href="Main.dc.html" style="{DISP}; font-size: 30px; text-decoration: none; white-space: nowrap">Old Money <i>Style</i></a>
<span style="display: flex; gap: 8px; align-items: center; font-size: 14px; color: #5D5F61">{ic('lock', 18, '#384A51')}Secure checkout</span>
</div></header>'''
    def stephead(k, title):
        return f'''<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px">
<div><p style="margin: 0; font-size: 13px; font-style: italic; color: #5D5F61">{{{{{k}.num}}}}</p><h2 style="{{{{{k}.headStyle}}}}; margin: 4px 0 0">{title}</h2></div>
<sc-if value="{{{{{k}.done}}}}" hint-placeholder-val="{{{{false}}}}"><button type="button" onClick="{{{{{k}.edit}}}}" style="border: 0; background: transparent; font: inherit; font-size: 15px; text-decoration: underline; text-underline-offset: 4px; cursor: pointer">Edit</button></sc-if>
</div>'''
    body = f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 64px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<div style="flex: 7 1 560px; min-width: 0">
<details class="mob-sum" style="border-top: 1px solid #0D0E0F; border-bottom: 1px solid #CFCECB; padding: 18px 0; margin-bottom: 40px"><summary style="cursor: pointer; display: flex; justify-content: space-between; font-size: 16px"><span>Show order summary</span><span style="{DISP}; font-size: 22px">{{{{total}}}}</span></summary><p style="margin: 12px 0 0; font-size: 15px; color: #5D5F61">3 items, delivery and tax included.</p></details>
<p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61; text-align: center">Express checkout</p>
<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 12px">
<button type="button" style="flex: 1 1 160px; height: 56px; border: 0; background: #0D0E0F; color: #F2F1EF; font: inherit; font-size: 16px; cursor: pointer">Apple Pay</button>
<button type="button" style="flex: 1 1 160px; height: 56px; border: 1px solid #0D0E0F; background: #FAFAF9; color: #0D0E0F; font: inherit; font-size: 16px; cursor: pointer">Google Pay</button>
<button type="button" style="flex: 1 1 160px; height: 56px; border: 1px solid #0D0E0F; background: #FAFAF9; color: #0D0E0F; font: inherit; font-size: 16px; cursor: pointer">PayPal</button>
</div>
<p style="display: flex; align-items: center; gap: 16px; margin: 32px 0 0; font-size: 14px; font-style: italic; color: #5D5F61"><span style="flex: 1; height: 1px; background: #CFCECB"></span>or pay by card<span style="flex: 1; height: 1px; background: #CFCECB"></span></p>
<form style="margin-top: 32px">
<section style="border-top: 1px solid #0D0E0F; padding: 32px 0 40px">
{stephead('s1', 'Contact and delivery')}
<sc-if value="{{{{s1.open}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display: flex; flex-wrap: wrap; gap: 20px; margin-top: 28px">
{field('co-email', 'Email address', 'email', 'you@example.com', 'email')}
<label style="flex: 1 1 100%; display: flex; gap: 10px; align-items: center; font-size: 15px"><input type="checkbox" checked style="width: 18px; height: 18px; accent-color: #263344">Send me the Sunday letter</label>
{field('co-first', 'First name', auto='given-name', half=True)}{field('co-last', 'Last name', auto='family-name', half=True)}
{field('co-addr', 'Address', auto='address-line1')}
{field('co-addr2', 'Apartment, suite (optional)', auto='address-line2')}
{field('co-city', 'City', auto='address-level2', half=True)}{field('co-state', 'State', auto='address-level1', half=True)}
{field('co-zip', 'ZIP code', auto='postal-code', half=True)}{field('co-phone', 'Phone, for delivery updates', 'tel', '', 'tel', half=True)}
<button type="button" onClick="{{{{toStep2}}}}" style="{PRIMARY}; margin-top: 12px">Continue to delivery</button>
</div></sc-if>
<sc-if value="{{{{s1.done}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin: 16px 0 0; font-size: 15px; color: #2A2C2E">you@example.com<br>[Name], [Address], [City] [ZIP]</p></sc-if>
</section>
<section style="border-top: 1px solid #0D0E0F; padding: 32px 0 40px">
{stephead('s2', 'Delivery method')}
<sc-if value="{{{{s2.open}}}}" hint-placeholder-val="{{{{false}}}}"><fieldset style="border: 0; padding: 0; margin: 28px 0 0; display: flex; flex-direction: column; gap: 10px"><legend style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Delivery method</legend>
<sc-for list="{{{{options}}}}" as="o" hint-placeholder-count="3"><label for="{{{{o.id}}}}" style="{{{{o.style}}}}"><input id="{{{{o.id}}}}" type="radio" name="ship" checked="{{{{o.checked}}}}" onChange="{{{{o.pick}}}}" style="width: 20px; height: 20px; accent-color: #263344"><span style="flex: 1"><span style="display: block; font-size: 16px">{{{{o.name}}}}</span><span style="display: block; font-size: 14px; font-style: italic; color: #5D5F61">{{{{o.when}}}}</span></span><span>{{{{o.cost}}}}</span></label></sc-for>
<button type="button" onClick="{{{{toStep3}}}}" style="{PRIMARY}; margin-top: 18px">Continue to payment</button>
</fieldset></sc-if>
<sc-if value="{{{{s2.done}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin: 16px 0 0; font-size: 15px; color: #2A2C2E">{{{{shipping}}}} delivery</p></sc-if>
</section>
<section style="border-top: 1px solid #0D0E0F; border-bottom: 1px solid #0D0E0F; padding: 32px 0 40px">
{stephead('s3', 'Payment')}
<sc-if value="{{{{s3.open}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display: flex; flex-wrap: wrap; gap: 20px; margin-top: 28px">
<p style="flex: 1 1 100%; margin: 0; font-size: 14px; color: #5D5F61; display: flex; gap: 8px; align-items: center">{ic('lock', 16, '#384A51')}Card details are handled by our payment provider and never stored by us.</p>
{field('co-card', 'Card number', 'text', '1234 1234 1234 1234', 'cc-number')}
{field('co-exp', 'Expiry (MM / YY)', 'text', 'MM / YY', 'cc-exp', True)}{field('co-cvc', 'Security code', 'text', 'CVC', 'cc-csc', True)}
{field('co-name', 'Name on card', auto='cc-name')}
<label style="flex: 1 1 100%; display: flex; gap: 10px; align-items: center; font-size: 15px; cursor: pointer"><input type="checkbox" checked="{{{{sameBilling}}}}" onChange="{{{{toggleBilling}}}}" style="width: 18px; height: 18px; accent-color: #263344">Billing address is the same as delivery</label>
<sc-if value="{{{{diffBilling}}}}" hint-placeholder-val="{{{{false}}}}">{field('co-bill', 'Billing address', auto='billing street-address')}</sc-if>
<a href="Confirmation.dc.html" style="{PRIMARY}; margin-top: 12px">Pay {{{{total}}}}</a>
<p style="flex: 1 1 100%; margin: 0; font-size: 13px; line-height: 20px; color: #5D5F61">By placing your order you agree to our <a href="Terms.dc.html" style="color: #5D5F61">terms</a> and <a href="Returns.dc.html" style="color: #5D5F61">returns policy</a>. Read how we handle your data in our <a href="Privacy.dc.html" style="color: #5D5F61">privacy policy</a>.</p>
</div></sc-if>
</section>
</form>
</div>
<aside aria-label="Order summary" style="flex: 4 1 340px; min-width: 0; background: #FAFAF9; border-top: 1px solid #0D0E0F; padding: 40px 36px; position: sticky; top: 24px">
<h2 style="margin: 0; {DISP}; font-size: 30px">In your bag</h2>
<ul style="list-style: none; margin: 24px 0 0; padding: 0"><sc-for list="{{{{items}}}}" as="i" hint-placeholder-count="3"><li style="display: flex; gap: 16px; align-items: center; padding: 14px 0; border-top: 1px solid #CFCECB">{thumb(80, 64)}<span style="flex: 1; min-width: 0"><span style="display: block; font-size: 15px">{{{{i.name}}}}</span><span style="display: block; font-size: 13px; font-style: italic; color: #5D5F61">{{{{i.opt}}}}</span></span><span>{{{{i.price}}}}</span></li></sc-for></ul>
<dl style="margin: 20px 0 0; font-size: 15px; border-top: 1px solid #CFCECB; padding-top: 12px">
<div style="display: flex; justify-content: space-between; padding: 8px 0"><dt>Subtotal</dt><dd style="margin: 0">{{{{subtotal}}}}</dd></div>
<div style="display: flex; justify-content: space-between; padding: 8px 0"><dt>Delivery</dt><dd style="margin: 0">{{{{shipping}}}}</dd></div>
<div style="display: flex; justify-content: space-between; padding: 8px 0"><dt>Estimated tax</dt><dd style="margin: 0">{{{{tax}}}}</dd></div>
<div style="display: flex; justify-content: space-between; padding: 16px 0 0; margin-top: 8px; border-top: 1px solid #0D0E0F; {DISP}; font-size: 28px"><dt>Total</dt><dd style="margin: 0">{{{{total}}}}</dd></div>
</dl>
<p style="margin: 20px 0 0; font-size: 13px; line-height: 20px; font-style: italic; color: #5D5F61">Sample prices and an illustrative 8% tax. 30 day returns on own label pieces.</p>
</aside>
</section>'''
    css = '\n.mob-sum{display:none}\n@media (max-width:959px){.mob-sum{display:block}aside[aria-label="Order summary"]{position:static!important;order:-1}}'
    open(f'{OUT}/Checkout.dc.html', 'w').write(page('Checkout, Old Money Style', body, h, js, ", step: 1, ship: 'std', same: true", css, minimal))

# =====================================================================
# CONFIRMATION
# =====================================================================
def confirmation(h):
    steps = [['Confirmed', 'Today', True], ['Packed', 'Within one working day', False], ['On its way', 'Tracking link by email', False], ['Delivered', '3 to 5 working days', False]]
    tl = ''.join(f'''<li style="flex: 1 1 180px; position: relative; padding-top: 36px"><span aria-hidden="true" style="position: absolute; top: 0; left: 0; right: -40px; height: 1px; background: {'#0D0E0F' if d else '#CFCECB'}"></span><span aria-hidden="true" style="position: absolute; top: -9px; left: 0; width: 19px; height: 19px; border-radius: 999px; background: {'#263344' if d else '#F2F1EF'}; border: 1px solid {'#263344' if d else '#0D0E0F'}"></span><p style="margin: 0; {DISP}; font-size: 26px">{a}</p><p style="margin: 6px 0 0; font-size: 14px; font-style: italic; color: #5D5F61">{b}</p></li>''' for a, b, d in steps)
    items = ''.join(f'<li style="display: flex; gap: 20px; align-items: center; padding: 16px 0; border-top: 1px solid #CFCECB">{thumb(96, 76)}<span style="flex: 1"><span style="display: block; {DISP}; font-size: 22px">{s["name"]}</span><span style="display: block; font-size: 14px; font-style: italic; color: #5D5F61">{s["opt"]}</span></span><span>${s["price"]:.2f}</span></li>' for s in SAMPLE)
    body = f'''
<section class="bg-waves" style="position: relative; color: #F2F1EF"><div style="position: absolute; inset: 0; background: rgba(13,14,15,.7)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 200px 80px 160px; text-align: center">
<p class="rv" style="--d: 0; margin: 0; display: inline-flex; width: 64px; height: 64px; border-radius: 999px; border: 1px solid #F2F1EF; align-items: center; justify-content: center">{ic('check', 28)}</p>
<h1 style="margin: 40px 0 0; {DISP}; font-size: clamp(56px, 8vw, 120px); line-height: .92"><span class="rv" style="--d: 1; display: block">Thank you,</span><i class="rv" style="--d: 2; display: block; color: #A9BCC0">[First name]</i></h1>
<p class="rv" style="--d: 3; margin: 40px auto 0; max-width: 480px; font-size: 19px; line-height: 30px; color: #E4E3E0">Your order <b style="font-weight: 400; font-style: italic">[OMS-10482]</b> is confirmed. A receipt is on its way to you@example.com.</p>
</div></section>
<section style="max-width: 1360px; margin: 0 auto; padding: 160px 80px 0">
<h2 class="rv" style="--d: 0; margin: 0 0 80px; {DISP}; font-size: clamp(40px, 4.4vw, 64px); line-height: 1">What happens <i style="color: #384A51">next</i></h2>
<ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 48px 40px; overflow: hidden">{tl}</ol>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 160px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<div class="rv" style="--d: 0; flex: 6 1 480px; min-width: 0">
<h2 style="margin: 0; {DISP}; font-size: 40px">Order <i style="color: #384A51">summary</i></h2>
<ul style="list-style: none; margin: 24px 0 0; padding: 0; border-bottom: 1px solid #CFCECB">{items}</ul>
<dl style="margin: 20px 0 0; font-size: 16px"><div style="display: flex; justify-content: space-between; padding: 8px 0"><dt>Delivery</dt><dd style="margin: 0">Free, standard</dd></div><div style="display: flex; justify-content: space-between; padding: 14px 0 0; border-top: 1px solid #0D0E0F; {DISP}; font-size: 28px"><dt>Total paid</dt><dd style="margin: 0">[TOTAL]</dd></div></dl>
<p style="margin: 28px 0 0; display: flex; flex-wrap: wrap; gap: 8px 28px; font-size: 15px"><a href="Track.dc.html">Track this order</a><a href="Returns.dc.html">Returns</a><a href="Help.dc.html">Need help?</a></p>
</div>
<div class="rv" style="--d: 1; flex: 4 1 340px; min-width: 0; background: #263344; color: #F2F1EF; padding: 48px 40px">
<h2 style="margin: 0; {DISP}; font-size: 36px; line-height: 42px">Save your details <i style="color: #8DAAAD">for next time</i></h2>
<p style="margin: 16px 0 0; color: #C4CEDA; font-size: 16px; line-height: 27px">Create an account with the same email to follow orders, keep a wishlist and return things in two clicks. No password needed: we email you a sign-in link.</p>
<a href="Account.dc.html" style="display: block; margin-top: 28px; background: #8DAAAD; color: #0D0E0F; text-align: center; padding: 18px; text-decoration: none; font-size: 15px; letter-spacing: .04em">Create my account</a>
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 160px 80px 0" class="rv">
<dc-import name="Slideshow" slides="{{{{null}}}}" heading="Look after" italic="your pieces" variant="cards" hint-size="100%,700px"></dc-import>
</section>'''
    open(f'{OUT}/Confirmation.dc.html', 'w').write(page('Order confirmed, Old Money Style', body, h, 'const vals = { bagCount: 0 };'))

# =====================================================================
# WISHLIST
# =====================================================================
WISH = [
 {'id': 'w1', 'name': 'The Shetland crewneck', 'brand': 'Old Money Style', 'opt': 'Navy', 'price': '$185.00', 'own': True, 'note': ''},
 {'id': 'w2', 'name': 'Weejuns Larson penny loafer', 'brand': 'G.H. Bass', 'opt': 'Burgundy', 'price': '[PRICE] at [RETAILER]', 'own': False, 'note': 'Price dropped since you saved it'},
 {'id': 'w3', 'name': 'Bedale waxed jacket', 'brand': 'Barbour', 'opt': 'Olive', 'price': '[PRICE] at [RETAILER]', 'own': False, 'note': ''},
 {'id': 'w4', 'name': 'The grenadine tie', 'brand': 'Old Money Style', 'opt': 'Navy', 'price': '$95.00', 'own': True, 'note': 'Back in stock'}]
def wishlist(h):
    js = 'const vals = (() => { const W = ' + json.dumps(WISH) + ''';
const st = this.state; const list = W.filter((w) => !st.gone[w.id]);
const offs = ['0px', '120px', '40px', '160px'];
return {
items: list.map((w, i) => ({ name: w.name, brand: w.brand, opt: w.opt, price: w.price, own: w.own, aff: !w.own, note: w.note, hasNote: !!w.note, off: offs[i % 4],
  remove: () => this.setState({ gone: Object.assign({}, st.gone, { [w.id]: true }) }),
  alertOn: !!st.alerts[w.id], alertLabel: st.alerts[w.id] ? 'Alerts on' : 'Alert me to price drops',
  toggleAlert: () => this.setState({ alerts: Object.assign({}, st.alerts, { [w.id]: !st.alerts[w.id] }) }),
  alertPressed: st.alerts[w.id] ? 'true' : 'false' })),
count: list.length + (list.length === 1 ? ' piece' : ' pieces'), wishCount: list.length, empty: list.length === 0,
copied: st.copied, share: () => this.setState({ copied: true }), shareLabel: st.copied ? 'Link copied' : 'Share this list'
}; })();'''
    body = f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0; display: flex; flex-wrap: wrap; gap: 32px 64px; justify-content: space-between; align-items: flex-end">
<div>{h1('Your', 'wishlist')}<p style="margin: 24px 0 0; color: #2A2C2E; max-width: 520px">Pieces you are considering, from our own label and from the makers we recommend. We will tell you when a price drops or a size comes back.</p></div>
<div style="display: flex; gap: 20px; align-items: center"><span style="font-style: italic; color: #5D5F61">{{{{count}}}}</span><button type="button" onClick="{{{{share}}}}" style="height: 48px; padding: 0 22px; border: 1px solid #0D0E0F; background: transparent; font: inherit; font-size: 15px; cursor: pointer">{{{{shareLabel}}}}</button></div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 32px 80px 0">
<p style="margin: 0; padding: 16px 20px; background: #FAFAF9; border-top: 1px solid #CFCECB; font-size: 15px">Not signed in. Your wishlist is saved on this device. <a href="Account.dc.html">Sign in</a> to keep it everywhere.</p>
<sc-if value="{{{{empty}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin: 96px 0; text-align: center; {DISP}; font-size: 36px">Nothing saved yet. <a href="Capsule.dc.html">Start with the capsule</a>.</p></sc-if>
<div style="display: flex; flex-wrap: wrap; gap: 0 48px; align-items: flex-start">
<sc-for list="{{{{items}}}}" as="w" hint-placeholder-count="4">
<article class="rv" style="--d: 0; flex: 1 1 260px; min-width: 0; margin-top: calc(64px + {{{{w.off}}}})">
<div style="position: relative; height: 360px; background: #FAFAF9; border: 1px solid #CFCECB; display: flex; align-items: center; justify-content: center"><span style="font-size: 14px; font-style: italic; color: #5D5F61">Product image</span>
<button type="button" onClick="{{{{w.remove}}}}" aria-label="Remove from wishlist" style="position: absolute; top: 10px; right: 10px; width: 44px; height: 44px; border: 0; background: #F2F1EF; cursor: pointer; display: flex; align-items: center; justify-content: center">{ic('x', 18)}</button>
<sc-if value="{{{{w.hasNote}}}}" hint-placeholder-val="{{{{false}}}}"><span style="position: absolute; left: 0; bottom: 0; background: #263344; color: #F2F1EF; font-size: 13px; font-style: italic; padding: 6px 12px">{{{{w.note}}}}</span></sc-if>
</div>
<p style="margin: 16px 0 0; font-size: 14px; font-style: italic; color: #5D5F61">{{{{w.brand}}}} · {{{{w.opt}}}}</p>
<h2 style="margin: 4px 0 0; {DISP}; font-size: 26px; line-height: 32px">{{{{w.name}}}}</h2>
<p style="margin: 8px 0 0">{{{{w.price}}}}</p>
<sc-if value="{{{{w.own}}}}" hint-placeholder-val="{{{{true}}}}"><a href="Cart.dc.html" style="{PRIMARY}; height: 52px; line-height: 52px; margin-top: 16px">Add to bag</a></sc-if>
<sc-if value="{{{{w.aff}}}}" hint-placeholder-val="{{{{false}}}}"><a href="#" style="display: block; height: 52px; line-height: 52px; margin-top: 16px; border: 1px solid #0D0E0F; text-align: center; text-decoration: none; font-size: 16px">View at retailer</a></sc-if>
<button type="button" onClick="{{{{w.toggleAlert}}}}" aria-pressed="{{{{w.alertPressed}}}}" style="margin-top: 12px; border: 0; background: transparent; padding: 0; font: inherit; font-size: 14px; text-decoration: underline; text-underline-offset: 4px; cursor: pointer">{{{{w.alertLabel}}}}</button>
</article>
</sc-for>
</div>
</section>'''
    open(f'{OUT}/Wishlist.dc.html', 'w').write(page('Your wishlist, Old Money Style', body, h, js, ', gone: {}, alerts: { w2: true }, copied: false'))

# =====================================================================
# ACCOUNT (sign in + dashboard)
# =====================================================================
def account(h):
    js = '''const vals = (() => { const st = this.state;
const tabs = [['overview', 'Overview'], ['orders', 'Orders'], ['wishlist', 'Wishlist'], ['addresses', 'Addresses'], ['sizes', 'My sizes'], ['letters', 'Email preferences']];
const on = 'display: block; width: 100%; text-align: left; padding: 14px 0; border: 0; border-top: 1px solid #CFCECB; background: transparent; font: inherit; font-size: 17px; font-style: italic; color: #263344; cursor: pointer';
const off = 'display: block; width: 100%; text-align: left; padding: 14px 0; border: 0; border-top: 1px solid #CFCECB; background: transparent; font: inherit; font-size: 17px; color: #0D0E0F; cursor: pointer';
return { signedIn: st.signed, signedOut: !st.signed, signIn: () => this.setState({ signed: true }), signOut: () => this.setState({ signed: false }),
tabs: tabs.map(([k, l]) => ({ l, style: st.tab === k ? on : off, current: st.tab === k ? 'page' : 'false', pick: () => this.setState({ tab: k }) })),
isOverview: st.tab === 'overview', isOrders: st.tab === 'orders', isWish: st.tab === 'wishlist', isAddr: st.tab === 'addresses', isSizes: st.tab === 'sizes', isLetters: st.tab === 'letters' }; })();'''
    orders = ''.join(f'<li style="display: grid; grid-template-columns: minmax(0, 1fr) auto auto; gap: 24px; align-items: center; padding: 22px 0; border-top: 1px solid #CFCECB"><span><span style="display: block; {DISP}; font-size: 22px">{n}</span><span style="display: block; font-size: 14px; font-style: italic; color: #5D5F61">{d} · {c}</span></span><span style="font-size: 14px; padding: 6px 12px; background: {bg}; color: {fg}">{s}</span><a href="{u}" style="font-size: 15px">{a}</a></li>' for n, d, c, s, bg, fg, u, a in [('[OMS-10482]', '28 November 2026', '3 pieces', 'On its way', '#263344', '#F2F1EF', 'Track.dc.html', 'Track'), ('[OMS-10311]', '2 October 2026', '1 piece', 'Delivered', '#E4E3E0', '#0D0E0F', 'Returns.dc.html', 'Return an item'), ('[OMS-10107]', '14 August 2026', '2 pieces', 'Returned', '#E4E3E0', '#0D0E0F', '#', 'View')])
    sizes = ''.join(f'<li style="display: flex; justify-content: space-between; padding: 16px 0; border-top: 1px solid #CFCECB"><span>{a}</span><span style="{DISP}; font-size: 22px">{b}</span></li>' for a, b in [('Knitwear', 'M'), ('Shirt collar', '15.5'), ('Trousers', '32 waist, 32 leg'), ('Shoes', 'US 9 / UK 8')])
    letters = ''.join(f'<label style="display: flex; justify-content: space-between; gap: 16px; padding: 18px 0; border-top: 1px solid #CFCECB; cursor: pointer"><span><span style="display: block">{a}</span><span style="display: block; font-size: 14px; font-style: italic; color: #5D5F61">{b}</span></span><input type="checkbox"{" checked" if c else ""} style="width: 20px; height: 20px; accent-color: #263344"></label>' for a, b, c in [('The Sunday letter', 'One email a week', True), ('Price drops on my wishlist', 'Only when something you saved gets cheaper', True), ('New own label pieces', 'A few times a year', False), ('Order updates', 'Always on while an order is open', True)])
    body = f'''
<sc-if value="{{{{signedOut}}}}" hint-placeholder-val="{{{{false}}}}">
<section class="bg-dunes" style="position: relative"><div style="position: absolute; inset: 0; background: rgba(242,241,239,.84)"></div>
<div style="position: relative; max-width: 560px; margin: 0 auto; padding: 200px 40px 200px; text-align: center">
{h1('Sign', 'in')}
<p style="margin: 28px 0 0; color: #2A2C2E">No password. Enter your email and we will send you a link that signs you in.</p>
<form style="margin-top: 40px; text-align: left; display: flex; flex-direction: column; gap: 16px">{field('acc-email', 'Email address', 'email', 'you@example.com', 'email')}<button type="button" onClick="{{{{signIn}}}}" style="{PRIMARY}">Email me a sign-in link</button></form>
<p style="margin: 24px 0 0; font-size: 14px; color: #5D5F61">New here? The same link creates your account.</p>
</div></section>
</sc-if>
<sc-if value="{{{{signedIn}}}}" hint-placeholder-val="{{{{true}}}}">
<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0; display: flex; flex-wrap: wrap; gap: 32px; justify-content: space-between; align-items: flex-end">
{h1('Good evening,', '[First name]')}
<button type="button" onClick="{{{{signOut}}}}" style="border: 0; background: transparent; font: inherit; font-size: 15px; text-decoration: underline; text-underline-offset: 4px; cursor: pointer">Sign out</button>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 80px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<nav aria-label="Account" style="flex: 0 1 260px; min-width: 0; border-bottom: 1px solid #CFCECB"><sc-for list="{{{{tabs}}}}" as="t" hint-placeholder-count="6"><button type="button" onClick="{{{{t.pick}}}}" aria-current="{{{{t.current}}}}" style="{{{{t.style}}}}">{{{{t.l}}}}</button></sc-for></nav>
<div style="flex: 1 1 560px; min-width: 0">
<sc-if value="{{{{isOverview}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display: flex; flex-wrap: wrap; gap: 24px">
<div style="flex: 1 1 260px; background: #263344; color: #F2F1EF; padding: 36px"><p style="margin: 0; font-size: 14px; font-style: italic; color: #A9BCC0">Latest order</p><p style="margin: 8px 0 0; {DISP}; font-size: 30px">On its way</p><p style="margin: 8px 0 0; color: #C4CEDA; font-size: 15px">[OMS-10482] · arriving in 3 to 5 working days</p><a href="Track.dc.html" style="display: inline-block; margin-top: 20px; color: #F2F1EF">Track it</a></div>
<div style="flex: 1 1 260px; background: #FAFAF9; border-top: 1px solid #0D0E0F; padding: 36px"><p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61">Wishlist</p><p style="margin: 8px 0 0; {DISP}; font-size: 30px">4 pieces saved</p><p style="margin: 8px 0 0; font-size: 15px; color: #2A2C2E">One price drop since last week.</p><a href="Wishlist.dc.html" style="display: inline-block; margin-top: 20px">Open wishlist</a></div>
<div style="flex: 1 1 260px; background: #FAFAF9; border-top: 1px solid #0D0E0F; padding: 36px"><p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61">My sizes</p><p style="margin: 8px 0 0; {DISP}; font-size: 30px">Saved</p><p style="margin: 8px 0 0; font-size: 15px; color: #2A2C2E">We use these to pre-select sizes for you.</p><a href="SizeGuide.dc.html" style="display: inline-block; margin-top: 20px">Size guide</a></div>
</div></sc-if>
<sc-if value="{{{{isOrders}}}}" hint-placeholder-val="{{{{false}}}}"><h2 style="margin: 0; {DISP}; font-size: 40px">Orders</h2><ul style="list-style: none; margin: 24px 0 0; padding: 0; border-bottom: 1px solid #CFCECB">{orders}</ul></sc-if>
<sc-if value="{{{{isWish}}}}" hint-placeholder-val="{{{{false}}}}"><h2 style="margin: 0; {DISP}; font-size: 40px">Wishlist</h2><p style="margin: 16px 0 0">4 pieces saved. <a href="Wishlist.dc.html">Open the full wishlist</a>.</p></sc-if>
<sc-if value="{{{{isAddr}}}}" hint-placeholder-val="{{{{false}}}}"><h2 style="margin: 0; {DISP}; font-size: 40px">Addresses</h2><div style="display: flex; flex-wrap: wrap; gap: 24px; margin-top: 24px"><div style="flex: 1 1 260px; border: 1px solid #0D0E0F; padding: 28px"><p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61">Default delivery</p><p style="margin: 8px 0 0">[Name]<br>[Street address]<br>[City, State ZIP]</p><p style="margin: 16px 0 0; display: flex; gap: 20px; font-size: 15px"><a href="#">Edit</a><a href="#">Remove</a></p></div><button type="button" style="flex: 1 1 260px; min-height: 180px; border: 1px dashed #5D5F61; background: transparent; font: inherit; cursor: pointer">Add an address</button></div></sc-if>
<sc-if value="{{{{isSizes}}}}" hint-placeholder-val="{{{{false}}}}"><h2 style="margin: 0; {DISP}; font-size: 40px">My sizes</h2><ul style="list-style: none; margin: 24px 0 0; padding: 0; border-bottom: 1px solid #CFCECB">{sizes}</ul></sc-if>
<sc-if value="{{{{isLetters}}}}" hint-placeholder-val="{{{{false}}}}"><h2 style="margin: 0; {DISP}; font-size: 40px">Email preferences</h2><div style="margin-top: 24px; border-bottom: 1px solid #CFCECB">{letters}</div></sc-if>
</div>
</section>
</sc-if>'''
    open(f'{OUT}/Account.dc.html', 'w').write(page('Your account, Old Money Style', body, h, js, ", signed: true, tab: 'overview'"))

# =====================================================================
# RETURNS (policy + start a return)
# =====================================================================
def returns(h):
    js = 'const vals = (() => { const S = ' + json.dumps(SAMPLE) + ''';
const st = this.state; const go = (n) => () => this.setState({ step: n });
const reasons = ['Too small', 'Too big', 'Not as described', 'Changed my mind', 'Arrived damaged'];
return { step1: st.step === 1, step2: st.step === 2, step3: st.step === 3, find: go(2), next: go(3), restart: go(1),
items: S.map((s) => ({ id: 'ret-' + s.id, name: s.name, opt: s.opt, checked: !!st.pick[s.id], toggle: () => this.setState({ pick: Object.assign({}, st.pick, { [s.id]: !st.pick[s.id] }) }) })),
reasons: reasons.map((r) => ({ r })),
methods: [['drop', 'Drop off at a carrier point', 'Free, print-free QR code'], ['pickup', 'Collection from your door', '[PRICE], choose a day']].map((m) => ({ id: 'm-' + m[0], name: m[1], note: m[2], checked: st.method === m[0], pick: () => this.setState({ method: m[0] }), style: 'display: flex; gap: 14px; align-items: center; padding: 18px; border: 1px solid ' + (st.method === m[0] ? '#0D0E0F' : '#CFCECB') + '; cursor: pointer' })),
progress: 'height: 100%; background: #263344; transition: width .6s; width: ' + (st.step / 3 * 100) + '%', stepLabel: 'Step ' + st.step + ' of 3' }; })();'''
    pol = [['30 days', 'Return own label pieces within 30 days of delivery, unworn and with tags.'], ['Free in the US', 'Drop-off returns are free. Door collection costs [PRICE].'], ['Refunds in 5 days', 'We refund to your original payment within 5 working days of receiving the parcel.'], ['Exchanges', 'Need another size? Choose an exchange and we send it as soon as the return is scanned.']]
    pcells = ''.join(f'<div class="rv" style="--d: {i}; flex: 1 1 220px; min-width: 0; border-top: 1px solid #0D0E0F; padding-top: 22px; margin-top: {[0, 48, 16, 64][i]}px"><p style="margin: 0; {DISP}; font-size: 34px; line-height: 40px">{a}</p><p style="margin: 10px 0 0; font-size: 15px; line-height: 25px; color: #2A2C2E">{b}</p></div>' for i, (a, b) in enumerate(pol))
    body = f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0">
{h1('Returns', 'and exchanges')}
<p style="margin: 28px 0 0; max-width: 620px; color: #2A2C2E">Simple, free and quick for our own label. Pieces bought from other retailers through our links go back to that retailer, under their policy.</p>
<div style="display: flex; flex-wrap: wrap; gap: 0 48px; margin-top: 64px; align-items: flex-start">{pcells}</div>
</section>
<section style="max-width: 900px; margin: 0 auto; padding: 200px 40px 0">
<div style="background: #FAFAF9; border-top: 1px solid #0D0E0F; padding: 56px 56px 64px">
<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px"><h2 style="margin: 0; {DISP}; font-size: 40px">Start a <i style="color: #384A51">return</i></h2><span style="font-size: 14px; font-style: italic; color: #5D5F61">{{{{stepLabel}}}}</span></div>
<div aria-hidden="true" style="height: 3px; background: #CFCECB; margin-top: 20px"><div style="{{{{progress}}}}"></div></div>
<sc-if value="{{{{step1}}}}" hint-placeholder-val="{{{{true}}}}"><form style="display: flex; flex-wrap: wrap; gap: 20px; margin-top: 36px">{field('ret-order', 'Order number', 'text', 'OMS-10482', half=True)}{field('ret-email', 'Email address', 'email', 'you@example.com', 'email', True)}<button type="button" onClick="{{{{find}}}}" style="{PRIMARY}">Find my order</button></form></sc-if>
<sc-if value="{{{{step2}}}}" hint-placeholder-val="{{{{false}}}}"><div style="margin-top: 36px"><p style="margin: 0">Which pieces are you returning?</p>
<sc-for list="{{{{items}}}}" as="i" hint-placeholder-count="3"><div style="padding: 18px 0; border-top: 1px solid #CFCECB"><label for="{{{{i.id}}}}" style="display: flex; gap: 16px; align-items: center; cursor: pointer"><input id="{{{{i.id}}}}" type="checkbox" checked="{{{{i.checked}}}}" onChange="{{{{i.toggle}}}}" style="width: 20px; height: 20px; accent-color: #263344">{thumb(72, 56)}<span><span style="display: block; {DISP}; font-size: 22px">{{{{i.name}}}}</span><span style="display: block; font-size: 14px; font-style: italic; color: #5D5F61">{{{{i.opt}}}}</span></span></label>
<sc-if value="{{{{i.checked}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display: flex; flex-wrap: wrap; gap: 12px; margin: 14px 0 0 36px"><label style="flex: 1 1 200px"><span style="display: block; font-size: 14px; margin-bottom: 6px">Reason</span><select style="{INPUT}; height: 48px"><sc-for list="{{{{reasons}}}}" as="r" hint-placeholder-count="5"><option>{{{{r.r}}}}</option></sc-for></select></label><label style="flex: 1 1 200px"><span style="display: block; font-size: 14px; margin-bottom: 6px">I would like</span><select style="{INPUT}; height: 48px"><option>A refund</option><option>An exchange for another size</option></select></label></div></sc-if>
</div></sc-for>
<fieldset style="border: 0; padding: 0; margin: 28px 0 0; display: flex; flex-direction: column; gap: 10px"><legend style="margin-bottom: 10px">How will you send it?</legend><sc-for list="{{{{methods}}}}" as="m" hint-placeholder-count="2"><label for="{{{{m.id}}}}" style="{{{{m.style}}}}"><input id="{{{{m.id}}}}" type="radio" name="rmethod" checked="{{{{m.checked}}}}" onChange="{{{{m.pick}}}}" style="width: 20px; height: 20px; accent-color: #263344"><span><span style="display: block">{{{{m.name}}}}</span><span style="display: block; font-size: 14px; font-style: italic; color: #5D5F61">{{{{m.note}}}}</span></span></label></sc-for></fieldset>
<button type="button" onClick="{{{{next}}}}" style="{PRIMARY}; margin-top: 28px">Confirm return</button></div></sc-if>
<sc-if value="{{{{step3}}}}" hint-placeholder-val="{{{{false}}}}"><div style="margin-top: 40px; text-align: center"><p style="margin: 0; display: inline-flex; width: 56px; height: 56px; border-radius: 999px; border: 1px solid #0D0E0F; align-items: center; justify-content: center">{ic('check', 24)}</p><p style="margin: 20px 0 0; {DISP}; font-size: 34px">Your return is booked.</p><p style="margin: 12px auto 0; max-width: 440px; color: #2A2C2E">We have emailed you a QR code. Show it at any carrier drop-off point within 14 days. No printing needed.</p><button type="button" onClick="{{{{restart}}}}" style="margin-top: 24px; border: 0; background: transparent; font: inherit; text-decoration: underline; text-underline-offset: 4px; cursor: pointer">Start another return</button></div></sc-if>
</div>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0">
<dc-import name="Faq" items="{{{{retFaq}}}}" heading="Returns," italic="answered" intro="Anything else, write to us at [hello@oldmoney.style]." hint-size="100%,700px"></dc-import>
</section>'''
    faq = [{'q': 'Can I return something I bought from another retailer through your link?', 'a': 'Yes, but with that retailer, not with us. Their returns policy applies. Find the order in your email from them.'},
           {'q': 'Can I return a worn item?', 'a': 'We can only accept own label pieces that are unworn, unwashed and with their tags. If something has a fault, write to us and we will make it right.'},
           {'q': 'When will I get my refund?', 'a': 'Within 5 working days of the parcel reaching us. Your bank may take a few more days to show it.'},
           {'q': 'Do you offer exchanges?', 'a': 'Yes. Choose an exchange when you start the return, and we send the new size as soon as the return is scanned by the carrier.'}]
    js2 = js.replace('return { step1', 'return { retFaq: ' + json.dumps(faq) + ', step1')
    open(f'{OUT}/Returns.dc.html', 'w').write(page('Returns and exchanges, Old Money Style', body, h, js2, ", step: 1, pick: { shet: true }, method: 'drop'"))

# =====================================================================
# SHIPPING
# =====================================================================
def shipping(h):
    rows = [['Standard', '3 to 5 working days', 'Free over $250, otherwise [PRICE]'], ['Express', '1 to 2 working days', '[PRICE]'], ['Next day', 'Order by 2pm Eastern, Monday to Thursday', '[PRICE]'], ['Canada', '5 to 8 working days', '[PRICE], duties included'], ['UK and Europe', '4 to 7 working days', '[PRICE], duties included']]
    tr = ''.join(f'<tr><th scope="row" style="text-align: left; font-weight: 400; padding: 22px 24px 22px 0; border-top: 1px solid #0D0E0F; {DISP}; font-size: 26px">{a}</th><td style="padding: 22px 24px 22px 0; border-top: 1px solid #0D0E0F">{b}</td><td style="padding: 22px 0; border-top: 1px solid #0D0E0F; font-style: italic; color: #2A2C2E">{c}</td></tr>' for a, b, c in rows)
    notes = [['Packaging', 'Recycled card and paper, no plastic, and nothing branded on the outside.'], ['Tracking', 'You get a tracking link by email as soon as the parcel leaves us.'], ['Duties', 'Prices for Canada, the UK and Europe include duties, so there is nothing to pay on arrival.'], ['Pieces from other retailers', 'Delivery for anything bought through our links is handled by that retailer.']]
    nc = ''.join(f'<div class="rv" style="--d: {i}; flex: 1 1 260px; min-width: 0; border-top: 1px solid #0D0E0F; padding-top: 22px"><h3 style="margin: 0; {DISP}; font-size: 28px">{a}</h3><p style="margin: 10px 0 0; font-size: 16px; line-height: 27px; color: #2A2C2E">{b}</p></div>' for i, (a, b) in enumerate(notes))
    body = f'''
<section class="bg-path" style="position: relative; color: #F2F1EF"><div style="position: absolute; inset: 0; background: rgba(13,14,15,.66)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 200px 80px 160px">
<h1 style="margin: 0; {DISP}; font-size: clamp(64px, 9vw, 132px); line-height: .9"><span class="rv" style="--d: 0; display: block">Delivery,</span><i class="rv" style="--d: 1; display: block; color: #A9BCC0; padding-left: 14%">wherever you are</i></h1>
<p class="rv" style="--d: 2; margin: 40px 0 0 14%; max-width: 460px; color: #E4E3E0">Own label orders ship from [WAREHOUSE LOCATION]. Times below are from dispatch.</p>
</div></section>
<section style="max-width: 1360px; margin: 0 auto; padding: 160px 80px 0">
<div class="rv" style="overflow-x: auto"><table style="width: 100%; min-width: 680px; border-collapse: collapse; font-size: 17px; line-height: 28px"><thead><tr><th scope="col" style="text-align: left; font-weight: 400; font-style: italic; color: #5D5F61; padding: 0 24px 14px 0">Service</th><th scope="col" style="text-align: left; font-weight: 400; font-style: italic; color: #5D5F61; padding: 0 24px 14px 0">Time</th><th scope="col" style="text-align: left; font-weight: 400; font-style: italic; color: #5D5F61; padding: 0 0 14px">Cost</th></tr></thead><tbody>{tr}</tbody></table></div>
<p style="margin: 20px 0 0; font-size: 14px; font-style: italic; color: #5D5F61">Rates and the free delivery threshold are placeholders until carriers are chosen.</p>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0"><div style="display: flex; flex-wrap: wrap; gap: 48px">{nc}</div></section>'''
    open(f'{OUT}/Shipping.dc.html', 'w').write(page('Delivery, Old Money Style', body, h))

# =====================================================================
# TRACK ORDER
# =====================================================================
def track(h):
    ev = [['28 Nov, 18:40', 'Out of the warehouse', 'Handed to the carrier in [CITY].', True], ['28 Nov, 14:12', 'Packed', 'Folded, wrapped in paper and boxed.', True], ['28 Nov, 11:03', 'Order confirmed', 'Payment received.', True]]
    evs = ''.join(f'<li style="display: grid; grid-template-columns: 140px 24px minmax(0, 1fr); gap: 20px; padding: 20px 0; border-top: 1px solid #CFCECB"><span style="font-size: 14px; font-style: italic; color: #5D5F61">{t}</span><span aria-hidden="true" style="width: 11px; height: 11px; border-radius: 999px; background: #263344; margin-top: 8px"></span><span><span style="display: block; {DISP}; font-size: 22px">{a}</span><span style="display: block; font-size: 15px; color: #2A2C2E">{b}</span></span></li>' for t, a, b, d in ev)
    body = f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<div style="flex: 5 1 420px; min-width: 0">
{h1('Track', 'your order')}
<form style="display: flex; flex-wrap: wrap; gap: 16px; margin-top: 48px">{field('tr-order', 'Order number', 'text', 'OMS-10482', half=True)}{field('tr-email', 'Email or ZIP code', 'text', '', '', True)}<button type="button" style="{PRIMARY}">Find my order</button></form>
<p style="margin: 20px 0 0; font-size: 14px; color: #5D5F61">Bought through one of our links? Track it with that retailer.</p>
</div>
<div class="rv" style="--d: 1; flex: 6 1 480px; min-width: 0; background: #FAFAF9; border-top: 1px solid #0D0E0F; padding: 48px">
<p style="margin: 0; font-size: 14px; font-style: italic; color: #5D5F61">[OMS-10482] · Standard delivery</p>
<p style="margin: 8px 0 0; {DISP}; font-size: 44px; line-height: 48px">On its way</p>
<p style="margin: 8px 0 0; color: #2A2C2E">Expected <i>Tuesday 2 December to Thursday 4 December</i></p>
<div aria-hidden="true" style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 6px; margin-top: 32px"><span style="height: 4px; background: #263344"></span><span style="height: 4px; background: #263344"></span><span style="height: 4px; background: #263344"></span><span style="height: 4px; background: #CFCECB"></span></div>
<p style="display: flex; justify-content: space-between; margin: 10px 0 0; font-size: 13px; color: #5D5F61"><span>Confirmed</span><span>Packed</span><span>On its way</span><span>Delivered</span></p>
<ol style="list-style: none; margin: 36px 0 0; padding: 0; border-bottom: 1px solid #CFCECB">{evs}</ol>
<p style="margin: 24px 0 0; display: flex; flex-wrap: wrap; gap: 8px 24px; font-size: 15px"><a href="#">Carrier tracking page</a><a href="Help.dc.html">Something wrong?</a></p>
</div>
</section>'''
    open(f'{OUT}/Track.dc.html', 'w').write(page('Track your order, Old Money Style', body, h))

# =====================================================================
# SIZE GUIDE
# =====================================================================
def sizeguide(h):
    T = {'knit': {'label': 'Knitwear and jackets', 'cols': ['Size', 'Chest (in)', 'Chest (cm)'], 'rows': [['S', '36 to 38', '91 to 97'], ['M', '39 to 41', '99 to 104'], ['L', '42 to 44', '107 to 112'], ['XL', '45 to 47', '114 to 119']]},
         'shirt': {'label': 'Shirts', 'cols': ['Size', 'Collar (in)', 'Collar (cm)'], 'rows': [['S', '14 to 14.5', '36 to 37'], ['M', '15 to 15.5', '38 to 39'], ['L', '16 to 16.5', '41 to 42'], ['XL', '17 to 17.5', '43 to 44']]},
         'mshoe': {'label': 'Men’s shoes', 'cols': ['US', 'UK', 'EU'], 'rows': [['7', '6', '40'], ['8', '7', '41'], ['9', '8', '42'], ['10', '9', '43'], ['11', '10', '44 to 45'], ['12', '11', '46']]},
         'wshoe': {'label': 'Women’s shoes', 'cols': ['US', 'UK', 'EU'], 'rows': [['6', '4', '37'], ['7', '5', '38'], ['8', '6', '39'], ['9', '7', '40'], ['10', '8', '41 to 42']]}}
    js = 'const vals = (() => { const T = ' + json.dumps(T) + ''';
const t = this.state.t; const on = 'height: 48px; padding: 0 22px; border-radius: 999px; border: 1px solid #263344; background: #263344; color: #F2F1EF; font: inherit; font-size: 15px; font-style: italic; cursor: pointer';
const off = 'height: 48px; padding: 0 22px; border-radius: 999px; border: 1px solid #0D0E0F; background: transparent; color: #0D0E0F; font: inherit; font-size: 15px; cursor: pointer';
return { tabs: Object.keys(T).map((k) => ({ l: T[k].label, style: t === k ? on : off, pressed: t === k ? 'true' : 'false', pick: () => this.setState({ t: k }) })),
cols: T[t].cols.map((c) => ({ c })), rows: T[t].rows.map((r) => ({ a: r[0], b: r[1], c: r[2] })), title: T[t].label }; })();'''
    how = [['Chest', 'Around the fullest part, under the arms, tape level.'], ['Collar', 'Around the neck where a shirt collar sits, with one finger inside the tape.'], ['Waist', 'Where you wear your trousers, not your natural waist.'], ['Feet', 'Stand on paper in the evening, mark heel and longest toe, measure the gap.']]
    hc = ''.join(f'<li class="rv" style="--d: {i}; flex: 1 1 220px; min-width: 0; border-top: 1px solid #0D0E0F; padding-top: 22px"><p style="margin: 0; {DISP}; font-size: 20px; color: #5C6F7F">0{i+1}</p><h3 style="margin: 8px 0 0; {DISP}; font-size: 28px">{a}</h3><p style="margin: 10px 0 0; font-size: 15px; line-height: 25px; color: #2A2C2E">{b}</p></li>' for i, (a, b) in enumerate(how))
    body = f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0; display: flex; flex-wrap: wrap; gap: 32px 96px; align-items: flex-end">
<div style="flex: 6 1 480px">{h1('Size', 'guide', 'clamp(64px, 9vw, 132px)')}</div>
<p style="flex: 4 1 320px; margin: 0; color: #2A2C2E">Our own label sizing, plus standard shoe conversions. Makers vary, so on product pages we add fit notes for each piece.</p>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 96px 80px 0">
<div role="group" aria-label="Size chart" style="display: flex; flex-wrap: wrap; gap: 10px; padding-bottom: 32px; border-bottom: 1px solid #0D0E0F"><sc-for list="{{{{tabs}}}}" as="t" hint-placeholder-count="4"><button type="button" onClick="{{{{t.pick}}}}" aria-pressed="{{{{t.pressed}}}}" style="{{{{t.style}}}}">{{{{t.l}}}}</button></sc-for></div>
<div style="overflow-x: auto; margin-top: 48px"><table style="width: 100%; min-width: 520px; border-collapse: collapse"><caption style="text-align: left; {DISP}; font-size: 36px; padding-bottom: 24px">{{{{title}}}}</caption><thead><tr><sc-for list="{{{{cols}}}}" as="c" hint-placeholder-count="3"><th scope="col" style="text-align: left; font-weight: 400; font-style: italic; color: #5D5F61; padding: 0 24px 14px 0">{{{{c.c}}}}</th></sc-for></tr></thead>
<tbody><sc-for list="{{{{rows}}}}" as="r" hint-placeholder-count="5"><tr><th scope="row" style="text-align: left; font-weight: 400; {DISP}; font-size: 28px; padding: 18px 24px 18px 0; border-top: 1px solid #CFCECB">{{{{r.a}}}}</th><td style="padding: 18px 24px 18px 0; border-top: 1px solid #CFCECB; font-size: 18px">{{{{r.b}}}}</td><td style="padding: 18px 0; border-top: 1px solid #CFCECB; font-size: 18px">{{{{r.c}}}}</td></tr></sc-for></tbody></table></div>
<p style="margin: 20px 0 0; font-size: 14px; font-style: italic; color: #5D5F61">Own label measurements are samples until the first production run. Shoe conversions are approximate and differ between makers.</p>
</section>
<section style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0">
<h2 class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">How to <i style="color: #384A51">measure</i></h2>
<ol style="list-style: none; margin: 64px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 40px">{hc}</ol>
</section>'''
    open(f'{OUT}/SizeGuide.dc.html', 'w').write(page('Size guide, Old Money Style', body, h, js, ", t: 'knit'"))

# =====================================================================
# SEARCH RESULTS
# =====================================================================
def search(h):
    R = {'products': [['G.H. Bass', 'Weejuns Larson penny loafer', 'Product.dc.html'], ['Morjas', 'Classic penny loafer', '#'], ['Alden', 'Leisure handsewn in shell cordovan', '#'], ['Church’s', 'Pembrey penny loafer', '#']],
         'guides': [['Category', 'Old money loafers', 'Category.dc.html'], ['Guide', 'Old money style for men', 'Guide.dc.html'], ['Lookbook', 'Old money outfits', 'Outfits.dc.html']],
         'brands': [['Shoes', 'G.H. Bass', 'Brands.dc.html'], ['Shoes', 'Alden', 'Brands.dc.html'], ['Shoes', 'Morjas', 'Brands.dc.html']]}
    js = 'const vals = (() => { const R = ' + json.dumps(R) + ''';
const f = this.state.f; const on = 'height: 44px; padding: 0 20px; border-radius: 999px; border: 1px solid #263344; background: #263344; color: #F2F1EF; font: inherit; font-size: 15px; font-style: italic; cursor: pointer';
const off = 'height: 44px; padding: 0 20px; border-radius: 999px; border: 1px solid #0D0E0F; background: transparent; color: #0D0E0F; font: inherit; font-size: 15px; cursor: pointer';
const tabs = [['all', 'All', 10], ['products', 'Products', 4], ['guides', 'Guides', 3], ['brands', 'Brands', 3]];
const show = (k) => f === 'all' || f === k;
return { tabs: tabs.map((t) => ({ l: t[1] + ' ' + t[2], style: f === t[0] ? on : off, pressed: f === t[0] ? 'true' : 'false', pick: () => this.setState({ f: t[0] }) })),
showP: show('products'), showG: show('guides'), showB: show('brands'),
products: R.products.map((p) => ({ b: p[0], n: p[1], u: p[2] })), guides: R.guides.map((g) => ({ k: g[0], n: g[1], u: g[2] })), brands: R.brands.map((b) => ({ k: b[0], n: b[1], u: b[2] })) }; })();'''
    body = f'''
<section style="max-width: 1360px; margin: 0 auto; padding: 120px 80px 0">
<form role="search" style="display: flex; align-items: center; gap: 20px; border-bottom: 1px solid #0D0E0F; padding-bottom: 20px">{ic('search', 32)}<label for="q" style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Search</label><input id="q" type="search" value="loafers" style="flex: 1; min-width: 0; border: 0; background: transparent; {DISP}; font-size: clamp(48px, 7vw, 96px); line-height: 1.1; color: #0D0E0F; padding: 0"></form>
<div style="display: flex; flex-wrap: wrap; gap: 16px; justify-content: space-between; align-items: center; margin-top: 28px"><div role="group" aria-label="Filter results" style="display: flex; flex-wrap: wrap; gap: 10px"><sc-for list="{{{{tabs}}}}" as="t" hint-placeholder-count="4"><button type="button" onClick="{{{{t.pick}}}}" aria-pressed="{{{{t.pressed}}}}" style="{{{{t.style}}}}">{{{{t.l}}}}</button></sc-for></div><p style="margin: 0; font-style: italic; color: #5D5F61">10 results for <i>loafers</i></p></div>
</section>
<sc-if value="{{{{showP}}}}" hint-placeholder-val="{{{{true}}}}"><section style="max-width: 1360px; margin: 0 auto; padding: 96px 80px 0"><h2 style="margin: 0; {DISP}; font-size: 36px">Products</h2><div style="display: flex; flex-wrap: wrap; gap: 32px; margin-top: 32px"><sc-for list="{{{{products}}}}" as="p" hint-placeholder-count="4"><a href="{{{{p.u}}}}" style="flex: 1 1 240px; min-width: 0; display: block; text-decoration: none"><div style="height: 280px; background: #FAFAF9; border: 1px solid #CFCECB"></div><p style="margin: 14px 0 0; font-size: 14px; font-style: italic; color: #5D5F61">{{{{p.b}}}}</p><p style="margin: 4px 0 0; {DISP}; font-size: 24px; line-height: 30px">{{{{p.n}}}}</p><p style="margin: 6px 0 0; font-size: 15px">[PRICE]</p></a></sc-for></div></section></sc-if>
<sc-if value="{{{{showG}}}}" hint-placeholder-val="{{{{true}}}}"><section style="max-width: 1360px; margin: 0 auto; padding: 96px 80px 0"><h2 style="margin: 0; {DISP}; font-size: 36px">Guides</h2><ul style="list-style: none; margin: 24px 0 0; padding: 0; border-bottom: 1px solid #CFCECB"><sc-for list="{{{{guides}}}}" as="g" hint-placeholder-count="3"><li style="border-top: 1px solid #CFCECB"><a href="{{{{g.u}}}}" style="display: flex; gap: 24px; align-items: baseline; padding: 20px 0; text-decoration: none"><span style="flex: 0 0 120px; font-size: 14px; font-style: italic; color: #5D5F61">{{{{g.k}}}}</span><span style="{DISP}; font-size: 28px">{{{{g.n}}}}</span></a></li></sc-for></ul></section></sc-if>
<sc-if value="{{{{showB}}}}" hint-placeholder-val="{{{{true}}}}"><section style="max-width: 1360px; margin: 0 auto; padding: 96px 80px 0"><h2 style="margin: 0; {DISP}; font-size: 36px">Brands</h2><div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 24px"><sc-for list="{{{{brands}}}}" as="b" hint-placeholder-count="3"><a href="{{{{b.u}}}}" style="display: inline-flex; align-items: center; height: 48px; padding: 0 22px; border: 1px solid #0D0E0F; border-radius: 999px; text-decoration: none; {DISP}; font-size: 20px">{{{{b.n}}}}</a></sc-for></div></section></sc-if>
<section style="max-width: 1360px; margin: 0 auto; padding: 160px 80px 0"><div style="background: #FAFAF9; border-top: 1px solid #0D0E0F; padding: 40px 48px; display: flex; flex-wrap: wrap; gap: 16px 48px; align-items: baseline"><h2 style="margin: 0; {DISP}; font-size: 28px">Not what you were after?</h2><p style="margin: 0; color: #2A2C2E">Try <a href="#">penny loafers</a>, <a href="#">tassel loafers</a> or <a href="#">suede chukkas</a>, or <a href="Help.dc.html">ask us</a>.</p></div></section>'''
    open(f'{OUT}/Search.dc.html', 'w').write(page('Search results for loafers, Old Money Style', body, h, js, ", f: 'all'"))

# =====================================================================
# HELP AND CONTACT
# =====================================================================
def helpc(h):
    topics = [['Orders and delivery', 'Track.dc.html', 'Tracking, changes, delivery times'], ['Returns and exchanges', 'Returns.dc.html', 'Start a return, refunds, sizes'], ['Sizing and fit', 'SizeGuide.dc.html', 'Charts and how to measure'], ['Your account', 'Account.dc.html', 'Sign in, wishlist, preferences'], ['Buying from other retailers', 'Terms.dc.html#how-we-make-money', 'How our links work'], ['Privacy and data', 'Privacy.dc.html', 'What we keep and why']]
    tc = ''.join(f'<a href="{u}" class="rv" style="--d: {i % 3}; flex: 1 1 300px; min-width: 0; display: block; text-decoration: none; border-top: 1px solid #0D0E0F; padding: 28px 0; margin-top: {[0, 48, 16][i % 3]}px"><p style="margin: 0; {DISP}; font-size: 20px; color: #5C6F7F">0{i+1}</p><p style="margin: 8px 0 0; {DISP}; font-size: 32px; line-height: 38px">{a}</p><p style="margin: 8px 0 0; font-size: 15px; font-style: italic; color: #5D5F61">{d}</p></a>' for i, (a, u, d) in enumerate(topics))
    body = f'''
<section class="bg-mist" style="position: relative; color: #F2F1EF"><div style="position: absolute; inset: 0; background: rgba(13,14,15,.72)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 200px 80px 160px">
<h1 style="margin: 0; {DISP}; font-size: clamp(64px, 9vw, 132px); line-height: .9"><span class="rv" style="--d: 0; display: block">How can we</span><i class="rv" style="--d: 1; display: block; color: #A9BCC0; padding-left: 14%">help?</i></h1>
<form role="search" class="rv" style="--d: 2; display: flex; gap: 10px; margin: 48px 0 0 14%; max-width: 620px"><label for="hq" style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Search help</label><input id="hq" type="search" placeholder="Search help, for example refund" style="{INPUT}; height: 56px; background: #F2F1EF"><button type="button" style="height: 56px; padding: 0 26px; border: 0; background: #8DAAAD; font: inherit; cursor: pointer">Search</button></form>
</div></section>
<section style="max-width: 1360px; margin: 0 auto; padding: 160px 80px 0"><div style="display: flex; flex-wrap: wrap; gap: 0 48px; align-items: flex-start">{tc}</div></section>
<section style="max-width: 1360px; margin: 0 auto; padding: 200px 80px 0; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<div class="rv" style="--d: 0; flex: 4 1 320px; min-width: 0">
<h2 style="margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">Write <i style="color: #384A51">to us</i></h2>
<p style="margin: 24px 0 0; color: #2A2C2E">A person reads every message and replies within one working day, Monday to Friday.</p>
<p style="margin: 24px 0 0; font-size: 15px; line-height: 26px">[hello@oldmoney.style]<br>Veebidisainer OÜ, Telliskivi 60A, Tallinn, Estonia</p>
</div>
<form class="rv" style="--d: 1; flex: 6 1 480px; min-width: 0; display: flex; flex-wrap: wrap; gap: 20px">
{field('h-name', 'Your name', auto='name', half=True)}{field('h-email', 'Email address', 'email', '', 'email', True)}
<div style="flex: 1 1 100%"><label for="h-topic" style="display: block; font-size: 14px; margin-bottom: 6px">Topic</label><select id="h-topic" style="{INPUT}"><option>An order</option><option>A return</option><option>Sizing</option><option>A recommendation</option><option>Something else</option></select></div>
{field('h-order', 'Order number (optional)', half=True)}
<div style="flex: 1 1 100%"><label for="h-msg" style="display: block; font-size: 14px; margin-bottom: 6px">Message</label><textarea id="h-msg" style="width: 100%; height: 180px; padding: 14px 16px; border: 1px solid #0D0E0F; background: #FAFAF9; font: inherit; font-size: 16px; box-sizing: border-box; resize: vertical"></textarea></div>
<button type="button" style="{PRIMARY}">Send message</button>
</form>
</section>'''
    open(f'{OUT}/Help.dc.html', 'w').write(page('Help and contact, Old Money Style', body, h))

# =====================================================================
# 404
# =====================================================================
def notfound(h):
    links = [['The old money aesthetic', 'Aesthetic.dc.html'], ['Old money style for men', 'Guide.dc.html'], ['Brands A to Z', 'Brands.dc.html'], ['The capsule wardrobe', 'Capsule.dc.html']]
    lk = ''.join(f'<li style="border-top: 1px solid rgba(242,241,239,.24)"><a href="{u}" style="display: block; padding: 18px 0; color: #F2F1EF; text-decoration: none; {DISP}; font-size: 26px">{a}</a></li>' for a, u in links)
    body = f'''
<section class="bg-waves" style="position: relative; color: #F2F1EF; min-height: 900px"><div style="position: absolute; inset: 0; background: rgba(13,14,15,.72)"></div>
<div style="position: relative; max-width: 1360px; margin: 0 auto; padding: 200px 80px 200px; display: flex; flex-wrap: wrap; gap: 64px 96px; align-items: flex-end">
<div style="flex: 6 1 480px; min-width: 0">
<p class="rv" style="--d: 0; margin: 0; {DISP}; font-size: clamp(140px, 22vw, 320px); line-height: .8; letter-spacing: -.04em; color: #A9BCC0">404</p>
<h1 class="rv" style="--d: 1; margin: 40px 0 0; {DISP}; font-size: clamp(40px, 4.6vw, 64px); line-height: 1.04">This page has gone the way of <i style="color: #8DAAAD">the wide lapel.</i></h1>
<p class="rv" style="--d: 2; margin: 24px 0 0; max-width: 460px; color: #C9C9C6">It may have moved, or it never existed. Try a search, or start with one of these.</p>
<form role="search" class="rv" style="--d: 3; display: flex; gap: 10px; margin-top: 36px; max-width: 520px"><label for="nf-q" style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Search</label><input id="nf-q" type="search" placeholder="Search the guide" style="{INPUT}; height: 56px; background: #F2F1EF"><button type="button" style="height: 56px; padding: 0 26px; border: 0; background: #8DAAAD; font: inherit; cursor: pointer">Search</button></form>
</div>
<ul class="rv" style="--d: 4; flex: 4 1 320px; min-width: 0; list-style: none; margin: 0; padding: 0; border-bottom: 1px solid rgba(242,241,239,.24)">{lk}</ul>
</div></section>'''
    open(f'{OUT}/NotFound.dc.html', 'w').write(page('Page not found, Old Money Style', body, h))

cart(3300); checkout(2600); confirmation(4000); wishlist(2600); account(2000); returns(3200)
shipping(2800); track(2000); sizeguide(2800); search(3000); helpc(3200); notfound(2300)
json.dump({'sample_bag': SAMPLE, 'wishlist': WISH, 'free_delivery_threshold_sample': FREE}, open('/home/claude/oms-app/content/pages/shop-samples.json', 'w'), indent=1)
print('shop ok')
