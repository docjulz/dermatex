import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Scalp micropigmentation', 'Scalp Micropigmentation in Orange County',
                 'A cosmetic technique that uses pigment to create the look of closely cropped hair follicles, for men and women. Private consultations in Laguna Hills.',
                 '2025/02/Dermatex-Hair-Replacement-Orange-County-CA-Men-Women.jpg')
out += strip_block(['Serving Orange County since 1980', 'Free private consultation', 'For men and women'])
out += sticky_block()
out += split_block('canvas', 'A different approach', 'The look of fuller hair, without growing it.',
                   'Scalp micropigmentation (SMP) uses micro-needling and pigment to create the appearance of closely cropped hair follicles. It does not grow hair. It changes how your hair and scalp look.',
                   'Who it’s for',
                   ['Men and women with thinning hair or hair loss', 'Those with male pattern baldness or female pattern thinning', 'Anyone who wants the look of a closely cropped style', 'People looking to soften the look of scarring, including from a hair transplant'],
                   '2022/08/scalp-micropigmentation-laguna-hills.jpg', 'Close-up of a scalp micropigmentation result')
out += features_block('soft', 'Made personal', 'Designed around your hair and your goals.', [
    ('Matched to you', 'Pigments are matched to your natural hair color.'),
    ('A defined hairline', 'Discuss the shape and placement of your hairline.'),
    ('Added density', 'Fill in thinning areas such as the crown, temples and part.'),
    ('Soften scarring', 'Can help soften the look of scarring.')])
out += steps_block('white', [
    ('01 / Consultation', 'Start with a conversation', 'A private, no-obligation consultation of about one hour, in studio or by Zoom.'),
    ('02 / Plan', 'Shape your look', 'Talk through your hairline, density and pigment shade, and whether SMP suits you.'),
    ('03 / Treatment', 'Your sessions', 'Your specialist explains how many sessions to plan for and what each involves.'),
    ('04 / Aftercare', 'Know what comes next', 'You will get clear aftercare guidance and learn what maintenance to expect.')])
out += expect_block([
    ('Appointment length', 'Your consultation takes about one hour, in studio or by Zoom.'),
    ('Sessions', 'We’ll explain how many sessions are typical for your plan.'),
    ('Longevity', 'We’ll explain how results are expected to age and whether touch-ups are needed.'),
    ('Aftercare', 'You will receive clear aftercare guidance before you begin.')])
out += cost_block('Cost depends on the areas treated and your plan. We’ll go over it with you at your consultation, including any follow-up sessions.')
out += faq_block([
    ('Is scalp micropigmentation a scalp tattoo?', 'SMP is related to tattooing, but it is a different technique. It uses specialized pigments and very fine micro-needles to create the look of hair follicles on the scalp. Your specialist can explain the differences at your consultation.'),
    ('Does SMP grow hair?', 'No. SMP is cosmetic. It creates the appearance of closely cropped hair follicles and does not regrow hair.'),
    ('Who is a good candidate for SMP?', 'Men and women with thinning hair, pattern hair loss or scarring may be candidates. A private consultation is the best way to find out whether SMP suits you.'),
    ('How many sessions will I need?', 'It depends on the areas treated and your goals. Your specialist will explain what to plan for.'),
    ('What aftercare should I expect?', 'You will receive clear aftercare guidance from your specialist before you begin.'),
    ('Can SMP cover scars?', 'SMP can help soften the look of scarring, including from a hair transplant. We’ll tell you what is realistic for your situation.')])
out += related_block([
    card(MEN, 'Men’s Hair Replacement', 'Custom, non-surgical systems made with natural human hair.', '/services/mens-hair-replacement/'),
    card(WOMEN, 'Women’s Hair Replacement', 'Virtuesse, additions, extensions and more.', '/services/womens-hair-replacement/'),
    card(WIG, 'Medical &amp; Chemo Wigs', 'Gentle, personal guidance for hair loss from medical causes.', '/services/medical-wigs/')])
out += contact_block()
open(sys.argv[1], 'w').write(out)
