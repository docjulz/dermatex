import sys, html, json
B = 'https://serene-lightgray-gerbil-32.hostingersite.com/wp-content/uploads/'
E = html.escape
def esc(s): return s.replace('&', '&amp;') if '&amp;' not in s else s

def p(text, cls=None):
    if cls:
        return f'<!-- wp:paragraph {{"className":"{cls}"}} -->\n<p class="{cls}">{text}</p>\n<!-- /wp:paragraph -->\n'
    return f'<!-- wp:paragraph -->\n<p>{text}</p>\n<!-- /wp:paragraph -->\n'
def h(text, lvl=2):
    if lvl == 2:
        return f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{text}</h2>\n<!-- /wp:heading -->\n'
    return f'<!-- wp:heading {{"level":{lvl}}} -->\n<h{lvl} class="wp-block-heading">{text}</h{lvl}>\n<!-- /wp:heading -->\n'
def grp(cls, inner, align=None, tag=None, extra=None):
    import json
    a = {}
    if tag: a['tagName'] = tag
    if align: a['align'] = align
    if cls: a['className'] = cls
    lay = {"type":"constrained","wideSize":"1312px"} if tag == 'section' else {"type":"default"}
    a['layout'] = lay
    attrs = json.dumps(a, separators=(',', ':'))
    t = tag or 'div'
    classes = ' '.join(x for x in ['wp-block-group', 'alignwide' if align == 'wide' else '', cls] if x)
    return f'<!-- wp:group {attrs} -->\n<{t} class="{classes}">\n{inner}\n</{t}>\n<!-- /wp:group -->\n'
def section(band, inner, extra=''):
    return grp(f'dx-section is-style-band-{band}{extra}', grp('dx-stack', inner, align='wide'), tag='section')
def ul(items, cls):
    li = ''.join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->\n' for i in items)
    return f'<!-- wp:list {{"className":"{cls}"}} -->\n<ul class="wp-block-list {cls}">{li}</ul>\n<!-- /wp:list -->\n'.replace('</li>\n<!-- /wp:list-item -->\n</ul>', '</li>\n<!-- /wp:list-item -->\n</ul>')
def btn(label, href, cls=None):
    ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
    c = f' {{"className":"{cls}"}}' if cls else ''
    cc = f' {cls}' if cls else ''
    return f'<!-- wp:button{c} -->\n<div class="wp-block-button{cc}"><a class="wp-block-button__link wp-element-button" href="{href}"{ext}>{label}</a></div>\n<!-- /wp:button -->\n'
def btns(inner, cls=None):
    c = f' {{"className":"{cls}"}}' if cls else ''
    cc = f' {cls}' if cls else ''
    return f'<!-- wp:buttons{c} -->\n<div class="wp-block-buttons{cc}">\n{inner}</div>\n<!-- /wp:buttons -->\n'
def img(path, alt, cls=None, lightbox=True, size='large'):
    a = f'{{"sizeSlug":"{size}","linkDestination":"none"'
    if lightbox: a += ',"lightbox":{"enabled":true}'
    if cls: a += f',"className":"{cls}"'
    a += '}'
    c = f' {cls}' if cls else ''
    return f'<!-- wp:image {a} -->\n<figure class="wp-block-image size-{size}{c}"><img src="{B}{path}" alt="{alt}"/></figure>\n<!-- /wp:image -->\n'
def embed(vid, caption):
    url = f'https://www.youtube.com/watch?v={vid}'
    return (f'<!-- wp:embed {{"url":"{url}","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"}} -->\n'
            f'<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">\n{url}\n</div><figcaption class="wp-element-caption">{caption}</figcaption></figure>\n<!-- /wp:embed -->\n')
def compare(b, a, name, bid, aid):
    return (f'<!-- wp:dermatex/compare {{"beforeId":{bid},"beforeUrl":"{B}{b}","beforeAlt":"{name} before hair replacement","afterId":{aid},"afterUrl":"{B}{a}","afterAlt":"{name} after hair replacement","caption":"Drag to compare"}} /-->\n')
def faq(q, a, open_=False):
    o = ',"showContent":true' if open_ else ''
    oa = ' open' if open_ else ''
    return (f'<!-- wp:details {{"className":"dx-faq__item"{o}}} -->\n<details class="wp-block-details dx-faq__item"{oa}><summary>{q}</summary>\n'
            f'<!-- wp:paragraph -->\n<p>{a}</p>\n<!-- /wp:paragraph --></details>\n<!-- /wp:details -->\n')
def feature(n, title, text):
    return grp('dx-feature', p(n, 'dx-feature__num') + h(title, 3) + p(text))
def step(label, title, text):
    return grp('dx-step dx-stack', p(label, 'dx-eyebrow') + h(title, 3) + p(text))
def expect(title, text):
    return grp('dx-expect__item dx-stack', h(title, 3) + p(text))
def product(path, alt, eyebrow, title, text, link_label, href):
    body = grp('dx-product__body', p(eyebrow, 'dx-eyebrow') + h(title, 3) + p(text) + p(f'<a href="{href}">{link_label}</a>'))
    return grp('dx-product', img(path, alt) + body)
def review(text, name, src):
    return grp('dx-review', p(text, 'dx-review__quote') + p(f'<strong>{name}</strong>') + p(src, 'dx-note'))


BOOK = 'https://forms.vagaro.com/6b1ad4b65c46be81d230845f'
TEL = 'tel:+19493052661'

def hero_block(eyebrow, h1, lede, bgpath, kind='service'):
    text = (p('[dx_breadcrumb]', 'dx-crumbs') + (p(eyebrow, 'dx-eyebrow') if eyebrow else '') +
            f'<!-- wp:heading {{"level":1}} -->\n<h1 class="wp-block-heading">{h1}</h1>\n<!-- /wp:heading -->\n' +
            p(lede, 'dx-lede') +
            btns(btn('Book a Free Consultation', BOOK, 'is-style-gold') + btn('Call (949) 305-2661', TEL, 'is-style-outline')))
    bg = f'<!-- wp:image {{"sizeSlug":"full","linkDestination":"none","className":"dx-subhero__bg"}} -->\n<figure class="wp-block-image size-full dx-subhero__bg"><img src="{B}{bgpath}" alt=""/></figure>\n<!-- /wp:image -->\n'
    return grp(f'dx-subhero dx-subpage--{kind}', bg + grp('', grp('dx-subhero__text dx-stack', text), align='wide'), tag='section')

def strip_block(items):
    return grp('dx-strip', grp('', ul(items, 'dx-strip__list'), align='wide'), tag='section')

def sticky_block():
    sb = grp('dx-stickybar__row', grp('dx-stickybar__text', p('A private next step, whenever you’re ready.', 'dx-stickybar__title') + p('Free consultation · About one hour · Studio or Zoom', 'dx-stickybar__meta')) +
             p(f'<a href="{TEL}">(949) 305-2661</a>', 'dx-stickybar__phone') + btns(btn('Book a Free Consultation', BOOK, 'is-style-gold')), align='wide')
    return grp('dx-stickybar', sb, tag='section')

def contact_block():
    head = grp('dx-contact__head', grp('dx-stack', p('Let’s talk about you', 'dx-eyebrow') + h('Schedule your private consultation') +
                                       p('A free, private conversation. About one hour, in our Laguna Hills studio or by Zoom.')) +
               btns(btn('Book a Free Consultation', BOOK) + btn('Call (949) 305-2661', TEL, 'is-style-outline'), 'dx-contact__buttons'))
    info = grp('dx-contact__info',
               grp('dx-stack', p('Call the studio', 'dx-eyebrow') + p(f'<a href="{TEL}">(949) 305-2661</a>')) +
               grp('dx-stack', p('Visit Laguna Hills', 'dx-eyebrow') + p('<a href="https://maps.app.goo.gl/XzdoxBuNySrudMFd7">23201 Mill Creek Dr #225<br>Laguna Hills, CA 92653</a>')) +
               grp('dx-stack', p('Studio hours', 'dx-eyebrow') + p('Mon–Fri 9–6 · Sat 9–5<br>Sun closed')))
    return grp('dx-section is-style-band-canvas dx-contact', grp('dx-stack', head + info + p(f'<a href="{BOOK}">Virtual Zoom consult ↗</a>', 'dx-contact__zoom'), align='wide'), tag='section')

def split_block(band, eyebrow, title, body, who_label, who_items, imgpath, imgalt):
    left = grp('dx-stack', p(eyebrow, 'dx-eyebrow') + h(title) + p(body) + p(who_label, 'dx-eyebrow') + ul(who_items, 'dx-checks'))
    return section(band, grp('dx-grid dx-grid--2 dx-split', left + img(imgpath, imgalt, 'dx-split__img')))

def features_block(band, eyebrow, title, feats):
    g = grp('dx-grid dx-grid--4', ''.join(feature(f'0{i+1}', t, x) for i, (t, x) in enumerate(feats)))
    return section(band, p(eyebrow, 'dx-eyebrow') + h(title) + g)

def steps_block(band, steps_):
    g = grp('dx-grid dx-grid--4', ''.join(step(l, t, x) for l, t, x in steps_))
    return section(band, p('Four steps', 'dx-eyebrow') + h('A clear path, with you at the center.') + g)

def videos_block(band, vids_, title='See how it works.'):
    g = grp('dx-grid dx-grid--2', ''.join(embed(v, c) for v, c in vids_))
    return section(band, p('Watch', 'dx-eyebrow') + h(title) + g)

def expect_block(items):
    g = grp('dx-grid dx-grid--4', ''.join(expect(t, x) for t, x in items))
    return section('navy', p('What to expect', 'dx-eyebrow') + h('No surprises. Room for your questions.') +
                   p('Your specialist will explain what is typical for your plan. Details vary by person.') + g)

def cost_block(text):
    pricing = grp('dx-grid dx-grid--2 dx-pricing',
                  grp('dx-pricecard dx-stack', h('Priced to your plan', 3) + p(text)) +
                  grp('dx-stack', h('Understand the whole picture.', 3) + p('We’ll explain the available choices so you can make an informed decision, with no pressure.') +
                      btns(btn('Book a consultation for a personal quote', BOOK, 'is-style-gold')) + p('<a href="/how-it-works/">Read about cost and maintenance →</a>')))
    return section('soft', p('Investment &amp; maintenance', 'dx-eyebrow') + h('A clear conversation about cost.') + pricing)

def faq_block(items):
    f = grp('dx-faq', ''.join(faq(q, a, i == 0) for i, (q, a) in enumerate(items)))
    return section('white', p('Good questions', 'dx-eyebrow') + h('A little clarity, before we meet.') + f + p('<a href="/how-it-works/faq/">See all questions →</a>'))

def related_block(cards):
    r = grp(f'dx-grid dx-grid--{len(cards)}', ''.join(product(*c) for c in cards))
    return section('soft', p('Other ways / Personal choices', 'dx-eyebrow') + h('Keep your options open.') + r)

def reviews_block(revs_):
    r = grp('dx-grid dx-grid--3', ''.join(review(*x) for x in revs_))
    return section('canvas', p('Client voices', 'dx-eyebrow') + h('A more personal kind of care.') + r + p('<a href="/reviews/">Read more reviews →</a>'))

MEN = ('2022/02/virtual-reality-mens-hair-replacement-orange-county-california.jpg', 'Man with a natural-looking hairline')
WOMEN = ('2024/05/womens-hair-extensions-laguna-hills.jpg', 'Woman with long natural hair')
SMP = ('2025/07/smp-scalp-micropigmentation-laguna-hills-ca.jpg', 'Smiling man with a natural hairline')
WIG = ('2021/09/human-hair-wigs-orange-county.jpg', 'Woman with a natural-looking human hair wig')
def card(kind, title, text, href):
    path, alt = kind
    return (path, alt, 'Explore your options', title, text, 'Explore this service →', href)


# ---- informational pages ----
import re
def slug(t): return re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')
def hx(text, anchor, lvl=2):
    a = f'{{"anchor":"{anchor}"}}' if lvl == 2 else f'{{"level":{lvl},"anchor":"{anchor}"}}'
    return f'<!-- wp:heading {a} -->\n<h{lvl} class="wp-block-heading" id="{anchor}">{text}</h{lvl}>\n<!-- /wp:heading -->\n'
def info_main(eyebrow, title, paras, toc):
    main = grp('dx-info-main dx-stack', p('[dx_reading_time]', 'dx-meta-line') + p(eyebrow, 'dx-eyebrow') + h(title) + ''.join(p(x) for x in paras))
    cta = grp('dx-aside-cta', h('You don’t have to figure it out alone.', 3) + p('Bring your questions to a free, private consultation.') + btns(btn('Book a Free Consultation', BOOK, 'is-style-gold')))
    aside = grp('dx-info-aside', grp('dx-tocnav', p('On this page', 'dx-eyebrow') + ul([f'<a href="#{slug(t)}">{t}</a>' for t in toc], 'dx-tocnav__list') + cta))
    return section('canvas', grp('dx-info-layout', main + aside))
def takeaways(items):
    return section('soft', p('The short version', 'dx-eyebrow') + h('Key takeaways') + ul(items, 'dx-bullets'))
def prose(sections, callout=None, numbered=True):
    out = ''
    for i, (t, paras) in enumerate(sections):
        out += grp('dx-prose__section dx-stack', (p(f'0{i+1} / {t}', 'dx-eyebrow') if numbered else '') + hx(t, slug(t)) + ''.join(p(x) for x in paras))
        if callout and i == callout[0]:
            out += grp('dx-callout', h(callout[1], 3) + p(callout[2]))
    return section('white', grp('dx-prose dx-prose--sections', out))
def table(eyebrow, title, intro, head, rows):
    th = ''.join(f'<th>{x}</th>' for x in head)
    tb = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    t = f'<!-- wp:table {{"className":"dx-table"}} -->\n<figure class="wp-block-table dx-table"><table class="has-fixed-layout"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></figure>\n<!-- /wp:table -->\n'
    return section('canvas', p(eyebrow, 'dx-eyebrow') + h(title) + p(intro) + t + p('Swipe horizontally to compare all columns →', 'dx-swipe-hint'))
def faq_groups(groups, band='white'):
    inner = ''
    for gi, (gt, items) in enumerate(groups):
        inner += h(gt, 3) + grp('dx-faq', ''.join(faq(q, a, gi == 0 and i == 0) for i, (q, a) in enumerate(items)))
    return section(band, p('Good questions', 'dx-eyebrow') + h('A little clarity, before we meet.') + inner)

def download_band(href, kind, title, text, meta):
    """kind: 'compact' (light strip under the takeaways) or 'full' (navy band)."""
    a = f'<a class="wp-block-button__link wp-element-button" href="{href}" target="_blank" rel="noopener">Download the guide (PDF)</a>'
    b = f'<!-- wp:buttons -->\n<div class="wp-block-buttons"><!-- wp:button {{"className":"is-style-gold"}} -->\n<div class="wp-block-button is-style-gold">{a}</div>\n<!-- /wp:button --></div>\n<!-- /wp:buttons -->\n'
    if kind == 'compact':
        return section('canvas', grp('dx-download dx-download--compact', grp('dx-download__text', p(f'<strong>{title}</strong> {text}')) + grp('dx-download__action', b + p(meta, 'dx-note'))))
    return section('navy', grp('dx-download dx-stack', p('Take it with you', 'dx-eyebrow') + h(title) + p(text) + b + p(meta, 'dx-note')))

def related_cards(cards):
    return section('soft', p('Keep exploring', 'dx-eyebrow') + h('A little more guidance.') + grp(f'dx-grid dx-grid--{len(cards)}', ''.join(product(*c) for c in cards)))
def rcard(path, alt, eyebrow, title, text, href, label='Read more →'):
    return (path, alt, eyebrow, title, text, label, href)

# ---- forms / contact ----
FORM_ID = 11771
def shortcode(sc):
    return f'<!-- wp:shortcode -->\n{sc}\n<!-- /wp:shortcode -->\n'
def form_block(band, eyebrow, title, intro, side=''):
    left = grp('dx-stack', p(eyebrow, 'dx-eyebrow') + h(title) + p(intro) + side)
    right = grp('dx-form dx-stack', shortcode(f'[forminator_form id="{FORM_ID}"]'))
    return section(band, grp('dx-grid dx-grid--2 dx-split', left + right))
def info_cards():
    return section('canvas', grp('dx-contact__info',
        grp('dx-stack', p('Call the studio', 'dx-eyebrow') + p(f'<a href="{TEL}">(949) 305-2661</a>')) +
        grp('dx-stack', p('Visit Laguna Hills', 'dx-eyebrow') + p('<a href="https://maps.app.goo.gl/XzdoxBuNySrudMFd7">23201 Mill Creek Dr #225<br>Laguna Hills, CA 92653</a>')) +
        grp('dx-stack', p('Studio hours', 'dx-eyebrow') + p('Mon–Fri 9:00am–6:00pm<br>Sat 9:00am–5:00pm<br>Sun closed'))))
def map_block():
    src = 'https://www.google.com/maps?q=23201+Mill+Creek+Dr+%23225,+Laguna+Hills,+CA+92653&amp;output=embed'
    html = f'<iframe title="Map of Dermatex Hair Replacement in Laguna Hills" src="{src}" width="100%" height="380" style="border:0;border-radius:16px" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>'
    return section('white', p('Find us', 'dx-eyebrow') + h('A private studio in Laguna Hills.') + f'<!-- wp:html -->\n{html}\n<!-- /wp:html -->\n')
