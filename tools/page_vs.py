import sys, re; sys.path.insert(0, '.')
from pagelib import *
ASOF = 'December 6, 2026'
out = hero_block('', 'Dermatex vs. HairClub',
                 'A fair, side-by-side guide to choosing a hair replacement provider in Orange County, and the questions to ask any of them.',
                 '2021/10/wp-content.jpg', kind='info')
toc = ['Why people choose Dermatex', 'Who it’s for', 'About HairClub', 'Side by side', 'Questions to ask any provider']
out += info_main('Comparison guide', 'Two different ways to get help with hair loss.',
                 ['HairClub is a national company with more than 100 centers. Dermatex is an independent, private studio in Laguna Hills that has served Orange County since 1986. Both offer a free consultation, and both can help you understand your options.',
                  'This guide compares them on facts that can be checked, so you can decide what fits you. Information about HairClub comes from its public website as of ' + ASOF + '.'], toc)
out += takeaways(['HairClub offers a wide range, including medical regrowth programs and hair transplants through affiliated physicians. Dermatex focuses on custom, non-surgical hair replacement.',
                  'Dermatex is independently owned and operated, with one private studio in Laguna Hills and one-on-one consultations.',
                  'HairClub publishes starting prices. Dermatex explains cost at your free consultation.',
                  'Whichever you choose, ask about contract terms, ownership of your system, visit schedule and first-year cost before you commit.'])
out += download_band('/wp-content/uploads/2026/12/Dermatex-Guide-Dermatex-vs-HairClub.pdf', 'compact', 'Prefer to read it later?', 'Download this comparison as a PDF to print or share.', '4 pages · Free, no sign-up')
out += prose([
    ('Why people choose Dermatex', ['A studio, not a chain. Dermatex is independently owned and operated, with one private studio in Laguna Hills. There is no larger network behind it, so the people who greet you are the people who work with you.',
                        'A story that began in 1986. For more than 40 years, Dermatex has helped men and women across Orange County feel like themselves again, one private conversation at a time.',
                        'It starts with you. Your free consultation is one-on-one, about an hour, in the studio or by Zoom. We listen first, then design a custom, non-surgical solution matched to your hair, your style and your life.',
                        'Rated 4.9 on Google from 146 reviews (as of ' + ASOF + ').',
                        'Clients tell it best. Spencer wore hats to cover his receding hairline, and today he no longer wears one. <a href="/stories/spencer/">Read Spencer’s story →</a> You can also <a href="/stories/">meet more Dermatex clients →</a>']),
    ], callout=None)
col = lambda title, paras: '<!-- wp:column -->\n<div class="wp-block-column">\n' + h(title, 3) + ''.join(p(x) for x in paras) + '</div>\n<!-- /wp:column -->\n'
men = col('For men', ['Male pattern baldness is the most common cause of hair loss in men, and a transplant can work for some. It is a surgery of about 4 to 8 hours, it generally costs $4,000 to $15,000 and most insurance plans do not cover it, and you may need another procedure later if you keep losing hair.<sup>3,4</sup> Donor hair is limited and this kind of hair loss is progressive.<sup>5</sup>',
                 'A non-surgical solution means no surgery, no incision and no recovery period. Spencer wore hats to cover his receding hairline, and today he no longer wears one. <a href="/stories/spencer/">Read Spencer’s story →</a> <a href="/services/mens-hair-replacement/">Explore men’s options →</a>'])
women = col('For women', ['Hair loss in women often looks different. Female pattern baldness is usually a diffuse thinning across the whole scalp, so the back and sides, which supply donor hair in a transplant, are often affected too.<sup>1,2</sup> Cleveland Clinic says a very small percentage of women are good candidates for a hair transplant.<sup>1</sup>',
                 'A non-surgical solution does not rely on donor hair, so it can suit women whose thinning is spread across the scalp, and women facing medical hair loss. “The more hair I lost, the more self-conscious I became.” Sara, Dermatex client. <a href="/services/womens-hair-replacement/">Explore women’s options →</a>'])
out += section('soft', hx('Who it’s for', slug('Who it’s for')) + '<!-- wp:columns -->\n<div class="wp-block-columns">\n' + men + women + '</div>\n<!-- /wp:columns -->\n')
out += prose([
    ('About HairClub', ['HairClub says it has been in business since 1976, has served more than 500,000 clients, and operates more than 100 centers across the U.S., Canada and Puerto Rico. It offers a prevention and regrowth program, Xtrands+ non-surgical hair replacement, scalp micropigmentation, and hair transplants through affiliated Bosley Medical Group physicians.',
                        'HairClub may suit someone who wants medical regrowth programs or a transplant, or who values a large national network. If your hair loss is sudden or unexplained, see a doctor first.']),
    ('Questions to ask any provider', ['Is there a contract or minimum term, and how do I cancel?',
                                       'Who owns my hair system, and what happens if I stop?',
                                       'How often are visits, and what does each visit include?',
                                       'What is my total cost in the first year, including maintenance and replacement systems?',
                                       'Who will work with me, and will it be the same person each time?',
                                       'Can I see examples and speak with a client?'])],
    callout=(1, 'Compare in person', 'The best comparison is a free consultation at each. Bring this list of questions and compare the answers side by side.'))
out += table('Side by side', 'Dermatex vs. HairClub.', 'HairClub details are from its public website, and ratings are from Google, as of ' + ASOF + '. Check with each provider for current information.',
             ['', 'Dermatex', 'HairClub'],
             [['Ownership', 'Independently owned and operated', 'National company'],
              ['Locations', 'One private studio in Laguna Hills', '100+ centers in the U.S., Canada and Puerto Rico'],
              ['Surgical options', 'No surgery; non-surgical only', 'Hair transplants through affiliated Bosley Medical Group physicians'],
              ['Consultation', 'Free, private, one-on-one, about one hour; studio or Zoom', 'Free, in person, with scalp and hair analysis and a personalized plan'],
              ['Google rating', '4.9 from 146 reviews', '4.4 from 60 reviews (Orange, CA center)'],
              ['Published pricing', 'Not published; explained at your consultation', 'Starting prices listed: $349/month (prevention and regrowth), $400/month (Xtrands+); SMP typically $399 per session, three or more sessions'],
              ['Contract and cancellation', 'Ask at your consultation', 'Ask at your consultation']])
out += section('canvas', grp('dx-footnotes', p('<strong>Note:</strong> Dermatex is independent and is not affiliated with HairClub or Bosley. HairClub and other names are trademarks of their owners and are used here only to identify them. HairClub information was taken from its public website on ' + ASOF + ' and may have changed. Dermatex does not offer hair transplants.', 'dx-note') + p('<strong>Sources:</strong> (1) Cleveland Clinic, <a href="https://my.clevelandclinic.org/cosmetic-plastic-surgery/procedures/hair-loss/hair-replacement-surgery-transplant.aspx">Hair Replacement Surgery/Hair Transplant</a>. (2) WebMD, <a href="https://www.webmd.com/a-to-z-guides/women-hair-restoration">Women and Hair Restoration</a>. (3) American Academy of Dermatology, <a href="https://www.aad.org/public/skin-hair-nails/hair-care/hair-transplant">Hair transplant</a>, and WebMD, <a href="https://www.webmd.com/skin-problems-and-treatments/hair-loss/hair-transplants%232">Hair Transplants: What to Expect</a>. (4) WebMD, <a href="https://www.webmd.com/skin-problems-and-treatments/hair-loss/qa/how-is-a-hair-transplant-done">How a hair transplant is done</a>. (5) <a href="https://www.dermatologytimes.com/view/what-nps-and-pas-should-know-about-hair-transplantation">Dermatology Times</a>. HairClub, hairclub.com (landing page and Xtrands+ pages); Google ratings for Dermatex Hair Replacement Center (Laguna Hills) and HairClub (431 S Batavia St, Orange, CA). All accessed ' + ASOF + '. Dermatex information is from Dermatex.', 'dx-note')))
out += download_band('/wp-content/uploads/2026/12/Dermatex-Guide-Dermatex-vs-HairClub.pdf', 'full', 'Download the comparison as a PDF', 'The side-by-side comparison, the questions to ask any provider and the sources, in a clean four-page guide. Facts current as of ' + ASOF + '.', '4 pages · Free, no sign-up')
out += faq_block([
    ('Is Dermatex affiliated with HairClub?', 'No. Dermatex is independently owned and operated and is not part of HairClub or any larger network or chain.'),
    ('Does Dermatex offer hair transplants?', 'No. Dermatex offers non-surgical solutions. If surgery is a better fit for you, we will say so.'),
    ('How much does Dermatex cost?', 'It depends on the option and plan. Your free consultation explains the choices and the full picture, with no pressure.'),
    ('Can I visit both before deciding?', 'Yes, and we encourage it. Compare the answers to the questions above.')])
out += related_cards([
    rcard(MEN[0], MEN[1], 'Men', 'Men’s Hair Replacement', 'Custom systems made with natural human hair.', '/services/mens-hair-replacement/', 'Explore men’s options →'),
    rcard(WOMEN[0], WOMEN[1], 'Women', 'Women’s Hair Replacement', 'Systems, additions, extensions and wigs.', '/services/womens-hair-replacement/', 'Explore women’s options →'),
    rcard(SMP[0], SMP[1], 'Cosmetic', 'Scalp Micropigmentation', 'A cosmetic option for the look of closely cropped hair.', '/services/scalp-micropigmentation/', 'Explore SMP →')])
out += contact_block()
out = re.sub(r'<!-- wp:paragraph \{"className":"dx-eyebrow"\} -->\n<p class="dx-eyebrow">[^<]*</p>\n<!-- /wp:paragraph -->\n(?=<!-- wp:heading)', '', out)
out = re.sub(r'<!-- wp:paragraph \{"className":"dx-eyebrow"\} -->\n<p class="dx-eyebrow"></p>\n<!-- /wp:paragraph -->\n', '', out)
out = out.replace('{"className":"dx-table"}', '{"className":"dx-table dx-table--zebra"}').replace('class="wp-block-table dx-table"', 'class="wp-block-table dx-table dx-table--zebra"')
open(sys.argv[1], 'w').write(out)
