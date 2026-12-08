import json,sys
def link(label,url): return f'<!-- wp:navigation-link {json.dumps({"label":label,"type":"custom","url":url,"kind":"custom"},ensure_ascii=False,separators=(",",":"))} /-->'
def sub(label,url,kids):
    a=json.dumps({"label":label,"type":"custom","url":url,"kind":"custom"},ensure_ascii=False,separators=(",",":"))
    return f'<!-- wp:navigation-submenu {a} -->\n'+'\n'.join(link(*k) for k in kids)+'\n<!-- /wp:navigation-submenu -->'
MAIN='\n'.join([
 sub('Men','/services/mens-hair-replacement/',[("Men’s Hair Replacement",'/services/mens-hair-replacement/'),('Virtual Reality Hair Replacement','/services/mens-hair-replacement/virtual-reality/'),('Scalp Micropigmentation','/services/scalp-micropigmentation/')]),
 sub('Women','/services/womens-hair-replacement/',[("Women’s Hair Replacement",'/services/womens-hair-replacement/'),('Virtuesse','/services/womens-hair-replacement/virtuesse/'),('Hair Additions','/services/womens-hair-replacement/hair-additions/'),('Hair Extensions','/services/womens-hair-replacement/hair-extensions/'),('Medical, Chemo & Alopecia Wigs','/services/medical-wigs/'),('Scalp Micropigmentation','/services/scalp-micropigmentation/')]),
 sub('How It Works','/how-it-works/',[('How It Works','/how-it-works/'),('Surgical vs. Non-Surgical Guide','/how-it-works/hair-system-vs-transplant/'),('FAQ','/how-it-works/faq/')]),
 sub('Stories','/stories/',[('Client Stories','/stories/'),('Reviews','/reviews/')]),
 link('About','/about/'),link('Contact','/contact/'),link('Journal','/blog/')])
FOOT='\n'.join([link(*x) for x in [("Men’s Hair Replacement",'/services/mens-hair-replacement/'),("Women’s Hair Replacement",'/services/womens-hair-replacement/'),('Scalp Micropigmentation','/services/scalp-micropigmentation/'),('Medical, Chemo & Alopecia Wigs','/services/medical-wigs/'),('How It Works','/how-it-works/'),('Surgical vs. Non-Surgical Guide','/how-it-works/hair-system-vs-transplant/'),('FAQ','/how-it-works/faq/'),('Client Stories','/stories/'),('Reviews','/reviews/'),('About','/about/'),('Contact','/contact/'),('Journal','/blog/')]])
open('generated/menu-main.html','w').write(MAIN); open('generated/menu-footer.html','w').write(FOOT)
print(len(MAIN),len(FOOT))
