import sys; sys.path.insert(0, '.')
from pagelib import *
out = hero_block('Guide', 'Surgical vs. Nonsurgical Hair Replacement',
                 'An honest side-by-side look, and why so many people in Orange County choose non-surgical hair replacement with Dermatex.',
                 '2021/10/wp-content.jpg', kind='info')
toc = ['What surgical means', 'What non-surgical means', 'Side by side', 'Why people choose non-surgical', 'When surgery can make sense', 'Why Dermatex']
out += info_main('The short version', 'Two very different roads to a fuller head of hair.',
                 ['A hair transplant moves your own hair from one part of your scalp to another. Non-surgical hair replacement gives you a custom, cosmetic solution with no operation at all.',
                  'For many people, especially those with moderate to severe or still-progressing hair loss, non-surgical is the simpler, more predictable and more flexible choice. This guide explains why, and where surgery may still fit.'], toc)
out += takeaways(['A transplant is a surgical procedure that takes about 4 to 8 hours, and new growth can take 6 to 12 months to fill in.',
                  'Non-surgical replacement means no surgery, no incision and no recovery period.',
                  'Surgery depends on healthy donor hair and a stable pattern of loss, so not everyone is a candidate.',
                  'A transplant generally costs $4,000 to $15,000 and most insurance plans do not cover it.',
                  'Dermatex has served Orange County since 1986. Your first consultation is free and private.'])
out += download_band('/wp-content/uploads/2026/12/Dermatex-Guide-Surgical-vs-Nonsurgical-Hair-Replacement.pdf', 'compact', 'Prefer to read it later?', 'Download this guide as a PDF to print or share.', '4 pages · Free, no sign-up')
out += prose([
    ('What surgical means', ['A hair transplant moves healthy hairs from a donor area, usually the back and sides of the scalp, to the areas that are thinning. Surgeons use one of two methods: removing a strip of scalp, or taking individual grafts one at a time.',
                             'Depending on the size of the area, the procedure takes about 4 to 8 hours. The transplanted hair typically sheds in the first weeks, then regrows, and full results can take 6 to 12 months. Some people need more than one procedure over time, and a transplant is generally used when other treatments have not worked.']),
    ('What non-surgical means', ['There is no surgery, no incision and no recovery period. A custom hair system or addition is made for you, with color, density and style matched to your own hair, and your specialist fits it and shows you how to wear and style it.',
                                 'It is a cosmetic solution that sits on top of or blends with the hair you have. It does not treat the cause of hair loss, and it is maintained with regular visits, much like regular haircuts.']),
    ('Why people choose non-surgical', ['You decide how you look. Your solution is designed around you, so you are not waiting a year to find out how a procedure turned out.',
                                        'There is nothing to heal. No downtime, no bandages, and no time off work for recovery.',
                                        'It works when surgery may not. Transplants rely on healthy donor hair, and a very small percentage of women are good transplant candidates because of diffuse thinning. Non-surgical options can suit hair loss that is moderate, severe or still progressing.',
                                        'You avoid surgical risk. As with any surgery, a transplant carries risks, such as follicle inflammation or infection that may need antibiotics.',
                                        'Cost is explained up front. We walk you through the choices and the full picture at your consultation, with no pressure.']),
    ('When surgery can make sense', ['A transplant can be a good fit for someone with a stable, well-defined pattern of loss, plenty of healthy donor hair, realistic expectations, and the budget, time and patience for surgery and recovery. A board-certified dermatologist or a qualified surgeon is the right person to assess that.',
                                     'We would rather tell you honestly what suits you than sell you the wrong thing. If surgery is a better fit, we will say so.']),
    ('Why Dermatex', ['Serving Orange County since 1986: more than 40 years of helping men and women feel like themselves again.',
                      'Independently owned and operated: not part of any larger network or chain, so the advice you get is about you.',
                      'Private, one-on-one consultations: free, about one hour, in our Laguna Hills studio or by Zoom. Your questions come first.',
                      'Custom for every client: your solution is designed and matched to you, then looked after at regular visits.',
                      'Real stories: read how clients describe the change in our Client Stories.'])],
    callout=(2, 'Talk to a doctor first when it matters', 'Sudden, patchy or unexplained hair loss, or scalp pain, redness or irritation, deserves medical advice first. A cosmetic consultation is not a medical assessment.'))
out += table('Side by side', 'Hair transplant vs. non-surgical hair replacement.',
             'A starting point for your questions. Costs and timelines vary by person.',
             ['', 'Hair transplant', 'Non-surgical (Dermatex)'],
             [['What it is', 'Surgery that moves your own hair to thinning areas', 'A custom, cosmetic hair system or addition; no surgery'],
              ['Procedure', 'About 4 to 8 hours, depending on the area', 'Designed and fitted by your specialist after a private consultation'],
              ['Recovery', 'Tenderness and bandages; many people return to work within days', 'None; no incision and no downtime'],
              ['Time to full results', 'Shedding first, with full growth over 6 to 12 months', 'Your look is designed with you and fitted; no waiting for growth'],
              ['Who it suits', 'Stable pattern loss with enough healthy donor hair', 'A wide range of hair loss, including moderate, severe or progressing loss'],
              ['Cost', 'Generally $4,000 to $15,000; most insurance does not cover it', 'Depends on the option and plan; explained at your free consultation'],
              ['Ongoing care', 'Little once healed, though more procedures may be needed if loss continues', 'Regular visits to keep it fitting and looking natural']])
out += download_band('/wp-content/uploads/2026/12/Dermatex-Guide-Surgical-vs-Nonsurgical-Hair-Replacement.pdf', 'full', 'Download the guide as a PDF', 'The side-by-side comparison, the questions to ask and the sources, in a clean four-page guide you can print or share.', '4 pages · Free, no sign-up')
out += faq_block([
    ('Is non-surgical better than a hair transplant?', 'It depends on you. For many people with moderate to severe or progressing hair loss, non-surgical is the more predictable, flexible choice with no surgery or recovery. Your specialist will tell you honestly what fits.'),
    ('How long does a transplant take to show results?', 'New growth usually begins a few months after surgery, and healing and full results can take 6 to 12 months.'),
    ('Does insurance cover a hair transplant?', 'Most insurance plans do not cover it.'),
    ('Is non-surgical hair replacement permanent?', 'It is a cosmetic solution that is maintained with regular visits, not a one-time procedure. Your specialist will explain what to expect.'),
    ('Do I need to see a doctor first?', 'If your hair loss is sudden, patchy or unexplained, or your scalp is painful or irritated, see a doctor first.')])
out += section('canvas', grp('dx-footnotes', p('<strong>Sources:</strong> American Academy of Dermatology (aad.org); Cleveland Clinic; Mayo Clinic; WebMD, &ldquo;Hair Transplants: What to Expect&rdquo;; Healthline, &ldquo;Is a hair transplant permanent?&rdquo;; True, R.H., &ldquo;Is Every Patient of Hair Loss a Candidate for Hair Transplant?&rdquo; (2021).', 'dx-note')))
out += related_cards([
    rcard(MEN[0], MEN[1], 'Men', 'Men’s Hair Replacement', 'Custom systems made with natural human hair.', '/services/mens-hair-replacement/', 'Explore men’s options →'),
    rcard(WOMEN[0], WOMEN[1], 'Women', 'Women’s Hair Replacement', 'Systems, additions, extensions and wigs.', '/services/womens-hair-replacement/', 'Explore women’s options →'),
    rcard(SMP[0], SMP[1], 'Cosmetic', 'Scalp Micropigmentation', 'A cosmetic option for the look of closely cropped hair.', '/services/scalp-micropigmentation/', 'Explore SMP →')])
out += contact_block()
import re
# no eyebrows above headings (client preference); keep non-heading labels like "On this page"
out = re.sub(r'<!-- wp:paragraph \{"className":"dx-eyebrow"\} -->\n<p class="dx-eyebrow">[^<]*</p>\n<!-- /wp:paragraph -->\n(?=<!-- wp:heading)', '', out)
out = out.replace('{"className":"dx-table"}', '{"className":"dx-table dx-table--zebra"}').replace('class="wp-block-table dx-table"', 'class="wp-block-table dx-table dx-table--zebra"')
open(sys.argv[1], 'w').write(out)
