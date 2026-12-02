"""Builds every page of the site from the product list below.
Edit PRODUCTS / CATS, then run: python3 build.py"""
import html
from guides import GUIDES

V = "10"
PIN = "https://in.pinterest.com/dailyselfcareroutines/"
BASE = "https://hasini2427.github.io/selfcare-routines/"
TODAY = "2026-12-02"

# slug, nav label, page title, h1, intro, image, image position, seo title, seo description
CATS = [
 ("skincare", "Skincare", "Skincare picks", "Skincare picks",
  "Cleansers, moisturisers, serums, sunscreen and eye patches, sorted by skin type.", "dewy.jpg", "center",
  "Best Skincare Products for Beginners: Cleanser, Moisturiser, Serum & Sunscreen",
  "Beginner skincare picks sorted by skin type: face wash, moisturiser, serum and SPF 50 sunscreen."),
 ("hair", "Hair Care", "Hair care picks", "Hair care picks",
  "Hair oil, shampoo, a wide tooth comb and satin scrunchies.", "hair.jpg", "center 30%",
  "Best Hair Care Picks: Hair Oil, Shampoo, Comb & Scrunchies", "Hair oil, shampoo, a wide tooth comb and satin scrunchie picks."),
 ("makeup", "Makeup", "Makeup picks", "Makeup picks",
  "Easy everyday makeup basics with thousands of reviews.", "lips.jpg", "center",
  "Everyday Makeup Basics: Lip Balm & Kajal Picks", "Popular, budget everyday makeup picks: tinted lip balm and kajal."),
 ("workouts", "Fitness & Wellness", "Fitness & wellness picks", "Fitness & wellness picks",
  "Simple gear for working out at home, plus a sleep mask for better rest.", "yoga.jpg", "center 30%",
  "Home Workout Gear & Sleep Mask Picks", "Beginner home workout gear (yoga mat, resistance bands) and a silk sleep mask."),
 ("food", "Drinks", "Healthy drink picks", "Healthy drink picks",
  "Green tea and a bottle to keep you drinking water all day.", "greentea.jpg", "center",
  "Green Tea & Water Bottle Picks", "Popular green tea and a 1 litre steel water bottle."),
 ("quotes", "Planners", "Planners & journals", "Planners & journals",
  "Undated planners to plan your day and keep your goals in one place.", "journal.jpg", "center",
  "Undated Daily Planner & Journal Picks", "Undated A5 daily planners for to-do lists, goals and notes."),
]
CAT = {c[0]: c for c in CATS}

# category slug, group heading (or ""), name, good for, one line, link, store
PRODUCTS = [
 ("skincare", "Cleansers", "Cetaphil Gentle Skin Cleanser", "Normal & dry skin", "A mild, low-foam face wash for everyday use.", "https://bitli.in/kccTK3A", "Nykaa"),
 ("skincare", "Cleansers", "Cetaphil Oily Skin Cleanser", "Oily & combination skin", "A foaming face wash made for oily skin.", "https://bitli.in/8QxvqkZ", "Nykaa"),
 ("skincare", "Moisturisers", "Neutrogena Hydro Boost Water Gel", "Oily & normal skin", "A light gel moisturiser with hyaluronic acid.", "https://bitli.in/WmjnRV3", "Nykaa"),
 ("skincare", "Moisturisers", "Cetaphil Moisturising Lotion", "Dry & sensitive skin", "A simple, gentle lotion for dry skin.", "https://bitli.in/RoI6xll", "Nykaa"),
 ("skincare", "Serums", "Minimalist 10% Niacinamide Serum", "Oily skin & marks", "A budget niacinamide serum, popular for oily skin.", "https://bitli.in/U7pY2so", "Nykaa"),
 ("skincare", "Serums", "Minimalist 10% Vitamin C Serum", "Dull skin", "A beginner-strength vitamin C serum.", "https://bitli.in/a9Vh1t8", "Nykaa"),
 ("skincare", "Sunscreen", "Minimalist Light Fluid SPF 50", "All skin types", "A thin, fluid SPF 50 for daily wear.", "https://bitli.in/Ib1SoIO", "Nykaa"),
 ("skincare", "Sunscreen", "Neutrogena Ultrasheer SPF 50+", "Oily & sensitive skin", "A light, dry-touch SPF 50+ sunscreen.", "https://bitli.in/7zbxbLC", "Nykaa"),
 ("hair", "Oil & shampoo", "Soulflower Rosemary Lavender Hair Oil", "Scalp massage", "A scented rosemary and lavender hair oil.", "https://bitli.in/e4d3YO1", "Nykaa"),
 ("hair", "Oil & shampoo", "Mamaearth Onion Shampoo", "Everyday wash", "A popular budget shampoo with onion and keratin.", "https://bitli.in/ES927mw", "Nykaa"),
 ("hair", "Combs & accessories", "Nat Habit Neem Wide Tooth Comb", "Detangling wet hair", "A handmade wooden wide tooth comb.", "https://bitli.in/qXxSaDp", "Nykaa"),
 ("hair", "Combs & accessories", "Bronson Satin Scrunchies (2 pcs)", "Less pulling & creases", "Large, soft satin scrunchies.", "https://bitli.in/WiQG4ig", "Nykaa"),
 ("makeup", "", "Maybelline Baby Lips Color Balm", "Tinted lips", "A tinted lip balm with a natural colour.", "https://bitli.in/0vjYLHQ", "Nykaa"),
 ("makeup", "", "Lakme Eyeconic Kajal", "Everyday eyes", "A smudge-resistant black kajal pencil.", "https://bitli.in/bzI7QG1", "Nykaa"),
 ("workouts", "Workout gear", "Boldfit 6mm Yoga Mat", "Yoga & floor workouts", "An anti-skid yoga mat with a carry strap.", "https://fktr.in/IvTbGo9", "Flipkart"),
 ("workouts", "Workout gear", "Boldfit Mini Loop Resistance Bands", "Toning at home", "A set of mini loop bands with a carry bag.", "https://fktr.in/o6oqYOi", "Flipkart"),
 ("food", "", "Tetley Lemon & Honey Green Tea (100 bags)", "Daily cup", "Green tea bags with lemon and honey flavour.", "https://fktr.in/XdjdiEj", "Flipkart"),
 ("food", "", "Milton Thermosteel Flip Lid Bottle 1L", "Water all day", "A steel bottle that keeps drinks hot or cold.", "https://fktr.in/JpKqghm", "Flipkart"),
 ("workouts", "Rest", "Bronson Silk Sleep Mask", "Darker, deeper sleep", "A smooth silk eye mask that blocks light.", "https://bitli.in/y0Ecl56", "Nykaa"),
 ("skincare", "Eye care", "Swiss Beauty Hydra Eye Patches", "Tired-looking eyes", "Hydrating under-eye gel patches.", "https://bitli.in/d6o0Eyc", "Nykaa"),
 ("quotes", "", "The Papier Ocean Undated Daily Planner", "Daily to-do lists", "An A5 undated planner that lies flat.", "https://fktr.in/Urhfh9x", "Flipkart"),
 ("quotes", "", "AccuPrints Daily Planner A5", "Planning your day", "A ruled A5 daily planner, 176 pages.", "https://fktr.in/txKpl38", "Flipkart"),
]
TOP = ["Minimalist Light Fluid SPF 50", "Cetaphil Gentle Skin Cleanser", "Minimalist 10% Niacinamide Serum",
       "Maybelline Baby Lips Color Balm", "Boldfit 6mm Yoga Mat", "Milton Thermosteel Flip Lid Bottle 1L",
       "Soulflower Rosemary Lavender Hair Oil", "Bronson Silk Sleep Mask"]

e = html.escape
DISC = ("<b>Affiliate disclosure:</b> product buttons are affiliate links. If you buy through them, "
        "I may earn a small commission at no extra cost to you. Price and stock are shown on the store's site.")


def head(title, desc, fn=None):
    canon = f'<link rel="canonical" href="{BASE}{fn}">' if fn else ""
    return f'''<!DOCTYPE html>
<html lang="en"><head>
<meta name="p:domain_verify" content="22573afec72f19050c49a3e690fdffe6"/>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Self Care Picks</title>
<meta name="description" content="{e(desc)}">{canon}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={V}">
</head><body>
<div class="topbar">Hand-picked self care products &middot; Shop on Nykaa &amp; Flipkart</div>
<header><a class="brand" href="index.html">Self Care</a>
<nav>{''.join(f'<a href="{c[0]}.html">{e(c[1])}</a>' for c in CATS)}<a href="products.html">All Picks</a><a href="guides.html">Guides</a></nav><button class="burger" type="button" aria-label="Open menu" aria-expanded="false">Menu</button></header>
'''


def foot():
    links = ''.join(f'<a href="{c[0]}.html">{e(c[2])}</a>' for c in CATS)
    return f'''<footer>
 <div class="fcols">
  <div><span class="brand">Self Care</span><p>Hand-picked skincare, hair, makeup, fitness and wellness products, with links to trusted Indian stores.</p></div>
  <div><h5>Shop</h5>{links}<a href="products.html">All picks</a></div>
  <div><h5>About</h5><a href="guides.html">Guides</a><a href="about.html">About</a><a href="privacy.html">Privacy</a><a href="contact.html">Contact</a></div>
  <div><h5>Follow</h5><a href="{PIN}">@dailyselfcareroutines on Pinterest</a><p style="margin-top:8px">Routines and tips are posted on Pinterest.</p></div>
 </div>
 <p>Product picks are general suggestions, not medical advice. Check ingredients for allergies and patch test new products. Product buttons are affiliate links, which cost you nothing extra. Product pictures are AI-generated images of each product type, not store photos, so the real product may look different.</p>
</footer>
<script src="main.js?v={V}"></script>
</body></html>
'''


ART = {"Cetaphil Gentle Skin Cleanser":"cleanser","Cetaphil Oily Skin Cleanser":"cleanser","Neutrogena Hydro Boost Water Gel":"gel-jar",
 "Cetaphil Moisturising Lotion":"lotion","Minimalist 10% Niacinamide Serum":"serum","Minimalist 10% Vitamin C Serum":"serum",
 "Minimalist Light Fluid SPF 50":"sunscreen","Neutrogena Ultrasheer SPF 50+":"sunscreen","Swiss Beauty Hydra Eye Patches":"eye-patches",
 "Soulflower Rosemary Lavender Hair Oil":"hair-oil","Mamaearth Onion Shampoo":"shampoo","Nat Habit Neem Wide Tooth Comb":"comb",
 "Bronson Satin Scrunchies (2 pcs)":"scrunchies","Maybelline Baby Lips Color Balm":"lip-balm","Lakme Eyeconic Kajal":"kajal",
 "Boldfit 6mm Yoga Mat":"yoga-mat","Boldfit Mini Loop Resistance Bands":"bands","Bronson Silk Sleep Mask":"sleep-mask",
 "Tetley Lemon & Honey Green Tea (100 bags)":"green-tea","Milton Thermosteel Flip Lid Bottle 1L":"bottle",
 "The Papier Ocean Undated Daily Planner":"planner","AccuPrints Daily Planner A5":"planner"}


def card(p):
    _, _, name, tag, line, url, store = p
    img = f'<div class="pimg"><img src="p/{ART[name]}.jpg" alt="{e(name)}" loading="lazy" width="400" height="400"></div>'
    return (f'<div class="prod">{img}<div class="ptop"><small>{e(tag)}</small><span class="store">{e(store)}</span></div>'
            f'<h3>{e(name)}</h3><p>{e(line)}</p>'
            f'<a class="buy" href="{url}" target="_blank" rel="sponsored noopener">View on {e(store)} &rarr;</a></div>')


def catrow(exclude=None):
    return '<div class="catrow">' + ''.join(
        f'<a class="catc" href="{c[0]}.html"><div class="ph"><img src="{c[5]}" alt="" style="object-position:{c[6]}"></div><span>{e(c[1])}</span></a>'
        for c in CATS if c[0] != exclude) + '</div>'


def write(fn, s):
    open(fn, "w").write(s)


# category pages
for c in CATS:
    slug, label, ptitle, h1, intro, img, pos, seo, sdesc = c
    items = [p for p in PRODUCTS if p[0] == slug]
    groups = []
    for p in items:
        if not groups or groups[-1][0] != p[1]:
            groups.append((p[1], []))
        groups[-1][1].append(p)
    body = ''
    for g, ps in groups:
        if g:
            body += f'<h2 class="gh">{e(g)}</h2>'
        body += '<div class="pgrid">' + ''.join(card(p) for p in ps) + '</div>'
    write(f"{slug}.html", head(seo, sdesc) + f'''<div class="crumbs"><a href="index.html">Home</a> &rsaquo; {e(ptitle)}</div>
<div class="cbanner"><div class="bg"><img src="{img}" alt="" style="object-position:{pos}"></div><div class="in"><span class="eyebrow">{len(items)} picks</span><h1>{e(h1)}</h1><p>{e(intro)}</p></div></div>
<div class="disc">{DISC}</div>
<main class="plist">{body}</main>
<section class="more"><div class="wrap"><h2 class="title center">Shop other <em>categories</em></h2>{catrow(slug)}</div></section>
''' + foot())

# all picks
allbody = ''
for c in CATS:
    ps = [p for p in PRODUCTS if p[0] == c[0]]
    allbody += f'<h2 class="gh" id="{c[0]}"><a href="{c[0]}.html">{e(c[2])} &rarr;</a></h2><div class="pgrid g3">' + ''.join(card(p) for p in ps) + '</div>'
write("products.html", head("All Product Picks: Skincare, Hair, Makeup, Fitness & Wellness",
                            "Every self care product pick on one page, sorted by category.") + f'''<div class="crumbs"><a href="index.html">Home</a> &rsaquo; All picks</div>
<div class="phero"><span class="eyebrow">{len(PRODUCTS)} picks</span><h1>All product picks</h1><p>Every pick on one page. Tap a button to see the price on the store.</p></div>
<div class="disc">{DISC}</div>
<main class="plist">{allbody}</main>
''' + foot())

# homepage
homesecs = ''
for c in CATS:
    ps = [p for p in PRODUCTS if p[0] == c[0]][:4]
    homesecs += (f'<div class="hsec"><div class="hhead"><h2 class="title">{e(c[1])}</h2><a href="{c[0]}.html">See all {e(c[1])} &rarr;</a></div>'
                 f'<div class="pgrid g4">' + ''.join(card(p) for p in ps) + '</div></div>')
# old page addresses (used by earlier pins) now forward to the merged pages
for old, new in (("hairstyles", "hair"), ("habits", "workouts")):
    write(f"{old}.html", f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={new}.html"><link rel="canonical" href="{new}.html"><meta name="robots" content="noindex"><title>Redirecting</title></head><body><a href="{new}.html">Continue</a></body></html>')
HG = ''.join(f'<a class="gcard" href="guide-{g[0]}.html"><h3>{e(g[1])}</h3><p>{e(g[2])}</p><span>Read the guide &rarr;</span></a>' for g in GUIDES[:3])
write("index.html", head("Self Care Product Picks: Skincare, Hair, Makeup & Wellness",
                         "Hand-picked skincare, hair care, makeup, fitness and wellness products with links to Nykaa and Flipkart.") + f'''<div class="hero">
 <div class="bg"><img src="hero.jpg" alt="Woman applying moisturiser"></div>
 <div class="hero-in">
  <span class="eyebrow" style="color:#f0cdbd">Hand-picked &middot; Well reviewed &middot; Budget friendly</span>
  <h1>Self care products,<br><em>picked for you.</em></h1>
  <p>Skincare, hair, makeup, fitness and wellness picks. Tap any product to see it on Nykaa or Flipkart.</p>
  <div class="hero-btns"><a class="btn solid" href="skincare.html">Shop skincare</a><a class="btn" href="products.html">See all picks</a></div>
 </div>
</div>
<section class="cats"><div class="wrap"><div class="center"><span class="eyebrow">Shop by category</span><h2 class="title">What are you <em>looking for?</em></h2></div>{catrow()}</div></section>
<section class="tops"><div class="wrap">{homesecs}
<p class="center" style="margin-top:36px"><a class="btn dark" href="products.html">See all {len(PRODUCTS)} picks</a></p></div></section>
<section class="hguides"><div class="wrap"><div class="center"><span class="eyebrow">New</span><h2 class="title">Beginner <em>guides</em></h2></div><div class="glist" style="padding:24px 0 10px">{HG}</div><p class="center"><a class="btn dark" href="guides.html">See all guides</a></p></div></section>
<div class="trust"><div class="row">
 <div><b>Well reviewed</b><span>Popular products with thousands of ratings</span></div>
 <div><b>Trusted stores</b><span>Every link goes to Nykaa or Flipkart</span></div>
 <div><b>By skin type</b><span>Each pick says who it suits</span></div>
 <div><b>Budget friendly</b><span>Mostly affordable everyday products</span></div>
</div></div>
<div class="disc" style="margin:40px auto">{DISC}</div>
<div class="quote">
 <div class="bg"><img src="journal.jpg" alt=""></div>
 <div class="in"><span class="eyebrow" style="color:#f0cdbd">Routines &amp; tips</span><p>Find step-by-step routines on our Pinterest.</p><a class="btn" href="{PIN}">Follow on Pinterest</a></div>
</div>
''' + foot())

# ---------- guides and trust pages ----------
PBYNAME = {p[2]: p for p in PRODUCTS}
sitepages = ["index.html", "products.html"] + [f"{c[0]}.html" for c in CATS]
write_list = []
for g in GUIDES:
    slug, title, desc, intro, secs, prods = g
    fn = f"guide-{slug}.html"
    body = ''
    for h, paras, bullets in secs:
        body += f'<h2>{e(h)}</h2>' + ''.join(f'<p>{e(t)}</p>' for t in paras)
        if bullets:
            body += '<ul>' + ''.join(f'<li>{e(b)}</li>' for b in bullets) + '</ul>'
    picks = '<div class="pgrid g3">' + ''.join(card(PBYNAME[n]) for n in prods) + '</div>'
    write(fn, head(title, desc, fn) + f'''<div class="crumbs"><a href="index.html">Home</a> &rsaquo; <a href="guides.html">Guides</a> &rsaquo; Guide</div>
<div class="phero"><span class="eyebrow">Guide &middot; Updated December 2026</span><h1>{e(title)}</h1><p>{e(intro)}</p></div>
<article class="guide">{body}
<p class="note">This guide is general information, not medical advice. If you have a skin, scalp or health condition, ask a doctor or dermatologist.</p></article>
<section class="plist" style="padding-top:0"><h2 class="gh">Picks mentioned in this guide</h2><div class="disc" style="margin:0 0 24px">{DISC}</div>{picks}</section>
''' + foot())
    sitepages.append(fn)
gl = ''.join(f'<a class="gcard" href="guide-{g[0]}.html"><h3>{e(g[1])}</h3><p>{e(g[2])}</p><span>Read the guide &rarr;</span></a>' for g in GUIDES)
write("guides.html", head("Self Care Guides: Skincare, Hair, Workouts & Wellness", "Simple beginner guides to skincare, hair care, home workouts, sleep and daily self care routines.", "guides.html") + f'''<div class="crumbs"><a href="index.html">Home</a> &rsaquo; Guides</div>
<div class="phero"><span class="eyebrow">{len(GUIDES)} guides</span><h1>Self care guides</h1><p>Simple, step-by-step guides for beginners. No jargon.</p></div>
<main class="glist">{gl}</main>
''' + foot())
sitepages.append("guides.html")

def info(fn, title, desc, h1, inner):
    write(fn, head(title, desc, fn) + f'''<div class="crumbs"><a href="index.html">Home</a> &rsaquo; {e(h1)}</div>
<div class="phero"><h1>{e(h1)}</h1></div><article class="guide">{inner}</article>
''' + foot())
    sitepages.append(fn)

info("about.html", "About Self Care Picks", "Who runs Self Care Picks, how products are chosen, and how this site earns money.", "About",
 """<p>Self Care Picks is a small, independent website with simple beginner guides and hand-picked self care products. It is linked to the Pinterest account <a href="%s">@dailyselfcareroutines</a>.</p>
<h2>How products are chosen</h2><p>Picks come from popular, well-reviewed products on Nykaa and Flipkart. I have not personally tested every product. Descriptions are based on the store listings and general guidance, so please read the product page and the ingredient list before buying.</p>
<h2>How this site earns money</h2><p>Product buttons are affiliate links. If you buy through them, I may earn a small commission at no extra cost to you. This never changes the price you pay.</p>
<h2>About the pictures</h2><p>Product pictures on this site are AI-generated images of each product type, not store photos, so the real product may look different.</p>
<h2>Not medical advice</h2><p>I am not a doctor or dermatologist. Guides are general information. If you have a skin, scalp or health condition, please speak to a qualified professional.</p>""" % PIN)

info("privacy.html", "Privacy Policy", "How Self Care Picks handles your data, cookies and affiliate links.", "Privacy policy",
 """<p>This website does not have accounts, comment forms or a newsletter, and it does not ask for your name or email.</p>
<h2>What is collected</h2><p>I do not run analytics on this site. The website is hosted on GitHub Pages, which may keep standard server logs such as IP addresses. Fonts are loaded from Google Fonts, so your browser connects to Google servers to download them.</p>
<h2>Affiliate links and cookies</h2><p>When you click a product button, you are sent to Nykaa or Flipkart through an affiliate tracking link. These companies and their affiliate partners may set cookies on your device to record that your visit came from this site, so that a commission can be credited. Please read their own privacy policies for details.</p>
<h2>External links</h2><p>This site links to other websites, including Pinterest, Nykaa and Flipkart. I am not responsible for their content or privacy practices.</p>
<h2>Changes</h2><p>This policy may be updated. The latest version is always on this page. Last updated: December 2026.</p>""")

info("contact.html", "Contact", "How to contact Self Care Picks.", "Contact",
 """<p>The easiest way to reach me is by sending a message on Pinterest: <a href="%s">@dailyselfcareroutines</a>.</p>
<p>If you spot a broken link, a wrong product detail or something that should be corrected, please send a message there and I will fix it as soon as I can.</p>""" % PIN)

# sitemap
urls = ''.join(f'<url><loc>{BASE}{"" if p == "index.html" else p}</loc><lastmod>{TODAY}</lastmod></url>' for p in sitepages)
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')

print("built", len(sitepages), "pages,", len(PRODUCTS), "products")
