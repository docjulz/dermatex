import sys; sys.path.insert(0, '.')
from pagelib import *
W='/services/womens-hair-replacement/'
DS='2024/12/DermaStrand-Orange-County-scaled-1.jpg'
out = hero_block('Hair additions · DermaStrand™', 'DermaStrand™ Hair Additions in Orange County',
                 'A lightweight way to add volume where you need it, blended with your own hair. For women and men. Private consultations in Laguna Hills.',
                 '2024/12/dermastrand-hair-addition-women-laguna-hills-ca.jpg')
out += strip_block(['Serving Orange County since 1986', 'Free private consultation', 'Non-surgical, matched to your hair'])
out += sticky_block()
out += split_block('canvas', 'A simple, feather-light option', 'Add hair where you need it.',
                   'DermaStrand™ hair additions add new strands to your own hair, matched in color and texture, including at the crown. It is a non-surgical option, usually done in a single visit, and a good fit for early-stage thinning.',
                   'Who it’s for',
                   ['Women and men with early-stage thinning', 'Anyone who wants more volume at the crown or part', 'People who prefer a lighter option than a full system', 'Anyone who wants to keep styling their own hair'],
                   '2024/12/hair-additions-for-women-orange-county-california.jpg', 'Woman with fuller, natural-looking hair')
out += features_block('soft', 'Why choose hair additions', 'Light, natural, and matched to you.', [
    ('Matched strands', 'New strands are chosen to match your natural color and texture.'),
    ('Where you need it', 'Hair is added where it is thinnest, including the crown.'),
    ('No glue or clips', 'Added without glue, clips or chemicals. Your specialist explains how it works.'),
    ('Style freely', 'Wear and style your hair the way you normally do, with guidance on care.')])
out += steps_block('white', [
    ('01 / Consultation', 'Start with a conversation', 'A free, private consultation of about one hour, in studio or by Zoom.'),
    ('02 / Evaluation', 'We look at your hair', 'We talk through where you are thinning and what you would like.'),
    ('03 / Match', 'Choose your strands', 'Color and texture are matched to your own hair.'),
    ('04 / Care', 'Know how to care for it', 'We explain everyday care and any follow-up that may be needed.')])
out += expect_block([
    ('Appointment length', 'Your consultation takes about one hour, in studio or by Zoom.'),
    ('Maintenance', 'We’ll explain how often to visit and what care looks like.'),
    ('Longevity', 'Added strands shed naturally over time. We’ll explain what to expect.'),
    ('Everyday care', 'We’ll show you how to wash, style and care for it day to day.')])
out += cost_block('Cost depends on how much hair is added and your plan. We’ll go over it with you at your consultation, including ongoing care.')
out += faq_block([
    ('What are DermaStrand™ hair additions?', 'A non-surgical way to add strands to your own hair for more volume, matched to your color and texture.'),
    ('Is it the same as extensions?', 'Not quite. Hair additions are aimed at adding volume where you are thinning. Extensions add length and fullness. Your specialist can help you choose.'),
    ('Is it for men too?', 'Yes. Hair additions can work for men and women with early-stage thinning.'),
    ('Will the added hair shed?', 'Yes. Added strands shed naturally over time, so follow-up care is part of the plan.'),
    ('How do I get a personal quote?', 'Book a consultation. We’ll explain the available choices and the cost for your plan.')])
out += related_block([
    card(WOMEN, 'Virtuesse™ Hair Replacement', 'A custom, non-surgical system for fuller coverage.', W+'virtuesse/'),
    card(WOMEN, 'Hair Extensions', 'Add fullness, body and length to the hair you have.', W+'hair-extensions/'),
    card(MEN, 'Men’s Hair Replacement', 'Custom, non-surgical systems made with natural human hair.', '/services/mens-hair-replacement/')])
out += contact_block()
open(sys.argv[1], 'w').write(out)
