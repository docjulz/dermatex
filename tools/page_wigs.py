import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Medical wigs', 'Medical, Chemo &amp; Alopecia Wigs in Orange County',
                 'Custom human hair wigs for hair loss from medical causes, fitted with care and privacy in Laguna Hills.',
                 '2024/05/female-hair-loss-treatment-orange-county.jpg')
out += strip_block(['Serving Orange County since 1986', 'Private consultations', '100% human hair, custom-made'])
out += sticky_block()
out += split_block('canvas', 'Medical hair loss', 'Gentle, personal wig fittings.',
                   'Our custom wigs are made from 100% human hair and matched to your texture, natural color, density and style. They are designed to be lightweight and gentle on a sensitive scalp.',
                   'Who it’s for',
                   ['Alopecia areata, totalis or universalis', 'Hair loss from chemotherapy or radiation', 'Trichotillomania (compulsive hair pulling)', 'Hair loss from surgery, injury, burns, scarring, stress or chemical damage'],
                   '2021/09/human-hair-wigs-orange-county.jpg', 'Woman with a natural-looking human hair wig')
out += features_block('soft', 'Made personal', 'Made to fit you, not a shelf.', [
    ('100% human hair', 'European-style human hair for a natural look and feel.'),
    ('Hand-knotted', 'Hand-knotted, and partially or fully hand-tied construction.'),
    ('Gentle on sensitive scalps', 'Smaller caps for little or no hair, lightweight and cool.'),
    ('Style it your way', 'Human hair can be heat-styled, colored and cut. Synthetic hair cannot.')])
out += steps_block('white', [
    ('01 / Consultation', 'Start with a conversation', 'A private consultation of about one hour, in studio or by Zoom. Bring your questions.'),
    ('02 / Match', 'Matched to you', 'We match texture, natural color, density and style to your preferences.'),
    ('03 / Fit', 'Fitted for comfort', 'Your wig is fitted for comfort and a natural look.'),
    ('04 / Care', 'Learn to style and care', 'Learn how to style and care for your wig so it keeps looking its best.')])
out += videos_block('canvas', [('XCO8A3ZLvgM', 'Five reasons for medical hair loss, KUSI'), ('SvOnaeIHhd4', 'Hair loss solutions on FOX 5 San Diego')], 'Hear it from us.')
out += expect_block([
    ('Appointment length', 'Your consultation takes about one hour, in studio or by Zoom.'),
    ('Privacy', 'Consultations are private, in our Laguna Hills studio or by Zoom.'),
    ('Timing', 'We’ll talk through timing, especially if you are starting or planning treatment.'),
    ('Everyday care', 'We’ll show you how to wash, style and care for your wig.')])
out += cost_block('Every wig is custom-made, so cost depends on your plan. We’ll go over it with you at your consultation.')
out += faq_block([
    ('How is a custom wig different from a store-bought wig?', 'A custom wig is made for you, matched to your texture, color, density and style, and fitted for comfort. Off-the-shelf wigs are not made around your head or your hair.'),
    ('Why choose human hair over synthetic?', 'Human hair can be heat-styled, colored and cut. Synthetic wigs cannot.'),
    ('Can I wear a wig during treatment?', 'Many people find a wig a comfortable option during treatment. Talk with us about timing and fit.'),
    ('Is a wig covered by insurance?', 'Coverage varies by plan and situation. Ask your insurance provider and your accountant, and we can talk it through at your consultation.'),
    ('How do I get a personal quote?', 'Book a consultation. We’ll explain the available choices and the cost for your plan.')])
out += related_block([
    card(WOMEN, 'Women’s Hair Replacement', 'Virtuesse, additions, extensions and more.', '/services/womens-hair-replacement/'),
    card(MEN, 'Men’s Hair Replacement', 'Custom, non-surgical systems made with natural human hair.', '/services/mens-hair-replacement/'),
    card(SMP, 'Scalp Micropigmentation', 'A cosmetic option for the look of closely cropped hair.', '/services/scalp-micropigmentation/')])
out += contact_block()
open(sys.argv[1], 'w').write(out)
