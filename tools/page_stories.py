import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Client stories', 'Client Stories',
                 'Real Dermatex clients, in their own words and in their own photos.',
                 '2021/10/wp-content.jpg', kind='info')
out += strip_block(['Real client photos', 'Men and women', 'Laguna Hills, CA'])
cards = grp('dx-grid dx-grid--2',
    grp('dx-card dx-resultcard', compare('2026/12/spencer-before.jpg', '2026/12/spencer-after.jpg', 'Spencer', 11742, 11743) + h('Spencer', 3) + p('Non-surgical hair replacement · Laguna Hills')) +
    grp('dx-card dx-resultcard', compare('2026/12/shane-before.jpg', '2026/12/shane-after.jpg', 'Shane', 11747, 11748) + h('Shane', 3) + p('Non-surgical hair replacement · Laguna Hills')) +
    grp('dx-card dx-resultcard', compare('2026/12/monique-before.jpg', '2026/12/monique-after.jpg', 'Monique', 11744, 11745) + h('Monique', 3) + p('Women’s hair replacement · Laguna Hills')))
out += section('canvas', p('Before and after', 'dx-eyebrow') + h('See the difference for yourself.') + cards +
               p('Photos of Dermatex clients. Individual results vary.', 'dx-note'))
out += videos_block('soft', [('Pr9FQYiea8U', 'Anna’s testimonial for Dermatex'), ('GEDwGAkejqU', 'Ron Stark at Dermatex, men’s hair loss solutions')], 'Hear it from our clients.')
out += section('white', grp('dx-stack', p('Read what clients say', 'dx-eyebrow') + h('More voices from our clients.') +
    p('See what Dermatex clients say about their consultations and their results.') +
    btns(btn('Read client reviews', '/journal/reviews/', 'is-style-gold'))))
out += sticky_block()
open(sys.argv[1], 'w').write(out)
