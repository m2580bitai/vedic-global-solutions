#!/usr/bin/env python3
"""Builds the static site into docs/ (published through the gh-pages branch). No dependencies."""
import json, html, pathlib
from content import SERVICES, INDUSTRIES, STEPS
R = pathlib.Path(__file__).parent; OUT = R/"docs"; C = json.loads((R/"site.json").read_text())
N = C["name"]; e = html.escape; BY = {s[0]: s for s in SERVICES}
GROUPS = ["Marketing","Search","Technology","Automation"]
MARK = '<svg class="mark" viewBox="0 0 44 32" aria-hidden="true"><path d="M20 0h4v6h-4zM17 8h10v6H17zM17 16h10v6H17zM13 24h18v6H13zM5 6h10v6H5zM29 6h10v6H29zM0 14h8v6H0zM36 14h8v6h-8z"/></svg>'

def falcon():
    """Falcon built of bricks, after the stepped fire altars of Vedic geometry."""
    W, H = 44, 24; cx = 600; out = []
    col = {"Marketing":("#c2185b","#e0457f"),"Technology":("#0e6b6b","#2b9191"),"Search":("#f7f3ff","#ffffff"),"body":("#4a0d2b","#742449")}
    def row(y, a, b, part):
        # one course from half-column a to b, staggered on alternate rows
        x = a
        first = 1 if (y % 2) else 2
        while x < b:
            w = min(first if x == a else 2, b-x); fill, lite = col[part]
            X, Y, w2 = cx+x*W/2, y*H, w*W/2
            out.append(f'<rect x="{X+1:g}" y="{Y+1:g}" width="{w2-2:g}" height="{H-2}" fill="{fill}"/><rect x="{X+1:g}" y="{Y+1:g}" width="{w2-2:g}" height="4" fill="{lite}"/>')
            x += w
    row(1,-2,3,"body"); row(2,-2,2,"body"); row(3,-2,2,"body")
    for y in range(4,14): row(y,-4,4,"body")
    wing = {3:(9,15),4:(6,18),5:(4,20),6:(4,22),7:(4,23),8:(4,24),9:(4,25),10:(12,25),11:(16,26),12:(19,26),13:(21,26),14:(23,26)}
    for y,(a,b) in wing.items(): row(y,a,b,"Technology"); row(y,-b,-a,"Marketing")
    for i,y in enumerate(range(14,19)): row(y,-4-i,4+i,"Search")
    t = lambda x,y,s,f: f'<text x="{x}" y="{y}" fill="{f}" text-anchor="middle">{s}</text>'
    plate = lambda x,y,w,f: f'<rect x="{x-w/2}" y="{y-29}" width="{w}" height="42" fill="{f}"/>'
    lab = plate(400,193,174,"#c2185b")+t(400,192,"Marketing","#fff")+plate(800,193,184,"#0e6b6b")+t(800,192,"Technology","#fff")+plate(600,416,124,"#fff")+t(600,415,"Search","#4a0d2b")+plate(600,240,150,"#4a0d2b")+t(600,239,"One team","#fff")
    b = "".join(out)
    return f'<svg class="falcon" viewBox="20 10 1160 470" role="img" aria-label="A falcon built from bricks. One wing is Marketing, the other is Technology, the tail is Search and the body is one team."><g opacity=".18" transform="translate(12 14)" style="filter:brightness(0)">{b}</g>{b}{lab}</svg>'

def page(slug, title, desc, body, here=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h==here else ""}>{t}</a>' for h,t in
        [("services.html","Services"),("industries.html","Industries"),("about.html","How we work"),("contact.html","Contact")])
    contact = "".join(f"<p>{x}</p>" for x in [
        C["email"] and f'<a href="mailto:{e(C["email"])}">{e(C["email"])}</a>',
        C["phone"] and f'<a href="tel:{e(C["phone"].replace(" ",""))}">{e(C["phone"])}</a>', e(C["address"])] if x)
    foot = "".join(f'<div><h2>{g}</h2>'+"".join(f'<a href="{s[0]}.html">{s[1]}</a>' for s in SERVICES if s[2]==g)+"</div>" for g in GROUPS)
    (OUT/f"{slug}.html").write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(desc)} A page of an agency website in turmeric yellow and maroon with a brick falcon illustration.">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#f6b80c">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anek+Latin:wdth,wght@75..125,400..800&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="band top"><a class="logo" href="index.html">{MARK}<span>{e(N)}</span></a>
<button id="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav" aria-label="Main">{nav}</nav></header>
<main id="main">
{body}
</main>
<footer class="band foot"><div class="cols"><div><a class="logo" href="index.html">{MARK}<span>{e(N)}</span></a>{contact}</div>{foot}</div>
<p class="legal"><span>© 2026 {e(N)}</span><a href="privacy.html">Privacy</a></p></footer>
<script src="site.js"></script>
</body>
</html>
''')

CTA = '<section class="band cta"><h2>Tell us what isn\'t working</h2><p>A few lines about your business and the problem is enough to begin.</p><a class="btn" href="contact.html">Start a conversation</a></section>'
steps = '<ol class="steps">'+"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in STEPS)+"</ol>"
def slist(g): return "".join(f'<a class="row" href="{s[0]}.html"><h3>{s[1]}</h3><p>{s[3]}</p></a>' for s in SERVICES if s[2]==g)
groups = "".join(f'<div class="group {g.lower()}"><h2>{g}</h2><div>{slist(g)}</div></div>' for g in GROUPS)

page("index", f"{N} | Digital marketing and technology", "Digital marketing, SEO, websites, Shopify, CRM and WhatsApp automation from one team.", f'''
<section class="band hero"><div class="intro"><h1>Marketing and technology, built as one</h1><div><p>We run your ads and search, and build the website, store and CRM they depend on. One team is responsible for the whole result.</p><p class="acts"><a class="btn" href="contact.html">Start a conversation</a><a class="more" href="services.html">See all services</a></p></div></div>{falcon()}</section>
<section class="band services" id="services">{groups}</section>
<section class="band why"><h2>Why keep it under one roof</h2><div class="pair"><div><h3>When the work is split</h3><ul><li>The ad team blames the website, and the web team blames the ads.</li><li>Leads arrive in four places and nobody owns the follow-up.</li><li>Each supplier reports its own success while sales stay flat.</li></ul></div><div class="ours"><h3>When one team owns it</h3><ul><li>The person planning the campaign can change the landing page.</li><li>Every enquiry reaches one list, with a name beside it.</li><li>One report follows the money from click to customer.</li></ul></div></div></section>
<section class="band how"><h2>How a project runs</h2>{steps}</section>
<section class="band ind"><h2>Industries we work with</h2><p class="tags">{"".join(f'<a href="industries.html">{i[0]}</a>' for i in INDUSTRIES)}</p></section>{CTA}''')

page("services", f"Services | {N}", "Ads, SEO, social media, marketplaces, websites, Shopify, CRM, apps and automation.", f'<section class="band head"><h1>Services</h1><p>Take one service or several. If something here won\'t help you, we\'d rather say so early.</p></section><section class="band services">{groups}</section>{CTA}', "services.html")

for s in SERVICES:
    slug,name,g,short,lead,inc,fit,need,(q,a) = s
    rel = [x for x in SERVICES if x[2]==g and x[0]!=slug][:3] or [BY["websites"],BY["crm"],BY["performance-marketing"]]
    page(slug, f"{name} | {N}", short, f'''<section class="band head {g.lower()}"><p class="crumb"><a href="services.html">Services</a> / {g}</p><h1>{name}</h1><p>{lead}</p><a class="btn" href="contact.html?service={slug}">Ask about this</a></section>
<section class="band"><h2>What's included</h2><dl class="inc">{"".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t,d in inc)}</dl></section>
<section class="band fit"><div><h2>A good fit if</h2><p>{fit}</p></div><div><h2>What we'll need from you</h2><p>{need}</p></div><div><h2>{q}</h2><p>{a}</p></div></section>
<section class="band rel"><h2>Works well with</h2>{"".join(f'<a class="row" href="{x[0]}.html"><h3>{x[1]}</h3><p>{x[3]}</p></a>' for x in rel)}</section>{CTA}''', "services.html")

page("industries", f"Industries | {N}", "How our marketing and technology work changes from one industry to the next.", f'''<section class="band head"><h1>Industries</h1><p>The tools are similar from one sector to the next. What a customer needs to know before buying is not.</p></section><section class="band"><div class="inds">{"".join(f'<article><h2>{n}</h2><p>{d}</p><p class="links">'+"".join(f'<a href="{x}.html">{BY[x][1]}</a>' for x in l)+'</p></article>' for n,d,l in INDUSTRIES)}</div></section>{CTA}''', "industries.html")

page("about", f"How we work | {N}", "How we plan, build and report on marketing and technology projects.", f'''<section class="band head"><h1>How we work</h1><p>{e(N)} brings marketing and technology into one team, because customers experience them as one thing.</p></section>
<section class="band how"><h2>Four stages</h2>{steps}</section>
<section class="band"><h2>Why a falcon</h2><p class="long">Vedic builders laid out falcon-shaped altars from bricks of exact sizes, using geometry recorded in the Shulba Sutras. Each brick had its place, and the shape only appeared when all of them were laid. That is how we think about a website, an ad campaign and a follow-up message.</p></section>
<section class="band fit"><div><h2>You own your accounts</h2><p>Domains, ad accounts, analytics and code should be in your company's name.</p></div><div><h2>We don't guarantee rankings</h2><p>Nobody controls Google. We commit to the work and show you what it changed.</p></div><div><h2>Plain reports</h2><p>What was spent, what came back, what we got wrong and what happens next.</p></div></section>{CTA}''', "about.html")

opts = "".join(f'<option value="{s[0]}">{s[1]}</option>' for s in SERVICES)
cfg = json.dumps({"email":C["email"],"whatsapp":"".join(c for c in C["whatsapp"] if c.isdigit())})
page("contact", f"Contact | {N}", "Tell us about your business and what you need help with.", f'''<section class="band head contact"><div><h1>Tell us what isn't working</h1><p>Describe the problem in your own words. You don't need to know which service you want.</p></div>
<form id="enquiry" data-to="{e(cfg)}"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required>
<label for="f-reach">Phone or email</label><input id="f-reach" name="reach" required>
<label for="f-service">What do you need?</label><select id="f-service" name="service"><option value="">Not sure yet</option>{opts}</select>
<label for="f-msg">What's going on?</label><textarea id="f-msg" name="msg" rows="5" required></textarea>
<button class="btn">Prepare my message</button><div id="done" role="status"></div></form></section>''', "contact.html")

page("privacy", f"Privacy | {N}", "What this website does with your information.", f'''<section class="band head"><h1>Privacy</h1><p>This page describes how this website handles information.</p></section><section class="band long"><h2>The enquiry form</h2><p>The form prepares a message on your own device. Nothing reaches us until you send it yourself by WhatsApp or email. Those services handle it under their own policies.</p><h2>Cookies and analytics</h2><p>This website sets no cookies and runs no analytics.</p><h2>Fonts</h2><p>Typefaces load from Google Fonts, so Google receives your IP address when a page loads.</p></section>''')
page("404", f"Page not found | {N}", "This page could not be found.", '<section class="band head"><h1>That page isn\'t here</h1><p>It may have moved. The services page is a good place to pick up again.</p><a class="btn" href="services.html">See services</a></section>')
(OUT/"favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -12 56 56"><path fill="#f6b80c" d="M-6-12h56v56H-6z"/><path fill="#4a0d2b" d="M20 0h4v6h-4zM17 8h10v6H17zM17 16h10v6H17zM13 24h18v6H13zM5 6h10v6H5zM29 6h10v6H29zM0 14h8v6H0zM36 14h8v6h-8z"/></svg>')
(OUT/".nojekyll").touch()
if not (C["email"] or C["whatsapp"]): print("NOTE: set email or whatsapp in site.json; enquiries cannot be sent until then.")
print(len(list(OUT.glob("*.html"))), "pages built")
