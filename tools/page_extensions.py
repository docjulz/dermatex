import sys; sys.path.insert(0, '.')
from pagelib import *
W='/services/womens-hair-replacement/'
out = hero_block('Hair extensions', 'Hair Extensions for Thinning Hair in Orange County',
                 'Add length, body and fullness to the hair you have, with human hair matched to yours. Private consultations in Laguna Hills.',
                 '2024/05/hair-extensions-laguna-hills.jpg')
out += strip_block(['Serving Orange County since 1980', 'Free private consultation', 'Human hair, matched to you'])
out += sticky_block()
out += split_block('canvas', 'Amazing hair, amazing length', 'The look you love, added to your own hair.',
                   'Some women want more fullness, others want length, and some want both. Our extensions use human hair selected to match your color and texture, with an attachment method that is gentle on your natural hair.',
                   'Who it’s for',
                   ['Women with thinning hair who want more fullness', 'Anyone who wants to add length quickly', 'Women who want color, curl or styling options', 'Anyone who wants to keep their usual routine'],
                   '2024/05/womens-hair-extensions-laguna-hills.jpg', 'Woman with long natural hair')
out += features_block('soft', 'Why choose extensions', 'Natural length and fullness.', [
    ('Human hair', 'Human hair selected to match your color and texture.'),
    ('Gentle attachment', 'An attachment method chosen to be gentle on your own hair.'),
    ('Style your way', 'Color, curl and styling options. Updos and ponytails are fine.'),
    ('Everyday life', 'Shower, exercise and go about your day. Your specialist explains the care.')])
out += steps_block('white', [
    ('01 / Consultation', 'Start with a conversation', 'A free, private consultation of about one hour, in studio or by Zoom.'),
    ('02 / Choose', 'Pick your look', 'We talk through length, fullness, color and style.'),
    ('03 / Match', 'Matched to your hair', 'Hair is selected to match your color and texture.'),
    ('04 / Care', 'Know how to care for it', 'We explain everyday care and any follow-up that may be needed.')])
out += expect_block([
    ('Appointment length', 'Your consultation takes about one hour, in studio or by Zoom.'),
    ('Maintenance', 'We’ll explain how often to visit and what care looks like.'),
    ('Longevity', 'We’ll explain how long extensions are designed to last and how care affects it.'),
    ('Everyday care', 'We’ll show you how to wash, style and care for them day to day.')])
out += cost_block('Cost depends on the length and fullness you choose. We’ll go over it with you at your consultation, including ongoing care.')
out += faq_block([
    ('Are the extensions human hair?', 'Yes. We use human hair selected to match your color and texture.'),
    ('Are they suitable for thinning hair?', 'They can be, depending on your hair and scalp. Your specialist will tell you what suits you.'),
    ('Can I wear a ponytail or updo?', 'Yes. Your specialist will explain how to style and care for them.'),
    ('Can I exercise and shower as usual?', 'Yes. Your specialist will explain everyday care.'),
    ('How do I get a personal quote?', 'Book a consultation. We’ll explain the available choices and the cost for your plan.')])
out += related_block([
    card(WOMEN, 'Virtuesse™ Hair Replacement', 'A custom, non-surgical system for fuller coverage.', W+'virtuesse/'),
    card(WOMEN, 'Hair Additions (DermaStrand™)', 'A lightweight option that blends new strands with your own hair.', W+'hair-additions/'),
    card(WIG, 'Medical &amp; Chemo Wigs', 'Gentle, personal guidance for hair loss from medical causes.', '/services/medical-wigs/')])
out += contact_block()
open(sys.argv[1], 'w').write(out)
