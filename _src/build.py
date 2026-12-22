#!/usr/bin/env python3
"""Build helplaunch.in (shopfront design, live since 22 Dec 2026).

Content: _src/data/projects.json, _src/data/services.json and _src/posts/*.md.
Templates: this file, shop.py (shop, sample businesses, drawings), base.py (helpers), pages_text.py (careers, privacy, blog, sitemap).
Run from website/:  python3 -I _src/build.py      Never hand-edit generated index.html files.
"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
exec((HERE / "base.py").read_text().replace("__file__", repr(str(HERE / "build.py"))))
from shop import TYPES, mini, site, every, phone_google, phone_site, phone_chat, phone_inbox, NM, need_icon, need_reply, need_repeat, need_build, step_art

for _p in POSTS: _p["body"] = _p["body"].replace("free audit", "free check")

FONTS = "https://fonts.googleapis.com/css2?family=Anek+Devanagari:wdth,wght@75..125,400..800&family=Anek+Latin:wdth,wght@75..125,400..800&display=swap"
AUDIT = "/contact/#audit"
CHECK = "Get a free check"
# The shared content says "free audit". Shop owners do not use that word, so this site says "check".
for _s in SERVICES:
    if _s["key"] == "websites-seo":
        _s.update(json.loads(json.dumps(_s, ensure_ascii=False).replace("website audit", "website check").replace("free audit", "free check").replace("Free audit", "Free check")))
WA_ICON = WA_SVG
def wa_btn(text="WhatsApp us", cls="btn-w"): return f'<a class="btn {cls}" data-wa href="{WA}" target="_blank" rel="noopener">{WA_ICON}{e(text)}</a>'

NAV = [("Services", "/services/"), ("Work", "/work/"), ("How we work", "/how-we-work/")]
if POSTS: NAV.append(("Blogs", "/blog/"))

def head(title, desc, path, schema=(), noindex=False):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en-IN" data-type="any">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<script>document.documentElement.classList.add('js')</script>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}"/>
{'<meta name="robots" content="noindex"/>' if noindex else ''}
<link rel="canonical" href="{url}"/>
<meta name="google-site-verification" content="_LKjxinHBuqfI-D0YC5KniZZqQHaTfeW1HIGTtAvojI"/>
<meta name="theme-color" content="#FF7A1A"/>
<link rel="icon" type="image/png" href="/favicon.png"/>
<link rel="apple-touch-icon" href="/apple-touch-icon.png"/>
<meta property="og:type" content="website"/><meta property="og:site_name" content="HelpLaunch"/><meta property="og:locale" content="en_IN"/>
<meta property="og:url" content="{url}"/><meta property="og:title" content="{e(title)}"/><meta property="og:description" content="{e(desc)}"/>
<meta property="og:image" content="{SITE}/share-card.png"/><meta property="og:image:width" content="1200"/><meta property="og:image:height" content="630"/>
<meta name="twitter:card" content="summary_large_image"/><meta name="twitter:title" content="{e(title)}"/><meta name="twitter:description" content="{e(desc)}"/><meta name="twitter:image" content="{SITE}/share-card.png"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link rel="stylesheet" href="{e(FONTS)}"/>
<link rel="stylesheet" href="/assets/site.css?v={VER}"/>
{ld(ORG)}{''.join(ld(s) for s in schema)}
<script>if(/(^|\\.)helplaunch\\.in$/.test(location.hostname)){{var s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtag/js?id={GA4_ID}';document.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){{dataLayer.push(arguments)}};gtag('js',new Date());gtag('config','{GA4_ID}');}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def header(active):
    ACT = ' aria-current="page"'
    links = "".join(f'<a href="{u}"{ACT if active == u else ""}>{n}</a>' for n, u in NAV)
    return f"""<header class="hd"><div class="wrap hd-in">
<a class="logo" href="/" aria-label="HelpLaunch home"><img src="/assets/img/logo-on-light.png" alt="HelpLaunch" width="520" height="116"/></a>
<button class="burger" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main">{links}<a class="btn btn-o" href="{AUDIT}">{CHECK}</a></nav>
</div></header>
<main id="main">
"""

def footer():
    svc = "".join(f'<li><a href="{svc_url(s)}">{e(s["short"])}</a></li>' for s in SERVICES)
    comp = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in NAV) + '<li><a href="/careers/">Careers</a></li><li><a href="/contact/">Contact</a></li><li><a href="/privacy-policy/">Privacy policy</a></li>'
    return f"""</main>
<footer class="ft"><div class="wrap">
<div class="ft-grid">
<div class="ft-a"><img src="/assets/img/logo-on-dark.png" alt="HelpLaunch" width="520" height="112" loading="lazy"/>
<p>We take Indian businesses online and keep them growing.</p>
<p>Block C, Jain Derasar Road, near HDFC Bank, David S Barretto Road, Wadala West, Mumbai 400031</p>
<p>Monday to Friday, 10 am to 9 pm<br/>Saturday and Sunday, 9 am to 10 pm</p></div>
<div><h2>Services</h2><ul>{svc}</ul></div>
<div><h2>Company</h2><ul>{comp}</ul></div>
<div><h2>Talk to us</h2><ul><li><a data-wa href="{WA}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a></li><li><a href="tel:{PHONE_E164}">Call {PHONE_DISPLAY}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{GMAPS}" target="_blank" rel="noopener">Find us on Google Maps</a></li></ul></div>
</div>
<p class="ft-bot">© {datetime.date.today().year} HelpLaunch</p>
</div></footer>
<a class="wa" data-wa href="{WA}" target="_blank" rel="noopener" aria-label="Chat with HelpLaunch on WhatsApp">{WA_ICON}</a>
<script src="/assets/site.js?v={VER}" defer></script>
</body>
</html>
"""

def cta(title="Send us your business name.", btn="Get a free check", text="We look you up on Google, open your website and tell you what to fix first. You get a reply within one working day."):
    """Closing section: the shutter comes down with our own advert painted on it."""
    return f"""<section class="close" aria-labelledby="close-h"><div class="close-back" aria-hidden="true"></div>
<div class="close-sh"><div class="wrap close-in">
<h2 id="close-h">{e(title)}</h2><p>{e(text)}</p>
<div class="btns"><a class="btn btn-y" href="{AUDIT}">{e(btn)}</a>{wa_btn("WhatsApp " + PHONE_DISPLAY)}</div>
</div><div class="sh-bar" aria-hidden="true"><i></i></div></div></section>
"""

# What customers come to us with, and the services that solve it. `say` is the customer talking, `gets` is what we do about it.
NEEDS = [
    dict(k="found", say="More people should find me.", head="We help people nearby find you.",
         gets=["A website that works well on a phone", "Your shop on Google Maps, with photos and reviews", "Better places in Google search over time"],
         ask="I want more people to find my business.", svcs=["websites-seo", "dashboards-growth"],
         why="Most customers look on Google before they call. We build the website, set up your Google profile and do the SEO, then show you what is bringing people in."),
    dict(k="reply", say="I can't reply to everyone.", head="Every customer gets a reply, even at night.",
         gets=["WhatsApp answers common questions on its own", "It takes bookings and sends payment links", "Difficult ones come to you"],
         ask="I can't reply to all my customers in time.", svcs=["whatsapp-automation", "ai-chatbots-assistants", "ai-voice-calling"],
         why="Enquiries come at night, on Sundays and ten at a time. We set up WhatsApp, chat and phone assistants that answer, book and pass the tricky ones to you."),
    dict(k="repeat", say="We do the same work every day.", head="Software does the daily work. You approve.",
         gets=["Orders, bills and reports fill themselves in", "Reminders go out on time", "Nothing important happens without your yes"],
         ask="My team does the same work by hand every day.", svcs=["ai-agents-automation", "data-scraping"],
         why="Copying orders, chasing payments, making the same report. Software can do most of it, and a person on your team approves what matters."),
    dict(k="build", say="I want my own app.", head="Your own app, from idea to app store.",
         gets=["An app or software made for your business", "You see it working every week", "You own it. We keep it running"],
         ask="I want an app or software for my business.", svcs=["web-mobile-apps", "security-cloud-private-ai"],
         why="From the first screen to the app store. We design it, build it, launch it and stay on to run it. You own the code."),
]
NEED_OF = {k: n for n in NEEDS for k in n["svcs"]}
NEED_ART = {"found": lambda: every(phone_google), "reply": need_reply, "repeat": need_repeat, "build": need_build}

QUOTES = [("First page of Google in 45 days", "HelpLaunch rebuilt our website and within 45 days we were ranking on the first page of Google for our top 3 keywords. The SEO work alone brought us 12 new clients in the first month.", "Ramesh S.", "Hardware store, Pune"),
          ("Bounce rate down 40% in a month", "Our old website took 8 seconds to load on mobile. HelpLaunch redesigned it, got our PageSpeed to 94, and our bounce rate dropped by 40% in the first month. More enquiries from the same traffic.", "Priya M.", "Nutrition clinic, Surat"),
          ("Twice the bookings in 6 weeks", "I had a website but it was not converting. They revamped the UX, rewrote the copy, and added clear CTAs. Our consultation bookings doubled within 6 weeks with no increase in ad spend.", "Dr. Kavita N.", "Dermatology clinic, Nagpur")]

def faq_items(items): return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items)

STEPS = [("Talk", "Tell us the problem on a 30-minute call or on WhatsApp.", "A clear idea of what to build first"),
         ("Plan", "We write down what we will build, how long it takes and the price.", "A written plan in a few days"),
         ("Build", "You see a working version early, then a demo every week.", "Something you can click, every week"),
         ("Launch", "Website, Google profile, app stores, WhatsApp, payments. We handle it.", "Your product, live"),
         ("Grow", "We fix, improve and help you get customers.", "Monthly updates on what is working")]
def steps_html(full=False):
    """A shop goes from a conversation to a second floor, with an arrow from each step to the next."""
    return f'<ol class="steps{" full" if full else ""}">' + "".join(f"""<li><div class="step-a">{step_art(t)}</div><div class="step-t"><h3>{e(t)}</h3><p>{e(d)}</p></div>{f'<p class="get"><b>You get</b>{e(g)}</p>' if full else ''}</li>""" for t, d, g in STEPS) + "</ol>"

def before_after():
    return f"""<div class="ba" data-tabs>
<div class="seg" role="tablist" aria-label="Choose a website"><button role="tab" aria-selected="true" aria-controls="ba-0" id="bt-0">MEC India, exhibitions</button><button role="tab" aria-selected="false" aria-controls="ba-1" id="bt-1">Medexus, diagnostics</button></div>
<div role="tabpanel" id="ba-0" aria-labelledby="bt-0">{compare("MEC India", "/assets/img/mecindia-before.jpg", "/assets/img/mecindia-after1.jpg", "")}</div>
<div role="tabpanel" id="ba-1" aria-labelledby="bt-1" hidden>{compare("Medexus Diagnostics", "/assets/img/medexus-before.jpg", "/assets/img/medexus-after.jpg", "")}</div>
</div>"""

# ------------------------------------------------------------------ HOME
def home():
    chips = "".join(f'<button type="button" data-t="{t["key"]}" aria-pressed="false">{e(t["label"])}</button>' for i, t in enumerate(TYPES[1:]))
    story = [("6:10 pm", "Someone nearby searches on Google.", "They see your photos, your reviews and a call button. We set up the Google profile and the SEO that help you show up here.", phone_google, "open"),
             ("6:12 pm", "They open your website and like it.", "It loads fast on a phone, shows what you do and what it costs, and has one clear button to book.", phone_site, "open"),
             ("11:42 pm", "Your shutter is down. Your WhatsApp still answers.", "An assistant replies in seconds, books the slot and leaves anything tricky for you.", phone_chat, "shut"),
             ("9:00 am", "You open to new enquiries.", "They are all on one screen, with where each one came from, so you know what is working.", phone_inbox, "open")]
    texts = "".join(f'<li class="st-t" data-i="{i}"><p class="clock">{t}</p><h3>{e(h)}</h3><p>{e(d)}</p></li>' for i, (t, h, d, _, _) in enumerate(story))
    screens = "".join(f'<div class="scr" data-i="{i}">{every(f)}</div>' for i, (_, _, _, f, _) in enumerate(story))
    sky = ('<svg class="sky" viewBox="0 0 1440 260" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g class="bld">'
           '<path d="M0 260V120h110v-30h90v170zM230 260V70h120v190zM380 260V140h150v120zM560 260V96h100V60h60v200zM750 260V130h140v130zM920 260V84h110v176zM1060 260V150h130v110zM1220 260V60h90v50h130v150z"/></g><g class="win">'
           + "".join(f'<rect x="{x}" y="{y}" width="14" height="18" rx="2"/>' for x, y in [(24,140),(60,140),(130,112),(160,150),(256,94),(296,94),(256,140),(316,186),(410,164),(460,164),(490,200),(590,120),(620,160),(670,86),(690,130),(780,154),(830,190),(944,110),(984,110),(944,160),(1090,176),(1140,176),(1244,86),(1274,130),(1340,136),(1390,170)]) + '</g></svg>')
    where = [("down", False, "Not online yet", "People search, but they can't find you.", "/services/website-design-seo/", "Get me online"),
             ("half", False, "Online, but quiet", "You have a website. It brings very few calls.", AUDIT, "Find out why, free"),
             ("open", True, "Busy, and want more", "Work is good. Replies and reports eat your day.", "/services/", "Save me time")]
    wh = "".join(f"""<li>{mini(st, fl)}<div><h3>{e(t)}</h3><p>{e(p)}</p><a class="link" href="{u}">{e(c)}</a></div></li>""" for st, fl, t, p, u, c in where)
    needs = "".join(f"""<h3 class="nd-q np-{n['k']}"><button type="button" id="nb-{i}" aria-controls="np-{i}" aria-expanded="{'true' if i == 0 else 'false'}">{need_icon(n['k'])}<span>{e(n['say'])}</span></button></h3>
<div class="nd-a np-{n['k']}" id="np-{i}" role="region" aria-labelledby="nb-{i}"{' hidden' if i else ''}><div class="nd-t"><p class="nd-h">{e(n['head'])}</p><ul>{''.join(f'<li>{e(g)}</li>' for g in n['gets'])}</ul>
<a class="btn btn-i" data-ask="{e(n['ask'])}" href="{WA}" target="_blank" rel="noopener">{WA_ICON}Ask us about this</a>
<ul class="nd-m">{''.join(f'<li><a href="{svc_url(SVC[k])}">{e(SVC[k]["name"])}</a></li>' for k in n['svcs'])}</ul></div><div class="nd-v" aria-hidden="true">{NEED_ART[n['k']]()}</div></div>""" for i, n in enumerate(NEEDS))
    built = "".join(f"""<article class="card"><div class="card-m" aria-hidden="true">{mock(PRJ[k], cap=False)}</div><div class="card-b"><p class="sector">{e(PRJ[k]['sector'])}</p><h3>{e(PRJ[k]['name'])}</h3><p>{e(PRJ[k]['line'])}</p></div></article>""" for k in ("whatsapp-campaign-manager", "company-command-centre", "ai-research-assistant"))
    qh = "".join(f"""<figure><blockquote><p class="q-h">{e(h)}</p><p>{e(q)}</p></blockquote><figcaption><span class="av" aria-hidden="true">{e(''.join(w[0] for w in n.replace('Dr. ', '').split()))}</span><span><b>{e(n)}</b>{e(w)}</span></figcaption></figure>""" for h, q, n, w in QUOTES)
    w, app = SVC["websites-seo"]["faqs"], SVC["web-mobile-apps"]["faqs"]
    faqs = [w[0], w[1], w[2], app[1], app[2]]
    # no FAQPage markup here: these questions carry it on their service pages, and Google wants it once per site
    website_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "HelpLaunch", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}}
    body = head("Website Design, SEO, WhatsApp & Apps in India | HelpLaunch",
                "HelpLaunch takes Indian businesses online and keeps them growing: websites, Google visibility, SEO, WhatsApp chatbots, AI and custom apps. Free check first.",
                "/", [website_ld]) + header("/") + f"""
<section class="hero"><div class="wrap hero-in">
<div class="hero-t"><h1>We put your business online, so more customers find you.</h1>
<p>Website, Google Maps, WhatsApp, apps and AI tools. One team does it all, for businesses across India.</p>
<a class="btn btn-o btn-big" href="{AUDIT}">Check my business for free</a>
<p class="hero-n">We look at how you show up online and tell you what to fix first.</p></div>
<div class="shop">
<div class="board"><input id="nm" type="text" maxlength="28" placeholder="Your Business Name" aria-label="Write your business name on the board" autocomplete="organization" spellcheck="false" enterkeyhint="done"/><span class="ptr" aria-hidden="true"><svg viewBox="0 0 28 40"><path d="M3 3v28l7-6 5 12 6-2.500-5-12h9z"/></svg></span>
<label for="nm" class="hint"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1-5L16 4l4 4L9 19z"/></svg>Tap and write your business name</label>
<div class="kinds" role="group" aria-label="Type of business" hidden>{chips}</div></div>
<div class="awn" aria-hidden="true"></div>
<div class="opening" role="img" aria-label="A sample website with your business name, shown inside a shop as the shutter opens">
<div class="inside">{every(site)}</div>
<div class="shutter"><p>HelpLaunch</p><div class="sh-bar"><i></i></div></div>
</div><div class="pave-s" aria-hidden="true"></div></div>
</div><div class="pave" aria-hidden="true"></div></section>

<section class="sec needs" id="services"><div class="wrap">
<h2>What do you need help with?</h2><p class="lead">Pick the one that sounds like you.</p>
<noscript><style>.nd .nd-a[hidden]{{display:grid!important}}.nd .nd-a{{grid-row:auto;margin-bottom:16px}}</style></noscript>
<div class="nd">{needs}</div>
</div></section>

<section class="sec where"><div class="wrap">
<h2>Where is your business today?</h2>
<ul class="where-l">{wh}</ul>
</div></section>

<section class="story" data-s="0" aria-labelledby="story-h"><div class="stage">
<div class="orb" aria-hidden="true"></div>{sky}
<div class="wrap st-grid"><div class="st-l"><h2 id="story-h">How a stranger becomes your customer</h2><ol>{texts}</ol></div>
<div class="dev" aria-hidden="true"><div class="dev-s">{screens}</div></div>
<div class="st-shop">{mini("open")}</div></div>
<div class="road" aria-hidden="true"></div>
<p class="sample">Sample data</p>
</div></section>

<section class="sec work-sec"><div class="wrap">
<div class="two-h"><h2>Apps, bots, websites and tools we built</h2><a class="btn btn-i" href="/work/">See all {len(PROJECTS)} projects</a></div>
<div class="built">{built}</div>
<p class="note">Screens are illustrations with sample data.</p>
</div></section>

<section class="scale" aria-labelledby="scale-h"><div class="wrap">
<h2 id="scale-h">Our team has done this at scale.</h2>
<dl><div><dt>80x</dt><dd>revenue growth in 9 months from a WhatsApp-led growth engine</dd></div>
<div><dt>50M+</dt><dd>messages sent a month, on systems we built and ran</dd></div>
<div><dt>3M+</dt><dd>users on a healthcare app we built and launched</dd></div>
<div><dt>1 crore+</dt><dd>documents searched by an AI assistant we run</dd></div></dl>
</div></section>

<section class="sec sky-sec"><div class="wrap">
<h2>What clients say</h2><div class="quotes">{qh}</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="two-h"><h2>How a project runs</h2><p><a class="link" href="/how-we-work/">Read how we work</a></p></div>
{steps_html()}
</div></section>

<section class="sec sky-sec"><div class="wrap faq-g"><div><h2>Questions we get asked</h2><p class="lead">Something else on your mind?</p>{wa_btn("Ask on WhatsApp")}</div><div class="faq">{faq_items(faqs)}</div></div></section>
{cta()}
<script>(function(){{var m={{'#how':'/how-we-work/','#contact':'/contact/','#careers':'/careers/','#privacy':'/privacy-policy/'}};if(m[location.hash])location.replace(m[location.hash]);}})();</script>
""" + footer()
    return write("/", body, "1.0")

# ------------------------------------------------------------------ SERVICES
def services_hub():
    items_ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["name"], "url": SITE + svc_url(s)} for i, s in enumerate(SERVICES)]}
    cr = [("Home", "/"), ("Services", "/services/")]
    groups = ""
    for n in NEEDS:
        rows = "".join(f"""<li><a href="{svc_url(SVC[k])}"><h3>{e(SVC[k]['name'])}</h3><p>{e(SVC[k]['line'])}</p><p class="inc">{e(', '.join(b[0] for b in SVC[k]['builds']))}</p></a></li>""" for k in n["svcs"])
        groups += f'<section class="grp"><div class="wrap grp-in"><div class="grp-h">{need_icon(n["k"])}<h2>{e(n["say"])}</h2><p>{e(n["why"])}</p></div><ul>{rows}</ul></div></section>'
    body = head("Websites, WhatsApp, AI & App Development | HelpLaunch",
                "One team for your website, SEO, Google profile, WhatsApp chatbots, AI assistants, web and mobile apps and dashboards. Built, launched and run by HelpLaunch.",
                "/services/", [items_ld, crumbs_ld(cr)]) + header("/services/") + f"""
<section class="ph"><div class="wrap">{crumbs_html(cr)}<h1>Tell us the problem. One team handles the rest.</h1>
<p class="lead">Start with what is bothering you. Each one below lists what we would build to fix it.</p></div></section>
{groups}
{cta("Not sure what you need?", text="Describe the problem in your own words. We will tell you what we would build, what we would not, and why.")}
""" + footer()
    write("/services/", body, "0.9")
    for s in SERVICES: service_page(s)

def service_page(s):
    # people do search for "website audit", so the service page keeps that name next to ours
    s = {**s, "faqs": [[q.replace("the website check really", "the website check (website audit) really"), a] for q, a in s["faqs"]]}
    rel = sorted([p for p in PROJECTS if s["key"] in p["services"]], key=lambda p: (s["key"] != p["services"][0], not p["featured"]))
    n = NEED_OF[s["key"]]
    builds = "".join(f"<div><dt>{e(t)}</dt><dd>{e(d)}</dd></div>" for t, d in s["builds"])
    others = "".join(f'<li><a href="{svc_url(o)}">{e(o["short"])}</a></li>' for o in SERVICES if o["key"] != s["key"])
    cr = [("Home", "/"), ("Services", "/services/"), (s["name"], svc_url(s))]
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["desc"], "url": SITE + svc_url(s), "provider": {"@id": SITE + "/#org"}, "areaServed": {"@type": "Country", "name": "India"}, "serviceType": s["name"]}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]}
    web = s["key"] == "websites-seo"
    vis = f'<div class="ph-g">{every(phone_google)}</div>' if web else (mock(rel[0], cap=False) if rel else "")
    work_ = before_after() if web else f'<div class="cards">{"".join(pcard(p) for p in rel[:6])}</div>'
    body = head(s["title"], s["desc"], svc_url(s), [svc_ld, faq_ld, crumbs_ld(cr)]) + header("/services/") + f"""
<section class="ph"><div class="wrap ph-split"><div>{crumbs_html(cr)}<h1>{e(s['name'])}</h1><p class="lead">{e(s['intro'])}</p>
<div class="btns"><a class="btn btn-o" href="{AUDIT if web else '/contact/'}">{'Get a free check' if web else 'Discuss your project'}</a>{wa_btn()}</div></div>
<div class="ph-v" aria-hidden="true">{vis}</div></div></section>
<section class="sec"><div class="wrap defs"><h2>What you get</h2><dl>{builds}</dl></div></section>
<section class="sec sky-sec"><div class="wrap"><div class="two-h"><h2>{'Before and after' if web else 'Projects like this'}</h2><p>{'Drag the handle to see the old site and the new one.' if web else 'Screens are illustrations with sample data.'}</p></div>{work_}</div></section>
<section class="sec"><div class="wrap faq-g"><div><h2>Questions we get asked</h2><p class="lead">Something else on your mind?</p>{wa_btn("Ask on WhatsApp")}</div><div class="faq">{faq_items(s['faqs'])}</div></div></section>
<section class="others"><div class="wrap"><h2>Other services</h2><ul>{others}</ul></div></section>
{cta() if web else cta("Tell us what you want built.", "Start a project", "Send a few lines about the problem. We reply within one working day with questions, a rough plan and the next step.")}
""" + footer()
    write(svc_url(s), body, "0.9")

# ------------------------------------------------------------------ WORK
def card_top(p):
    m = p["mock"]
    if m["type"] == "image": return f'<div class="card-m">{compare(m["title"], m["before"], m["after"], "")}</div>'
    return f'<div class="card-m" aria-hidden="true">{mock(p, cap=False)}</div>'

def pcard(p):
    return f"""<article class="card" data-s="{' '.join(p['services'])}">{card_top(p)}
<div class="card-b"><p class="sector">{e(p['sector'])}<span class="{status_cls(p['status'])}">{e(p['status'])}</span></p><h3>{e(p['name'])}</h3><p>{e(p['line'])}</p>
<a class="link" href="/contact/?like={p['slug']}#project" data-like="{e(p['name'])}">Ask for something like this</a></div></article>"""

def work():
    filters = '<button data-f="all" aria-pressed="true">All projects</button>' + "".join(f'<button data-f="{s["key"]}" aria-pressed="false">{e(s["short"])}</button>' for s in SERVICES if any(s["key"] in p["services"] for p in PROJECTS))
    cards = "".join(pcard(p) for p in sorted(PROJECTS, key=lambda p: (not p["featured"], p["n"])))
    cr = [("Home", "/"), ("Work", "/work/")]
    items_ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "CreativeWork", "name": p["name"], "description": p["line"]}} for i, p in enumerate(PROJECTS)]}
    body = head("Our Work: AI, App & Automation Projects | HelpLaunch",
                "Websites, WhatsApp systems, AI assistants, apps and data tools HelpLaunch has built for clinics, retailers, event companies, lenders and startups in India.",
                "/work/", [items_ld, crumbs_ld(cr)]) + header("/work/") + f"""
<section class="ph"><div class="wrap">{crumbs_html(cr)}<h1>Things we built for clients.</h1>
<p class="lead">Websites, bots, apps and tools for clinics, event companies, lenders, retail brands, software companies and founders.</p></div></section>
<section class="sec sky-sec"><div class="wrap"><h2>Apps, bots, websites and tools</h2>
<div class="filters" role="group" aria-label="Filter projects by service">{filters}</div>
<div class="cards">{cards}</div>
<p class="note">Live means people use it now. Delivered means handed over. In build is under way. Designed is planned in detail. Proposed is scoped for the client. Clients are named by sector, and screens are illustrations with sample data.</p>
</div></section>
{cta("Want something like this?", "Start a project", "Tell us what your version looks like. We reply with how we would build it and what the first release would include.")}
""" + footer()
    write("/work/", body, "0.9")

# ------------------------------------------------------------------ HOW WE WORK
def how():
    cr = [("Home", "/"), ("How we work", "/how-we-work/")]
    ways = [("A project", "One website, app, chatbot or tool, from plan to launch.", "A new website, a chatbot, an app"),
            ("Your tech team, monthly", "A team that builds and improves every month.", "Businesses with more ideas than developers"),
            ("Launch and grow", "Something already built? We take it live and bring users.", "Existing sites and apps")]
    wh = "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p><p class='get'><b>Best for</b>{e(b)}</p></li>" for t, d, b in ways)
    promises = [("Tested before launch", "Every release is checked before it goes live."), ("Security first", "Risky code is fixed on day one."), ("You own everything", "Code, accounts, data and documents."),
                ("Plain language", "Every update says what changed and why."), ("Costs with limits", "AI and cloud spend stays inside a cap."), ("Fast replies", "Within one working day, usually on WhatsApp.")]
    pr = "".join(f"<div><dt>{e(t)}</dt><dd>{e(d)}</dd></div>" for t, d in promises)
    body = head("How We Work: Plan, Build, Launch & Grow | HelpLaunch",
                "How HelpLaunch runs a project: a short call, a written plan, working software with weekly demos, launch, then support and growth. One team throughout.",
                "/how-we-work/", [crumbs_ld(cr)]) + header("/how-we-work/") + f"""
<section class="ph"><div class="wrap">{crumbs_html(cr)}<h1>Simple steps. Weekly progress. No surprises.</h1><p class="lead">Website, app or AI tool, every project runs the same clear way.</p></div></section>
<section class="sec"><div class="wrap"><h2>Five steps, start to finish</h2>{steps_html(True)}</div></section>
<section class="sec sky-sec"><div class="wrap"><h2>Three ways to work with us</h2><ul class="ways">{wh}</ul></div></section>
<section class="sec"><div class="wrap defs"><h2>What you can count on</h2><dl class="d2">{pr}</dl></div></section>
{cta()}
""" + footer()
    write("/how-we-work/", body, "0.8")

# ------------------------------------------------------------------ CONTACT
def contact():
    cr = [("Home", "/"), ("Contact", "/contact/")]
    opts = "".join(f"<option>{e(s['name'])}</option>" for s in SERVICES) + "<option>Not sure yet</option>"
    body = head("Contact HelpLaunch | Start an AI, App or Automation Project",
                "Tell HelpLaunch what you want built: AI chatbot, WhatsApp automation, app, scraper, dashboard or website. We reply within one working day.",
                "/contact/", [crumbs_ld(cr)]) + header("/contact/") + f"""
<section class="ph"><div class="wrap">{crumbs_html(cr)}<h1 data-h>Tell us about your business.</h1>
<p class="lead">A few lines are enough. We reply within one working day, usually on WhatsApp.</p></div></section>
<section class="sec"><div class="wrap ct">
<form class="form" action="{FORMSPREE}" method="POST" data-formspree>
<div class="fg"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required/></div>
<div class="fg"><label for="f-phone">Phone or WhatsApp</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required/></div>
<div class="fg"><label for="f-biz">Business name <span>optional</span></label><input id="f-biz" name="business" autocomplete="organization"/></div>
<div class="fg"><label for="f-email">Email <span>optional</span></label><input id="f-email" name="email" type="email" autocomplete="email"/></div>
<div class="fg"><label for="f-what">What do you need?</label><select id="f-what" name="service"><option value="">Choose one</option><option value="Free website audit">A free check of my business online</option>{opts}</select></div>
<div class="fg"><label for="f-site">Website link <span>if you have one</span></label><input id="f-site" name="website" inputmode="url"/></div>
<div class="fg full"><label for="f-msg">Tell us a little about it</label><textarea id="f-msg" name="message" required rows="5" placeholder="For example: we get 200 WhatsApp enquiries a day and reply to them by hand."></textarea></div>
<input type="hidden" name="_subject" value="New project enquiry from helplaunch.in"/>
<div class="full"><button class="btn btn-c" type="submit">Send</button><p class="fmsg" role="status" aria-live="polite"></p>
<p class="note">We use your details only to reply to you. Read our <a href="/privacy-policy/">privacy policy</a>.</p></div>
</form>
<aside class="ct-s"><h2>Rather talk?</h2>
{wa_btn("WhatsApp " + PHONE_DISPLAY)}
<ul><li><a href="tel:{PHONE_E164}">Call {PHONE_DISPLAY}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{GMAPS}" target="_blank" rel="noopener">Block C, Jain Derasar Road, Wadala West, Mumbai 400031</a></li></ul>
<h2>What happens next</h2><ol><li>We read your note and look at your website and Google listing.</li><li>We reply with questions and a first idea.</li><li>We book a 30-minute call, then send a written plan and price.</li></ol></aside>
</div></section>
""" + footer()
    write("/contact/", body, "0.8")

exec((HERE / "pages_text.py").read_text())

if __name__ == "__main__":
    home(); services_hub(); work(); how(); contact(); careers(); blog(); privacy(); not_found(); sitemap()
    print(f"built {len(PAGES)} pages ({len(POSTS)} posts) + 404")
