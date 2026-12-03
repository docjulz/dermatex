import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Women’s hair replacement', 'Women’s Hair Replacement in Orange County',
                 'Hair systems, additions, extensions and wigs, matched to your hair and your life. Private consultations in Laguna Hills.',
                 '2021/10/wp-content.jpg')
out += strip_block(['Serving Orange County since 1986', 'Free private consultation', 'Options for every stage of hair loss'])
out += sticky_block()
out += split_block('canvas', 'Options for every stage', 'From a little extra volume to full coverage.',
                   'Hair loss looks different for every woman, so we offer more than one solution. In a private consultation we talk through what is going on and what suits you.',
                   'Who it’s for',
                   ['Women with slight thinning', 'Women with more extensive hair loss', 'Women with a family history of female pattern baldness', 'Women with alopecia areata or other medically related hair loss'],
                   '2024/05/virtuesse-womens-hair-replacement-orange-county.jpg', 'Woman with natural-looking hair')
prods = grp('dx-grid dx-grid--2',
            product('2024/05/virtuesse-womens-hair-replacement-orange-county.jpg', 'Woman with natural-looking hair', 'Non-surgical', 'Virtuesse', 'A non-surgical hair replacement for full or partial hair loss, designed to fit an active lifestyle.', 'Explore Virtuesse →', '/services/womens-hair-replacement/virtuesse/') +
            product('2024/12/DermaStrand-Orange-County-scaled-1.jpg', 'DermaStrand hair addition for women', 'Hair additions', 'DermaStrand Hair Additions', 'A lightweight option for early-stage thinning that blends with your own hair to add volume.', 'Explore hair additions →', '/services/womens-hair-replacement/hair-additions/') +
            product('2024/05/womens-hair-extensions-laguna-hills.jpg', 'Woman with long natural hair', 'Extensions', 'Hair Extensions for Thinning Hair', 'Add fullness, body and length to the hair you have.', 'Explore extensions →', '/services/womens-hair-replacement/hair-extensions/') +
            product('2021/09/human-hair-wigs-orange-county.jpg', 'Woman with a natural-looking human hair wig', 'Wigs', 'Medical &amp; Chemo Wigs', 'Custom human hair wigs for hair loss from medical causes.', 'Explore wigs →', '/services/medical-wigs/'))
out += section('soft', p('Your options', 'dx-eyebrow') + h('Find what fits your hair.') +
               p('Your specialist will walk you through each option and recommend what suits your hair, lifestyle and goals.') + prods)
out += steps_block('white', [
    ('01 / Consultation', 'Start with a conversation', 'A free, private consultation of about one hour, in studio or by Zoom.'),
    ('02 / Explore', 'Look at your options', 'Talk through systems, additions, extensions and wigs, and what suits your hair loss.'),
    ('03 / Personalize', 'Matched to you', 'Your solution is chosen and customized around your hair, color and style.'),
    ('04 / Ongoing care', 'Know how to care for it', 'Ask about a care routine and any follow-up that may be needed.')])
out += videos_block('canvas', [('kHMC9rEG7WI', 'Female hair loss options, KUSI TV'), ('a3qHOvvYmw0', 'Virtuesse and Virtual Reality hair at Dermatex')], 'Hear it from us.')
res = grp('dx-grid dx-grid--2',
          grp('dx-card dx-resultcard', compare('2026/12/monique-before.jpg', '2026/12/monique-after.jpg', 'Monique', 11744, 11745) + h('Monique', 3) + p('Women’s hair replacement · Laguna Hills')) +
          grp('dx-stack', h('Real results, real stories.', 3) + p('See more before and after photos and read what clients have to say.') + p('<a href="/journal/stories/">See client stories →</a>')))
out += section('white', p('Real people', 'dx-eyebrow') + h('See the difference for yourself.') + res + p('Photos of Dermatex clients. Individual results vary.', 'dx-note'))
out += expect_block([
    ('Appointment length', 'Your consultation takes about one hour, in studio or by Zoom.'),
    ('Maintenance', 'We’ll explain how often to visit and what care looks like for your option.'),
    ('Longevity', 'We’ll explain how long your option is designed to last and how care affects it.'),
    ('Everyday care', 'We’ll show you how to wash, style and care for it day to day.')])
out += cost_block('Every option is different, so cost depends on the solution you choose. We’ll go over it with you at your consultation, including ongoing care.')
out += faq_block([
    ('Do you work with women?', 'Yes. Hair loss affects people of every gender, and women are a large part of our clients.'),
    ('Which option is best for thinning hair?', 'For noticeable hair loss, non-surgical options are often the best choice. At your consultation we’ll talk through your options and give our recommendation.'),
    ('Can I swim and stay active?', 'Many of our options are designed for active lifestyles. Your specialist will explain how to care for yours.'),
    ('How long does it last?', 'It depends on the option you choose. Your specialist will explain how long it is designed to last and how care affects it.'),
    ('How do I get a personal quote?', 'Book a consultation. We’ll explain the available choices and the cost for your plan.')])
out += related_block([
    card(MEN, 'Men’s Hair Replacement', 'Custom, non-surgical systems made with natural human hair.', '/services/mens-hair-replacement/'),
    card(SMP, 'Scalp Micropigmentation', 'A cosmetic option for the look of closely cropped hair.', '/services/scalp-micropigmentation/'),
    card(WIG, 'Medical &amp; Chemo Wigs', 'Gentle, personal guidance for hair loss from medical causes.', '/services/medical-wigs/')])
out += contact_block()
open(sys.argv[1], 'w').write(out)
