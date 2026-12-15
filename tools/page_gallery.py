import sys; sys.path.insert(0, '.')
from pagelib import *

PHOTOS = [
    ('2025/11/1doc.jpg', 'Dermatex Hair Replacement Laguna Hills CA'),
    ('2025/08/mens-hair-loss-replacement-options-orange-county.jpg', 'Men’s hair loss replacement options in Orange County'),
    ('2025/02/Dermatex-Men-Results-1.jpg', 'Dermatex men’s hair replacement results'),
    ('2025/02/Dermatex-Women-Results-3.jpg', 'Dermatex women’s hair replacement results'),
    ('2025/04/womens-hair-replacement-orange-county-ca.jpg', 'Women’s hair replacement in Orange County'),
    ('2025/04/mens-hair-replacement-procedure-orange-county-ca.jpg', 'Men’s hair replacement fitting in Orange County'),
    ('2025/02/Dermatex-Orange-County-Hair-Replacement-for-Men.jpg', 'Dermatex hair replacement for men'),
    ('2025/02/Dermatex-Hair-Replacement-Orange-County-Women.jpg', 'Dermatex hair replacement for women'),
    ('2024/05/california-custom-mens-hair-replacement-orange-county.jpg', 'Custom men’s hair replacement in Orange County'),
]
VIDEOS = [
    ('1FUz0ImUiQI', 'Virtual reality hair replacement for men'),
    ('0NAmPzOp56Y', 'Five reasons for medical hair loss (KUSI)'),
    ('VqgeFrQdcs4', 'Men’s non-surgical hair restoration, San Diego and Orange County'),
]

def photo(path, alt):
    return img(path, alt, 'dx-photo', lightbox=True, size='large')

def short(vid, caption):
    return ('<!-- wp:html -->\n<figure class="dx-short"><iframe src="https://www.youtube-nocookie.com/embed/%s?rel=0&modestbranding=1&playsinline=1" '
            'title="%s" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>'
            '<figcaption>%s</figcaption></figure>\n<!-- /wp:html -->\n') % (vid, caption, caption)

out = hero_block('Gallery', 'Photos & Videos',
                 'A look at our Laguna Hills studio, our work and the people we help. Watch and browse, then book a free, private consultation when you’re ready.',
                 '2025/02/Dermatex-Hair-Replacement-Orange-County-CA-Men-Women.jpg', kind='media')
out += strip_block(['<a href="#photos">Photos</a>', '<a href="#videos">Videos</a>', '<a href="/stories/">Client stories</a>'])
out += grp('dx-section is-style-band-canvas', grp('dx-stack', p('Photos', 'dx-eyebrow') + h('Inside Dermatex') +
        grp('dx-photos', ''.join(photo(a, b) for a, b in PHOTOS)), align='wide'), tag='section').replace('<section class="wp-block-group', '<section id="photos" class="wp-block-group', 1)
vids = grp('dx-grid dx-grid--3', ''.join(embed(v, c) for v, c in VIDEOS))
out += grp('dx-section is-style-band-soft', grp('dx-stack', p('Videos', 'dx-eyebrow') + h('Watch and learn') + vids +
        short('fLbYY5FgYhI', 'Boost confidence with a non-surgical hair solution'), align='wide'), tag='section').replace('<section class="wp-block-group', '<section id="videos" class="wp-block-group', 1)
out += contact_block()
open(sys.argv[1], 'w').write(out)
print(len(out))
