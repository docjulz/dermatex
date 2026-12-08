import sys, json; sys.path.insert(0, '.')
from pagelib import *
VID = '1FUz0ImUiQI'   # video from the original Virtual Reality page
out = hero_block('Men’s hair replacement', 'Virtual Reality Hair Replacement for Men in Orange County',
                 'Virtual Reality™ is our custom, non-surgical hair replacement for men, made with natural human hair and matched to your own. Private consultations in Laguna Hills.',
                 '2023/09/mm1.jpg')

left = grp('dx-stack', p('Virtual Reality™ custom men’s hair replacement', 'dx-eyebrow') + h('A natural look, made for you.') +
           p('Great hair replacement begins with a system made individually for you. Our Virtual Reality men’s hair systems use only the best Euro-textured natural human hair for a natural look and feel.') +
           p('If you lead an active lifestyle and enjoy exercising, swimming, skiing, sweating and high-impact sports, Virtual Reality could be the men’s hair loss solution you’ve been looking for.') +
           h('Total hair loss solutions for men', 3) +
           p('Have a full head of great-looking hair again, and feel great about the image you project. Virtual Reality integrates with your own existing hair, matching its color, density and angle of growth, so you can stop checking the mirror every five minutes.'))
right = grp('dx-stack', embed(VID, 'Virtual Reality men’s hair replacement from Dermatex'))
out += section('canvas', grp('dx-grid dx-grid--2 dx-split', left + right))

out += section('soft', p('How it works', 'dx-eyebrow') + h('State-of-the-art, non-surgical men’s hair restoration.') +
    grp('dx-grid dx-grid--3',
        feature('01', 'A private consultation first', 'The process begins with an in-depth, private consultation about your concerns and preferences. Our experienced professionals then customize your system to match your natural hair color, texture and style.') +
        feature('02', 'No surgery', 'Forget uncomfortable, invasive procedures. Virtual Reality is a non-surgical, non-invasive men’s hair loss solution you can get excited about.') +
        feature('03', 'Comfortable every day', 'The technology allows for comfort and cool breathability, making it practical for everyday wear and restored confidence.')))

FAQS = [
    ('What is Virtual Reality hair replacement?', 'Virtual Reality is Dermatex’s custom, non-surgical hair replacement for men. It is made with natural human hair and matched to the color, density and angle of growth of your own hair, then fitted and styled to blend in.'),
    ('Is Virtual Reality a non-surgical hair replacement for men?', 'Yes. There is no surgery, no incision and no recovery period.'),
    ('Can I swim and work out with it?', 'Yes. Exercising, swimming, skiing and sweating are part of everyday life for our clients. Your specialist will explain how to care for your system.'),
    ('How much does it cost?', 'Every system is custom-made, so cost depends on your plan. Book a free consultation and we’ll explain the choices and the cost, with no pressure.'),
    ('Where can I get Virtual Reality hair replacement in Orange County?', 'Dermatex Hair Replacement Center is in Laguna Hills, at 23201 Mill Creek Dr #225, and has served Orange County for over 40 years. Consultations are free, private and about one hour, in the studio or by Zoom.')]
out += faq_block(FAQS)
schema = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}
out += '<!-- wp:html -->\n<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False, separators=(',', ':')) + '</script>\n<!-- /wp:html -->\n'
out += contact_block()
out = out.replace('Book a Consultation', 'Book a Free Consultation')
open(sys.argv[1], 'w').write(out)
print(len(out))
