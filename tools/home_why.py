import sys
U = 'https://serene-lightgray-gerbil-32.hostingersite.com/wp-content/uploads/2026/12/'
SLIDES = [
 ('D4901950-80A4-48CC-8255-107556E43C30.HEIC.webp', 'Client checking the side of his hair in a hand mirror'),
 ('A8648E16-FE47-49D2-B8F9-91321758463A.webp', 'Client holding a hand mirror to see the side of his hair'),
 ('BDC0F567-1658-40DB-87A7-EBE60D2174F6.webp', 'Client with short dark hair checking his hair in a hand mirror'),
 ('1B2D2DC7-59BE-4327-9863-A8ACACB1F947.webp', 'Client reviewing his hair with a hand mirror'),
 ('AA397E27-D228-4B01-AA7C-2E800D8F7222.HEIC.webp', 'Client in profile with his hair tied back'),
]
POINTS = ['Serving Orange County since 1980', 'A private studio in Laguna Hills', 'One-to-one work with a personal specialist',
          'Non-surgical with no recovery time', 'Made to match your style, material and color']
def slide(i, f, alt):
    return ('<div class="dx-slider__slide"><img src="%s%s" alt="%s" width="1200" height="1600" loading="lazy" decoding="async"/></div>' % (U, f, alt))
ui = ('<div class="dx-slider__ui"><div class="dx-slider__controls">'
 '<button type="button" class="dx-slider__btn dx-slider__prev" aria-label="Previous slide"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"></path></svg></button>'
 '<button type="button" class="dx-slider__btn dx-slider__toggle" aria-pressed="false" aria-label="Pause slideshow"><svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6v12M15 6v12"></path></svg><svg class="i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5l11 7-11 7z"></path></svg></button>'
 '<button type="button" class="dx-slider__btn dx-slider__next" aria-label="Next slide"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"></path></svg></button>'
 '</div></div>')
media = ('<!-- wp:html -->\n<div class="dx-why-media"><div class="dx-slider" data-interval="5000" aria-label="Clients reviewing their hair">'
 '<div class="dx-slider__track">' + ''.join(slide(i, f, a) for i, (f, a) in enumerate(SLIDES)) + '</div>' + ui + '</div></div>\n<!-- /wp:html -->\n')
li = ''.join('<!-- wp:list-item -->\n<li>%s</li>\n<!-- /wp:list-item -->\n' % t for t in POINTS)
section = ('<!-- wp:group {"tagName":"section","anchor":"why","className":"dx-section dx-section--navy","layout":{"type":"constrained","wideSize":"1312px"}} -->\n'
 '<section id="why" class="wp-block-group dx-section dx-section--navy">\n'
 '<!-- wp:group {"align":"wide","className":"dx-why-split","layout":{"type":"default"}} -->\n'
 '<div class="wp-block-group alignwide dx-why-split">\n'
 '<!-- wp:group {"className":"dx-why-copy dx-stack","layout":{"type":"default"}} -->\n<div class="wp-block-group dx-why-copy dx-stack">\n'
 '<!-- wp:paragraph {"className":"dx-eyebrow"} -->\n<p class="dx-eyebrow">08 / Why Orange County chooses Dermatex</p>\n<!-- /wp:paragraph -->\n'
 '<!-- wp:heading -->\n<h2 class="wp-block-heading">Personal care. Lasting confidence.</h2>\n<!-- /wp:heading -->\n'
 '<!-- wp:list {"className":"dx-why"} -->\n<ul class="wp-block-list dx-why">' + li + '</ul>\n<!-- /wp:list -->\n'
 '</div>\n<!-- /wp:group -->\n' + media + '</div>\n<!-- /wp:group -->\n</section>\n<!-- /wp:group -->\n')
open('tools/generated/home-why.html', 'w').write(section)
php = ('<?php\n/**\n * Title: Homepage: Why Orange County chooses Dermatex\n * Slug: dermatex/why\n * Categories: dermatex-home\n * Keywords: why, benefits\n * Inserter: true\n */\n?>\n' + section)
open('patterns/why.php', 'w').write(php)
print(len(section))
