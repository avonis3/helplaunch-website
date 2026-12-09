#!/usr/bin/env python3
"""Build helplaunch.in pages from _src/site.html.

Edit _src/site.html, then run:  python3 _src/build.py
Each <!--PAGE:x--> block becomes its own page with its own title, description and URL.
"""
import re, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.helplaunch.in"
src = (ROOT / "_src" / "site.html").read_text()

PAGES = {
    "home":     ("/", "Website Design, SEO & UX for Indian Businesses | HelpLaunch",
                 "HelpLaunch builds high-performance websites, drives SEO growth, and optimises UX for small and medium businesses across India. Get your free website audit today."),
    "services": ("/services/", "Website Design, SEO & UX Services | HelpLaunch",
                 "Custom website design, SEO, UX optimisation, Google Business Profile, online reputation and analytics dashboards for Indian small businesses. Free audit first."),
    "how":      ("/how-we-work/", "How We Work: Audit-First Website & SEO Process | HelpLaunch",
                 "We audit your website before we pitch. See our step-by-step process from free audit to live site in 7 working days, with real before-and-after results."),
    "contact":  ("/contact/", "Contact HelpLaunch | Get a Free Website Audit",
                 "Get a free website audit and a 30-minute consultation from HelpLaunch. No jargon, no pressure. We reply within 24 hours on working days."),
    "careers":  ("/careers/", "Careers at HelpLaunch | Business Development Intern (Sales)",
                 "Join HelpLaunch as a Business Development Intern (Sales). Remote, India-wide. Learn digital marketing sales with a growing website and SEO agency."),
    "privacy":  ("/privacy-policy/", "Privacy Policy | HelpLaunch",
                 "How HelpLaunch collects, uses and protects the information you share through helplaunch.in."),
}

def rewrite_links(s):
    for key, (path, _, _) in PAGES.items():
        s = s.replace(f'href="#{key}"', f'href="{path}"')
        s = s.replace(f"go('{key}')", f"location.href='{path}'")
    # relative image paths -> absolute, so they work from /services/ etc.
    s = re.sub(r"""(?<=["'(\[])(?!/|https?:|data:|#|mailto:)([\w.-]+\.(?:png|jpe?g|webp|svg|gif))""", r"/\1", s)
    return s

def build(key):
    path, title, desc = PAGES[key]
    url = SITE + path
    s = src
    # keep only this page's section
    for other in PAGES:
        if other != key:
            s = re.sub(rf"<!--PAGE:{other}-->.*?<!--/PAGE:{other}-->\n?", "", s, flags=re.S)
    s = s.replace(f'<div class="page" id="page-{key}">', f'<div class="page active" id="page-{key}">')
    if key != "careers":
        s = re.sub(r"<!--JOBPOSTING-->.*?<!--/JOBPOSTING-->\n?", "", s, flags=re.S)
    if key != "home":
        # give every inner page its own H1 (first heading of the section)
        sec = re.search(rf'<div class="page active" id="page-{key}">', s).end()
        m = re.compile(r"<h2([^>]*)>(.*?)</h2>", re.S).search(s, sec)
        s = s[:m.start()] + f"<h1{m.group(1)}>{m.group(2)}</h1>" + s[m.end():]
    # per-page meta
    s = re.sub(r"<title>.*?</title>", f"<title>{title.replace('&', '&amp;')}</title>", s)
    esc = lambda t: t.replace("&", "&amp;").replace('"', "&quot;")
    s = re.sub(r'<meta name="description" content="[^"]*"/>', f'<meta name="description" content="{esc(desc)}"/>', s)
    s = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{url}"', s)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*"', rf'\g<1>{url}"', s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + esc(title) + '"', s)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*"', lambda m: m.group(1) + esc(desc) + '"', s)
    s = re.sub(r'(<meta name="twitter:title" content=")[^"]*"', lambda m: m.group(1) + esc(title) + '"', s)
    s = re.sub(r'(<meta name="twitter:description" content=")[^"]*"', lambda m: m.group(1) + esc(desc) + '"', s)
    s = re.sub(rf'data-p="{key}"', f'data-p="{key}" class="active"', s)
    s = rewrite_links(s)
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s)
    return out

def sitemap():
    today = datetime.date.today().isoformat()
    rows = []
    for key, (path, _, _) in PAGES.items():
        pr = "1.0" if key == "home" else ("0.3" if key == "privacy" else "0.8")
        rows.append(f"  <url>\n    <loc>{SITE}{path}</loc>\n    <lastmod>{today}</lastmod>\n    <priority>{pr}</priority>\n  </url>")
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n")

if __name__ == "__main__":
    for k in PAGES:
        print("built", build(k).relative_to(ROOT))
    sitemap(); print("built sitemap.xml")
