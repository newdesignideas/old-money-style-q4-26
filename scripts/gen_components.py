import json
src = open('/home/claude/scripts/gen_content.py').read()
exec(src.split('# =====================================================================\n# 1. Pillar')[0])
B6 = lambda k: f'/_blob/{X[k]}'

def child(title, body, props, js, w, h):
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
body{{margin:0}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{json.dumps({**props, "$preview": {"width": w, "height": h}}, ensure_ascii=False).replace("'", "&#39;")}'>
{js}
</script>
</body>
</html>
'''

# ------------------------------------------------------------------ Slideshow
SLIDES = [
 {'img': B6('mist'), 'meta': '01 · Tailoring', 'title': 'The navy blazer', 'text': 'Hopsack or serge, natural shoulders, horn buttons.', 'href': '#'},
 {'img': B6('dunes'), 'meta': '02 · Knitwear', 'title': 'The Shetland crewneck', 'text': 'Brushed wool that looks better every year.', 'href': '#'},
 {'img': B6('gull'), 'meta': '03 · Shirts', 'title': 'The oxford button-down', 'text': 'Heavy cloth, an unlined collar that rolls.', 'href': '#'},
 {'img': B6('boulders'), 'meta': '04 · Shoes', 'title': 'The penny loafer', 'text': 'Brown or burgundy, resoled rather than replaced.', 'href': '#'},
 {'img': B6('path'), 'meta': '05 · Summer', 'title': 'The linen shirt', 'text': 'A little loose, never ironed flat.', 'href': '#'},
 {'img': B6('waves'), 'meta': '06 · Outerwear', 'title': 'The waxed jacket', 'text': 'Rewax once a year and it outlasts you.', 'href': '#'}]
slideshow_body = f'''<section aria-roledescription="carousel" aria-label="{{{{heading}}}}" style="font-family: 'Anglecia Text', Georgia, serif; color: {{{{fg}}}}; background: {{{{bg}}}}; padding: {{{{pad}}}}">
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 24px 48px">
<h2 style="margin: 0; {DISP}; font-size: clamp(40px, 5vw, 72px); line-height: 1">{{{{heading}}}} <i style="color: {{{{accent}}}}">{{{{italic}}}}</i></h2>
<div style="display: flex; align-items: center; gap: 16px">
<span aria-live="polite" style="{DISP}; font-size: 20px; color: {{{{muted}}}}; min-width: 84px; text-align: right">{{{{counter}}}}</span>
<button type="button" onClick="{{{{prev}}}}" aria-label="Previous slide" style="width: 52px; height: 52px; border: 1px solid {{{{fg}}}}; background: transparent; color: {{{{fg}}}}; cursor: pointer; display: flex; align-items: center; justify-content: center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="square" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
<button type="button" onClick="{{{{next}}}}" aria-label="Next slide" style="width: 52px; height: 52px; border: 1px solid {{{{fg}}}}; background: transparent; color: {{{{fg}}}}; cursor: pointer; display: flex; align-items: center; justify-content: center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="square" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>
</div>
</div>
<div ref="{{{{setTrack}}}}" onScroll="{{{{onScroll}}}}" tabindex="0" aria-label="Slides, scroll sideways" style="display: flex; gap: 24px; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; margin-top: 48px; padding-bottom: 4px; overscroll-behavior-x: contain">
<sc-if value="{{{{isCards}}}}" hint-placeholder-val="{{{{true}}}}">
<sc-for list="{{{{slides}}}}" as="s" hint-placeholder-count="4">
<a href="{{{{s.href}}}}" aria-roledescription="slide" aria-label="{{{{s.label}}}}" style="flex: 0 0 min(400px, 84%); scroll-snap-align: start; text-decoration: none; color: inherit; display: block">
<div style="height: 500px; overflow: hidden; background: #E4E3E0"><img src="{{{{s.img}}}}" alt="" style="width: 100%; height: 100%; object-fit: cover; display: block"></div>
<p style="margin: 20px 0 0; font-size: 14px; font-style: italic; color: {{{{muted}}}}">{{{{s.meta}}}}</p>
<h3 style="margin: 8px 0 0; {DISP}; font-size: 30px; line-height: 36px">{{{{s.title}}}}</h3>
<p style="margin: 8px 0 0; font-size: 16px; line-height: 26px; color: {{{{soft}}}}">{{{{s.text}}}}</p>
</a>
</sc-for>
</sc-if>
<sc-if value="{{{{isFull}}}}" hint-placeholder-val="{{{{false}}}}">
<sc-for list="{{{{slides}}}}" as="s" hint-placeholder-count="3">
<a href="{{{{s.href}}}}" aria-roledescription="slide" aria-label="{{{{s.label}}}}" style="flex: 0 0 100%; scroll-snap-align: start; position: relative; height: 640px; overflow: hidden; text-decoration: none; color: #F2F1EF; display: block; background: #0D0E0F">
<img src="{{{{s.img}}}}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover">
<div style="position: absolute; inset: 0; background: linear-gradient(0deg, rgba(13,14,15,.82) 0%, rgba(13,14,15,.2) 60%, rgba(13,14,15,0) 100%)"></div>
<div style="position: absolute; left: 6%; right: 6%; bottom: 56px; max-width: 620px">
<p style="margin: 0; font-size: 14px; font-style: italic; color: #A9BCC0">{{{{s.meta}}}}</p>
<h3 style="margin: 12px 0 0; {DISP}; font-size: clamp(40px, 5vw, 72px); line-height: 1">{{{{s.title}}}}</h3>
<p style="margin: 16px 0 0; font-size: 18px; line-height: 30px; color: #C9C9C6">{{{{s.text}}}}</p>
</div>
</a>
</sc-for>
</sc-if>
</div>
<div aria-hidden="true" style="height: 1px; background: {{{{line}}}}; margin-top: 32px; position: relative"><div style="{{{{bar}}}}"></div></div>
</section>'''
slideshow_js = '''class Component extends DCLogic {
constructor(p) { super(p); this.state = { i: 0 }; this.el = null; }
step() { const el = this.el; if (!el || !el.firstElementChild) return el ? el.clientWidth : 0; return el.firstElementChild.getBoundingClientRect().width + 24; }
renderVals() {
const slides = this.props.slides ?? ''' + json.dumps(SLIDES) + ''';
const variant = this.props.variant ?? 'cards';
const dark = this.props.dark === true || this.props.dark === 'true';
const n = slides.length, i = this.state.i;
const pad = (x) => String(x).padStart(2, '0');
const go = (d) => { if (this.el) this.el.scrollBy({ left: d * this.step(), behavior: 'smooth' }); };
return {
heading: this.props.heading ?? 'The pieces,', italic: this.props.italic ?? 'one by one',
fg: dark ? '#F2F1EF' : '#0D0E0F', bg: dark ? '#0D0E0F' : 'transparent', pad: dark ? '96px 6%' : '0',
muted: dark ? '#9FA1A3' : '#5D5F61', soft: dark ? '#C9C9C6' : '#2A2C2E', accent: dark ? '#8DAAAD' : '#384A51', line: dark ? '#2C2F32' : '#CFCECB',
setTrack: (el) => { this.el = el; },
onScroll: () => { const w = this.step(); if (!w) return; const k = Math.max(0, Math.min(n - 1, Math.round(this.el.scrollLeft / w))); if (k !== this.state.i) this.setState({ i: k }); },
prev: () => go(-1), next: () => go(1),
counter: pad(i + 1) + ' / ' + pad(n),
bar: 'position: absolute; left: 0; top: -1px; height: 3px; background: ' + (dark ? '#8DAAAD' : '#0D0E0F') + '; width: ' + ((i + 1) / n * 100) + '%; transition: width .6s cubic-bezier(.22,1,.36,1)',
isCards: variant !== 'full', isFull: variant === 'full',
slides: slides.map((s, k) => Object.assign({ href: '#' }, s, { label: (k + 1) + ' of ' + n + ': ' + s.title }))
};
}
}'''
open(f'{OUT}/Slideshow.dc.html', 'w').write(child('Slideshow', slideshow_body,
 {'slides': {'editor': None}, 'variant': {'editor': 'enum', 'options': ['cards', 'full'], 'default': 'cards'}, 'dark': {'editor': 'boolean', 'default': False}, 'heading': {'editor': 'text', 'default': 'The pieces,'}, 'italic': {'editor': 'text', 'default': 'one by one'}},
 slideshow_js, 1280, 760))

# ------------------------------------------------------------------ Panel accordion
ACC = [
 {'title': 'Spring', 'sub': 'Light layers, first linen', 'img': B6('dunes'), 'text': 'The coat comes off and the knitwear gets lighter. Cotton crewnecks, the first linen shirt, chinos instead of flannel.', 'list': ['Cotton crewneck', 'Oxford shirt', 'Stone chinos', 'Suede chukkas']},
 {'title': 'Summer', 'sub': 'Linen, navy and white', 'img': B6('path'), 'text': 'Everything can get wet and nothing needs ironing twice. A sweater over the shoulders for the evening wind.', 'list': ['Linen shirt', 'Navy shorts', 'Navy Shetland', 'Boat shoes']},
 {'title': 'Autumn', 'sub': 'Tweed and texture', 'img': B6('boulders'), 'text': 'The best season for the old money wardrobe. Tweed, cords and Shetland, all in the colours of the hedgerow.', 'list': ['Tweed jacket', 'Shetland crewneck', 'Cord trousers', 'Brown brogues']},
 {'title': 'Winter', 'sub': 'Flannel and wool', 'img': B6('mist'), 'text': 'Heavier cloth and darker tones. The camel overcoat earns its keep, and flannel finally makes sense.', 'list': ['Camel overcoat', 'Grey flannels', 'Cable knit', 'Leather gloves']}]
acc_body = f'''<section style="font-family: 'Anglecia Text', Georgia, serif; color: #0D0E0F; font-size: 17px; line-height: 30px">
<h2 style="margin: 0 0 56px; {DISP}; font-size: clamp(44px, 5.4vw, 80px); line-height: .98">{{{{heading}}}} <i style="color: #384A51">{{{{italic}}}}</i></h2>
<div style="border-bottom: 1px solid #0D0E0F">
<sc-for list="{{{{items}}}}" as="r" hint-placeholder-count="4">
<div style="border-top: 1px solid #0D0E0F">
<h3 style="margin: 0"><button type="button" onClick="{{{{r.toggle}}}}" aria-expanded="{{{{r.expanded}}}}" style="width: 100%; display: grid; grid-template-columns: 56px minmax(0, 1fr) auto 52px; gap: 24px; align-items: center; padding: 28px 0; border: 0; background: transparent; color: inherit; font: inherit; cursor: pointer; text-align: left">
<span style="{DISP}; font-size: 20px; color: #5C6F7F">{{{{r.n}}}}</span>
<span style="{{{{r.titleStyle}}}}">{{{{r.title}}}}</span>
<span style="font-size: 15px; font-style: italic; color: #5D5F61">{{{{r.sub}}}}</span>
<span aria-hidden="true" style="position: relative; width: 52px; height: 52px; border: 1px solid #0D0E0F; border-radius: 999px; transition: transform .6s cubic-bezier(.22,1,.36,1); {{{{r.iconStyle}}}}"><span style="position: absolute; left: 16px; right: 16px; top: 25px; height: 1px; background: currentColor"></span><span style="position: absolute; top: 16px; bottom: 16px; left: 25px; width: 1px; background: currentColor"></span></span>
</button></h3>
<div style="display: grid; transition: grid-template-rows .9s cubic-bezier(.22,1,.36,1); {{{{r.rows}}}}">
<div style="overflow: hidden; min-height: 0">
<div style="display: flex; flex-wrap: wrap; gap: 32px 64px; padding: 8px 0 56px 80px; align-items: flex-start">
<div style="flex: 6 1 400px; min-width: 0; height: 480px; overflow: hidden; transition: clip-path 1.1s cubic-bezier(.22,1,.36,1) .1s; {{{{r.clip}}}}"><img src="{{{{r.img}}}}" alt="" style="width: 100%; height: 100%; object-fit: cover; display: block"></div>
<div style="flex: 4 1 280px; min-width: 0">
<p style="margin: 0; color: #2A2C2E">{{{{r.text}}}}</p>
<ul style="list-style: none; margin: 28px 0 0; padding: 0; border-bottom: 1px solid #CFCECB"><sc-for list="{{{{r.list}}}}" as="x" hint-placeholder-count="4"><li style="padding: 12px 0; border-top: 1px solid #CFCECB; font-size: 16px">{{{{x.t}}}}</li></sc-for></ul>
</div>
</div>
</div>
</div>
</div>
</sc-for>
</div>
</section>'''
acc_js = '''class Component extends DCLogic {
constructor(p) { super(p); this.state = { open: 0 }; }
renderVals() {
const items = this.props.items ?? ''' + json.dumps(ACC) + ''';
const o = this.state.open;
return {
heading: this.props.heading ?? 'Four seasons', italic: this.props.italic ?? 'of the capsule',
items: items.map((r, i) => ({
n: String(i + 1).padStart(2, '0'), title: r.title, sub: r.sub, img: r.img, text: r.text, list: (r.list || []).map((t) => ({ t })),
expanded: o === i ? 'true' : 'false',
toggle: () => this.setState({ open: o === i ? -1 : i }),
rows: 'grid-template-rows: ' + (o === i ? '1fr' : '0fr'),
clip: 'clip-path: ' + (o === i ? 'inset(0 0 0 0)' : 'inset(0 0 100% 0)'),
iconStyle: o === i ? 'transform: rotate(135deg); background: #0D0E0F; color: #F2F1EF' : 'transform: rotate(0deg)',
titleStyle: "font-family: 'Anglecia Display', Georgia, serif; font-size: clamp(36px, 5vw, 72px); line-height: 1; transition: color .4s; " + (o === i ? 'font-style: italic; color: #263344' : '')
}))
};
}
}'''
open(f'{OUT}/Accordion.dc.html', 'w').write(child('Panel accordion', acc_body,
 {'items': {'editor': None}, 'heading': {'editor': 'text', 'default': 'Four seasons'}, 'italic': {'editor': 'text', 'default': 'of the capsule'}},
 acc_js, 1280, 1100))

# ------------------------------------------------------------------ FAQ
FAQS = [
 {'q': 'Is the checklist really free?', 'a': 'Yes. You get it by joining the Sunday letter, and you can unsubscribe with one click whenever you like.'},
 {'q': 'Do I have to buy everything on it?', 'a': 'No. Most readers already own half of it. The checklist helps you see the gaps, so you buy three good things instead of ten average ones.'},
 {'q': 'Why three budgets?', 'a': 'Good taste is not a price bracket. For every piece we name a sensible first buy, a step up, and an investment that lasts decades.'},
 {'q': 'Do you sell the clothes?', 'a': 'No. We recommend pieces and link to the retailers who sell them. Some links earn us a commission, which never decides what we recommend.'},
 {'q': 'Is it for men or women?', 'a': 'Both. The checklist has a menswear page and a womenswear page, built on the same principles.'}]
faq_body = f'''<section style="font-family: 'Anglecia Text', Georgia, serif; color: {{{{fg}}}}; font-size: 17px; line-height: 30px; display: flex; flex-wrap: wrap; gap: 48px 96px; align-items: flex-start">
<div style="flex: 4 1 300px; min-width: 0">
<h2 style="margin: 0; {DISP}; font-size: clamp(44px, 5vw, 72px); line-height: 1">{{{{heading}}}} <i style="color: {{{{accent}}}}">{{{{italic}}}}</i></h2>
<p style="margin: 24px 0 0; color: {{{{soft}}}}; max-width: 360px">{{{{intro}}}}</p>
</div>
<div style="flex: 7 1 520px; min-width: 0; border-bottom: 1px solid {{{{line}}}}">
<sc-for list="{{{{items}}}}" as="f" hint-placeholder-count="5">
<div style="border-top: 1px solid {{{{line}}}}">
<h3 style="margin: 0"><button type="button" onClick="{{{{f.toggle}}}}" aria-expanded="{{{{f.expanded}}}}" style="width: 100%; display: flex; justify-content: space-between; align-items: center; gap: 24px; padding: 26px 0; border: 0; background: transparent; color: inherit; font: inherit; cursor: pointer; text-align: left">
<span style="{DISP}; font-size: 26px; line-height: 34px">{{{{f.q}}}}</span>
<span aria-hidden="true" style="position: relative; flex: 0 0 20px; height: 20px; transition: transform .5s cubic-bezier(.22,1,.36,1); {{{{f.icon}}}}"><span style="position: absolute; left: 0; right: 0; top: 10px; height: 1px; background: currentColor"></span><span style="position: absolute; top: 0; bottom: 0; left: 10px; width: 1px; background: currentColor"></span></span>
</button></h3>
<div style="display: grid; transition: grid-template-rows .7s cubic-bezier(.22,1,.36,1); {{{{f.rows}}}}"><div style="overflow: hidden; min-height: 0"><p style="margin: 0; padding: 0 64px 28px 0; color: {{{{soft}}}}">{{{{f.a}}}}</p></div></div>
</div>
</sc-for>
</div>
</section>'''
faq_js = '''class Component extends DCLogic {
constructor(p) { super(p); this.state = { open: { 0: true } }; }
renderVals() {
const items = this.props.items ?? ''' + json.dumps(FAQS) + ''';
const dark = this.props.dark === true || this.props.dark === 'true';
const o = this.state.open;
return {
heading: this.props.heading ?? 'Questions,', italic: this.props.italic ?? 'answered', intro: this.props.intro ?? 'Anything else, write to us at [hello@oldmoney.style].',
fg: dark ? '#F2F1EF' : '#0D0E0F', soft: dark ? '#C9C9C6' : '#2A2C2E', accent: dark ? '#8DAAAD' : '#384A51', line: dark ? 'rgba(242,241,239,.24)' : '#CFCECB',
items: items.map((f, i) => ({ q: f.q, a: f.a, expanded: o[i] ? 'true' : 'false', rows: 'grid-template-rows: ' + (o[i] ? '1fr' : '0fr'), icon: o[i] ? 'transform: rotate(45deg)' : '',
toggle: () => this.setState({ open: Object.assign({}, o, { [i]: !o[i] }) }) }))
};
}
}'''
open(f'{OUT}/Faq.dc.html', 'w').write(child('FAQ', faq_body,
 {'items': {'editor': None}, 'dark': {'editor': 'boolean', 'default': False}, 'heading': {'editor': 'text', 'default': 'Questions,'}, 'italic': {'editor': 'text', 'default': 'answered'}, 'intro': {'editor': 'text', 'default': 'Anything else, write to us at [hello@oldmoney.style].'}},
 faq_js, 1280, 760))
print('components ok')
