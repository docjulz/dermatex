import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('About Dermatex', 'About Dermatex Hair Replacement',
                 'A private Laguna Hills studio helping men and women with hair loss feel like themselves again, for more than 40 years.',
                 '2021/10/wp-content.jpg', kind='info')
out += strip_block(['40+ years serving Orange County', 'Independently owned and operated', 'Private, one-to-one consultations'])
out += split_block('canvas', 'Who we are', 'More than 40 years of helping Orange County feel like themselves again.',
                   'Dermatex helps men and women with hair loss regain confidence, including those experiencing alopecia, cancer treatment or other medical conditions. Our non-surgical approach has no recovery time, and your experience is private, personal and one-to-one. Dermatex is independently owned and operated, and not part of a larger chain or network, so every decision is made here, with you in mind.',
                   'What guides us',
                   ['Independently owned, never part of a chain or network', 'Private, one-to-one consultations', 'Solutions made around your style, material and color', 'Honest answers about options, care and cost', 'Support long after your first visit'],
                   *MEN)
out += features_block('soft', 'How we work', 'Personal from the first conversation.', [
    ('Private', 'Consultations take place in our Laguna Hills studio or by Zoom, with a specialist, one-to-one.'),
    ('Personal', 'Your style, material and color are chosen with you, not for you.'),
    ('Non-surgical', 'No surgery and no recovery time, so you can get back to your life.'),
    ('Ongoing', 'We handle the upkeep and show you how to care for your hair at home.')])
out += section('white', p('What we offer', 'dx-eyebrow') + h('Solutions for men, women and medical hair loss.') +
    grp('dx-grid dx-grid--3',
        product(*MEN, 'Men', 'Men’s hair replacement', 'Custom hair systems and scalp micropigmentation for men.', 'Learn more →', '/services/mens-hair-replacement/') +
        product(*WOMEN, 'Women', 'Women’s hair replacement', 'Hair systems, additions and extensions for fuller, natural-looking hair.', 'Learn more →', '/services/womens-hair-replacement/') +
        product(*WIG, 'Medical', 'Medical, chemo &amp; alopecia wigs', 'Custom human hair wigs, fitted with care and privacy.', 'Learn more →', '/services/medical-wigs/')))
out += section('soft', grp('dx-stack', p('Our team', 'dx-eyebrow') + h('Meet the people behind Dermatex.') +
    p('Team introductions are coming soon. In the meantime, call us at <a href="' + TEL + '">(949) 305-2661</a> and we’ll be glad to help.')))
out += section('canvas', grp('dx-grid dx-grid--2 dx-split',
    grp('dx-stack', p('Visit the studio', 'dx-eyebrow') + h('A private studio in Laguna Hills.') +
        p('23201 Mill Creek Dr #225<br>Laguna Hills, CA 92653') +
        p('Mon–Fri 9:00am–6:00pm<br>Sat 9:00am–5:00pm<br>Sun closed') +
        btns(btn('Contact us', '/contact/', 'is-style-gold'))) +
    img(*MEN, 'dx-split__img')))
out += sticky_block()
open(sys.argv[1], 'w').write(out)
