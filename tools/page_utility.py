import sys; sys.path.insert(0, '.')
from pagelib import *
BG = '2021/10/wp-content.jpg'
def page(eyebrow, h1, lede, sections):
    return hero_block(eyebrow, h1, lede, BG, kind='service') + prose(sections, numbered=False)

privacy = page('Last updated December 15, 2026', 'Privacy Policy', 'How Dermatex Hair Replacement handles your information.', [
 ('Who we are', ['Dermatex Hair Replacement (“Dermatex,” “we,” “us”) is an independently owned non-surgical hair replacement studio at 23201 Mill Creek Dr #225, Laguna Hills, CA 92653. This policy covers this website, dermatexhair.com, and the information collected through it.']),
 ('Information we collect', ['Information you give us. When you request a call-back, send a message, request a consultation or book an appointment, we collect what you provide, such as your name, phone number, email address and message. If you choose to share details such as your gender or the type of hair loss you have, we collect that too. Please share only what you are comfortable sharing.',
   'Information collected automatically. Like most websites, we and our service providers may collect technical information such as your IP address, browser type, device and the pages you visit, using cookies and similar technologies.']),
 ('How we use your information', ['We use your information to respond to your inquiry, call you back, schedule and manage consultations and appointments, keep this website secure and improve it. Form submissions are emailed to our team and stored in our website’s administration area so we can follow up. Unless you ask us not to, we may also contact you about our services or changes to this policy.']),
 ('Who we share it with', ['We do not sell or rent your personal information. We share it outside Dermatex only as needed to serve you and run this website, with service providers such as our web host, our email delivery provider and our online booking provider.',
   'This website also uses third-party features, including online booking and scheduling (Vagaro), Google reviews (displayed through Trustindex), embedded YouTube videos, and links to Google Maps. These providers have their own privacy policies and may collect information, such as through cookies, when you use their features.']),
 ('Cookies', ['Cookies are small files stored by your browser. This website and the third-party features above may use them to work properly and to understand how the site is used. You can block or delete cookies in your browser settings; some features, such as booking and embedded videos, may not work without them.']),
 ('Your choices and access', ['You can ask us at any time to show you the information we hold about you, correct it, delete it, or stop contacting you. Call (949) 305-2661 or visit us at the address below, and we will help. If you are a California resident, these requests are yours to make, and we will not treat you differently for making them.']),
 ('Security', ['We limit access to personal information to team members who need it to do their jobs, and this website uses an encrypted (https) connection. No method of transmission over the internet is completely secure, so we cannot guarantee absolute security.']),
 ('Client photos and stories', ['Photos and stories of our clients appear on this website only with the client’s permission.']),
 ('Children', ['This website is not directed to children under 13, and we do not knowingly collect their personal information.']),
 ('Changes to this policy', ['We may update this policy from time to time. The date of the latest update appears at the top of this page.']),
 ('Contact us', ['Questions about this policy or your information? Call (949) 305-2661 or visit us at 23201 Mill Creek Dr #225, Laguna Hills, CA 92653.'])])

access = page('', 'Accessibility Statement', 'We want everyone to be able to use this website.', [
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
