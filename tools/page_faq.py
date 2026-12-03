import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('FAQ', 'Frequently Asked Questions',
                 'Straight answers about non-surgical hair replacement, everyday life, care and cost.',
                 '2021/10/wp-content.jpg', kind='info')
groups = [
 ('Getting started', [
  ('What happens at a consultation?', 'A free, private conversation of about one hour, in our Laguna Hills studio or by Zoom. We talk through your hair loss, your goals and your options.'),
  ('Do you work with women as well as men?', 'Yes. Hair loss affects people of every gender, and women are a large part of our clients.'),
  ('What is the best hair replacement option?', 'Every client is unique. We talk through your options and give our recommendation.'),
  ('Does hair replacement really work?', 'We have decades of experience, and many long-term clients tell us it is the solution they wanted all along. Individual results vary, and we will explain what is realistic for you.')]),
 ('Living with it', [
  ('Can I swim and stay active?', 'Our clients are active. Your specialist will explain how to care for your option when you swim, exercise or sweat.'),
  ('How long does it last?', 'It depends on the option you choose and how it is cared for. Your specialist will explain what lasts, what is serviced and how often.'),
  ('What if it comes loose?', 'Call the studio at (949) 305-2661 and we will help. Your specialist will also show you how it is secured and what to watch for.'),
  ('Do I need to come in often for upkeep?', 'Many clients visit on a schedule similar to how often they get a haircut. Your specialist will recommend what suits you.')]),
 ('Hair loss and treatments', [
  ('What is the most effective treatment for hair loss?', 'For moderate to severe hair loss, or loss that is progressing, non-surgical hair replacement is often the most effective option for restoring a full head of hair. A healthcare professional can advise on medical treatments.'),
  ('Are there hair treatments that work?', 'Medical treatments suit some people and not others, and results vary. A healthcare professional can tell you what is appropriate for you; we can show you what a non-surgical solution looks like.'),
  ('How should I care for thinning hair as a woman?', 'For noticeable hair loss, non-surgical options are often the best choice. We will talk through the options that suit your hair and lifestyle.')]),
 ('Cost', [
  ('How much does it cost?', 'It depends on the option and your plan. We explain the available choices and the cost at your consultation, with no pressure.')])]
out += faq_groups(groups)
out += related_cards([
    rcard(MEN[0], MEN[1], 'Men', 'Men’s Hair Replacement', 'Custom systems made with natural human hair.', '/services/mens-hair-replacement/', 'Explore men’s options →'),
    rcard(WOMEN[0], WOMEN[1], 'Women', 'Women’s Hair Replacement', 'Systems, additions, extensions and wigs.', '/services/womens-hair-replacement/', 'Explore women’s options →'),
    rcard(WIG[0], WIG[1], 'Wigs', 'Medical &amp; Chemo Wigs', 'Gentle, personal guidance for hair loss from medical causes.', '/services/medical-wigs/', 'Explore wigs →')])
out += contact_block()
open(sys.argv[1], 'w').write(out)
