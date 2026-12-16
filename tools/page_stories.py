import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Client stories', 'Client Stories',
                 'Real Dermatex clients, in their own words and in their own photos.',
                 '2021/10/wp-content.jpg', kind='info')
out += strip_block(['Real client photos', 'Men and women', 'Laguna Hills, CA'])
out += section('soft', '<!-- wp:dermatex/stories-gallery /-->\n')
out += videos_block('soft', [('Pr9FQYiea8U', 'Anna’s testimonial for Dermatex'), ('GEDwGAkejqU', 'Ron Stark at Dermatex, men’s hair loss solutions')], 'Hear it from our clients.')
out += section('white', grp('dx-stack', p('Read what clients say', 'dx-eyebrow') + h('More voices from our clients.') +
    p('See what Dermatex clients say about their consultations and their results.') +
    btns(btn('Read client reviews', 'https://www.google.com/maps/search/?api=1&amp;query=Google&amp;query_place_id=ChIJOS2ZQ3jo3IARyM-P7VXNF5g', 'is-style-gold'))))
out += sticky_block()
open(sys.argv[1], 'w').write(out)
