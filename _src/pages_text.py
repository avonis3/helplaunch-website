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
<section class="ph"><div class="wrap">{crumbs_html(cr)}
<h1>Work with HelpLaunch.</h1>
<p class="lead">We are a small team building AI, apps and automation for Indian businesses. We are hiring for one role right now.</p>
</div></section>
<section class="sec sky-sec"><div class="wrap">
<article class="job">

<h2>Business Development Intern (Sales)</h2>
<p class="lead">Work from home, part time, flexible hours. Commission based: 15% of every client you convert, typically ₹10,000 to ₹60,000 a month.</p>
<div class="job-grid">
<div><h3>What you will do</h3><ul><li>Reach businesses by call, WhatsApp, LinkedIn and email</li><li>Understand what they need and introduce our services</li><li>Book meetings for the founders</li><li>Follow up with leads and help close deals</li><li>Keep records of prospects and conversations</li></ul></div>
<div><h3>Who can apply</h3><ul><li>Good communication skills</li><li>Self-motivated</li><li>No prior experience needed</li><li>Students and freshers welcome</li></ul></div>
<div><h3>Why join</h3><ul><li>Learn real-world sales of tech projects</li><li>Work directly with the founders</li><li>No cap on what you can earn</li></ul></div>
</div>
<p style="margin-top:34px"><a class="btn btn-c" href="mailto:{EMAIL}?subject=BD%20Intern%20Application">Apply by email</a></p>
<p class="note">Email {EMAIL} with the subject line “BD Intern Application” and a few lines about yourself.</p>
</article>
<p style="margin-top:40px;max-width:60ch">Do not see a role that fits? We are always open to meeting good engineers, designers and marketers. Write to <a class="link" href="mailto:{EMAIL}">{EMAIL}</a> and tell us what you would add.</p>
</div></section>
""" + footer()
    write("/careers/", body, "0.6")

# ------------------------------------------------------------------ PRIVACY
def privacy():
    cr = [("Home", "/"), ("Privacy policy", "/privacy-policy/")]
    body = head("Privacy Policy | HelpLaunch", "How HelpLaunch collects, uses and protects the information you share through helplaunch.in, our contact form, WhatsApp, phone and email.",
                "/privacy-policy/", [crumbs_ld(cr)]) + header("") + f"""
<section class="ph"><div class="wrap">{crumbs_html(cr)}<h1>Privacy policy</h1><p class="lead">Last updated: 9 December 2026</p></div></section>
<section class="sec"><div class="wrap prose">
<p>This policy explains what information HelpLaunch (“we”, “us”) collects through www.helplaunch.in, why we collect it and how we look after it.</p>
<h2>What we collect</h2><p>When you fill in our contact form, we collect the details you type in, such as your name, phone or WhatsApp number, email address, business name, website address and your message. We do not collect payment details on this website.</p>
<h2>How we use it</h2><p>We use these details only to reply to you, prepare the plan or quote you asked for, and follow up about that request. We do not sell or rent your information to anyone.</p>
<h2>Who processes it</h2><p>Form submissions are delivered to our inbox through Formspree, a form-handling service. The site is hosted on Vercel. Fonts are loaded from Google Fonts, and animation libraries from the cdnjs and jsDelivr content delivery networks. These providers process data only as needed to run their service.</p>
<h2>Analytics and cookies</h2><p>We use Google Analytics to understand how visitors use the site, such as which pages are viewed. This uses cookies and does not tell us who you are. You can block cookies in your browser settings.</p>
<h2>How long we keep it</h2><p>We keep enquiry details for as long as needed to handle your request and any work that follows, and then delete them.</p>
<h2>Your choices</h2><p>You can ask us to see, correct or delete the information we hold about you at any time by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Contact</h2><p>Questions about this policy can be sent to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
""" + footer()
    write("/privacy-policy/", body, "0.3")

def not_found():
    body = head("Page not found | HelpLaunch", "This page does not exist.", "/404.html", noindex=True) + header("") + f"""
<section class="ph" style="min-height:80vh;display:flex;align-items:center"><div class="wrap">
<h1>This page does not exist.</h1><p class="lead">It may have moved when we rebuilt the site. Try one of these instead.</p>
<div class="btns"><a class="btn btn-c" href="/">Home</a><a class="btn btn-l" href="/services/">Services</a><a class="btn btn-l" href="/work/">Our work</a></div>
</div></section>
""" + footer()
    (ROOT / "404.html").write_text(body)

# ------------------------------------------------------------------ BLOG
def blog():
    if not POSTS: return
    cr = [("Home", "/"), ("Blogs", "/blog/")]
    cards = "".join(f"""<a class="post-card" href="{post_url(p)}">{f'<img src="{e(p["image"])}" alt=""{img_size(p["image"])} loading="lazy"/>' if p.get("image") else ''}<div><span class="post-meta">{nice_date(p["date"])}, {max(1, round(p["words"] / 200))} min read</span><h2>{e(p["title"])}</h2><p>{e(p["description"])}</p><span class="more">Read the blog</span></div></a>""" for p in POSTS)
    items = {"@context": "https://schema.org", "@type": "Blog", "name": "HelpLaunch blog", "url": SITE + "/blog/", "publisher": {"@id": SITE + "/#org"},
             "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": SITE + post_url(p), "datePublished": p["date"]} for p in POSTS]}
    body = head("Guides for Growing Indian Businesses Online | HelpLaunch Blog",
                "Plain guides on websites, Google Business Profiles, SEO, WhatsApp automation and AI for Indian businesses, from the HelpLaunch team.",
                "/blog/", [items, crumbs_ld(cr)]) + header("/blog/") + f"""
<section class="ph"><div class="wrap">{crumbs_html(cr)}<h1>HelpLaunch blogs</h1><p class="lead">What we have learnt taking businesses online and keeping them growing.</p></div></section>
<section class="sec sky-sec"><div class="wrap"><div class="post-list">{cards}</div></div></section>
{cta("Want us to look at your website?", "Get a free check", text="Send your website or business name. We reply in one working day with what to fix first.")}
""" + footer()
    write("/blog/", body, "0.7")
    for p in POSTS: post_page(p)

def post_page(p):
    url = post_url(p)
    cr = [("Home", "/"), ("Blogs", "/blog/"), (p["title"], url)]
    svc = SVC.get(p.get("service", "")) or next((x for x in SERVICES if x["slug"] == p.get("service")), None)
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["description"],
           "datePublished": p["date"], "dateModified": p.get("updated", p["date"]), "mainEntityOfPage": SITE + url,
           "image": SITE + (p.get("image") or "/share-card.png"), "inLanguage": "en-IN",
           "author": {"@type": "Organization", "name": "HelpLaunch", "url": SITE + "/"}, "publisher": {"@id": SITE + "/#org"}}
    more = [q for q in POSTS if q["slug"] != p["slug"]][:3]
    more_html = "".join(f'<li><a href="{post_url(q)}">{e(q["title"])}</a></li>' for q in more)
    svc_box = f'<aside class="post-svc"><h3>Need help with this?</h3><p>{e(svc["line"])}</p><a class="link" href="{svc_url(svc)}">{e(svc["name"])}</a></aside>' if svc else ""
    body = head(f'{p["title"]} | HelpLaunch', p["description"], url, [art, crumbs_ld(cr)]) + header("/blog/") + f"""
<section class="ph"><div class="wrap post-hd">{crumbs_html(cr)}<h1>{e(p["title"])}</h1><p class="lead">{e(p["description"])}</p><p class="post-meta">By the HelpLaunch team, {nice_date(p["date"])}, {max(1, round(p["words"] / 200))} min read</p></div></section>
<section class="sec"><div class="wrap"><article class="prose post">
{f'<figure class="post-fig post-cover"><img src="{e(p["image"])}" alt="{e(p.get("image_alt", ""))}"{img_size(p["image"])} fetchpriority="high"/></figure>' if p.get("image") else ''}
{md(p["body"])}
{svc_box}
{f'<div class="post-more"><h3>More blogs</h3><ul>{more_html}</ul></div>' if more_html else ''}
</article></div></section>
{cta("Not sure where to start?", "Get a free check", text="Send your website or business name. We reply in one working day with what to fix first.")}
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
        lines += ["", "## Blog"] + [f"- [{p['title']}]({SITE}{post_url(p)}): {p['description']}" for p in POSTS]
    lines += ["", "## Company", f"- [How we work]({SITE}/how-we-work/)", f"- [Careers]({SITE}/careers/)"]
    (ROOT / "llms.txt").write_text("\n".join(lines) + "\n")

