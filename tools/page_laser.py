import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Men’s hair loss', 'Laser Therapy for Men’s Hair Loss',
                 'This page is a work in progress. Laser therapy information from Dermatex is coming soon.',
                 '2023/09/mm1.jpg')
out += section('canvas', p('Coming soon', 'dx-eyebrow') + h('More on laser therapy is on the way.') +
               p('We’re preparing details on laser therapy. In the meantime, your free, private consultation is the best place to ask questions and learn what suits you.') +
               btns(btn('Book a Free Consultation', BOOK, 'is-style-gold') + btn('Call (949) 305-2661', TEL, 'is-style-outline')) +
               p('<a href="/services/mens-hair-replacement/">Explore men’s hair replacement →</a>'))
out += contact_block()
out = out.replace('Book a Consultation', 'Book a Free Consultation')
open(sys.argv[1], 'w').write(out)
print(len(out))
