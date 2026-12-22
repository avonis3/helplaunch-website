"""Shared helpers for build.py: content loading, markdown, schema, mock product screens."""
import json, html, pathlib, datetime, hashlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.helplaunch.in"
SRC = ROOT / "_src"
DATA = SRC / "data"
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
GA4_ID = "G-P0S2VGDW7B"  # GA4 property "www.helplaunch.in", web stream 15243019652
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

def img_size(src):
    """width/height attributes read from the file itself (JPEG or PNG), or nothing if it is not a local image."""
    f = ROOT / src.lstrip("/")
    if not src.startswith("/") or not f.exists(): return ""
    b = f.read_bytes()
    if b[:4] == b"\x89PNG": w, h = int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
    elif b[:2] == b"\xff\xd8":
        i = 2
        while True:
            m, n = b[i + 1], int.from_bytes(b[i + 2:i + 4], "big")
            if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC): break
            i += 2 + n
        h, w = int.from_bytes(b[i + 5:i + 7], "big"), int.from_bytes(b[i + 7:i + 9], "big")
    else: return ""
    return f' width="{w}" height="{h}"'

def _inline(t):
    t = e(t)
    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: f'<img src="{m.group(2)}" alt="{m.group(1)}"{img_size(m.group(2))} loading="lazy"/>', t)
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
            out.append(f'<figure class="post-fig"><img src="{e(srcu)}" alt="{e(alt)}"{img_size(srcu)} loading="lazy"/>' + (f"<figcaption>{_inline(cap)}</figcaption>" if cap else "") + "</figure>"); continue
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

POSTS_DIR = SRC / "posts"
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


def write(path, body, priority="0.7", sitemap=True):
    out = ROOT / "index.html" if path == "/" else ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(body)
    if sitemap: PAGES.append((path, priority))
    return out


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


def compare(name, before, after, slug, w=1400, h=700):
    return f"""<figure class="cmp-fig"><div class="cmp" style="--p:50%">
<img src="{after}" alt="{e(name)} website after the HelpLaunch redesign" width="{w}" height="{h}" loading="lazy"/>
<div class="cmp-before"><img src="{before}" alt="{e(name)} website before the redesign" width="{w}" height="{h}" loading="lazy"/></div>
<span class="cmp-tag l">Before</span><span class="cmp-tag r">After</span><span class="cmp-line" aria-hidden="true"></span>
<input type="range" min="0" max="100" value="50" aria-label="Drag to compare the {e(name)} website before and after"/>
</div><figcaption>{e(name)}</figcaption></figure>"""

