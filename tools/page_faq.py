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
  ('Does hair replacement really work?', 'We have decades of experience, and many long-term clients tell us it is the solution they wanted all along. Individual results vary, and we will explain what is realistic for you.'),
  ('If I have early-stage hair loss, do I need a hair replacement?', 'Not necessarily. Follicles that stop working cannot come back, so it helps to act early and get advice as soon as thinning appears. A hair system suits some people, depending on the degree and cause of loss.')]),
 ('Understanding hair loss', [
  ('Why am I losing my hair?', 'It depends on your scalp, health changes, medications, diet and genetics. A healthcare professional can look at the cause.'),
  ('What causes hair loss in women?', 'Common causes include genetics, hormonal changes, nutritional deficiencies, stress and certain medical conditions. A dermatologist or trichologist can help identify the cause.'),
  ('How much hair loss is normal?', 'Losing roughly 50 to 100 hairs a day is typical and part of the normal growth cycle. If it seems like more than that, ask a healthcare professional.'),
  ('Is an itchy scalp or dandruff a sign of hair loss?', 'They can occur separately, but they may be linked. Allergic reactions, fungal infections and inflammation can cause itching and may affect follicles. Have persistent itching checked by a healthcare professional.'),
  ('Can over-styling cause hair loss?', 'Harsh chemicals, heat from styling tools and tight hairstyles can damage hair and cause breakage. Take breaks, use heat protectants and choose gentler techniques.'),
  ('Will a hair system or transplant prevent future hair loss?', 'No. Male and female pattern hair loss are progressive and continue over a lifetime. A hair system changes how your hair looks; it does not stop the underlying cause. Talk to a qualified professional early.')]),
 ('Treatments', [
  ('Do over-the-counter hair loss remedies work?', 'Prescription and over-the-counter treatments can help slow progression for some people who are just starting to notice thinning. Results vary, so ask a healthcare professional what suits you.'),
  ('What is the most effective option for moderate to severe hair loss?', 'For moderate to severe hair loss, or loss that is progressing, non-surgical hair replacement is often the most effective way to restore a full head of hair.'),
  ('How should women care for thinning hair?', 'For noticeable hair loss, non-surgical options are often the best choice. We will talk through the options that suit your hair and lifestyle.')]),
 ('Living with it', [
  ('Will it damage my own hair or scalp?', 'A properly customized system, fitted by a trained specialist and kept clean and well maintained, should not damage your scalp or existing hair. Regular professional maintenance matters.'),
  ('Will people be able to tell?', 'Our custom systems are made from fine natural human hair and blended to match your own. Your specialist will show you how the look is matched and maintained.'),
  ('Is it a hassle?', 'There is a short adjustment, similar to getting used to contact lenses, and most people soon find it feels normal.'),
  ('Are human hair systems better than synthetic?', 'Human hair is generally more natural looking, easier to maintain and more customizable. Synthetic systems are mass produced, with limited styling and personalization.'),
  ('Can I swim and stay active?', 'Our clients are active. Your specialist will explain how to care for your option when you swim, exercise or sweat.'),
  ('How long does it last?', 'It depends on the option you choose and how it is cared for. Your specialist will explain what lasts, what is serviced and how often.'),
  ('What if it comes loose?', 'Call the studio at (949) 305-2661 and we will help. Your specialist will also show you how it is secured and what to watch for.'),
  ('Do I need to come in often for upkeep?', 'Many clients visit on a schedule similar to how often they get a haircut. Your specialist will recommend what suits you.')]),
 ('Cost', [
  ('How much does it cost?', 'It depends on the option and your plan. We explain the available choices and the cost at your consultation, with no pressure.')])]
out += faq_groups(groups)
out += related_cards([
    rcard(MEN[0], MEN[1], 'Men', 'Men’s Hair Replacement', 'Custom systems made with natural human hair.', '/services/mens-hair-replacement/', 'Explore men’s options →'),
    rcard(WOMEN[0], WOMEN[1], 'Women', 'Women’s Hair Replacement', 'Systems, additions, extensions and wigs.', '/services/womens-hair-replacement/', 'Explore women’s options →'),
    rcard(WIG[0], WIG[1], 'Wigs', 'Medical &amp; Chemo Wigs', 'Gentle, personal guidance for hair loss from medical causes.', '/services/medical-wigs/', 'Explore wigs →')])
out += contact_block()
open(sys.argv[1], 'w').write(out)
