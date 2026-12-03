import sys, html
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
    c = f' {{"className":"{cls}"}}' if cls else ''
    cc = f' {cls}' if cls else ''
    return f'<!-- wp:button{c} -->\n<div class="wp-block-button{cc}"><a class="wp-block-button__link wp-element-button" href="{href}">{label}</a></div>\n<!-- /wp:button -->\n'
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

BOOK = '/consultation/'
TEL = 'tel:+19493052661'
out = ''

# 1 hero
hero_inner = grp('', '', align='wide')  # placeholder, replaced below
text = (p('[dx_breadcrumb]', 'dx-crumbs') + p('Men’s hair replacement', 'dx-eyebrow') +
        '<!-- wp:heading {"level":1} -->\n<h1 class="wp-block-heading">Men’s Hair Replacement in Orange County</h1>\n<!-- /wp:heading -->\n' +
        p('Custom, non-surgical hair systems made with natural human hair and matched to your color, density and style. Private consultations in Laguna Hills.', 'dx-lede') +
        btns(btn('Book a Consultation', BOOK, 'is-style-gold') + btn('Call (949) 305-2661', TEL, 'is-style-outline')))
bg = f'<!-- wp:image {{"sizeSlug":"full","linkDestination":"none","className":"dx-subhero__bg"}} -->\n<figure class="wp-block-image size-full dx-subhero__bg"><img src="{B}2023/09/mm1.jpg" alt=""/></figure>\n<!-- /wp:image -->\n'
out += grp('dx-subhero dx-subpage--service', bg + grp('', grp('dx-subhero__text dx-stack', text), align='wide'), tag='section')

# 2 trust strip
out += grp('dx-strip', grp('', ul(['Serving Orange County since 1986', 'Free private consultation', 'Non-surgical, custom-made'], 'dx-strip__list'), align='wide'), tag='section')

# 3 sticky bar
sb = grp('dx-stickybar__row', grp('dx-stickybar__text', p('A private next step, whenever you’re ready.', 'dx-stickybar__title') + p('Free consultation · About one hour · Studio or Zoom', 'dx-stickybar__meta')) +
         p(f'<a href="{TEL}">(949) 305-2661</a>', 'dx-stickybar__phone') + btns(btn('Book a Consultation', BOOK, 'is-style-gold')), align='wide')
out += grp('dx-stickybar', sb, tag='section')

# 4 intro split
left = grp('dx-stack', p('Virtual Reality custom systems', 'dx-eyebrow') + h('A natural look, made for you.') +
           p('Each Virtual Reality system is individually customized and made with natural human hair, so it can match the color, density and angle of your own. It is a non-surgical option for men of all ages and hair types.') +
           p('Who it’s for', 'dx-eyebrow') +
           ul(['Men with male pattern baldness', 'Men with thinning hair', 'Men with medically related hair loss', 'Anyone who wants a natural result without surgery'], 'dx-checks'))
split = grp('dx-grid dx-grid--2 dx-split', left + img('2022/02/virtual-reality-mens-hair-replacement-orange-county-california.jpg', 'Man with a natural-looking hairline', 'dx-split__img'))
out += section('canvas', split)

# 5 features
feats = grp('dx-grid dx-grid--4',
            feature('01', 'Matched to you', 'Color, density and hairline angle matched to your own hair.') +
            feature('02', 'Natural human hair', 'Euro-textured human hair for a natural look and feel.') +
            feature('03', 'Comfortable all day', 'Designed for comfort and cool breathability in everyday wear.') +
            feature('04', 'Made for active life', 'Built for work, workouts, swimming, skiing and everything in between.'))
out += section('soft', p('Made personal', 'dx-eyebrow') + h('Made to look and feel like your own.') + feats)

# 6 two systems
prods = grp('dx-grid dx-grid--2',
            product('2022/02/virtual-reality-mens-hair-replacement-orange-county-california.jpg', 'Man with a natural-looking hairline', 'Custom system', 'Virtual Reality',
                    'Our custom system for adjusting length, density or overall style, from traditional cuts to modern ones like a high fade quiff, undercut, pompadour or textured cut.', 'Ask about Virtual Reality →', BOOK) +
            product('2024/05/hairskeen-mens-hair-patch-toupee-orange-county-california.jpg', 'Man with a natural-looking hairstyle', 'Custom system', 'HairSkeen',
                    'Custom European hair replacement technology, made for a natural look and a comfortable fit.', 'Ask about HairSkeen →', BOOK))
out += section('white', p('Two custom options', 'dx-eyebrow') + h('Virtual Reality and HairSkeen.') +
               p('Your specialist will walk you through both and recommend what suits your hair, lifestyle and goals.') + prods)

# 7 steps
steps = grp('dx-grid dx-grid--4',
            step('01 / Consultation', 'Start with a conversation', 'A private, one-hour conversation about your hair loss, goals and options. In studio or by Zoom.') +
            step('02 / Design &amp; match', 'Customized to you', 'Your system is individually made to match your natural color, texture and style.') +
            step('03 / Fit &amp; style', 'Blended with your hair', 'It is fitted and styled so it blends with your existing hair.') +
            step('04 / Ongoing care', 'Keep it looking fresh', 'Regular maintenance keeps your look sharp. Many clients visit about as often as they get a haircut.'))
out += section('canvas', p('Four steps', 'dx-eyebrow') + h('A clear path, with you at the center.') + steps)

# 8 videos
vids = grp('dx-grid dx-grid--2',
           embed('o_h719bw8Yo', 'Men’s non-surgical hair replacement at Dermatex') +
           embed('GEDwGAkejqU', 'Ron Stark at Dermatex: men’s hair loss solutions'))
out += section('white', p('Watch', 'dx-eyebrow') + h('See how it works.') + vids)

# 9 expect
exp = grp('dx-grid dx-grid--4',
          expect('Appointment length', 'Your consultation takes about one hour, in studio or by Zoom.') +
          expect('Maintenance', 'Many clients visit about as often as they get a haircut. Your specialist sets a schedule that fits you.') +
          expect('Longevity', 'We’ll explain how long your system is designed to last and how care affects it.') +
          expect('Everyday care', 'Swimming, working out and sweating are part of life. We’ll show you how to care for your system.'))
out += section('navy', p('What to expect', 'dx-eyebrow') + h('No surprises. Room for your questions.') +
               p('Your specialist will explain what is typical for your system. Details vary by person.') + exp)

# 10 results
cards = grp('dx-grid dx-grid--2',
            grp('dx-card dx-resultcard', compare('2026/12/spencer-before.jpg', '2026/12/spencer-after.jpg', 'Spencer', 11742, 11743) + h('Spencer', 3) + p('Non-surgical hair replacement · Laguna Hills')) +
            grp('dx-card dx-resultcard', compare('2026/12/shane-before.jpg', '2026/12/shane-after.jpg', 'Shane', 11747, 11748) + h('Shane', 3) + p('Non-surgical hair replacement · Laguna Hills')))
out += section('canvas', p('Real people', 'dx-eyebrow') + h('See the difference for yourself.') + cards +
               p('Photos of Dermatex clients. Individual results vary.', 'dx-note') + p('<a href="/journal/stories/">See more client stories →</a>'))

# 11 cost
pricing = grp('dx-grid dx-grid--2 dx-pricing',
              grp('dx-pricecard dx-stack', h('Priced to your plan', 3) + p('Every system is custom-made, so cost depends on your plan. We’ll go over it with you at your consultation, including ongoing maintenance.')) +
              grp('dx-stack', h('Understand the whole picture.', 3) + p('We’ll explain the available choices so you can make an informed decision, with no pressure.') +
                  btns(btn('Book a consultation for a personal quote', BOOK, 'is-style-gold')) + p('<a href="/how-it-works/cost-and-maintenance/">Read about cost and maintenance →</a>')))
out += section('soft', p('Investment &amp; maintenance', 'dx-eyebrow') + h('A clear conversation about cost.') + pricing)

# 12 reviews
revs = grp('dx-grid dx-grid--3',
           review('Felt at ease, with an honest opinion and no pressure to buy.', 'Phil S.', 'Yelp review') +
           review('Friendly staff and great service. Would recommend to anyone dealing with hair loss.', 'Felisha S.', 'Yelp review') +
           review('Chose Dermatex for the professional staff, no pressure and a reasonable price.', 'Gayley L.', 'Yelp review'))
out += section('canvas', p('Client voices', 'dx-eyebrow') + h('A more personal kind of care.') + revs + p('<a href="/journal/reviews/">Read more reviews →</a>'))

# 13 faq
faqs = grp('dx-faq',
           faq('Can it get wet?', 'Yes. Swimming, working out and sweating are part of everyday life for our clients. Your specialist will explain how to care for your system.', True) +
           faq('How long does it last?', 'Your specialist will explain how long your system is designed to last and how regular maintenance keeps it looking its best.') +
           faq('Do I need to come in often?', 'Many clients visit about as often as they get a haircut. We’ll set a schedule that fits you.') +
           faq('Does hair replacement really work?', 'Yes. Dermatex has been helping Orange County clients since 1986, and many have shared their results in our stories and reviews.') +
           faq('What is the best hair replacement option for me?', 'Every client is different. At your private consultation we’ll talk through your options and give our recommendation.') +
           faq('What is the most effective treatment for hair loss?', 'For moderate to severe hair loss, or for younger men whose hair loss is progressing, non-surgical hair replacement is often the most effective option. A consultation can help you decide.') +
           faq('How do I get a personal quote?', 'Book a consultation. We’ll explain the available choices and the cost for your plan.'))
out += section('white', p('Good questions', 'dx-eyebrow') + h('A little clarity, before we meet.') + faqs + p('<a href="/how-it-works/faq/">See all questions →</a>'))

# 14 related
rel = grp('dx-grid dx-grid--3',
          product('2024/05/womens-hair-extensions-laguna-hills.jpg', 'Woman with long natural hair', 'Explore your options', 'Women’s Hair Replacement', 'Virtuesse, DermaStrand additions, extensions and more.', 'Explore this service →', '/services/womens-hair-replacement/') +
          product('2025/07/smp-scalp-micropigmentation-laguna-hills-ca.jpg', 'Smiling man with a natural hairline', 'Explore your options', 'Scalp Micropigmentation', 'A cosmetic option for the look of a closer-cropped style.', 'Explore this service →', '/services/scalp-micropigmentation/') +
          product('2021/09/human-hair-wigs-orange-county.jpg', 'Woman with a natural-looking human hair wig', 'Explore your options', 'Medical &amp; Chemo Wigs', 'Gentle, personal guidance for hair loss from medical causes.', 'Explore this service →', '/services/medical-wigs/'))
out += section('soft', p('Other ways / Personal choices', 'dx-eyebrow') + h('Keep your options open.') + rel)

# 15 contact
head = grp('dx-contact__head', grp('dx-stack', p('Let’s talk about you', 'dx-eyebrow') + h('Schedule your private consultation') +
                                   p('A free, private conversation. About one hour, in our Laguna Hills studio or by Zoom.')) +
           btns(btn('Book a Consultation', BOOK) + btn('Call (949) 305-2661', TEL, 'is-style-outline'), 'dx-contact__buttons'))
info = grp('dx-contact__info',
           grp('dx-stack', p('Call the studio', 'dx-eyebrow') + p(f'<a href="{TEL}">(949) 305-2661</a>')) +
           grp('dx-stack', p('Visit Laguna Hills', 'dx-eyebrow') + p('<a href="https://maps.app.goo.gl/XzdoxBuNySrudMFd7">23201 Mill Creek Dr #225<br>Laguna Hills, CA 92653</a>')) +
           grp('dx-stack', p('Studio hours', 'dx-eyebrow') + p('Mon–Fri 9–6 · Sat 9–5<br>Sun closed')))
out += grp('dx-section is-style-band-canvas dx-contact', grp('dx-stack', head + info + p(f'<a href="{BOOK}">Virtual Zoom consult ↗</a>', 'dx-contact__zoom'), align='wide'), tag='section')

open(sys.argv[1], 'w').write(out)
print(len(out))
