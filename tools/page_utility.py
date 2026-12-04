import sys; sys.path.insert(0, '.')
from pagelib import *
BG = '2021/10/wp-content.jpg'
def page(eyebrow, h1, lede, sections):
    return hero_block(eyebrow, h1, lede, BG, kind='service') + prose(sections)

privacy = page('Legal', 'Privacy Policy', 'How Dermatex Hair Replacement handles your information.', [
 ('Who we are', ['Dermatex Hair Replacement (“Dermatex,” “we,” “us”) is a non-surgical hair replacement studio at 23201 Mill Creek Dr #225, Laguna Hills, CA 92653. This policy explains what information we collect through this website and how we use it.']),
 ('Information we collect', ['Information you give us. When you contact us, request a consultation or book an appointment, we collect the details you provide, such as your name, email address, phone number and message.',
   'Information collected automatically. Like most websites, we and our service providers may collect technical information such as your IP address, browser type, device and the pages you visit, using cookies and similar technologies.']),
 ('How we use your information', ['We use your information to respond to your questions, schedule and manage consultations and appointments, improve this website, and keep it secure. We do not sell your personal information.']),
 ('Services we use', ['This website may use third-party services, including online booking and scheduling, embedded videos (YouTube), maps (Google Maps) and website analytics. These providers have their own privacy policies and may collect information when you use their features.']),
 ('Client photos and stories', ['Photos and stories of our clients appear on this website only with the client’s permission.']),
 ('Your choices', ['You can ask us to update or delete the information you have given us, or stop contacting you, by calling (949) 305-2661. You can control cookies through your browser settings.']),
 ('Children', ['This website is not directed to children under 13, and we do not knowingly collect their personal information.']),
 ('Changes to this policy', ['We may update this policy from time to time. The date of the latest update will appear on this page.']),
 ('Contact us', ['Questions about this policy? Call (949) 305-2661 or visit us at 23201 Mill Creek Dr #225, Laguna Hills, CA 92653.'])])

access = page('Accessibility', 'Accessibility Statement', 'We want everyone to be able to use this website.', [
 ('Our commitment', ['Dermatex Hair Replacement is committed to making this website usable for everyone, including people with disabilities. We aim to follow the Web Content Accessibility Guidelines (WCAG) 2.1, Level AA.']),
 ('What we do', ['We design with readable type and strong color contrast, support keyboard navigation, provide text alternatives for images, label form fields, and make our pages work on phones, tablets and desktops.']),
 ('Known limitations', ['Some content, such as embedded videos and maps from other providers, is outside our direct control. If you find something hard to use, please tell us.']),
 ('Need help or have feedback?', ['Call us at (949) 305-2661 and we will gladly help you with anything on this website, or arrange a consultation in a way that works for you. Please tell us the page and the problem you ran into so we can fix it.'])])

thanks = hero_block('Thank you', 'Thank You', 'We have received your message and will be in touch during studio hours.', BG, kind='service')
thanks += section('white', grp('dx-stack', p('What happens next', 'dx-eyebrow') + h('A specialist will follow up with you.') +
    p('Studio hours: Mon–Fri 9:00am–6:00pm · Sat 9:00am–5:00pm · Sun closed.') +
    p('In the meantime, you may like to read the questions we hear most, or see our clients’ stories.') +
    btns(btn('Read the FAQ', '/how-it-works/faq/', 'is-style-secondary') + btn('See client stories', '/stories/', 'is-style-gold'))))

for n, c in (('privacy', privacy), ('accessibility', access), ('thank-you', thanks)):
    open(f'/tmp/val5/{n}.html', 'w').write(c)
