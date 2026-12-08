import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Contact', 'Contact Dermatex Hair Replacement',
                 'Visit our private studio in Laguna Hills, call us, or send a message and we will get back to you.',
                 '2021/10/wp-content.jpg', kind='info')
out += info_cards()
out += form_block('soft', 'Send a message', 'How can we help?',
                  'Tell us a little about what you are looking for. We will reply during studio hours.',
                  btns(btn('Book a Free Consultation', BOOK, 'is-style-gold')))
out += map_block()
open(sys.argv[1], 'w').write(out)
