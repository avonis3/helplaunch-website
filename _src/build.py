#!/usr/bin/env python3
"""Build every page of helplaunch.in.

Content:  _src/data/projects.json (portfolio), _src/data/services.json (services)
Styles:   assets/site.css     Behaviour: assets/site.js
Run from website/:  python3 -I _src/build.py
Never hand-edit the generated index.html files; edit the data, the templates below, or assets/.
"""
import json, html, pathlib, datetime, hashlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.helplaunch.in"
DATA = ROOT / "_src" / "data"
PROJECTS = json.loads((DATA / "projects.json").read_text())
SERVICES = json.loads((DATA / "services.json").read_text())
SVC = {s["key"]: s for s in SERVICES}
PRJ = {p["slug"]: p for p in PROJECTS}
TODAY = datetime.date.today().isoformat()
PHONE_DISPLAY, PHONE_E164 = "+91 82916 49511", "+918291649511"
EMAIL = "info@helplaunch.in"
WA = "https://wa.me/918291649511?text=" + "Hi%20HelpLaunch%2C%20I%27d%20like%20to%20discuss%20a%20project."
FORMSPREE = "https://formspree.io/f/meebnzbr"
GMAPS = "https://www.google.com/maps?cid=6212234810803506476"
VER = hashlib.md5(((ROOT / "assets/site.css").read_bytes() + (ROOT / "assets/site.js").read_bytes())).hexdigest()[:8]

e = lambda t: html.escape(str(t), quote=True)
PAGES = []  # (path, priority) for the sitemap

# ------------------------------------------------------------------ blog posts (_src/posts/*.md)
# Front matter: title, description, date (YYYY-MM-DD), status (draft|published), optional image, image_alt, service (services.json key).
# Only status: published is built. The /blog/ section and its nav link appear once one post is published.
def _fm(text):
    meta, body = {}, text
    if text.startswith("---"):
        _, head_, body = text.split("---", 2)
        for line in head_.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1); meta[k.strip()] = v.strip().strip('"')
    return meta, body.strip()

def _inline(t):
    t = e(t)
    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: f'<img src="{m.group(2)}" alt="{m.group(1)}" loading="lazy"/>', t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}"' + ('' if m.group(2).startswith(("/", "#", SITE)) else ' target="_blank" rel="noopener"') + f'>{m.group(1)}</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return t

def md(src):
    out, para, lst = [], [], None
    def flush():
        nonlocal para, lst
        if para: out.append("<p>" + _inline(" ".join(para)) + "</p>"); para = []
        if lst: out.append(f"<{lst[0]}>" + "".join(f"<li>{_inline(i)}</li>" for i in lst[1]) + f"</{lst[0]}>"); lst = None
    for raw in src.splitlines():
        line = raw.rstrip()
        fig = re.match(r'^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)$', line.strip())
        if not line.strip(): flush(); continue
        if fig:
            flush(); alt, srcu, cap = fig.groups()
            out.append(f'<figure class="post-fig"><img src="{e(srcu)}" alt="{e(alt)}" loading="lazy"/>' + (f"<figcaption>{_inline(cap)}</figcaption>" if cap else "") + "</figure>"); continue
        m = re.match(r"^(#{2,3})\s+(.*)", line)
        if m: flush(); n = len(m.group(1)); out.append(f"<h{n}>{_inline(m.group(2))}</h{n}>"); continue
        if line.startswith("> "): flush(); out.append(f"<blockquote>{_inline(line[2:])}</blockquote>"); continue
        m = re.match(r"^\s*(?:[-*]|(\d+)\.)\s+(.*)", line)
        if m:
            if para: flush()
            kind = "ol" if m.group(1) else "ul"
            if not lst or lst[0] != kind:
                if lst: flush()
                lst = (kind, [])
            lst[1].append(m.group(2)); continue
        if lst: flush()
        para.append(line.strip())
    flush()
    return "\n".join(out)

POSTS_DIR = ROOT / "_src" / "posts"
POSTS = []
for f in sorted(POSTS_DIR.glob("*.md")) if POSTS_DIR.exists() else []:
    meta, body_md = _fm(f.read_text())
    if meta.get("status") != "published": continue
    meta["slug"] = f.stem; meta["body"] = body_md
    meta["words"] = len(re.findall(r"\w+", body_md))
    POSTS.append(meta)
POSTS.sort(key=lambda p: p["date"], reverse=True)
def post_url(p): return f"/blog/{p['slug']}/"
def nice_date(d): return datetime.date.fromisoformat(d).strftime("%-d %B %Y")

def svc_url(s): return f"/services/{s['slug']}/"
def prj_url(p): return f"/work/{p['slug']}/"
AUDIT_URL = "/contact/#audit"  # project cards are not links to detail pages; a tap goes to the free audit
def status_cls(st): return "st-" + st.lower().replace(" ", "")

ICONS = {
    "ai-chatbots-assistants": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h.01M12 10h.01M16 10h.01"/>',
    "whatsapp-automation": '<path d="M20 12a8 8 0 0 1-11.8 7L4 20l1.1-4A8 8 0 1 1 20 12z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5"/>',
    "ai-agents-automation": '<circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M5 19l3-3M16 8l3-3"/>',
    "ai-voice-calling": '<rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "web-mobile-apps": '<rect x="3" y="4" width="13" height="10" rx="2"/><rect x="15" y="9" width="6" height="11" rx="1.5"/><path d="M6 18h6"/>',
    "data-scraping": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>',
    "dashboards-growth": '<path d="M4 20V11M10 20V5M16 20v-6M2 20h20"/>',
    "security-cloud-private-ai": '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "websites-seo": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5M8 11h6M11 8v6"/>',
}
def icon(key): return f'<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[key]}</svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.5 6.5 0 0 0 1.3 3.4 14.6 14.6 0 0 0 5.6 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.2-.3-.3-.6-.4z"/></svg>'

# ------------------------------------------------------------------ schema
ORG = {
    "@context": "https://schema.org", "@type": "ProfessionalService", "@id": SITE + "/#org",
    "name": "HelpLaunch", "url": SITE + "/", "logo": SITE + "/assets/img/logo-on-light.png", "image": SITE + "/share-card.png",
    "description": "HelpLaunch takes Indian businesses online and keeps them growing. One team designs websites, handles SEO and Google Business Profiles, and builds WhatsApp chatbots, AI assistants and agents, web and mobile apps, dashboards and data tools, then launches and runs them.",
    "email": EMAIL, "telephone": PHONE_E164, "areaServed": {"@type": "Country", "name": "India"},
    "address": {"@type": "PostalAddress", "streetAddress": "Block C, Jain Derasar Road, near HDFC Bank, David S Barretto Road, Wadala West", "addressLocality": "Mumbai", "addressRegion": "Maharashtra", "postalCode": "400031", "addressCountry": "IN"},
    "knowsLanguage": ["en", "hi"], "priceRange": "₹₹",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "10:00", "closes": "21:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday", "Sunday"], "opens": "09:00", "closes": "22:00"}],
    "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": SITE + svc_url(s)}} for s in SERVICES],
    "sameAs": [GMAPS],
}
def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"
def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}
def crumbs_html(items):
    lis = "".join(f'<li><a href="{u}">{e(n)}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{e(n)}</li>' for i, (n, u) in enumerate(items))
    return f'<ol class="crumbs">{lis}</ol>'

# ------------------------------------------------------------------ chrome
NAV = [("Services", "/services/"), ("Work", "/work/"), ("How we work", "/how-we-work/"), ("Careers", "/careers/")]
if POSTS: NAV.insert(3, ("Blog", "/blog/"))

def head(title, desc, path, schema=(), noindex=False):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en-IN" class="no-js">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}"/>
{'<meta name="robots" content="noindex"/>' if noindex else ''}
<link rel="canonical" href="{url}"/>
<meta name="google-site-verification" content="_LKjxinHBuqfI-D0YC5KniZZqQHaTfeW1HIGTtAvojI"/>
<meta name="theme-color" content="#141A2E"/>
<link rel="icon" type="image/png" href="/favicon.png"/>
<link rel="apple-touch-icon" href="/apple-touch-icon.png"/>
<meta property="og:type" content="website"/>
<meta property="og:site_name" content="HelpLaunch"/>
<meta property="og:locale" content="en_IN"/>
<meta property="og:url" content="{url}"/>
<meta property="og:title" content="{e(title)}"/>
<meta property="og:description" content="{e(desc)}"/>
<meta property="og:image" content="{SITE}/share-card.png"/>
<meta property="og:image:width" content="1200"/><meta property="og:image:height" content="630"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="{e(title)}"/>
<meta name="twitter:description" content="{e(desc)}"/>
<meta name="twitter:image" content="{SITE}/share-card.png"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=IBM+Plex+Sans:wght@400;500;600&display=swap"/>
<link rel="stylesheet" href="/assets/site.css?v={VER}"/>
{ld(ORG)}
{''.join(ld(s) for s in schema)}
<!-- GA4: replace G-XXXXXXXXXX with the Measurement ID, then uncomment.
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-XXXXXXXXXX');</script>
-->
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def header(active):
    ACT = ' class="active" aria-current="page"'
    links = "".join(f'<a href="{u}"{ACT if active == u else ""}>{n}</a>' for n, u in NAV)
    return f"""<header class="hd"><div class="wrap hd-in">
<a class="logo" href="/" aria-label="HelpLaunch home"><img src="/assets/img/logo-on-dark.png" alt="HelpLaunch" width="260" height="56"/></a>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<nav id="nav" aria-label="Main">{links}<a class="btn btn-o" href="/contact/#audit">Get a free audit</a></nav>
</div></header>
<main id="main">
"""

def footer():
    svc = "".join(f'<li><a href="{svc_url(s)}">{e(s["short"])}</a></li>' for s in SERVICES)
    return f"""</main>
<footer class="ft"><div class="wrap">
<div class="ft-grid">
<div><img src="/assets/img/logo-on-dark.png" alt="HelpLaunch" width="260" height="56" loading="lazy"/>
<p>The tech team for growing Indian businesses. We build AI, apps and automation, launch them and keep them running.</p></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Company</h4><ul><li><a href="/work/">Our work</a></li><li><a href="/how-we-work/">How we work</a></li>{'<li><a href="/blog/">Blog</a></li>' if POSTS else ''}<li><a href="/careers/">Careers</a></li><li><a href="/contact/">Contact</a></li><li><a href="/privacy-policy/">Privacy policy</a></li></ul></div>
<div><h4>Talk to us</h4><ul><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a></li><li><a href="tel:{PHONE_E164}">Call {PHONE_DISPLAY}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{GMAPS}" target="_blank" rel="noopener">Find us on Google</a></li></ul></div>
</div>
<div class="ft-bot"><span>© {datetime.date.today().year} HelpLaunch, Wadala West, Mumbai. Working with businesses across India.</span><span>Mon to Fri 10:00–21:00, Sat and Sun 09:00–22:00</span></div>
</div></footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Chat with HelpLaunch on WhatsApp">{WA_SVG}</a>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" defer></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js" defer></script>
<script src="/assets/site.js?v={VER}" defer></script>
</body>
</html>
"""

def write(path, body, priority="0.7", sitemap=True):
    out = ROOT / "index.html" if path == "/" else ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(body)
    if sitemap: PAGES.append((path, priority))
    return out

def cta(title="Tell us what you want built.", btn="Start a project", text="Send a few lines about the problem. We reply within one working day with questions, a rough plan and the next step. If it is not a fit, we will say so."):
    return f"""<section class="sec cta"><div class="wrap cta-in">
<h2>{e(title)}</h2>
<div class="cta-side"><p>{e(text)}</p>
<div class="hero-cta"><a class="btn btn-o" href="/contact/">{btn} {ARROW}</a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></div></div>
</div></section>"""

STEPS_SHORT = [("Talk", "Tell us what you need. A 30-minute call."),
               ("Plan", "A clear plan, timeline and price."),
               ("Build", "A working version early. A demo every week."),
               ("Launch", "We take it live, start to finish."),
               ("Grow", "We fix, improve and bring in customers.")]

SVC_ART = {
    "websites-seo": '<div class="a-browser"><div class="a-bar"><i></i><i></i><i></i></div><div class="a-hero"><b></b><b class="s"></b><em></em></div><div class="a-rank">#1 on Google</div></div>',
    "whatsapp-automation": '<div class="a-wa"><span class="in">Is it in stock?</span><span class="out">Yes! Want it delivered today?</span><span class="in s">Yes please</span></div>',
    "ai-chatbots-assistants": '<div class="a-ai"><span class="q">What is your refund policy?</span><span class="a">Refunds within 7 days of delivery <sup>[1]</sup></span><span class="src">[1] Returns policy, page 2</span></div>',
    "web-mobile-apps": '<div class="a-dev"><div class="lap"><i></i><i></i><i class="s"></i></div><div class="ph"><i></i><i></i></div></div>',
    "ai-agents-automation": '<div class="a-flow"><span>New order</span><em></em><span>AI drafts reply</span><em></em><span class="ok">You approve</span></div>',
    "dashboards-growth": '<div class="a-bars">' + "".join(f'<i style="height:{h}%"></i>' for h in (30, 45, 40, 62, 58, 78, 92)) + '</div>',
    "ai-voice-calling": '<div class="a-wave">' + "".join(f'<i style="height:{h}%"></i>' for h in (20, 45, 70, 35, 90, 55, 30, 75, 50, 25, 60, 40, 80, 30, 20)) + '<span>Hindi + English</span></div>',
    "data-scraping": '<div class="a-dots">' + "".join(f'<i class="{"on" if k % 3 != 1 else ""}"></i>' for k in range(40)) + '</div>',
    "security-cloud-private-ai": '<div class="a-shield"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg><span>0 critical issues</span></div>',
}

# ------------------------------------------------------------------ mock UI
def mock(p, cap=True):
    m = p["mock"]; t = m["type"]
    hdr = f'<div class="mk-h"><i></i><i></i><i></i><span>{e(m.get("title", p["name"]))}</span></div>'
    def tag(txt, cls): return f'<span class="t {cls}">{e(txt)}</span>' if txt else ""
    if t == "rows":
        chips = "".join(f"<span>{e(c)}</span>" for c in m.get("chips", []))
        rows = "".join(f'<div class="mk-row"><span class="k">{e(k)}</span><span class="v tnum">{e(v)}</span>{tag(tg, cl)}</div>' for k, v, tg, cl in m["rows"])
        note = f'<div class="mk-note">{e(m["note"])}</div>' if m.get("note") else ""
        b = (f'<div class="mk-chips">{chips}</div>' if chips else "") + rows + note
    elif t == "chat":
        msgs = "".join(f'<div class="m {r}">{e(x)}</div>' for r, x in m["msgs"])
        src = "".join(f"<span>[{i+1}] {e(s)}</span>" for i, s in enumerate(m.get("sources", [])))
        btns = "".join(f"<span>{e(x)}</span>" for x in m.get("buttons", []))
        b = f'<div class="mk-chat">{msgs}{f"<div class=mk-src>{src}</div>" if src else ""}{f"<div class=mk-btns>{btns}</div>" if btns else ""}</div>'
    elif t == "phone":
        out = []
        for msg in m["msgs"]:
            r, x = msg[0], msg[1]; btn = f"<u>{e(msg[2])}</u>" if len(msg) > 2 else ""
            out.append(f'<div class="m {r}">{e(x)}{btn}</div>')
        return f'<div class="mk">{hdr}<div class="mk-phone">{"".join(out)}</div></div>' + (capline() if cap else "")
    elif t == "bars":
        b = '<div class="mk-bars">' + "".join(f'<div class="mk-bar"><div class="lab"><span>{e(l)}</span><b class="tnum">{e(v)}</b></div><div class="tr"><i style="width:{max(pc,2)}%"></i></div>{f"<small>{e(s)}</small>" if s else ""}</div>' for l, v, pc, s in m["bars"]) + "</div>"
    elif t == "tiles":
        b = '<div class="mk-tiles">' + "".join(f"<div><small>{e(s)}</small>{e(x)}</div>" for x, s in m["tiles"]) + "</div>"
    elif t == "kpi":
        mx = max(m["spark"])
        b = '<div class="mk-kpi">' + "".join(f'<div><b class="tnum">{e(v)}</b><small>{e(l)}</small></div>' for v, l in m["tiles"]) + "</div>"
        b += '<div class="mk-spark">' + "".join(f'<i style="height:{round(v / mx * 100)}%"></i>' for v in m["spark"]) + "</div>"
    elif t == "steps":
        b = '<div class="mk-steps">' + "".join(f'<div class="mk-step {c}"><i></i><div><b>{e(x)}</b><small>{e(s)}</small></div></div>' for x, s, c in m["steps"]) + "</div>"
        hdr = f'<div class="mk-h"><i></i><i></i><i></i><span>{e(m.get("title", "Workflow"))}</span></div>'
    elif t == "log":
        b = '<div class="mk-log">' + "".join(f'<div class="mk-row"><span class="tm tnum">{e(tm)}</span><span class="k">{e(x)}</span><span class="t good">{e(s)}</span></div>' for tm, x, s in m["rows"]) + "</div>"
    elif t == "notify":
        return f'<div class="mk">{hdr}<div class="mk-notify">' + "".join(f"<div><b>{e(x)}</b><small>{e(s)}</small></div>" for x, s in m["msgs"]) + "</div></div>" + (capline() if cap else "")
    elif t == "translate":
        b = f'<div class="mk-tr"><div>{e(m["left"])}</div><div lang="hi">{e(m["right"])}</div></div>'
    elif t == "call":
        chips = "".join(f"<span>{e(c)}</span>" for c in m.get("chips", []))
        b = '<div class="mk-call">' + "".join(f'<div class="m"><b>{e(s)}</b>{e(x)}</div>' for s, x in m["msgs"]) + f'</div><div class="mk-chips" style="margin:6px 0 0">{chips}</div>'
    elif t == "image":
        b = f'<div class="mk-site"><img class="aft" src="{m["after"]}" alt="{e(m["title"])} website after the HelpLaunch redesign" loading="lazy" width="1400" height="700"/><figure><img src="{m["before"]}" alt="{e(m["title"])} website before the redesign" loading="lazy" width="1400" height="700"/><figcaption>Before</figcaption></figure><span class="aft-tag">After</span></div>'
        return f'<div class="mk">{hdr}<div class="mk-b">{b}</div></div>'
    return f'<div class="mk">{hdr}<div class="mk-b">{b}</div></div>' + (capline() if cap else "")

def capline(): return '<p class="mk-cap">Illustration with sample data. Client screens are not shown.</p>'

def pcard(p):
    s = " ".join(p["services"])
    return f"""<a class="pcard" href="{AUDIT_URL}" data-s="{s}" aria-label="{e(p['name'])}: get a free audit">
<div class="viz" aria-hidden="true">{mock(p, cap=False)}</div>
<div class="body"><div class="meta"><span class="pill st {status_cls(p['status'])}">{e(p['status'])}</span><span class="pill">{e(p['sector'])}</span></div>
<h3>{e(p['name'])}</h3><p>{e(p['line'])}</p></div></a>"""

# ------------------------------------------------------------------ HOME
def compare(name, before, after, slug, w=1400, h=700):
    return f"""<figure class="cmp-fig"><div class="cmp" style="--p:50%">
<img src="{after}" alt="{e(name)} website after the HelpLaunch redesign" width="{w}" height="{h}" loading="lazy"/>
<div class="cmp-before"><img src="{before}" alt="{e(name)} website before the redesign" width="{w}" height="{h}" loading="lazy"/></div>
<span class="cmp-tag l">Before</span><span class="cmp-tag r">After</span><span class="cmp-line" aria-hidden="true"></span>
<input type="range" min="0" max="100" value="50" aria-label="Drag to compare the {e(name)} website before and after"/>
</div><figcaption>{e(name)}</figcaption></figure>"""

def home():
    site = """<div class="scene s1 first"><div class="s-site">
<div class="browser"><div class="browser-bar"><i></i><i></i><i></i><span>MEC India website, rebuilt by HelpLaunch</span></div>
<div class="browser-view"><img src="/assets/img/mecindia-after1.jpg" alt="" width="1400" height="694"/><div class="wipe"><img src="/assets/img/mecindia-before.jpg" alt="" width="1400" height="631"/><span>Before</span></div></div></div>
<div class="live-badge" data-a><em></em>Live</div>
</div></div>"""
    google = """<div class="scene s2"><div class="s-google">
<div class="gsearch" data-a><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/></svg>diagnostic centre near me</div>
<div class="gcard" data-a>
<div class="gmap" aria-hidden="true"><i></i></div>
<div class="gbody"><b>Your business name</b><span class="gstars">4.9 <em>★★★★★</em> (128 reviews)</span><span class="gmeta">Diagnostic centre · Open now, closes 9 pm</span>
<div class="gbtns"><span>Website</span><span>Call</span><span>WhatsApp</span><span>Directions</span></div></div>
</div>
<div class="gresult" data-a><small>www.yourbusiness.in</small><b>Full body check-up from ₹1,499 | Home sample collection</b><p>Book online or on WhatsApp. Reports in 24 hours.</p></div>
</div></div>"""
    chat = """<div class="scene s3"><div class="s-chat">
<div class="bub sys" data-a>WhatsApp, 11:42 pm</div>
<div class="bub in" data-a>Hi, can I book a full body check-up for tomorrow morning?</div>
<div class="bub out" data-a>Yes. Home collection is free. Which time suits you?<div class="btnrow"><span>7 am</span><span>8 am</span><span>9 am</span></div></div>
<div class="bub in" data-a>8 am</div>
<div class="bub out" data-a>Booked for 8 am tomorrow. Please fast for 10 hours. We'll send a reminder tonight.</div>
</div></div>"""
    bars = "".join(f'<i style="height:{h}%"></i>' for h in (22, 30, 28, 41, 38, 52, 49, 63, 60, 74, 79, 92))
    leads = f"""<div class="scene s4"><div class="s-dash">
<div class="tile wide2" data-a><small>Enquiries this month</small><b class="tnum">148</b><span class="up">Up from 61 before the new website</span></div>
<div class="tile" data-a><small>From Google</small><b class="tnum">62</b></div>
<div class="tile" data-a><small>From WhatsApp</small><b class="tnum">54</b></div>
<div class="tile" data-a><small>From the website</small><b class="tnum">32</b></div>
<div class="tile" data-a><small>Booked</small><b class="tnum">91</b></div>
<div class="chart tilechart" aria-hidden="true">{bars}</div>
</div></div>"""
    stage = f"""<div class="stage" role="region" aria-label="How we take a business online: website, Google, WhatsApp and enquiries">
<div class="stage-bar"><i></i><i></i><i></i><span>Going online, step by step</span><span class="sample">Sample data</span></div>
<div class="stage-tabs" role="tablist" aria-label="Steps"><button role="tab" class="on" aria-selected="true">Website</button><button role="tab" aria-selected="false">Google</button><button role="tab" aria-selected="false">WhatsApp</button><button role="tab" aria-selected="false">Enquiries</button></div>
{site}{google}{chat}{leads}
<div class="stage-cap" aria-live="polite"><p>A modern website, live in about 7 working days.</p><p>Show up when customers search nearby.</p><p>Reply to every WhatsApp, even at midnight.</p><p>See every enquiry and where it came from.</p></div>
</div>"""
    sectors = ["Clinics and diagnostics", "Retail stores", "Exhibitions and events", "Hardware and trade", "Nutrition and wellness", "Skin and dental clinics", "Software companies", "Lending and finance", "Legal and compliance", "Founders and startups"]
    sec_html = "".join(f"<span>{e(s)}</span>" for s in sectors)
    shop = '<svg viewBox="0 0 160 110" aria-hidden="true"><rect x="28" y="46" width="104" height="54" rx="6" fill="#fff" stroke="#D5DAE5" stroke-width="2"/><path d="M22 46h116l-10-24H32z" fill="#F97316"/><path d="M22 46c6 9 13 9 19 0 6 9 13 9 19 0 6 9 13 9 19 0 6 9 13 9 19 0 6 9 13 9 19 0 6 9 13 9 19 0" fill="#FDBA74"/><rect x="44" y="64" width="30" height="36" rx="3" fill="#E6EAF2"/><rect x="86" y="62" width="32" height="20" rx="3" fill="#E6EAF2"/><circle cx="68" cy="83" r="2" fill="#9AA3B8"/></svg>'
    flat = '<svg viewBox="0 0 200 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 48 L40 47 L80 49 L120 46 L160 48 L200 47" fill="none" stroke="#9AA3B8" stroke-width="3" stroke-linecap="round"/></svg>'
    rise = '<svg viewBox="0 0 200 80" preserveAspectRatio="none" aria-hidden="true"><path d="M0 72 C40 70 60 60 90 50 S150 22 200 6 V80 H0z" fill="rgba(249,115,22,.25)"/><path d="M0 72 C40 70 60 60 90 50 S150 22 200 6" fill="none" stroke="#F97316" stroke-width="3.5" stroke-linecap="round"/></svg>'
    journey = [
        ("j1", "Not online yet", "Customers cannot find you on Google.", ["Website", "Google profile", "WhatsApp button"], "/services/website-design-seo/", "Get online",
         f'<div class="ja ja1">{shop}<span class="ja-chip warn">Not on Google</span></div>'),
        ("j2", "Online, but quiet", "You have a site, but few calls or bookings.", ["Free audit", "SEO", "Clear call buttons"], "/contact/#audit", "Get a free audit",
         f'<div class="ja ja2"><div class="ja-browser"><div class="ja-bar"><i></i><i></i><i></i></div>{flat}</div><span class="ja-chip">2 enquiries this month</span></div>'),
        ("j3", "Ready for more", "Save hours, or build something of your own.", ["WhatsApp and AI bots", "Apps and portals", "Dashboards"], "/services/", "See all services",
         f'<div class="ja ja3">{rise}<span class="ja-chip f1">WhatsApp bot</span><span class="ja-chip f2">App</span><span class="ja-chip f3">Auto reports</span></div>'),
    ]
    jh = "".join(f"""<div class="jstep {c}">{art}<div class="jbody"><span class="jn">{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p><ul>{''.join(f'<li>{e(x)}</li>' for x in li)}</ul><a class="jlink" href="{u}">{e(cta_)} {ARROW}</a></div></div>""" for i, (c, t, d, li, u, cta_, art) in enumerate(journey))
    track = "".join(f"""<a class="svc svc-v" href="{svc_url(s)}"><div class="svc-art art-{s['key']}" aria-hidden="true">{SVC_ART[s['key']]}</div><div class="svc-body"><h3>{e(s['name'])}</h3><p>{e(s['line'])}</p><span class="more">See how it works {ARROW}</span></div></a>""" for s in SERVICES)
    featured = ["mec-india-website", "medexus-diagnostics-website", "whatsapp-campaign-manager", "ai-research-assistant", "case-status-tracker", "data-scrapers"]
    stack = ""
    for k, slug in enumerate(featured):
        p = PRJ[slug]
        st = "".join(f'<div><b class="tnum">{e(v)}</b><span>{e(l)}</span></div>' for v, l in p["stats"][:3])
        stack += f"""<a class="wcard" href="{AUDIT_URL}" aria-label="{e(p['name'])}: get a free audit" style="top:{96 + k * 18}px"><div>
<div class="meta"><span class="pill st {status_cls(p['status'])}">{e(p['status'])}</span><span class="pill">{e(p['sector'])}</span></div>
<h3>{e(p['name'])}</h3><p>{e(p['line'])} {e(p['body'].split('. ')[0])}.</p>
<div class="stats">{st}</div></div>
<div aria-hidden="true">{mock(p, cap=False)}</div></a>"""
    steps = STEPS_SHORT
    proc = "".join(f'<div class="step"><div class="n">{i+1}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(steps))
    quotes = [("HelpLaunch rebuilt our website and within 45 days we were ranking on the first page of Google for our top 3 keywords. The SEO work alone brought us 12 new clients in the first month.", "Ramesh S.", "Hardware store, Pune"),
              ("Our old website took 8 seconds to load on mobile. HelpLaunch redesigned it, got our PageSpeed to 94, and our bounce rate dropped by 40% in the first month. More enquiries from the same traffic.", "Priya M.", "Nutrition clinic, Surat"),
              ("I had a website but it was not converting. They revamped the UX, rewrote the copy, and added clear CTAs. Our consultation bookings doubled within 6 weeks with no increase in ad spend.", "Dr. Kavita N.", "Dermatology clinic, Nagpur")]
    qh = "".join(f'<figure class="quote"><blockquote>“{e(q)}”</blockquote><figcaption><cite>{e(n)}<span>{e(w)}</span></cite></figcaption></figure>' for q, n, w in quotes)
    chev = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{"M15 6l-6 6 6 6" if d < 0 else "M9 6l6 6-6 6"}"/></svg>'
    website_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "HelpLaunch", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}}
    body = head("Website Design, SEO, WhatsApp & Apps in India | HelpLaunch",
                "HelpLaunch takes Indian businesses online and keeps them growing: websites, Google visibility, SEO, WhatsApp chatbots, AI and custom apps. Free audit first.",
                "/", [website_ld]) + header("/") + f"""
<section class="hero dark"><div class="wrap hero-grid">
<div>
<h1>We take your business online and keep it growing.</h1>
<p class="lead">Websites, Google, WhatsApp and custom apps for Indian businesses.</p>
<div class="hero-cta"><a class="btn btn-o" href="/contact/#audit">Get a free audit {ARROW}</a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></div>
</div>
{stage}
</div>
<div class="sectors" aria-label="Businesses we work with"><div class="wrap sectors-in"><span class="sectors-label">Businesses we work with</span><div class="sectors-mask"><div class="track">{sec_html}<span aria-hidden="true" class="dup">{sec_html}</span></div></div></div></div>
</section>

<section class="sec journey-sec"><div class="wrap">
<div class="sec-head"><h2>Wherever you are today, we take you to the next step.</h2></div>
<div class="journey"><svg class="journey-line" viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true"><path d="M40 280 C 300 280, 330 160, 500 150 S 760 30, 960 20"/></svg>{jh}</div>
</div></section>


<section class="sec proof-sec" aria-labelledby="proof-h"><div class="wrap">
<div class="proof-head"><h2 id="proof-h">Our team has done this at scale.</h2></div>
<div class="proof">
<div><b class="tnum">80x</b><span>revenue growth in 9 months from a WhatsApp-led growth engine</span></div>
<div><b class="tnum">50M+</b><span>messages sent a month, on systems we built and ran</span></div>
<div><b class="tnum">3M+</b><span>users on a healthcare app we built and launched</span></div>
<div><b class="tnum">1&nbsp;crore+</b><span>documents searched by an AI assistant we run</span></div>
</div>
</div></section>

<section class="sec svc-sec" id="services"><div class="wrap svc-head sec-head" style="max-width:var(--wrap)">
<div><h2>What we build</h2><p class="lead">Start with a website. Add the rest when you need it.</p></div>
<div class="svc-nav"><button class="svc-btn" data-dir="-1" aria-label="Scroll services left">{chev(-1)}</button><button class="svc-btn" data-dir="1" aria-label="Scroll services right">{chev(1)}</button><a class="tlink" href="/services/">All services</a></div></div>
<div class="svc-scroll" tabindex="0" aria-label="Services, scroll sideways"><div class="svc-track">{track}</div></div>
</section>

<section class="sec sec-mist"><div class="wrap">
<div class="sec-head"><h2>Things we have built</h2><p class="lead">Websites, apps, AI and automation for real businesses.</p></div>
<div class="stack">{stack}</div>
<p class="note">App screens are illustrations with sample data. Clients are named by sector.</p>
<p style="margin-top:28px"><a class="btn btn-ink" href="/work/">Explore projects by type {ARROW}</a></p>
</div></section>

<section class="sec dark"><div class="wrap">
<div class="sec-head"><h2>How a project runs</h2><p class="lead">Simple steps. Progress every week.</p></div>
<div class="proc"><div class="proc-line" aria-hidden="true"><i></i></div>{proc}</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>What clients say</h2><p class="lead">From businesses whose websites and search we rebuilt.</p></div>
<div class="quotes">{qh}</div>
</div></section>
{cta("Not sure where to start?", "Get a free audit", text="Send your website or business name. We reply in one working day with what to fix first.")}
<script>(function(){{var m={{'#services':'/services/','#how':'/how-we-work/','#contact':'/contact/','#careers':'/careers/','#privacy':'/privacy-policy/'}};if(m[location.hash])location.replace(m[location.hash]);}})();</script>
""" + footer()
    return write("/", body, "1.0")

# ------------------------------------------------------------------ SERVICES
def services_hub():
    items = "".join(f"""<a class="svc" href="{svc_url(s)}" style="width:auto"><div class="ico">{icon(s['key'])}</div><h3>{e(s['name'])}</h3><p>{e(s['line'])}</p>
<ul>{''.join(f'<li>{e(b[0])}</li>' for b in s['builds'][:3])}</ul><span class="more">See how it works</span></a>""" for s in SERVICES)
    items_ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": s["name"], "url": SITE + svc_url(s)} for i, s in enumerate(SERVICES)]}
    cr = [("Home", "/"), ("Services", "/services/")]
    body = head("Websites, WhatsApp, AI & App Development | HelpLaunch",
                "One team for your website, SEO, Google profile, WhatsApp chatbots, AI assistants, web and mobile apps and dashboards. Built, launched and run by HelpLaunch.",
                "/services/", [items_ld, crumbs_ld(cr)]) + header("/services/") + f"""
<section class="ph dark"><div class="wrap">{crumbs_html(cr)}
<h1>Everything technical, from one team.</h1>
<p class="lead">Nine services, one group of people. Pick one, or let us look at the problem and suggest the simplest thing that solves it.</p>
</div></section>
<section class="sec sec-mist"><div class="wrap"><div class="grid-cards">{items}</div></div></section>
{cta("Not sure what you need?", text="Describe the problem in your own words. We will tell you what we would build, what we would not, and why.")}
""" + footer()
    write("/services/", body, "0.9")
    for s in SERVICES: service_page(s)

def service_page(s):
    rel = [p for p in PROJECTS if s["key"] in p["services"]]
    rel.sort(key=lambda p: (s["key"] != p["services"][0], not p["featured"]))
    builds = "".join(f"<div><h3>{e(t)}</h3><p>{e(d)}</p></div>" for t, d in s["builds"])
    faqs = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in s["faqs"])
    cards = "".join(pcard(p) for p in rel[:6])
    others = "".join(f'<a class="pill" href="{svc_url(o)}">{e(o["short"])}</a>' for o in SERVICES if o is not s)
    lead = rel[0] if rel else None
    cr = [("Home", "/"), ("Services", "/services/"), (s["name"], svc_url(s))]
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["desc"], "url": SITE + svc_url(s),
              "provider": {"@id": SITE + "/#org"}, "areaServed": {"@type": "Country", "name": "India"}, "serviceType": s["name"]}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]}
    body = head(s["title"], s["desc"], svc_url(s), [svc_ld, faq_ld, crumbs_ld(cr)]) + header("/services/") + f"""
<section class="ph dark"><div class="wrap ph-split">
<div>{crumbs_html(cr)}<h1>{e(s['name'])}</h1><p class="lead">{e(s['intro'])}</p>
<div class="hero-cta"><a class="btn btn-o" href="/contact/">Discuss your project {ARROW}</a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></div></div>
<div aria-hidden="true">{mock(lead, cap=False) if lead else ''}</div>
</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>What we build</h2></div>
<div class="builds">{builds}</div>
</div></section>
<section class="sec sec-mist"><div class="wrap">
<div class="sec-head"><h2>Work in this area</h2><p class="lead">Projects from our portfolio that use {e(s['short'].lower())}. Screens are illustrations with sample data.</p></div>
<div class="grid-cards">{cards}</div>
</div></section>
<section class="sec"><div class="wrap two">
<div><h2>Questions we get asked</h2><p class="lead" style="margin-top:16px">Something else on your mind? Ask us on WhatsApp.</p></div>
<div class="faq">{faqs}</div>
</div></section>
<section class="sec-sm sec-mist"><div class="wrap"><h3 style="margin-bottom:16px">Other services</h3><div class="meta" style="display:flex;gap:8px;flex-wrap:wrap">{others}</div></div></section>
{cta(btn="Get a free audit") if s["key"] == "websites-seo" else cta()}
""" + footer()
    write(svc_url(s), body, "0.9")

# ------------------------------------------------------------------ WORK
def work():
    used = [s for s in SERVICES if any(s["key"] in p["services"] for p in PROJECTS)]
    filters = '<button data-f="all" aria-pressed="true">All projects</button>' + "".join(f'<button data-f="{s["key"]}" aria-pressed="false">{e(s["short"])}</button>' for s in used)
    cards = "".join(pcard(p) for p in sorted(PROJECTS, key=lambda p: (not p["featured"], p["n"])))
    cr = [("Home", "/"), ("Work", "/work/")]
    items_ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "CreativeWork", "name": p["name"], "description": p["line"]}} for i, p in enumerate(PROJECTS)]}
    body = head("Our Work: AI, App & Automation Projects | HelpLaunch",
                "Websites, WhatsApp systems, AI assistants, apps and data tools HelpLaunch has built for clinics, retailers, event companies, lenders and startups in India.",
                "/work/", [items_ld, crumbs_ld(cr)]) + header("/work/") + f"""
<section class="ph dark"><div class="wrap">{crumbs_html(cr)}
<h1>Things we built for clients.</h1>
<p class="lead">Websites, AI tools, apps, automation and data systems for clinics, event companies, lenders, law and compliance firms, retail brands, software companies and founders. Clients are described by sector, not name.</p>
</div></section>
<section class="sec sec-mist"><div class="wrap">
<div class="filters" role="group" aria-label="Filter projects by service">{filters}</div>
<div class="grid-cards">{cards}</div>
<p class="note">Status labels: Live is running for users now, Delivered is handed over, In build is under way, Designed is planned in detail, Proposed is scoped for the client. Product screens on this site are illustrations with sample data.</p>
</div></section>
{cta()}
""" + footer()
    write("/work/", body, "0.9")
    # Project detail pages are switched off (Dec 2026): only the /work/ landing page is published.
    # To bring them back, uncomment the next line and point pcard()/wcard links at prj_url(p) again.
    # for p in PROJECTS: project_page(p)

def project_page(p):
    svcs = [SVC[k] for k in p["services"]]
    helped = "".join(f"<li>{e(h)}</li>" for h in p["helped"])
    stats = "".join(f'<div><b class="tnum">{e(v)}</b><span>{e(l)}</span></div>' for v, l in p["stats"])
    svc_links = "".join(f'<a class="pill" href="{svc_url(s)}">{e(s["short"])}</a>' for s in svcs)
    i = PROJECTS.index(p)
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    rel = [q for q in PROJECTS if q is not p and set(q["services"]) & set(p["services"])][:3]
    cr = [("Home", "/"), ("Work", "/work/"), (p["name"], prj_url(p))]
    title = f"{p['name']} | {p['sector']} | HelpLaunch"
    if len(title) > 68: title = f"{p['name']} | HelpLaunch Work"
    desc = f"{p['line']} {p['body']}"
    desc = desc if len(desc) <= 158 else desc[:155].rsplit(" ", 1)[0] + "…"
    cw_ld = {"@context": "https://schema.org", "@type": "CreativeWork", "name": p["name"], "description": p["body"], "url": SITE + prj_url(p),
             "creator": {"@id": SITE + "/#org"}, "about": [s["name"] for s in svcs]}
    big = p["mock"]["type"] == "image"
    vis = f'<div class="cmps one">{compare(p["mock"]["title"], p["mock"]["before"], p["mock"]["after"], p["slug"])}</div>' if big else mock(p)
    body = head(title, desc, prj_url(p), [cw_ld, crumbs_ld(cr)]) + header("/work/") + f"""
<section class="ph dark"><div class="wrap {'ph-split' if not big else ''}">
<div>{crumbs_html(cr)}
<div class="meta" style="display:flex;gap:8px;margin-bottom:18px;flex-wrap:wrap"><span class="pill st {status_cls(p['status'])}">{e(p['status'])}</span><span class="pill">{e(p['sector'])}</span></div>
<h1>{e(p['name'])}</h1><p class="lead">{e(p['line'])}</p></div>
{'' if big else f'<div>{vis}</div>'}
</div></section>
{f'<section class="sec-sm sec-mist"><div class="wrap">{vis}</div></section>' if big else ''}
<section class="sec"><div class="wrap two">
<div><h2>What we built</h2><p class="lead" style="margin-top:18px">{e(p['body'])}</p>
{f'<div class="statrow">{stats}</div>' if stats else ''}
<p class="note">Built with: {e(p['stack'])}</p></div>
<div><h2 style="font-size:1.7rem;margin-bottom:22px">How it helped</h2><ul class="helped">{helped}</ul>
<h3 style="margin:36px 0 12px;font-size:1.05rem">Services used</h3><div style="display:flex;gap:8px;flex-wrap:wrap">{svc_links}</div></div>
</div></section>
<section class="sec sec-mist"><div class="wrap">
<div class="svc-head sec-head" style="max-width:var(--wrap)"><h2>Related work</h2><a class="tlink" href="{prj_url(nxt)}">Next project: {e(nxt['name'])}</a></div>
<div class="grid-cards">{''.join(pcard(q) for q in rel)}</div>
</div></section>
{cta("Want something like this?", text="Tell us what your version looks like. We will reply with how we would build it and what the first release would include.")}
""" + footer()
    write(prj_url(p), body, "0.7")

# ------------------------------------------------------------------ HOW WE WORK
def how():
    cr = [("Home", "/"), ("How we work", "/how-we-work/")]
    steps = [("Talk", "A 30-minute call or a WhatsApp chat. You tell us the problem.", "A clear idea of what to build first"),
             ("Plan", "We write down what we will build, how long it takes and the price.", "A written plan in a few days"),
             ("Build", "You see a working version early, then a demo every week.", "Something you can click, every week"),
             ("Launch", "Website, Google profile, app stores, WhatsApp, payments. We handle it.", "Your product, live"),
             ("Grow", "We fix, improve and help you get customers.", "Monthly updates on what is working")]
    tl = "".join(f"""<div class="tl-step"><div class="tl-n">{i+1}</div><div class="tl-card"><h3>{e(t)}</h3><p>{e(d)}</p><span class="tl-get">You get: {e(g)}</span></div></div>""" for i, (t, d, g) in enumerate(steps))
    ways = [("A project", "One website, app, chatbot or tool, from plan to launch.", "New website, a chatbot, an app", ""),
            ("Your tech team, monthly", "A team that builds and improves every month.", "Businesses with more ideas than developers", "hl"),
            ("Launch and grow", "Something already built? We take it live and bring users.", "Existing sites and apps", "")]
    wh = "".join(f"""<div class="way {c}">{'<span class="way-tag">Most flexible</span>' if c else ''}<h3>{e(t)}</h3><p>{e(d)}</p><div class="way-best"><small>Best for</small>{e(b)}</div></div>""" for t, d, b, c in ways)
    ic = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
    promises = [(ic('<path d="M9 12l2 2 4-4"/><circle cx="12" cy="12" r="9"/>'), "Tested before launch", "Every release is checked before it goes live."),
                (ic('<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/>'), "Security first", "Risky code is fixed on day one."),
                (ic('<rect x="4" y="10" width="16" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>'), "You own everything", "Code, accounts, data and documents."),
                (ic('<path d="M4 5h16v11H9l-5 4z"/>'), "Plain language", "Every update says what changed and why."),
                (ic('<path d="M12 2v20M17 6H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>'), "Costs with limits", "AI and cloud spend stays inside a cap."),
                (ic('<path d="M12 8v4l3 2"/><circle cx="12" cy="12" r="9"/>'), "Fast replies", "Within one working day, usually on WhatsApp.")]
    pr = "".join(f'<div class="promise">{svg}<h3>{e(t)}</h3><p>{e(d)}</p></div>' for svg, t, d in promises)
    body = head("How We Work: Plan, Build, Launch & Grow | HelpLaunch",
                "How HelpLaunch runs a project: a short call, a written plan, working software with weekly demos, launch, then support and growth. One team throughout.",
                "/how-we-work/", [crumbs_ld(cr)]) + header("/how-we-work/") + f"""
<section class="ph dark"><div class="wrap">{crumbs_html(cr)}
<h1>Simple steps. Weekly progress. No surprises.</h1>
<p class="lead">Website, app or AI tool, every project runs the same clear way.</p>
</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Five steps, start to finish</h2></div>
<div class="tl"><div class="tl-line" aria-hidden="true"><i></i></div>{tl}</div>
</div></section>
<section class="sec sec-mist"><div class="wrap">
<div class="sec-head"><h2>Three ways to work with us</h2></div>
<div class="ways">{wh}</div>
</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>What you can count on</h2></div>
<div class="promises">{pr}</div>
</div></section>
<section class="sec sec-mist"><div class="wrap">
<div class="sec-head"><h2>Websites, before and after</h2><p class="lead">Drag the handle to compare.</p></div>
<div class="cmps">{compare("MEC India", "/assets/img/mecindia-before.jpg", "/assets/img/mecindia-after1.jpg", "mec-india-website")}{compare("Medexus Diagnostics", "/assets/img/medexus-before.jpg", "/assets/img/medexus-after.jpg", "medexus-diagnostics-website")}</div>
</div></section>
{cta("Ready when you are.", "Get a free audit", text="Tell us about your business. We reply in one working day.")}
""" + footer()
    write("/how-we-work/", body, "0.8")

# ------------------------------------------------------------------ CONTACT
def contact():
    cr = [("Home", "/"), ("Contact", "/contact/")]
    opts = "".join(f"<option>{e(s['name'])}</option>" for s in SERVICES) + "<option>Not sure yet</option>"
    pin = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>'
    mail = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>'
    phone = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
    chat = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a8 8 0 0 1-11.8 7L4 20l1.1-4A8 8 0 1 1 20 12z"/></svg>'
    body = head("Contact HelpLaunch | Start an AI, App or Automation Project",
                "Tell HelpLaunch what you want built: AI chatbot, WhatsApp automation, app, scraper, dashboard or website. We reply within one working day.",
                "/contact/", [crumbs_ld(cr)]) + header("/contact/") + f"""
<section class="ph dark"><div class="wrap">{crumbs_html(cr)}
<h1>Tell us what you want built.</h1>
<p class="lead">A few lines are enough. We reply within one working day with questions, a rough plan and the next step.</p>
</div></section>
<section class="sec"><div class="wrap ct">
<div>
<h2 style="font-size:1.8rem;margin-bottom:10px">Talk to a person</h2>
<p style="color:var(--slate);margin-bottom:12px">WhatsApp is the fastest way to reach us.</p>
<div class="ct-line">{chat}<div><small>WhatsApp</small><a href="{WA}" target="_blank" rel="noopener">{PHONE_DISPLAY}</a></div></div>
<div class="ct-line">{phone}<div><small>Call</small><a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></div></div>
<div class="ct-line">{mail}<div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
<div class="ct-line">{pin}<div><small>Office</small><a href="{GMAPS}" target="_blank" rel="noopener">Block C, Jain Derasar Road, Wadala West, Mumbai 400031</a></div></div>
<h3 style="margin:40px 0 14px">What happens next</h3>
<ul class="helped"><li>We read your note and look at anything you link to.</li><li>We reply with questions and a first idea of how we would solve it.</li><li>We book a 30-minute call, then send a written scope.</li></ul>
</div>
<form class="form" action="{FORMSPREE}" method="POST" data-formspree>
<h2>Project details</h2><p>Fields marked with * are needed.</p>
<div class="frow"><div class="fg"><label for="f-name">Your name *</label><input id="f-name" name="name" autocomplete="name" required/></div>
<div class="fg"><label for="f-biz">Business name</label><input id="f-biz" name="business" autocomplete="organization"/></div></div>
<div class="frow"><div class="fg"><label for="f-phone">Phone or WhatsApp *</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required/></div>
<div class="fg"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"/></div></div>
<div class="fg"><label for="f-what">What do you want built?</label><select id="f-what" name="service"><option value="">Choose one</option><option>Free website audit</option>{opts}</select></div>
<div class="fg"><label for="f-site">Website or app link, if you have one</label><input id="f-site" name="website" inputmode="url"/></div>
<div class="fg"><label for="f-msg">Tell us about it *</label><textarea id="f-msg" name="message" required placeholder="For example: we get 200 WhatsApp enquiries a day and reply to them by hand."></textarea></div>
<input type="hidden" name="_subject" value="New project enquiry from helplaunch.in"/>
<button class="btn btn-o" type="submit">Send project details {ARROW}</button>
<p class="fmsg" role="status" aria-live="polite"></p>
<p class="note" style="margin-top:14px">We use your details only to reply to this enquiry. See our <a href="/privacy-policy/">privacy policy</a>.</p>
</form>
</div></section>
""" + footer()
    write("/contact/", body, "0.8")

# ------------------------------------------------------------------ CAREERS
def careers():
    cr = [("Home", "/"), ("Careers", "/careers/")]
    job_ld = {"@context": "https://schema.org", "@type": "JobPosting", "title": "Business Development Intern (Sales)",
              "description": "<p>Join HelpLaunch as a Business Development Intern (Sales). Find businesses that need AI chatbots, WhatsApp automation, apps, websites and SEO, introduce our services, book meetings for the founders and help close deals. Work from home, part time, flexible hours. Earn 15% commission on every converted client, typically ₹10,000 to ₹60,000 a month.</p>",
              "datePosted": "2026-07-11", "employmentType": ["INTERN", "PART_TIME"],
              "hiringOrganization": {"@type": "Organization", "name": "HelpLaunch", "sameAs": SITE + "/", "logo": SITE + "/assets/img/logo-on-light.png"},
              "jobLocationType": "TELECOMMUTE", "applicantLocationRequirements": {"@type": "Country", "name": "India"},
              "baseSalary": {"@type": "MonetaryAmount", "currency": "INR", "value": {"@type": "QuantitativeValue", "minValue": 10000, "maxValue": 60000, "unitText": "MONTH"}},
              "directApply": True}
    body = head("Careers at HelpLaunch | Business Development Intern (Sales)",
                "Join HelpLaunch as a Business Development Intern (Sales). Remote, India-wide, part time. Sell AI, app, automation and website projects and earn 15% commission.",
                "/careers/", [job_ld, crumbs_ld(cr)]) + header("/careers/") + f"""
<section class="ph dark"><div class="wrap">{crumbs_html(cr)}
<h1>Work with HelpLaunch.</h1>
<p class="lead">We are a small team building AI, apps and automation for Indian businesses. We are hiring for one role right now.</p>
</div></section>
<section class="sec sec-mist"><div class="wrap">
<article class="job">
<span class="pill st st-live">Open now</span>
<h2>Business Development Intern (Sales)</h2>
<p class="lead">Work from home, part time, flexible hours. Commission based: 15% of every client you convert, typically ₹10,000 to ₹60,000 a month.</p>
<div class="job-grid">
<div><h3>What you will do</h3><ul><li>Reach businesses by call, WhatsApp, LinkedIn and email</li><li>Understand what they need and introduce our services</li><li>Book meetings for the founders</li><li>Follow up with leads and help close deals</li><li>Keep records of prospects and conversations</li></ul></div>
<div><h3>Who can apply</h3><ul><li>Good communication skills</li><li>Self-motivated</li><li>No prior experience needed</li><li>Students and freshers welcome</li></ul></div>
<div><h3>Why join</h3><ul><li>Learn real-world sales of tech projects</li><li>Work directly with the founders</li><li>No cap on what you can earn</li></ul></div>
</div>
<p style="margin-top:34px"><a class="btn btn-o" href="mailto:{EMAIL}?subject=BD%20Intern%20Application">Apply by email {ARROW}</a></p>
<p class="note">Email {EMAIL} with the subject line “BD Intern Application” and a few lines about yourself.</p>
</article>
<p style="margin-top:40px;max-width:60ch">Do not see a role that fits? We are always open to meeting good engineers, designers and marketers. Write to <a class="tlink" href="mailto:{EMAIL}">{EMAIL}</a> and tell us what you would add.</p>
</div></section>
""" + footer()
    write("/careers/", body, "0.6")

# ------------------------------------------------------------------ PRIVACY
def privacy():
    cr = [("Home", "/"), ("Privacy policy", "/privacy-policy/")]
    body = head("Privacy Policy | HelpLaunch", "How HelpLaunch collects, uses and protects the information you share through helplaunch.in, our contact form, WhatsApp, phone and email.",
                "/privacy-policy/", [crumbs_ld(cr)]) + header("") + f"""
<section class="ph dark"><div class="wrap">{crumbs_html(cr)}<h1>Privacy policy</h1><p class="lead">Last updated: 9 December 2026</p></div></section>
<section class="sec"><div class="wrap prose">
<p>This policy explains what information HelpLaunch (“we”, “us”) collects through www.helplaunch.in, why we collect it and how we look after it.</p>
<h2>What we collect</h2><p>When you fill in our contact form, we collect the details you type in, such as your name, phone or WhatsApp number, email address, business name, website address and your message. We do not collect payment details on this website.</p>
<h2>How we use it</h2><p>We use these details only to reply to you, prepare the plan or quote you asked for, and follow up about that request. We do not sell or rent your information to anyone.</p>
<h2>Who processes it</h2><p>Form submissions are delivered to our inbox through Formspree, a form-handling service. The site is hosted on Vercel. Fonts are loaded from Google Fonts, and animation libraries from the cdnjs and jsDelivr content delivery networks. These providers process data only as needed to run their service.</p>
<h2>Analytics and cookies</h2><p>We may use Google Analytics to understand how visitors use the site, such as which pages are viewed. This uses cookies and does not tell us who you are. You can block cookies in your browser settings.</p>
<h2>How long we keep it</h2><p>We keep enquiry details for as long as needed to handle your request and any work that follows, and then delete them.</p>
<h2>Your choices</h2><p>You can ask us to see, correct or delete the information we hold about you at any time by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Contact</h2><p>Questions about this policy can be sent to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
""" + footer()
    write("/privacy-policy/", body, "0.3")

def not_found():
    body = head("Page not found | HelpLaunch", "This page does not exist.", "/404.html", noindex=True) + header("") + f"""
<section class="ph dark" style="min-height:80vh;display:flex;align-items:center"><div class="wrap">
<h1>This page does not exist.</h1><p class="lead">It may have moved when we rebuilt the site. Try one of these instead.</p>
<div class="hero-cta"><a class="btn btn-o" href="/">Home</a><a class="btn btn-ghost" href="/services/">Services</a><a class="btn btn-ghost" href="/work/">Our work</a></div>
</div></section>
""" + footer()
    (ROOT / "404.html").write_text(body)

# ------------------------------------------------------------------ BLOG
def blog():
    if not POSTS: return
    cr = [("Home", "/"), ("Blog", "/blog/")]
    cards = "".join(f"""<a class="post-card" href="{post_url(p)}">{f'<img src="{e(p["image"])}" alt="" loading="lazy"/>' if p.get("image") else ''}<div><span class="post-meta">{nice_date(p["date"])} · {max(1, round(p["words"] / 200))} min read</span><h2>{e(p["title"])}</h2><p>{e(p["description"])}</p><span class="more">Read the guide {ARROW}</span></div></a>""" for p in POSTS)
    items = {"@context": "https://schema.org", "@type": "Blog", "name": "HelpLaunch blog", "url": SITE + "/blog/", "publisher": {"@id": SITE + "/#org"},
             "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": SITE + post_url(p), "datePublished": p["date"]} for p in POSTS]}
    body = head("Guides for Growing Indian Businesses Online | HelpLaunch Blog",
                "Plain guides on websites, Google Business Profiles, SEO, WhatsApp automation and AI for Indian businesses, from the HelpLaunch team.",
                "/blog/", [items, crumbs_ld(cr)]) + header("/blog/") + f"""
<section class="ph dark"><div class="wrap">{crumbs_html(cr)}<h1>Guides</h1><p class="lead">What we have learnt taking businesses online and keeping them growing.</p></div></section>
<section class="sec sec-mist"><div class="wrap"><div class="post-list">{cards}</div></div></section>
{cta("Want us to look at your website?", "Get a free audit", text="Send your website or business name. We reply in one working day with what to fix first.")}
""" + footer()
    write("/blog/", body, "0.7")
    for p in POSTS: post_page(p)

def post_page(p):
    url = post_url(p)
    cr = [("Home", "/"), ("Blog", "/blog/"), (p["title"], url)]
    svc = SVC.get(p.get("service", "")) or next((x for x in SERVICES if x["slug"] == p.get("service")), None)
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["description"],
           "datePublished": p["date"], "dateModified": p.get("updated", p["date"]), "mainEntityOfPage": SITE + url,
           "image": SITE + (p.get("image") or "/share-card.png"), "inLanguage": "en-IN",
           "author": {"@type": "Organization", "name": "HelpLaunch", "url": SITE + "/"}, "publisher": {"@id": SITE + "/#org"}}
    more = [q for q in POSTS if q["slug"] != p["slug"]][:3]
    more_html = "".join(f'<li><a href="{post_url(q)}">{e(q["title"])}</a></li>' for q in more)
    svc_box = f'<aside class="post-svc"><h3>Need help with this?</h3><p>{e(svc["line"])}</p><a class="tlink" href="{svc_url(svc)}">{e(svc["name"])} {ARROW}</a></aside>' if svc else ""
    body = head(f'{p["title"]} | HelpLaunch', p["description"], url, [art, crumbs_ld(cr)]) + header("/blog/") + f"""
<section class="ph dark"><div class="wrap post-hd">{crumbs_html(cr)}<h1>{e(p["title"])}</h1><p class="lead">{e(p["description"])}</p><p class="post-meta">By the HelpLaunch team · {nice_date(p["date"])} · {max(1, round(p["words"] / 200))} min read</p></div></section>
<section class="sec"><div class="wrap"><article class="prose post">
{f'<figure class="post-fig post-cover"><img src="{e(p["image"])}" alt="{e(p.get("image_alt", ""))}"/></figure>' if p.get("image") else ''}
{md(p["body"])}
{svc_box}
{f'<div class="post-more"><h3>More guides</h3><ul>{more_html}</ul></div>' if more_html else ''}
</article></div></section>
{cta("Not sure where to start?", "Get a free audit", text="Send your website or business name. We reply in one working day with what to fix first.")}
""" + footer()
    write(url, body, "0.6")

# ------------------------------------------------------------------ sitemap, robots, llms.txt
def sitemap():
    rows = "\n".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for p, pr in PAGES)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}\n</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    lines = ["# HelpLaunch", "", "> HelpLaunch takes Indian businesses online and keeps them growing. One team designs websites, handles SEO and Google Business Profiles, and builds WhatsApp chatbots, AI assistants and agents, web and mobile apps, dashboards and data tools, then launches and runs them.", "",
             f"Contact: WhatsApp or call {PHONE_DISPLAY}, {EMAIL}, {SITE}/contact/", "", "## Services"]
    lines += [f"- [{s['name']}]({SITE}{svc_url(s)}): {s['line']}" for s in SERVICES]
    lines += ["", "## Work (clients described by sector)"]
    lines += [f"- {p['name']} ({p['sector']}, {p['status']}): {p['line']}" for p in PROJECTS]
    if POSTS:
        lines += ["", "## Guides"] + [f"- [{p['title']}]({SITE}{post_url(p)}): {p['description']}" for p in POSTS]
    lines += ["", "## Company", f"- [How we work]({SITE}/how-we-work/)", f"- [Careers]({SITE}/careers/)"]
    (ROOT / "llms.txt").write_text("\n".join(lines) + "\n")

if __name__ == "__main__":
    home(); services_hub(); work(); how(); contact(); careers(); blog(); privacy(); not_found(); sitemap()
    print(f"built {len(PAGES)} pages ({len(POSTS)} blog posts) + 404, sitemap.xml, robots.txt, llms.txt (assets v={VER})")
