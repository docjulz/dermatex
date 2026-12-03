import sys; sys.path.insert(0, '.')
from pagelib import *
W='/services/womens-hair-replacement/'
out = hero_block('Virtuesse™ for women', 'Virtuesse Custom Hair Replacement for Women',
                 'A custom, non-surgical hair replacement made with human hair, matched to your own hair. Private consultations in Laguna Hills.',
                 '2024/05/womens-hair-replacement-laguna-hills.jpg')
out += strip_block(['Serving Orange County since 1986', 'Free private consultation', 'Custom-made, non-surgical'])
out += sticky_block()
out += split_block('canvas', 'Live life without worrying about your hair', 'A custom system, made around you.',
                   'Virtuesse is a custom hair replacement system for women. It is made with human hair that can be matched to your own, and you choose how much hair is added. In a private consultation, our certified stylists look at your hair and scalp and talk through what suits you.',
                   'Who it’s for',
                   ['Women with thinning hair', 'Women with genetic or hormonal hair loss', 'Women with hair loss from medical treatments', 'Women who want more than a short-term fix'],
                   '2024/05/virtuesse-womens-hair-replacement-orange-county.jpg', 'Woman with natural-looking hair')
out += features_block('soft', 'Why women choose Virtuesse', 'Designed to look and feel like you.', [
    ('Human hair', 'Made with human hair that can be matched to your color and texture.'),
    ('Custom to you', 'You choose how much hair is added, from partial to fuller coverage.'),
    ('Non-surgical', 'No surgery. Your specialist explains how it is worn and cared for.'),
    ('Style freely', 'Wash, style and wear it the way you wear your own hair, with guidance on care.')])
out += steps_block('white', [
    ('01 / Consultation', 'Start with a conversation', 'A free, private consultation of about one hour, in studio or by Zoom.'),
    ('02 / Evaluation', 'We look at your hair and scalp', 'Our certified stylists evaluate your hair and suggest options.'),
    ('03 / Design and match', 'Made around you', 'Color, texture and the amount of added hair are chosen with you.'),
    ('04 / Fitting and care', 'Fitted and explained', 'Your system is fitted, and you learn how to care for it day to day.')])
out += videos_block('canvas', [('a3qHOvvYmw0', 'Virtuesse and Virtual Reality hair at Dermatex'), ('Pr9FQYiea8U', 'Anna’s testimonial')], 'Hear it from us and our clients.')
res = grp('dx-grid dx-grid--2',
          grp('dx-card dx-resultcard', compare('2026/12/monique-before.jpg', '2026/12/monique-after.jpg', 'Monique', 11744, 11745) + h('Monique', 3) + p('Women’s hair replacement · Laguna Hills')) +
          grp('dx-stack', h('Real results, real stories.', 3) + p('See more before and after photos and read what clients have to say.') + p('<a href="/journal/stories/">See client stories →</a>')))
out += section('white', p('Real people', 'dx-eyebrow') + h('See the difference for yourself.') + res + p('Photos of Dermatex clients. Individual results vary.', 'dx-note'))
out += expect_block([
    ('Appointment length', 'Your consultation takes about one hour, in studio or by Zoom.'),
    ('Maintenance', 'We’ll explain how often to visit and what care looks like.'),
    ('Longevity', 'We’ll explain how long it is designed to last and how care affects it.'),
    ('Everyday care', 'We’ll show you how to wash, style and care for it day to day.')])
out += cost_block('Cost depends on the design you choose. We’ll go over it with you at your consultation, including ongoing care.')
out += faq_block([
    ('What is Virtuesse?', 'A custom hair replacement system for women, made with human hair that can be matched to your own.'),
    ('Is it surgical?', 'No. It is a non-surgical option.'),
    ('Who is it for?', 'Women with thinning hair, genetic or hormonal hair loss, or hair loss from medical treatments. Your specialist will tell you whether it suits you.'),
    ('Can I style it?', 'Yes. Your specialist will show you how to wash, style and care for it.'),
    ('How do I get a personal quote?', 'Book a consultation. We’ll explain the available choices and the cost for your plan.')])
out += related_block([
    card(WOMEN, 'Hair Additions (DermaStrand™)', 'A lightweight option that blends new strands with your own hair.', W+'hair-additions/'),
    card(WOMEN, 'Hair Extensions', 'Add fullness, body and length to the hair you have.', W+'hair-extensions/'),
    card(WIG, 'Medical &amp; Chemo Wigs', 'Gentle, personal guidance for hair loss from medical causes.', '/services/medical-wigs/')])
out += contact_block()
open(sys.argv[1], 'w').write(out)
