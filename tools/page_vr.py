import sys, json; sys.path.insert(0, '.')
from pagelib import *
M = '/services/mens-hair-replacement/'
VID = 'fLbYY5FgYhI'
def vembed(vid, caption):
    url = f'https://www.youtube.com/watch?v={vid}'
    return (f'<!-- wp:embed {{"url":"{url}","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-9-16 wp-has-aspect-ratio dx-embed--vertical"}} -->\n'
            f'<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-9-16 wp-has-aspect-ratio dx-embed--vertical"><div class="wp-block-embed__wrapper">\n{url}\n</div><figcaption class="wp-element-caption">{caption}</figcaption></figure>\n<!-- /wp:embed -->\n')

out = hero_block('Men’s hair replacement', 'Virtual Reality Hair Replacement for Men in Orange County',
                 'Virtual Reality is our custom, non-surgical hair replacement for men, made with natural human hair and matched to your own. Private consultations in Laguna Hills.',
                 '2023/09/mm1.jpg')
out += strip_block(['Serving Orange County for over 40 years', 'Free private consultation', 'Custom-made, non-surgical'])
out += sticky_block()

# answer-first intro with the video
left = grp('dx-stack', p('What it is', 'dx-eyebrow') + h('What is Virtual Reality hair replacement?') +
           p('<strong>Virtual Reality is Dermatex’s custom, non-surgical hair replacement for men.</strong> It is individually made with natural human hair, matched to the color, density and angle of growth of your own hair, and fitted and styled so it blends in. There is no surgery and no recovery period.') +
           p('It is made for men with male pattern baldness, thinning hair, or medically related hair loss, and for anyone who wants a natural result without surgery. Your free, private consultation in our Laguna Hills studio (or by Zoom) is where you see if it is right for you.') +
           p('Who it’s for', 'dx-eyebrow') +
           ul(['Men with male pattern baldness', 'Men with thinning hair', 'Men with medically related hair loss', 'Anyone who wants a natural result without surgery'], 'dx-checks'))
right = grp('dx-stack', vembed(VID, 'Boost confidence with a non-surgical hair solution (Dermatex Hair Orange County)'))
out += section('canvas', grp('dx-grid dx-grid--2 dx-split', left + right))

out += features_block('soft', 'Made personal', 'Made to look and feel like your own.', [
    ('Matched to you', 'Color, density and hairline angle matched to your own hair.'),
    ('Natural human hair', 'Made with natural human hair for a natural look and feel.'),
    ('Comfortable all day', 'Designed for comfort and cool breathability in everyday wear.'),
    ('Made for active life', 'Built for work, workouts, swimming and everything in between.')])
out += steps_block('white', [
    ('01 / Consultation', 'Start with a conversation', 'A private, one-hour conversation about your hair loss, goals and options. In studio or by Zoom.'),
    ('02 / Design &amp; match', 'Customized to you', 'Your system is individually made to match your natural color, texture and style.'),
    ('03 / Fit &amp; style', 'Blended with your hair', 'It is fitted and styled so it blends with your existing hair, in the cut you want, from traditional to modern.'),
    ('04 / Ongoing care', 'Keep it looking fresh', 'Regular maintenance keeps your look sharp. Many clients visit about as often as they get a haircut.')])

# compare to surgery (internal link to the guide)
out += section('canvas', p('Surgery or not?', 'dx-eyebrow') + h('Virtual Reality vs. a hair transplant') +
    p('A transplant moves hair from one part of your scalp to another. It is an operation, and new growth can take 6 to 12 months to fill in. Virtual Reality involves no surgery and no recovery period, and it is designed around you from the start. Read our honest side-by-side in the <a href="/how-it-works/hair-system-vs-transplant/">Surgical vs. Non-Surgical guide →</a>'))

out += expect_block([
    ('Appointment length', 'Your consultation takes about one hour, in studio or by Zoom.'),
    ('Maintenance', 'Many clients visit about as often as they get a haircut. Your specialist sets a schedule that fits you.'),
    ('Longevity', 'We’ll explain how long your system is designed to last and how care affects it.'),
    ('Everyday care', 'Swimming, working out and sweating are part of life. We’ll show you how to care for your system.')])

cards = grp('dx-grid dx-grid--2',
            grp('dx-card dx-resultcard', compare('2026/12/spencer-before.jpg', '2026/12/spencer-after.jpg', 'Spencer', 11742, 11743) + h('Spencer', 3) + p('Non-surgical hair replacement · Laguna Hills')) +
            grp('dx-card dx-resultcard', compare('2026/12/shane-before.jpg', '2026/12/shane-after.jpg', 'Shane', 11747, 11748) + h('Shane', 3) + p('Non-surgical hair replacement · Laguna Hills')))
out += section('white', p('Real people', 'dx-eyebrow') + h('See the difference for yourself.') + cards +
               p('Photos of Dermatex clients. Individual results vary.', 'dx-note') + p('<a href="/stories/">See more client stories →</a>'))
out += cost_block('Every Virtual Reality system is custom-made, so cost depends on your plan. We’ll go over it with you at your consultation, including ongoing maintenance.')

FAQS = [
    ('What is Virtual Reality hair replacement?', 'Virtual Reality is Dermatex’s custom, non-surgical hair system for men. It is made with natural human hair and matched to the color, density and angle of growth of your own hair, then fitted and styled to blend in.'),
    ('Is Virtual Reality a non-surgical hair replacement for men?', 'Yes. There is no surgery, no incision and no recovery period. It is a custom hair system, fitted and styled to blend with your own hair.'),
    ('Can I swim and work out with it?', 'Yes. Swimming, working out and sweating are part of everyday life for our clients. Your specialist will explain how to care for your system.'),
    ('How long does it last?', 'Your specialist will explain how long your system is designed to last and how regular maintenance keeps it looking its best.'),
    ('How often do I need to come in?', 'Many clients visit about as often as they get a haircut. We’ll set a schedule that fits you.'),
    ('How much does it cost?', 'Every system is custom-made, so cost depends on your plan. Book a free consultation and we’ll explain the choices and the cost, with no pressure.'),
    ('Where can I get Virtual Reality hair replacement in Orange County?', 'Dermatex Hair Replacement Center is in Laguna Hills, at 23201 Mill Creek Dr #225, and has served Orange County for over 40 years. Consultations are free, private, and available in the studio or by Zoom.')]
out += faq_block(FAQS)
schema = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}
out += '<!-- wp:html -->\n<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False, separators=(',', ':')) + '</script>\n<!-- /wp:html -->\n'

out += related_cards([
    rcard(MEN[0], MEN[1], 'Men', 'Men’s Hair Replacement', 'Custom systems made with natural human hair.', M, 'Explore men’s options →'),
    rcard(WIG[0], WIG[1], 'Guide', 'Surgical vs. Non-Surgical', 'An honest side-by-side look at your options.', '/how-it-works/hair-system-vs-transplant/', 'Read the guide →'),
    rcard(SMP[0], SMP[1], 'Real people', 'Client Stories', 'See how clients describe the change.', '/stories/', 'See stories →')])
out += contact_block()
out = out.replace('Book a Consultation', 'Book a Free Consultation')
open(sys.argv[1], 'w').write(out)
print(len(out))
