import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Free private consultation', 'Book Your Free Private Consultation',
                 'About one hour, one-to-one with a specialist, in our Laguna Hills studio or by Zoom. Your questions come first.',
                 '2021/10/wp-content.jpg', kind='info')
out += strip_block(['Free and private', 'About one hour', 'Studio or Zoom'])
out += steps_block('soft', [
    ('01 / Tell us about you', 'Share your goals', 'Tell us what has changed and what you would like.'),
    ('02 / Look at your options', 'See what is possible', 'We talk through options for your hair loss, privately and without pressure.'),
    ('03 / Ask anything', 'Your questions first', 'Ask about the process, care and cost.'),
    ('04 / Decide at your pace', 'No pressure', 'Take your time. We explain the next step if you want one.')])
out += form_block('canvas', 'Let’s talk about you', 'Request your consultation',
                  'Send us a few details and we will get back to you during studio hours. Prefer to talk? Call (949) 305-2661.',
                  p('Prefer Zoom? Mention it in your message and we will set up a virtual consultation.') +
                  p('Studio hours: Mon–Fri 9:00am–6:00pm · Sat 9:00am–5:00pm · Sun closed', 'dx-note'))
out += faq_block([
    ('Is the consultation really free?', 'Yes. The consultation is free and private.'),
    ('How long does it take?', 'About one hour.'),
    ('Can I meet by Zoom?', 'Yes. A virtual Zoom consultation is available.'),
    ('Do I need to decide anything at the visit?', 'No. You can ask questions and take your time.')])
open(sys.argv[1], 'w').write(out)
