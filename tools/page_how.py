import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('How it works', 'How Non-Surgical Hair Replacement Works',
                 'A clear look at the process, what to expect, what it costs to keep up, and how to care for it. Start with a free, private conversation.',
                 '2021/10/wp-content.jpg', kind='info')
toc = ['The process', 'What non-surgical means', 'Cost and maintenance', 'Everyday care', 'Is it right for you?']
out += info_main('A private start', 'No pressure. Plenty of room for questions.',
                 ['Non-surgical hair replacement is a custom, cosmetic way to restore a full head of hair without surgery. Every Dermatex client begins with a free, private consultation of about one hour, in our Laguna Hills studio or by Zoom.',
                  'This page walks through what happens, what to expect afterward, and how to keep your hair looking its best.'], toc)
out += takeaways(['It starts with a free, private consultation, about one hour, in studio or by Zoom.',
                  'Your solution is custom-made and matched to your hair, color and style.',
                  'Cost depends on the option and the plan we build with you; we explain it before you decide.',
                  'Regular visits keep it looking natural, much like regular haircuts.',
                  'Hair loss with a sudden or unexplained cause is worth discussing with a doctor first.'])
out += prose([
    ('The process', ['Consultation: we talk through your hair loss, your goals and your lifestyle, and look at your options together.',
                     'Design and match: your solution is designed around you, with color, density and style matched to your own hair.',
                     'Fitting: your specialist fits it and shows you how to wear and style it.',
                     'Ongoing care: regular visits keep it fitting well and looking natural, and we are here for your questions.']),
    ('What non-surgical means', ['There is no surgery, no incision and no recovery period. A custom hair system or addition is made for you and worn on top of or blended with the hair you have. It is a cosmetic solution: it does not treat the cause of hair loss.',
                                 'Your specialist will explain how each option works, what it feels like day to day, and how it compares with other approaches you may be considering.']),
    ('Cost and maintenance', ['Cost depends on the option you choose, how customized it is, and the care plan that goes with it. Because every plan is different, we do not publish one price. We explain the available choices and the full picture at your consultation, with no pressure.',
                              'Maintenance is part of the plan. Many clients visit on a schedule similar to how often they get a haircut, and your specialist will recommend what suits you.']),
    ('Everyday care', ['Most clients live their normal lives: working, exercising, swimming and sweating. Your specialist will show you how to wash, dry and style your hair, and which products to use.',
                       'Bring your questions about sleeping, swimming and travel to your appointment; the right guidance depends on your option.']),
    ('Is it right for you?', ['Non-surgical hair replacement is often a good fit for moderate to severe hair loss, and for people whose hair loss is progressing. It is not the only option, and we will tell you honestly what we think suits you.'])],
    callout=(3, 'Talk to a doctor first when it matters', 'Sudden, patchy or unexplained hair loss, or scalp pain, redness or irritation, deserves medical advice first. A cosmetic consultation is not a medical assessment.'))
out += table('Options / At a glance', 'Different approaches. Different conversations.',
             'A starting point for your questions, not a recommendation or a promise of results.',
             ['Approach', 'What it involves', 'A question to ask'],
             [['Non-surgical hair replacement', 'A custom, cosmetic hair system or addition; no surgery', 'How will it fit my daily routine?'],
              ['Hair transplant', 'A surgical procedure performed by a licensed physician', 'What are the risks, recovery time and likely coverage?'],
              ['Medical treatments', 'Medicines or treatments prescribed by a clinician', 'What results are realistic for my type of hair loss?']])
out += faq_block([
    ('What happens at a consultation?', 'A free, private conversation of about one hour, in our Laguna Hills studio or by Zoom. Your questions come first.'),
    ('Is it surgical?', 'No. Our solutions are non-surgical.'),
    ('How often will I need to come in?', 'Many clients visit on a schedule similar to their haircuts. Your specialist will recommend what suits you.'),
    ('Can I swim and work out?', 'Our clients are active. Your specialist will explain how to care for your option.')])
out += related_cards([
    rcard(MEN[0], MEN[1], 'Men', 'Men’s Hair Replacement', 'Custom systems made with natural human hair.', '/services/mens-hair-replacement/', 'Explore men’s options →'),
    rcard(WOMEN[0], WOMEN[1], 'Women', 'Women’s Hair Replacement', 'Systems, additions, extensions and wigs.', '/services/womens-hair-replacement/', 'Explore women’s options →'),
    rcard(SMP[0], SMP[1], 'Cosmetic', 'Scalp Micropigmentation', 'A cosmetic option for the look of closely cropped hair.', '/services/scalp-micropigmentation/', 'Explore SMP →')])
out += contact_block()
open(sys.argv[1], 'w').write(out)
