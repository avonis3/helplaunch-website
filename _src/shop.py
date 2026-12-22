"""The shopfront: sample businesses, their websites and illustrations, and the small shop drawing."""
import html
e = lambda t: html.escape(str(t), quote=True)

# Each type is a sample business a visitor can switch between on the home page. All prices and chats are sample data.
# "any" is what everyone sees first: it fits every business. The others appear once the visitor writes a name.
TYPES = [
    dict(key="any", label="", noun="Local business", search="best shop near me", c="#2138C9", bg="#FFF3D0",
         head="Good service, close to home.", sub="Call, message or book online.", btn="Book now",
         items=[("Our services", "See prices"), ("Photos", "42"), ("Reviews", "4.9 stars")],
         chat=[("in", "Hi, are you open tomorrow?"), ("out", "Yes, 10 am to 8 pm. Shall I book a time for you?", ["11 am", "4 pm", "6 pm"]), ("in", "4 pm"), ("out", "Done. See you tomorrow at 4 pm.")],
         got=[("Booking, tomorrow 4 pm", "WhatsApp"), ("Asked for a price", "Website"), ("Asked for directions", "Google")]),
    dict(key="clinic", label="Clinic", noun="Dental clinic", search="dental clinic near me", c="#0B7F78", bg="#DDF3EF",
         head="A dentist who runs on time.", sub="Check-ups, cleaning and braces, seven days a week.", btn="Book a visit",
         items=[("Check-up", "₹499"), ("Cleaning", "₹1,200"), ("Braces", "Free consult")],
         chat=[("in", "Hi, can I get a check-up tomorrow morning?"), ("out", "Yes. Which time suits you?", ["9 am", "10 am", "11 am"]), ("in", "10 am"), ("out", "Booked for 10 am tomorrow. We will remind you at 8.")],
         got=[("Check-up, 10 am", "WhatsApp"), ("Cleaning, 12:30 pm", "Website"), ("Missed call, asked to call back", "Google")]),
    dict(key="store", label="Shop", noun="Hardware shop", search="hardware shop near me", c="#C23A12", bg="#FFE9D2",
         head="Tools, paint and fittings, delivered today.", sub="Over 2,000 items in stock. Order before 4 pm.", btn="Check stock",
         items=[("Drill machine", "₹2,450"), ("Wall paint, 4 L", "₹1,180"), ("Tap set", "₹890")],
         chat=[("in", "Do you have a 13 mm drill machine?"), ("out", "Yes, 4 in stock at ₹2,450. Shall we deliver tomorrow?", ["Yes, deliver", "I will visit"]), ("in", "Yes, deliver"), ("out", "Done. It reaches you by 11 am. Here is your payment link.")],
         got=[("Drill machine, ₹2,450", "WhatsApp"), ("Paint order, 6 cans", "Website"), ("Asked for directions", "Google")]),
    dict(key="food", label="Restaurant", noun="Restaurant", search="best thali near me", c="#A3231F", bg="#FFE7B8",
         head="A full thali, hot, in ten minutes.", sub="Lunch and dinner, family tables and party orders.", btn="Reserve a table",
         items=[("Veg thali", "₹220"), ("Biryani", "₹280"), ("Party order", "From 20 plates")],
         chat=[("in", "Table for 6 on Saturday night?"), ("out", "Yes. Which time suits you?", ["7:30 pm", "8:30 pm", "9:30 pm"]), ("in", "8:30 pm"), ("out", "Table for 6 is booked, Saturday 8:30 pm. See you soon.")],
         got=[("Table for 6, Saturday", "WhatsApp"), ("Party order, 40 plates", "Website"), ("Asked if you are open", "Google")]),
    dict(key="salon", label="Salon", noun="Salon", search="salon near me", c="#8A2A6B", bg="#FBE0EC",
         head="Walk in tired. Walk out ready.", sub="Hair, skin and bridal, with slots you can book online.", btn="Book a slot",
         items=[("Haircut", "₹450"), ("Hair colour", "₹1,800"), ("Bridal", "Free trial")],
         chat=[("in", "Is a haircut slot free tomorrow evening?"), ("out", "Yes. Pick a time:", ["5 pm", "6 pm", "7 pm"]), ("in", "6 pm"), ("out", "Booked for 6 pm tomorrow. Reply here if you need to change it.")],
         got=[("Haircut, 6 pm", "WhatsApp"), ("Bridal trial, Sunday", "Website"), ("Asked for prices", "Google")]),
    dict(key="events", label="Events", noun="Exhibition stall designer", search="exhibition stall designer near me", c="#2A3FB0", bg="#DFE6FF",
         head="Stalls that stop people walking past.", sub="Designed, built and set up at every major venue.", btn="Get a quote",
         items=[("3 x 3 m stall", "In 7 days"), ("Custom stall", "3D design first"), ("Lighting", "Included")],
         chat=[("in", "Need a 6 x 3 m stall for an expo in January."), ("out", "Happy to help. Which city is it in?", ["Mumbai", "Pune", "Other"]), ("in", "Mumbai"), ("out", "Thanks. Our designer will call at 10 am with two layout ideas.")],
         got=[("6 x 3 m stall, Mumbai", "WhatsApp"), ("Asked for a 3D design", "Website"), ("Call back requested", "Google")]),
]

ART = {
"any": '''<path d="M40 92l106-34 108 34 106-34v190l-106 34-108-34-106 34z" fill="#fff"/><path d="M146 58l108 34v190l-108-34z" fill="#DCE6FF"/>
<path d="M40 190l106-40 108 44 106-50M92 76l20 190M306 76l-16 194" fill="none" stroke="#2138C9" stroke-width="9" opacity=".22"/>
<path d="M200 22c-44 0-76 33-76 75 0 56 76 127 76 127s76-71 76-127c0-42-32-75-76-75z" fill="#FF7A1A"/><circle cx="200" cy="98" r="42" fill="#fff"/>
<path d="M178 96h44v26h-44z" fill="#2138C9"/><path d="M172 80h56l6 14c0 9-13 9-14 1-1 8-13 8-14 0-1 8-12 8-13 0-1 8-13 8-14 0-1 8-14 8-13-1z" fill="#FFCB2E"/><path d="M194 106h12v16h-12z" fill="#fff"/>''',
"clinic": '''<rect x="44" y="196" width="312" height="12" rx="6" fill="#0B7F78" opacity=".18"/>
<path d="M196 58c-26-22-80-20-94 28-12 42 10 70 18 108 6 32 10 72 32 72 24 0 18-68 44-68s20 68 44 68c22 0 26-40 32-72 8-38 30-66 18-108-14-48-68-50-94-28z" fill="#fff"/>
<path d="M290 86c-9-31-36-42-60-39 26 6 40 24 42 50 3 40-20 72-28 108-5 24-8 46-16 60 4 1 8 1 12 1 22 0 26-40 32-72 8-38 30-66 18-108z" fill="#BFE3DD"/>
<path d="M150 128c10 22 82 22 92 0" fill="none" stroke="#0B7F78" stroke-width="9" stroke-linecap="round"/><circle cx="164" cy="98" r="8" fill="#0B7F78"/><circle cx="228" cy="98" r="8" fill="#0B7F78"/>
<g transform="rotate(24 330 170)"><rect x="318" y="70" width="22" height="200" rx="11" fill="#FF7A1A"/><rect x="310" y="54" width="38" height="66" rx="8" fill="#fff"/><path d="M310 68h38M310 82h38M310 96h38" stroke="#0B7F78" stroke-width="5"/></g>
<path d="M66 70l7 18 18 7-18 7-7 18-7-18-18-7 18-7z" fill="#FFCB2E"/><path d="M92 224l5 12 12 5-12 5-5 12-5-12-12-5 12-5z" fill="#FFCB2E"/>''',
"store": '''<rect x="30" y="146" width="340" height="14" rx="3" fill="#7A2A10"/><rect x="30" y="280" width="340" height="14" rx="3" fill="#7A2A10"/>
<g><rect x="50" y="76" width="70" height="70" rx="5" fill="#fff"/><rect x="50" y="98" width="70" height="30" fill="#2138C9"/><ellipse cx="85" cy="76" rx="35" ry="9" fill="#C9CEDA"/><ellipse cx="85" cy="75" rx="27" ry="6" fill="#2138C9"/></g>
<g><rect x="132" y="76" width="70" height="70" rx="5" fill="#fff"/><rect x="132" y="98" width="70" height="30" fill="#FFCB2E"/><ellipse cx="167" cy="76" rx="35" ry="9" fill="#C9CEDA"/><ellipse cx="167" cy="75" rx="27" ry="6" fill="#FFCB2E"/><path d="M188 78c0 14 0 22 5 22s5-10 5-22z" fill="#FFCB2E"/></g>
<g><path d="M236 62h92c14 0 22 10 22 22s-8 22-22 22h-92z" fill="#FF7A1A"/><path d="M262 104h38l10 42h-40z" fill="#C23A12"/><rect x="216" y="74" width="22" height="20" fill="#3A3F55"/><path d="M216 80l-34 3v2l34 3z" fill="#8A91A8"/><circle cx="318" cy="84" r="9" fill="#FFCB2E"/></g>
<g><rect x="62" y="196" width="20" height="84" rx="4" fill="#E0A458"/><path d="M38 178h70c4 0 6 3 6 7v14H52c-10 0-14-9-14-21z" fill="#4B5270"/></g>
<g fill="none" stroke-linecap="round"><path d="M150 280v-56a22 22 0 0 1 44 0v14" stroke="#9AA3BC" stroke-width="16"/><path d="M134 214h32" stroke="#C23A12" stroke-width="12"/></g>
<g><rect x="226" y="216" width="60" height="64" rx="3" fill="#D88C3E"/><path d="M226 234h60M226 252h60" stroke="#A8621E" stroke-width="3"/><rect x="292" y="196" width="60" height="84" rx="3" fill="#EDB36A"/><path d="M322 196v84" stroke="#C98436" stroke-width="8"/></g>''',
"food": '''<circle cx="200" cy="164" r="146" fill="#C7CCD8"/><circle cx="200" cy="160" r="146" fill="#EEF1F6"/><circle cx="200" cy="160" r="126" fill="#DCE1EB"/>
<g><circle cx="200" cy="72" r="33" fill="#fff"/><circle cx="200" cy="72" r="26" fill="#F2A900"/><path d="M188 70c6-8 16-6 22 2" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/></g>
<g><circle cx="280" cy="110" r="33" fill="#fff"/><circle cx="280" cy="110" r="26" fill="#2F8F46"/><circle cx="272" cy="106" r="6" fill="#FFF3C9"/><circle cx="288" cy="114" r="6" fill="#FFF3C9"/><circle cx="282" cy="98" r="4" fill="#FFF3C9"/></g>
<g><circle cx="120" cy="110" r="33" fill="#fff"/><circle cx="120" cy="110" r="26" fill="#C23A12"/><circle cx="114" cy="104" r="7" fill="#FF9A4D"/><circle cx="128" cy="116" r="7" fill="#FF9A4D"/></g>
<g><circle cx="288" cy="196" r="29" fill="#fff"/><circle cx="288" cy="196" r="22" fill="#FFF6E3"/><circle cx="282" cy="192" r="10" fill="#7A3511"/><circle cx="297" cy="201" r="9" fill="#8F4318"/></g>
<path d="M112 176c18-28 66-28 84 0 14 26-6 58-42 58s-56-32-42-58z" fill="#E9B871"/><path d="M128 184c8-10 18-12 26-11M160 208c8-1 14-5 18-10M134 210l8 6" stroke="#B87A32" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M196 246c2-26 18-40 36-40s32 14 34 40c-20 12-50 12-70 0z" fill="#fff"/><path d="M212 232h6M226 222h6M240 234h6M230 242h6" stroke="#F2A900" stroke-width="5" stroke-linecap="round"/>
<path d="M176 128c12-14 38-14 50 0-8 14-42 14-50 0z" fill="#9BCB5B"/>''',
"salon": '''<path d="M92 290V128a86 86 0 0 1 172 0v162z" fill="#8A2A6B"/><path d="M106 276V130a72 72 0 0 1 144 0v146z" fill="#fff"/><path d="M120 276L236 92c9 11 14 24 14 38v10l-86 136z" fill="#F6C9DD" opacity=".6"/>
<rect x="60" y="284" width="290" height="14" rx="5" fill="#5F1848"/>
<g transform="rotate(-28 296 150)" ><path d="M288 60l14 118-10 6z" fill="#B9C0D2"/><path d="M308 60l-16 118 11 6z" fill="#DDE2EC"/><circle cx="282" cy="206" r="20" fill="none" stroke="#FF7A1A" stroke-width="11"/><circle cx="318" cy="206" r="20" fill="none" stroke="#FF7A1A" stroke-width="11"/><circle cx="298" cy="172" r="5" fill="#5F1848"/></g>
<g><rect x="276" y="236" width="26" height="48" rx="6" fill="#FFCB2E"/><rect x="282" y="222" width="14" height="16" rx="3" fill="#3A3F55"/><rect x="310" y="248" width="28" height="36" rx="6" fill="#fff"/><rect x="314" y="240" width="20" height="10" rx="3" fill="#8A2A6B"/></g>
<path d="M150 262c-6-64 2-108 30-108s34 44 28 108z" fill="#3B1230"/><ellipse cx="179" cy="196" rx="20" ry="25" fill="#D99A6C"/><path d="M158 190c4-20 14-26 24-26s16 8 18 24c-12 0-20-6-24-12-2 8-10 13-18 14z" fill="#3B1230"/><path d="M146 276c2-24 14-36 33-36s31 12 33 36z" fill="#FF7A1A"/>''',
"events": '''<path d="M40 282h320l-30 18H70z" fill="#AEBBEF"/><rect x="70" y="74" width="260" height="210" fill="#fff"/><rect x="70" y="74" width="70" height="210" fill="#C9D3FA"/>
<rect x="56" y="46" width="288" height="48" rx="4" fill="#2A3FB0"/><rect x="164" y="62" width="110" height="16" rx="3" fill="#FFCB2E"/>
<g fill="#FFCB2E" opacity=".45"><path d="M168 94l-22 92h52z"/><path d="M232 94l-24 92h50z"/><path d="M296 94l-22 92h50z"/></g><g fill="#141B5E"><rect x="160" y="92" width="16" height="10" rx="2"/><rect x="224" y="92" width="16" height="10" rx="2"/><rect x="288" y="92" width="16" height="10" rx="2"/></g>
<rect x="160" y="126" width="150" height="74" rx="4" fill="#2A3FB0"/><path d="M172 186l30-34 22 22 24-30 48 42z" fill="#FF7A1A"/>
<path d="M176 230h140l-10 54H186z" fill="#FF7A1A"/><rect x="168" y="220" width="156" height="14" rx="4" fill="#141B5E"/>
<g><circle cx="106" cy="172" r="15" fill="#C98455"/><path d="M80 284v-66c0-16 10-26 26-26s26 10 26 26v66z" fill="#141B5E"/><path d="M100 192l6 14 6-14z" fill="#fff"/></g>
<g><rect x="338" y="248" width="28" height="36" rx="4" fill="#141B5E"/><path d="M352 250c-22-10-22-36-16-48 12 8 18 24 16 48zm0 0c18-8 24-28 20-42-14 6-22 22-20 42z" fill="#2F8F46"/></g>''',
}
def art(k): return f'<svg class="art" viewBox="0 0 400 310" aria-hidden="true">{ART[k]}</svg>'

NM = '<span data-nm>Your Business Name</span>'

def site(t):
    """The sample website inside the shop: a name, one line, one button, one picture."""
    return f"""<div class="v v-{t['key']} site" style="--c:{t['c']};--bg:{t['bg']}"><div class="site-nav">{NM}</div>
<div class="site-main"><div><p class="site-h">{e(t['head'])}</p><u>{e(t['btn'])}</u></div>{art(t['key'])}</div></div>"""

def phone_google(t):
    return f"""<div class="v v-{t['key']} g">
<div class="g-search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/></svg>{e(t['search'])}</div>
<div class="g-map"><svg viewBox="0 0 280 130" preserveAspectRatio="xMidYMid slice"><rect width="280" height="130" fill="#E3EFE4"/><path d="M-10 90L290 40M60-10l40 150M190-10l20 150M-10 20l300 100" stroke="#fff" stroke-width="11"/><path d="M60-10l40 150" stroke="#FFE08A" stroke-width="9"/><rect x="118" y="6" width="54" height="26" rx="4" fill="#CFE3D0"/><path d="M140 40a19 19 0 0 1 19 19c0 14-19 32-19 32s-19-18-19-32a19 19 0 0 1 19-19z" fill="#E5392B"/><circle cx="140" cy="59" r="7" fill="#fff"/><circle cx="52" cy="58" r="7" fill="#9AA3BC"/><circle cx="232" cy="82" r="7" fill="#9AA3BC"/></svg></div>
<div class="g-r me"><b>{NM}</b><span><em>4.9 ★★★★★</em> (128)</span><span>{e(t['noun'])}, 400 m away</span><span class="open">Open now</span><div class="g-b"><i>Call</i><i>Directions</i><i>Website</i></div></div>
<div class="g-r dim"><b></b><span></span></div><div class="g-r dim"><b></b><span></span></div><div class="g-r dim"><b></b><span></span></div></div>"""

def phone_site(t):
    items = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in t["items"])
    return f"""<div class="v v-{t['key']} ps" style="--c:{t['c']};--bg:{t['bg']}"><div class="ps-nav">{NM}</div><div class="ps-hero">{art(t['key'])}<p class="site-h">{e(t['head'])}</p></div><ul>{items}</ul><div class="ps-b"><u>{e(t['btn'])}</u><u class="wa-u">WhatsApp</u></div></div>"""

def phone_chat(t):
    out = ""
    for m in t["chat"]:
        opts = f'<div class="opts">{"".join(f"<i>{e(o)}</i>" for o in m[2])}</div>' if len(m) > 2 else ""
        out += f'<div class="b {m[0]}">{e(m[1])}</div>{opts}'
    return f'<div class="v v-{t["key"]} wc"><div class="wc-h"><i></i><div><b>{NM}</b><span>Replies automatically</span></div></div><div class="wc-b"><span class="wc-d">Tonight, 11:42 pm</span>{out}</div><div class="wc-f"><span>Message</span><i></i></div></div>'

def phone_inbox(t):
    rows = "".join(f'<li><b>{e(a)}</b><span class="from f-{b.lower()}">{e(b)}</span></li>' for a, b in t["got"])
    return f"""<div class="v v-{t['key']} ib"><p class="ib-t">Good morning</p><p class="ib-n">While you were closed</p><div class="ib-big"><b>{len(t['got'])}</b><span>new enquiries</span></div><ul>{rows}</ul><div class="ib-src"><span>Where they came from this month</span><div><i style="flex:62" class="f-google"></i><i style="flex:54" class="f-whatsapp"></i><i style="flex:32" class="f-website"></i></div><small><em class="f-google"></em>Google <em class="f-whatsapp"></em>WhatsApp <em class="f-website"></em>Website</small></div></div>"""

def every(fn):
    """The general sample shows by default. The per-trade ones sit in a <template>, so they are not page content until a visitor picks a trade."""
    return fn(TYPES[0]) + "<template data-trades>" + "".join(fn(t) for t in TYPES[1:]) + "</template>"

def mini(state="open", floor=False, cls=""):
    """A small shop. The shutter position carries the meaning: down, half up, or open."""
    up = '<div class="mini-up"><i>App</i><i>WhatsApp bot</i><i>Reports</i></div>' if floor else ""
    return f"""<div class="mini {state} {cls}" aria-hidden="true">{up}<div class="mini-board">{NM}</div><div class="mini-awn"></div>
<div class="mini-open"><div class="mini-in"><s></s><s></s><s></s><s></s><s></s><s></s><em></em></div><div class="mini-sh"></div></div><div class="mini-step"></div></div>"""


# ---- pictures for "What do you need help with?"
NEED_ICON = {
"found": '<path d="M14 40h60l-5-20H19z" fill="#FF7A1A"/><path d="M19 40h50v34H19z" fill="#fff"/><path d="M26 50h15v24H26z" fill="#2138C9"/><path d="M47 50h16v12H47z" fill="#FFCB2E"/><circle cx="76" cy="54" r="21" fill="#E3EDFF" stroke="#10124A" stroke-width="7"/><path d="M91 70l16 17" stroke="#10124A" stroke-width="10" stroke-linecap="round"/><path d="M76 43c-6 0-10 4-10 10 0 7 10 15 10 15s10-8 10-15c0-6-4-10-10-10z" fill="#E5392B"/>',
"reply": '<path d="M12 22h62a8 8 0 0 1 8 8v28a8 8 0 0 1-8 8H36L20 80V66h-8a8 8 0 0 1-8-8V30a8 8 0 0 1 8-8z" fill="#fff"/><path d="M18 38h48M18 50h32" stroke="#B9BED6" stroke-width="6" stroke-linecap="round"/><path d="M58 52h42a8 8 0 0 1 8 8v20a8 8 0 0 1-8 8h-4v11L83 88H58a8 8 0 0 1-8-8V60a8 8 0 0 1 8-8z" fill="#0F7A4C"/><path d="M68 70l8 8 16-15" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><circle cx="82" cy="22" r="16" fill="#E5392B"/><path d="M78 17l5-3v17" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
"repeat": '<rect x="22" y="26" width="50" height="62" rx="5" fill="#B9BED6"/><rect x="30" y="18" width="50" height="62" rx="5" fill="#fff"/><path d="M40 34h30M40 46h30M40 58h18" stroke="#2138C9" stroke-width="6" stroke-linecap="round"/><path d="M62 78a22 22 0 0 1 38-14M106 72a22 22 0 0 1-38 16" fill="none" stroke="#10124A" stroke-width="8" stroke-linecap="round"/><path d="M103 50v16H87zM65 102V86h16z" fill="#10124A"/>',
"build": '<rect x="32" y="8" width="52" height="92" rx="10" fill="#10124A"/><rect x="38" y="16" width="40" height="74" rx="4" fill="#fff"/><rect x="43" y="22" width="13" height="13" rx="3" fill="#FF7A1A"/><rect x="60" y="22" width="13" height="13" rx="3" fill="#2138C9"/><rect x="43" y="40" width="13" height="13" rx="3" fill="#FFCB2E"/><rect x="60" y="40" width="13" height="13" rx="3" fill="#0F7A4C"/><rect x="43" y="62" width="30" height="10" rx="3" fill="#B9BED6"/><path d="M93 26l4 10 10 4-10 4-4 10-4-10-10-4 10-4z" fill="#FFCB2E"/>',
}
def need_icon(k): return f'<svg viewBox="{dict(found=12, reply=10, repeat=20, build=30)[k]} 2 104 102" aria-hidden="true">{NEED_ICON[k]}</svg>'

def need_reply():
    rows = [("Priya", "How much does it cost?", "11:42 pm"), ("Imran", "Are you open Sunday?", "11:58 pm"), ("Neha", "Can I come on Friday?", "12:16 am"), ("Rakesh", "Can I pay online?", "7:05 am")]
    return ('<div class="nv"><p class="nv-h">' + NM + '</p><ul>' + "".join(f'<li><b>{n}</b><span>{m}</span><small>{t}</small><em class="ok">Replied</em></li>' for n, m, t in rows) + '</ul></div>')
def need_repeat():
    rows = [("Copy new orders into the sheet", 1), ("Send payment reminders", 1), ("Make the daily sales report", 1), ("Refund of ₹1,200 to a customer", 0)]
    return ('<div class="nv"><p class="nv-h">Today\'s work</p><ul class="one">' + "".join(f'<li><b>{m}</b>{"<em class=ok>Done</em>" if d else "<em class=you>You approve</em>"}</li>' for m, d in rows) + '</ul></div>')
def need_build():
    tiles = [("Book", "#FF7A1A"), ("My bookings", "#FFCB2E"), ("Pay bill", "#BDEBCB"), ("Offers", "#E3EDFF")]
    return ('<div class="nv app"><p class="nv-h">' + NM + '</p><div class="app-g">' + "".join(f'<span style="background:{c}">{t}</span>' for t, c in tiles) + '</div><p class="app-n"><b>Your booking is confirmed</b>Tomorrow, 4 pm</p></div>')


# ---- the five steps of a project: a shop gets talked about, drawn, built, opened and extended
def _scallops(x, y, n, w=17):
    return "".join(f'<path d="M{x + i * w} {y}h{w}v9a{w / 2} {w / 2} 0 0 1-{w} 0z" fill="{"#D9540B" if i % 2 else "#fff"}"/>' for i in range(n))
def _shop(y=0, h=118):
    return (f'<path d="M38 {54 + y}h84v{h - 54 - y}H38z" fill="#FFE7A8"/><path d="M34 {50 + y}h7v{h - 50 - y}h-7zM119 {50 + y}h7v{h - 50 - y}h-7z" fill="#141B6B"/>'
            f'<path d="M50 {h - 34}h26v34H50z" fill="#2138C9"/><path d="M86 {h - 34}h26v18H86z" fill="#fff"/><path d="M84 {h - 14}h30v5H84z" fill="#A8621E"/>'
            f'<rect x="33" y="{28 + y}" width="94" height="22" rx="4" fill="#2138C9" stroke="#FFCB2E" stroke-width="4"/><path d="M52 {39 + y}h56" stroke="#FFCB2E" stroke-width="6" stroke-linecap="round"/>' + _scallops(29, 51 + y, 6))
STEP_ART = {
"Talk": '<path d="M26 22h64a9 9 0 0 1 9 9v30a9 9 0 0 1-9 9H50L34 86V70h-8a9 9 0 0 1-9-9V31a9 9 0 0 1 9-9z" fill="#2138C9"/><path d="M36 46h.1M58 46h.1M80 46h.1" stroke="#fff" stroke-width="11" stroke-linecap="round"/><path d="M82 58h50a9 9 0 0 1 9 9v26a9 9 0 0 1-9 9h-6v14l-16-14H82a9 9 0 0 1-9-9V67a9 9 0 0 1 9-9z" fill="#FFCB2E" stroke="#E9EFFF" stroke-width="5"/><path d="M92 81l9 9 20-19" fill="none" stroke="#10124A" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
"Plan": '<rect x="24" y="16" width="104" height="96" rx="8" fill="#2138C9"/><path d="M44 58h64M50 58v36h52V58M44 58l7-18h50l7 18M60 94V74h16v20M84 72h10v10H84z" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="7 6"/><path d="M142 44l12 12-40 42-16 5 4-17z" fill="#FFCB2E"/><path d="M142 44l12 12-8 8-12-12z" fill="#FF7A1A"/><path d="M98 103l2-8 6 6z" fill="#10124A"/>',
"Build": '<path d="M34 50h7v68h-7zM119 50h7v68h-7z" fill="#141B6B"/><path d="M41 96h22v22H41zM66 96h22v22H66zM53 72h22v21H53z" fill="#FFB56B"/><rect x="33" y="28" width="94" height="22" rx="4" fill="none" stroke="#2138C9" stroke-width="4" stroke-dasharray="8 6"/>'+_scallops(29, 51, 3)+'<path d="M94 118l10-74M116 118l10-74" stroke="#10124A" stroke-width="5" stroke-linecap="round"/><path d="M97 102h21M99 86h21M101 70h21M104 54h20" stroke="#10124A" stroke-width="4"/>',
"Launch": _shop()+'<path d="M16 26l3 8 8 3-8 3-3 8-3-8-8-3 8-3zM143 12l2.5 7 7 2.500-7 2.500-2.500 7-2.500-7-7-2.500 7-2.500z" fill="#FF7A1A"/>',
"Grow": '<path d="M44 14h72v28H44z" fill="#FF7A1A"/><path d="M52 21h16v15H52zM72 21h16v15H72zM92 21h16v15H92z" fill="#fff"/>'+_shop(16)+'<path d="M144 112V60M144 60l-10 12M144 60l10 12" fill="none" stroke="#0F7A4C" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
}
def step_art(k): return f'<svg viewBox="0 0 160 124" aria-hidden="true">{STEP_ART[k]}<path d="M6 120h148" stroke="#8D93B5" stroke-width="5" stroke-linecap="round"/></svg>'
