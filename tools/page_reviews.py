import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Reviews', 'Dermatex Client Reviews',
                 'What clients say about their consultations, their care and their results.',
                 '2021/10/wp-content.jpg', kind='info')
out += strip_block(['Private consultations', 'Honest, no-pressure advice', 'Laguna Hills, CA'])
revs = [
  ('Phil had seen several dermatologists before visiting Dermatex. He found the specialist’s opinion honest rather than sales-driven, and he recommends Dermatex to anyone weighing hair loss options.', 'Phil S.', 'Yelp review'),
  ('Gayley felt comfortable at the first consultation and found the staff professional, with no pressure. After years of looking older, getting new hair felt like a change, and the price was reasonable compared with two other centers.', 'Gayley L.', 'Yelp review'),
  ('Felisha found Dermatex while visiting Orange County. She found the staff friendly and the service great, and would recommend Dermatex to anyone with hair loss.', 'Felisha S.', 'Yelp review')]
out += section('canvas', p('Client voices', 'dx-eyebrow') + h('A more personal kind of care.') +
               grp('dx-grid dx-grid--3', ''.join(review(*x) for x in revs)))
out += videos_block('soft', [('FWbzqzbKSdo', 'Dermatex Hair Orange County: five-star review'), ('aCmJeDX5fxQ', 'Top reviews for Dermatex Hair Orange County')], 'Hear it in their words.')
out += section('white', grp('dx-stack', p('See the results', 'dx-eyebrow') + h('Real clients, real photos.') +
    p('Browse before-and-after photos and stories from men and women we have worked with.') +
    btns(btn('See client stories', '/journal/stories/', 'is-style-gold'))))
out += sticky_block()
open(sys.argv[1], 'w').write(out)
