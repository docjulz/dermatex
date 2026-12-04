import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Our services', 'Non-Surgical Hair Replacement Services',
                 'Hair solutions for men, women and medical hair loss, fitted privately in our Laguna Hills studio.',
                 '2021/10/wp-content.jpg', kind='info')
out += strip_block(['40+ years serving Orange County', 'Non-surgical', 'Private, one-to-one consultations'])
cards = (product(*MEN, 'Men', 'Men’s hair replacement', 'Custom hair systems made around your look and lifestyle.', 'Learn more →', '/services/mens-hair-replacement/') +
         product(*SMP, 'Men and women', 'Scalp micropigmentation', 'A non-surgical option that recreates the look of a closely shaved head of hair.', 'Learn more →', '/services/scalp-micropigmentation/') +
         product(*WOMEN, 'Women', 'Women’s hair replacement', 'Hair systems, additions and extensions for fuller, natural-looking hair.', 'Learn more →', '/services/womens-hair-replacement/') +
         product(*WIG, 'Medical hair loss', 'Medical, chemo &amp; alopecia wigs', 'Custom human hair wigs, fitted with care and privacy.', 'Learn more →', '/services/medical-wigs/'))
out += section('canvas', p('Choose a path', 'dx-eyebrow') + h('Find the right solution for you.') +
               p('Every solution is non-surgical and made around you. Not sure where to start? Your specialist will walk you through the options at a private consultation.') +
               grp('dx-grid dx-grid--2', cards))
out += section('soft', grp('dx-grid dx-grid--2 dx-split',
    grp('dx-stack', p('Not sure yet?', 'dx-eyebrow') + h('Start with a conversation.') +
        p('A private consultation takes about one hour, in our studio or by Zoom. Bring your questions, and decide at your own pace.') +
        btns(btn('How it works', '/how-it-works/', 'is-style-secondary') + btn('Read the FAQ', '/how-it-works/faq/', 'is-style-secondary'))) +
    grp('dx-stack', p('See real results', 'dx-eyebrow') + h('Client stories.') +
        p('See before-and-after photos and read stories from men and women we have worked with.') +
        btns(btn('See client stories', '/stories/', 'is-style-gold')))))
out += sticky_block()
open(sys.argv[1], 'w').write(out)
