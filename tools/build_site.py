#!/usr/bin/env python3
"""Generates website/index.html (PL) and website/en/index.html (EN) for HELIMAC MATERIALS.

Single source: texts in this file (T = {pl, en}) + website/data/materials.json.
Run:  python3 tools/build_site.py
"""
import json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEB = ROOT / "website"
DATA = json.loads((WEB / "data" / "materials.json").read_text(encoding="utf-8"))

SITE = "https://helimac.pl"
import os
# Set HELIMAC_GITHUB_LIVE=1 once the public repo mactom75/helimac-materials exists.
GITHUB_LIVE = os.environ.get("HELIMAC_GITHUB_LIVE") == "1"
GH_ORG = "helimac-pl"  # GitHub organisation - set to the real name once created
GITHUB = f"https://github.com/{GH_ORG}/helimac-materials"
EMAIL = "kontakt@helimac.pl"
SOURCE_VLM = "https://supernova3d.com/production-platform/vlm-technology/"

e = html.escape


def T(pl, en):
    return {"pl": pl, "en": en}


# ---------------------------------------------------------------- SVG pieces
def hero_svg():
    # Conceptual vector visualisation: dense paste-like photopolymer folding over a thin membrane.
    return """<svg viewBox="0 0 640 520" role="img" aria-labelledby="hero-svg-t">
<title id="hero-svg-t">{title}</title>
<defs>
 <linearGradient id="hg-paste" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a313b"/><stop offset=".55" stop-color="#151a20"/><stop offset="1" stop-color="#0b0d10"/></linearGradient>
 <linearGradient id="hg-rim" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e8070f" stop-opacity="0"/><stop offset=".5" stop-color="#ff4d55"/><stop offset="1" stop-color="#e8070f" stop-opacity="0"/></linearGradient>
 <linearGradient id="hg-mem" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a7b7c9" stop-opacity=".55"/><stop offset="1" stop-color="#a7b7c9" stop-opacity="0"/></linearGradient>
 <radialGradient id="hg-glow" cx=".55" cy=".78" r=".5"><stop offset="0" stop-color="#e8070f" stop-opacity=".35"/><stop offset="1" stop-color="#e8070f" stop-opacity="0"/></radialGradient>
 <pattern id="hg-grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#343c47" stroke-width=".6"/></pattern>
</defs>
<rect width="640" height="520" fill="url(#hg-grid)" opacity=".55"/>
<ellipse cx="350" cy="420" rx="300" ry="90" fill="url(#hg-glow)"/>
<path d="M20 392 L620 362 L620 372 L20 404Z" fill="url(#hg-mem)"/>
<path d="M20 392 L620 362" stroke="#a7b7c9" stroke-width="1.2" opacity=".8"/>
<path d="M60 388 C110 300 170 250 240 262 C300 272 300 200 370 186 C450 170 520 230 548 300 C566 344 590 360 600 364 L60 390Z" fill="url(#hg-paste)" stroke="#343c47"/>
<path d="M120 380 C160 330 200 300 255 310 C310 320 330 262 392 252 C452 242 500 286 520 330 C530 352 548 362 560 364" fill="none" stroke="#202630" stroke-width="14" stroke-linecap="round"/>
<path d="M160 376 C200 340 236 330 280 338 C330 346 352 300 400 292 C446 284 480 314 500 344" fill="none" stroke="url(#hg-rim)" stroke-width="2.4" stroke-linecap="round"/>
<path d="M232 262 C292 254 310 214 368 196 C430 178 494 214 528 270" fill="none" stroke="url(#hg-rim)" stroke-width="1.6" opacity=".8" stroke-linecap="round"/>
<path d="M300 346 C340 330 372 324 420 330" fill="none" stroke="#a7b7c9" stroke-width="1" opacity=".35"/>
<g font-family="ui-monospace, Menlo, monospace" font-size="11" fill="#a7b7c9" opacity=".75">
 <path d="M430 150 L430 120 L560 120" fill="none" stroke="#a7b7c9" stroke-width=".8"/>
 <text x="440" y="112">η ↑   high viscosity</text>
 <path d="M90 420 L90 450 L210 450" fill="none" stroke="#a7b7c9" stroke-width=".8"/>
 <text x="100" y="468">membrane · 0.0 mm</text>
</g>
</svg>"""


def lms_loop_svg(title=""):
    """LMS principle, side section: a closed loop of transparent film (vertical rectangle on 4 rollers) turns clockwise.
    Resin is applied on the outer face at the top, carried down the right side, laid onto the part on the table at the bottom,
    cured by a laser placed INSIDE the loop (exposing downward through the film); the table moves sideways with the film;
    the film rises on the left side and returns to the top for fresh resin."""
    R, F, A, D = "#a7b7c9", "#e8070f", "#ff4d55", "#6b2a2e"
    badge = lambda x, y, n: f'<circle cx="{x}" cy="{y}" r="13" fill="{F}"/><text x="{x}" y="{y+5}" text-anchor="middle" font-family="Archivo, sans-serif" font-weight="700" font-size="14" fill="#fff">{n}</text>'
    arrow = lambda d, hx, hy, ang: (f'<path d="{d}" fill="none" stroke="{F}" stroke-width="2.4"/>'
                                    f'<path d="M0 -6 L10 0 L0 6Z" fill="{F}" transform="translate({hx} {hy}) rotate({ang})"/>')
    layers = "".join(f'<path d="M330 {y} H470" stroke="#0b0d10" stroke-width=".8" opacity=".6"/>' for y in range(318, 372, 8))
    return f"""<svg viewBox="190 0 420 430" role="img" aria-label="{title}">
<rect x="190" y="0" width="420" height="430" fill="#0b0d10"/>
<!-- rollers -->
{''.join(f'<circle cx="{cx}" cy="{cy}" r="30" fill="#15191f" stroke="{R}" stroke-width="1.2"/><circle cx="{cx}" cy="{cy}" r="4" fill="{R}"/>' for cx, cy in ((336, 96), (464, 96), (464, 264), (336, 264)))}
<!-- film loop -->
<rect x="300" y="60" width="200" height="240" rx="36" fill="none" stroke="{R}" stroke-width="2.4"/>
<!-- resin on outer face: top (from applicator) -> right side -> bottom up to the exposure line -->
<path d="M400 55 H464 A41 41 0 0 1 505 96 V264 A41 41 0 0 1 464 305 H420" fill="none" stroke="{D}" stroke-width="8" stroke-linejoin="round"/>
<path d="M400 55 H464 A41 41 0 0 1 505 96 V264 A41 41 0 0 1 464 305 H420" fill="none" stroke="{A}" stroke-width=".8" transform="translate(0 0)"/>
<!-- applicator -->
<rect x="372" y="10" width="40" height="26" rx="3" fill="none" stroke="{R}"/>
<path d="M392 36 V48" stroke="{F}" stroke-width="2.4" stroke-dasharray="4 3"/>
<!-- table + part -->
<rect x="215" y="372" width="370" height="12" fill="{R}"/>
<rect x="330" y="310" width="140" height="62" fill="#3a434f"/>{layers}
<!-- layer being cured (exposure zone) and fresh cured layer moving left with the table -->
<rect x="384" y="301" width="36" height="9" fill="{F}"/>
<rect x="330" y="304" width="54" height="6" fill="{F}" opacity=".55"/>
<!-- laser inside the loop -->
<rect x="374" y="196" width="52" height="22" rx="3" fill="#15191f" stroke="{R}"/>
<path d="M400 218 L386 297 M400 218 L400 297 M400 218 L414 297" stroke="{F}" stroke-width="1.6"/>
<!-- motion arrows -->
{arrow("M430 30 H470", 470, 30, 0)}
{arrow("M540 150 V215", 540, 215, 90)}
{arrow("M260 230 V160", 260, 160, -90)}
{arrow("M470 404 H340", 340, 404, 180)}
<path d="M400 120 m-26 0 a26 26 0 1 1 26 26" fill="none" stroke="{R}" stroke-width="1.4" opacity=".7"/>
<path d="M0 -5 L8 0 L0 5Z" fill="{R}" opacity=".8" transform="translate(400 146) rotate(180)"/>
<!-- step badges -->
{badge(354, 23, 1)}{badge(565, 182, 2)}{badge(452, 207, 3)}{badge(260, 278, 4)}
</svg>"""


import random
_r = random.Random(7)
_pts = [(_r.uniform(0,400), _r.uniform(0,88), _r.uniform(0,1)) for _ in range(140)]
TEXTURES = {
    "smooth": '<rect width="400" height="88" fill="url(#tx-smooth)"/>',
    "fiber": "".join(f'<path d="M{x} 0 L{x+60} 88" stroke="#a7b7c9" stroke-opacity=".28" stroke-width="1.2"/>' for x in range(-60, 420, 14)),
    "mineral": "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1+k*3:.1f}" fill="#a7b7c9" fill-opacity="{.15+k*.25:.2f}"/>' for x, y, k in _pts),
    "carbon": "".join(f'<rect x="{x}" y="{y}" width="12" height="12" fill="#{"2a313b" if (x//12+y//12)%2 else "1b2027"}"/>' for x in range(0, 400, 12) for y in range(0, 88, 12)),
    "hex": "".join(f'<path d="M{x} {y} l10 -6 l10 6 v12 l-10 6 l-10 -6z" fill="none" stroke="#a7b7c9" stroke-opacity=".3"/>' for y in range(6, 100, 18) for x in range((y//18)%2*10, 400, 20)),
    "wave": "".join(f'<path d="M0 {y} C50 {y-14} 100 {y+14} 150 {y} S250 {y-14} 300 {y} S400 {y+14} 450 {y}" fill="none" stroke="#a7b7c9" stroke-opacity=".3"/>' for y in range(8, 96, 10)),
    "grid": "".join(f'<path d="M{x} 0 V88" stroke="#a7b7c9" stroke-opacity=".22"/>' for x in range(0, 400, 16)) + "".join(f'<path d="M0 {y} H400" stroke="#a7b7c9" stroke-opacity=".22"/>' for y in range(0, 88, 16)),
    "foam": "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3+k*9:.1f}" fill="none" stroke="#a7b7c9" stroke-opacity=".3"/>' for x, y, k in _pts[:50]),
    "dots": "".join(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#a7b7c9" fill-opacity=".35"/>' for x in range(6, 400, 12) for y in range(6, 88, 12)),
}


def texture_svg(kind):
    return ('<svg viewBox="0 0 400 88" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            '<defs><linearGradient id="tx-smooth" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a313b"/><stop offset="1" stop-color="#15191f"/></linearGradient></defs>'
            '<rect width="400" height="88" fill="#15191f"/>' + TEXTURES[kind] +
            '<path d="M0 86 H400" stroke="#e8070f" stroke-width="2" stroke-opacity=".7"/></svg>')


# ---------------------------------------------------------------- content
NAV = [("przelom", "breakthrough", T("Przełom", "Breakthrough")),
       ("technologia", "technology", T("Technologia", "Technology")),
       ("materialy", "materials", T("Materiały", "Materials")),
       ("zastosowania", "applications", T("Zastosowania", "Applications")),
       ("badania", "research", T("R&D", "R&D")),
       ("roadmapa", "roadmap", T("Roadmapa", "Roadmap")),
       ("faq", "faq", T("FAQ", "FAQ")),
       ("dokumentacja", "docs", T("Dokumentacja", "Docs")),
       ("kontakt", "contact", T("Kontakt", "Contact"))]


def anchor(key, lang):
    for pl, en, _ in NAV:
        if key in (pl, en):
            return pl if lang == "pl" else en
    raise KeyError(key)


# Tab "HELIMAC projekt" (vehicle) – shown since 1 Dec 2026 (owner).
SHOW_PROJECT = True
PROJECT_URL = {"pl": "/projekt/", "en": "/en/project/"}
IMG = "/assets/img/heli2015/"


def home_main(lang, L):
    mat = "/materials/" if lang == "pl" else "/en/materials/"
    prj = PROJECT_URL[lang]
    enter = L(T('Wejdź', 'Enter'))
    panels = []
    if SHOW_PROJECT:
        panels.append(f"""<a class="panel panel-project" href="{prj}">
  <img class="panel-bg" src="{IMG}od-dolu-noc.webp" srcset="{IMG}od-dolu-noc-700.webp 700w, {IMG}od-dolu-noc.webp 1400w" sizes="(min-width: 860px) 50vw, 100vw" width="1400" height="1050" alt="">
  <div class="panel-txt">
   <p class="panel-tag">{L(T('Projekt open source','Open-source project'))}</p>
   <h2>HELIMAC<span>{L(T('projekt','project'))}</span></h2>
   <p>{L(T('Przewidywany otwarty projekt jednoosobowego pojazdu latającego typu śmigłowiec. Kontynuacja koncepcji HeliMac z lat 2013–2015.','A planned open-source single-seat helicopter-type flying vehicle. A continuation of the HeliMac concept from 2013–2015.'))}</p>
   <span class="btn btn-ghost">{enter}</span>
  </div>
  <span class="panel-credit">{L(T('Wizualizacja koncepcji HeliMac, 2013–2015','HeliMac concept visualisation, 2013–2015'))}</span>
 </a>""")
    panels.append(f"""<a class="panel panel-materials" href="{mat}">
  <img class="panel-bg" src="/assets/img/materials/samples-panel.webp" width="1140" height="750" alt="">
  <div class="panel-txt">
   <p class="panel-tag">Advanced Photopolymers &amp; Composites</p>
   <h2>Materials<span>{L(T('druk 3D','3D printing'))}</span></h2>
   <p>{L(T('Wysokolepkie fotopolimery utwardzane światłem UV i kompozyty do druku 3D w technologii LMS.','High-viscosity UV-curable photopolymers and composites for 3D printing with LMS technology.'))}</p>
   <span class="btn btn-primary">{enter}</span>
  </div>
  <span class="panel-credit">{L(T('Wizualizacja koncepcyjna 3D','Conceptual 3D visualisation'))}</span>
 </a>""")
    return f"""<h1 class="visually-hidden">HELIMAC</h1>
<div class="split{' two' if len(panels) == 2 else ''}">{''.join(panels)}</div>"""


def project_main(lang, L):
    gal = [("ulica-noc", T("HeliMac na ulicy: koła pozwalały dojechać na miejsce startu.", "HeliMac on the street: wheels let it drive to the take-off site.")),
           ("miasto", T("Lot nad miastem – trzy osłony z podwójnymi, przeciwbieżnymi śmigłami.", "Flight over a city – three ducts with twin counter-rotating propellers.")),
           ("od-dolu-noc", T("Widok od dołu, nocą.", "View from below, at night.")),
           ("z-boku", T("Widok z boku: siedzisko jak w gokarcie.", "Side view: a go-kart style seat."))]
    gal_html = "".join(f'<figure><img src="{IMG}{f}-700.webp" srcset="{IMG}{f}-700.webp 700w, {IMG}{f}.webp 1400w" sizes="(min-width: 860px) 600px, 100vw" loading="lazy" alt="{e(L(c))}"><figcaption>{e(L(c))}</figcaption></figure>' for f, c in gal)
    return f"""<section class="hero hero-photo"><img class="hero-photo-bg" src="{IMG}od-dolu-noc.webp" srcset="{IMG}od-dolu-noc-700.webp 700w, {IMG}od-dolu-noc.webp 1400w" sizes="100vw" width="1400" height="1050" alt=""><div class="wrap">
 <p class="kicker">{L(T('Projekt open source','Open-source project'))}</p>
 <h1>{L(T('HELIMAC – jednoosobowy pojazd latający','HELIMAC – a single-seat flying vehicle'))}</h1>
 <p class="lead">{L(T('Przewidywany otwarty projekt (open source) jednoosobowego pojazdu latającego typu śmigłowiec. To kontynuacja koncepcji HeliMac, nad którą Tomasz Maciąg pracował w latach 2013–2015 – tym razem jako jednoosobowy pojazd typu śmigłowiec.','A planned open-source project of a single-seat helicopter-type flying vehicle. It continues the HeliMac concept Tomasz Maciąg worked on in 2013–2015 – this time as a single-seat helicopter-type vehicle.'))}</p>
 <p class="badge">{L(T('Projekt w przygotowaniu','Project in preparation'))}</p>
 <p class="note" style="margin-top:1.5rem">{L(T('Dokumentację techniczną udostępnimy publicznie, gdy będzie gotowa do publikacji.','Technical documentation will be published once it is ready.'))}</p>
</div></section>
<section class="light" aria-labelledby="hist-h"><div class="wrap">
 <p class="kicker"><b>2013–2015</b>{L(T('Historia','History'))}</p>
 <h2 id="hist-h">{L(T('Od HeliMac do HELIMAC','From HeliMac to HELIMAC'))}</h2>
 <p class="lead">{L(T('Nazwa łączy słowa <b>heli</b>kopter i <b>Mac</b>iąg. W latach 2013–2015 Tomasz Maciąg rozwijał HeliMac – koncepcję jednoosobowego elektrycznego pojazdu pionowego startu. Zbudował zespół, prowadził próby układów napędowych i współpracował m.in. z Wojskowymi Zakładami Lotniczymi Nr 2 w Bydgoszczy oraz Instytutem KOMEL. Projekt, finansowany głównie z prywatnych środków, nie doczekał się wtedy inwestora.','The name combines <b>heli</b>copter and <b>Mac</b>iąg. In 2013–2015 Tomasz Maciąg developed HeliMac – a concept for a single-person electric vertical take-off vehicle. He built a team, ran powertrain tests and worked with, among others, Military Aviation Works No. 2 in Bydgoszcz and the KOMEL Institute. Funded mostly from private savings, the project did not find an investor at the time.'))}</p>
 <ul class="applist">
  <li><b>2014</b> · {L(T('Polskie Radio PiK','Polish Radio PiK'))} – <a href="https://www.radiopik.pl/77,12719,bydgoszczanin-pracuje-nad-ciekawym-wynalazkiem">„Bydgoszczanin pracuje nad ciekawym wynalazkiem”</a></li>
  <li><b>2015</b> · TVP1 „Jak to działa?”, {L(T('odc. 88 „Historie pewnych wynalazków”, emisja 23 maja 2015','ep. 88 “Historie pewnych wynalazków”, aired 23 May 2015'))}</li>
 </ul>
 <h3 style="margin-top:3rem">{L(T('Pierwotna koncepcja HeliMac (2013–2015)','Original HeliMac concept (2013–2015)'))}</h3>
 <p>{L(T('Pierwsze wizualizacje: trzy osłony z podwójnymi, przeciwbieżnymi śmigłami, siedzisko jak w gokarcie i koła do jazdy po ziemi. Nowy HELIMAC będzie jednoosobowym pojazdem typu śmigłowiec.','First visualisations: three ducts with twin counter-rotating propellers, a go-kart style seat and wheels for driving on the ground. The new HELIMAC will be a single-seat helicopter-type vehicle.'))}</p>
 <div class="gallery">{gal_html}</div>
</div></section>
<section aria-labelledby="pc-h"><div class="wrap">
 <h2 id="pc-h">{L(T('Chcesz śledzić projekt?','Want to follow the project?'))}</h2>
 <p class="lead">{L(T('Napisz do nas – damy znać, gdy udostępnimy dokumentację.','Write to us – we will let you know when documentation is published.'))}</p>
 <p class="cta-row"><a class="btn btn-primary" href="mailto:{EMAIL}?subject=HELIMAC%20{L(T('projekt','project'))}">{EMAIL}</a></p>
</div></section>"""


def page(lang, kind):
    L = lambda t: t[lang]
    A = lambda k: anchor(k, lang)
    other = "en" if lang == "pl" else "pl"
    path = {"home": {"pl": "/", "en": "/en/"}, "materials": {"pl": "/materials/", "en": "/en/materials/"}, "project": PROJECT_URL}[kind]
    url = SITE + path[lang]
    title = L(T("HELIMAC MATERIALS | Wysokolepkie żywice i kompozyty do druku LMS",
                "HELIMAC MATERIALS | High-viscosity photopolymers for LMS 3D printing"))
    desc = L(T("Rozwijamy fotopolimery funkcjonalne i kompozyty dla nowej generacji druku 3D. Poznaj technologię LMS, kierunki badań i planowane materiały.",
               "Explore membrane-based 3D printing, functional photopolymers and composite materials in development by HELIMAC MATERIALS."))
    if kind == "home":
        title = L(T("HELIMAC | Projekt pojazdu i Materials – druk 3D", "HELIMAC | Vehicle project and Materials – 3D printing"))
        desc = L(T("HELIMAC z Bydgoszczy: otwarty projekt jednoosobowego pojazdu latającego oraz HELIMAC MATERIALS – wysokolepkie fotopolimery i kompozyty do druku 3D LMS.",
                   "HELIMAC, Bydgoszcz: an open-source single-seat flying vehicle project and HELIMAC MATERIALS – high-viscosity photopolymers and composites for LMS 3D printing."))
    if kind == "project":
        title = L(T("HELIMAC – projekt | Jednoosobowy pojazd latający, open source", "HELIMAC – project | Single-seat flying vehicle, open source"))
        desc = L(T("Przewidywany otwarty projekt jednoosobowego pojazdu typu śmigłowiec – kontynuacja koncepcji HeliMac z lat 2013–2015.",
                   "A planned open-source single-seat helicopter-type vehicle – a continuation of the HeliMac concept from 2013–2015."))
    st = DATA["statuses"]

    def mat_card(m):
        return f"""<article class="card mat"><img class="mat-img" src="{m['image']}" width="640" height="480" loading="lazy" alt=""><div class="body">
<h3>{e(m['family'])}</h3><p>{e(L(m['description']))}</p>
<dl><dt>{L(T('Do walidacji','To be validated'))}</dt><dd>{e(L(m['target_properties']))}</dd>
<dt>{L(T('Potencjalny obszar','Potential area'))}</dt><dd>{e(L(m['intended_applications']))}</dd></dl>
<span class="status">{e(st[m['status']][lang])}</span></div></article>"""

    featured = "".join(mat_card(m) for m in DATA["families"] if m.get("featured") and m["publication_approved"])
    rest = "".join(mat_card(m) for m in DATA["families"] if not m.get("featured") and m["publication_approved"])

    HOME = "/" if lang == "pl" else "/en/"
    brand_sub = {"materials": '<span>MATERIALS<small>' + L(T('druk 3D', '3D printing')) + '</small></span>',
                 "project": '<span>' + L(T('PROJEKT', 'PROJECT')) + '<small>open source</small></span>'}.get(kind, "")
    MAT = HOME + "materials/"
    gnav = [(HOME, T("Start", "Home"), kind == "home")]
    if SHOW_PROJECT:
        gnav.append((PROJECT_URL[lang], T("HELIMAC – projekt", "HELIMAC – project"), kind == "project"))
    gnav.append((MAT, T("Materials – druk 3D", "Materials – 3D printing"), kind == "materials"))
    gnav.append((MAT + "#" + A("kontakt"), T("Kontakt", "Contact"), False))
    CUR = ' aria-current="page"'
    nav_items = "".join(f'<li><a href="{h}"{CUR if cur else ""}>{e(L(lbl))}</a></li>' for h, lbl, cur in gnav)
    subnav = "".join(f'<li><a href="#{(pl if lang=="pl" else en)}">{e(L(lbl))}</a></li>' for pl, en, lbl in NAV if pl != "dokumentacja")
    lang_switch = (f'<span aria-current="true" lang="{lang}">{lang.upper()}</span>'
                   f'<a href="{path[other]}" hreflang="{other}" lang="{other}">{other.upper()}</a>')

    steps = [
        (T("Nałożenie żywicy", "Resin coating"), T("Folia tworzy zamkniętą pętlę na rolkach. Na górze pętli żywica jest nakładana cienką warstwą na zewnętrzną stronę folii.", "The film forms a closed loop on rollers. At the top of the loop, resin is applied as a thin layer to the outer face of the film.")),
        (T("Transport w dół", "Transport down"), T("Pętla obraca się i przenosi warstwę żywicy po boku w dół, na spód pętli.", "The loop turns and carries the resin layer down the side to the bottom of the loop.")),
        (T("Naświetlanie przez folię", "Exposure through the film"), T("Na dole żywica styka się z wydrukiem na stole. Laser umieszczony wewnątrz pętli naświetla warstwę od góry, przez folię. Stół przesuwa się w poziomie z tą samą prędkością co folia.", "At the bottom, the resin meets the part on the table. A laser inside the loop cures the layer from above, through the film. The table moves sideways at the same speed as the film.")),
        (T("Powrót folii", "Film return"), T("Folia odchodzi w górę, a utwardzona warstwa zostaje na wydruku. Pętla wraca na górę po kolejną warstwę żywicy – proces działa w kółko.", "The film rises away and the cured layer stays on the part. The loop returns to the top for the next resin layer – the process runs continuously.")),
    ]
    steps_html = "".join(f'<li><h3>{e(L(h))}</h3><p>{e(L(p))}</p></li>' for h, p in steps)
    lms_svg = lms_loop_svg(e(L(T("Schemat LMS: pętla folii, nakładanie żywicy, laser wewnątrz pętli, stół z wydrukiem", "LMS diagram: film loop, resin coating, laser inside the loop, table with the part"))))

    tech_rows = [
        ("SLA", T("Punktowy laser selektywnie naświetla żywicę w kadzi.", "A point laser selectively cures resin in a vat."), T("żywica rozlewa się samodzielnie", "resin must level by itself")),
        ("MSLA / LCD", T("Cała warstwa naświetlana przez maskę LCD.", "The whole layer is exposed through an LCD mask."), T("żywica rozlewa się samodzielnie", "resin must level by itself")),
        ("DLP", T("Warstwa naświetlana obrazem z projektora.", "The layer is exposed by a projected image."), T("żywica rozlewa się samodzielnie", "resin must level by itself")),
        ("LMS", T("Obracająca się pętla folii układa warstwę żywicy na wydruku; laser wewnątrz pętli naświetla ją przez folię.", "A rotating film loop lays a resin layer onto the part; a laser inside the loop cures it through the film."), T("warstwa nakładana pętlą folii", "layer applied by the film loop")),
        ("FDM / FFF", T("Stopiony termoplast wyciskany przez dyszę.", "Molten thermoplastic extruded through a nozzle."), T("inna klasa materiałów (termoplasty)", "a different material class (thermoplastics)")),
    ]
    ind = [
        (T("LMS – obracająca się pętla folii", "LMS – rotating film loop"),
         T("Żywica jest nakładana na górze pętli folii, pętla układa ją na wydruku, a laser wewnątrz pętli utwardza warstwę przez folię. Stół jedzie w poziomie razem z folią.", "Resin is applied at the top of a film loop, the loop lays it onto the part and a laser inside the loop cures it through the film. The table travels sideways with the film."),
         T("Warstwę nakłada mechanizm, więc żywica nie musi sama spływać. Producent jednej z platform deklaruje materiały do 300 Pa·s.", "A mechanism places the layer, so the resin never has to flow by itself. One platform maker declares materials up to 300 Pa·s.")),
        (T("Laminowanie na folii transferowej (VLM)", "Transfer-film lamination (VLM)"),
         T("Wałek pobiera żywicę ze zbiornika i laminuje cienką warstwę na spodzie przezroczystej folii. Folia przenosi ją do pola roboczego, gdzie światło UV przez ekran LCD utwardza warstwę; platforma odsuwa się i odrywa ją od folii, a niewykorzystana żywica wraca do zbiornika.", "A roller picks resin up from a reservoir and laminates a thin layer onto the underside of a transparent film. The film carries it to the build area, where UV light through an LCD screen cures the layer; the platform retracts, peeling it from the film, and unused resin returns to the reservoir."),
         T("Producent deklaruje żywice do ok. 50 razy bardziej lepkie niż standardowe.", "The maker declares resins up to about 50 times more viscous than standard ones.")),
        (T("Litografia na gorąco (Hot Lithography)", "Hot Lithography"),
         T("Żywica jest podgrzewana, a każdą warstwę rozprowadza ostrze (rakla) zamiast swobodnego spływu.", "The resin is heated and each layer is spread by a blade instead of flowing freely."),
         T("Temperatura obniża lepkość do zakresu, który proces potrafi przetworzyć – w temperaturze pokojowej materiał może być bardzo gęsty.", "Heat lowers viscosity into the range the process can handle – at room temperature the material can be very thick.")),
        (T("Stereolitografia zawiesin ceramicznych (np. LCM)", "Ceramic slurry stereolithography (e.g. LCM)"),
         T("Zawiesina proszku ceramicznego w fotopolimerze jest rozprowadzana zgarniaczem, a obraz warstwy naświetlany przez przezroczyste dno. Wydruk jest potem odtłuszczany termicznie i spiekany.", "A slurry of ceramic powder in photopolymer is spread by a wiper and each layer is exposed through a transparent floor. The part is then debound and sintered."),
         T("Zawiesiny zawierają zwykle 45–60% obj. proszku i są bardzo gęste; wymagają specjalistycznych urządzeń.", "Slurries typically contain 45–60 vol% powder and are very thick; they need specialised machines.")),
    ]
    ind_cards = "".join(f'<article class="card ind"><h4>{e(L(h))}</h4><p>{e(L(a))}</p><p class="ind-v"><strong>{L(T("Lepkość","Viscosity"))}:</strong> {e(L(b))}</p></article>' for h, a, b in ind)
    industrial_html = f"""<div class="industrial">
  <h3>{L(T('Przemysłowe technologie dla żywic wysokolepkich','Industrial technologies for high-viscosity resins'))}</h3>
  <p class="lead">{L(T('LMS nie jest jedyną taką metodą. W zwykłych domowych drukarkach żywicznych (MSLA/LCD) żywica musi sama spłynąć w kadzi pod platformę, więc musi być rzadka. Profesjonalne, przemysłowe systemy rozwiązują to inaczej: nakładają warstwę mechanicznie – folią, wałkiem lub ostrzem – albo podgrzewają materiał. Dzięki temu mogą pracować z gęstymi żywicami, kompozytami i pastami.','LMS is not the only such method. In ordinary desktop resin printers (MSLA/LCD) the resin has to flow under the platform in a vat by itself, so it must be thin. Professional industrial systems solve this differently: they apply each layer mechanically – with a film, roller or blade – or heat the material. This lets them process thick resins, composites and pastes.'))}</p>
  <div class="grid ind-grid">{ind_cards}</div>
  <p class="note">{L(T('Opisy na podstawie publicznych informacji producentów i literatury naukowej; wartości lepkości to deklaracje producentów, nie parametry HELIMAC MATERIALS. Celem HELIMAC MATERIALS jest opracowanie materiałów dla tej klasy procesów.','Descriptions based on public manufacturer information and scientific literature; viscosity values are manufacturer declarations, not HELIMAC MATERIALS specifications. HELIMAC MATERIALS aims to develop materials for this class of processes.'))}</p>
 </div>"""
    HL = ' class="hl"'
    rows = "".join(f'<tr{HL if n=="LMS" else ""}><th scope="row">{n}</th><td>{e(L(a))}</td><td>{e(L(b))}</td></tr>' for n, a, b in tech_rows)

    apps = [T("prototypy inżynierskie i elementy testowe", "engineering prototypes and test parts"),
            T("uchwyty, oprzyrządowanie, elementy montażowe i obudowy", "fixtures, tooling, assembly aids and housings"),
            T("części o podwyższonej sztywności, odporności na obciążenia i zużycie", "parts with increased stiffness, load and wear resistance"),
            T("elementy wymagające specjalnych właściwości termicznych, elektrycznych lub powierzchniowych", "parts requiring specific thermal, electrical or surface properties"),
            T("eksperymentalne kompozyty ceramiczne i mineralne", "experimental ceramic and mineral composites")]
    apps_html = "".join(f"<li>{e(L(a))}</li>" for a in apps)

    proc = [T("Hipoteza", "Hypothesis"), T("Projekt eksperymentu", "Experiment design"), T("Próbki", "Samples"),
            T("Druk i post-processing", "Printing and post-processing"), T("Pomiary", "Measurements"),
            T("Analiza", "Analysis"), T("Poprawa formulacji", "Formulation update")]
    proc_html = "".join(f"<li>{e(L(p))}</li>" for p in proc)

    road = [T("Badania rynku i literatury, wybór kierunków chemicznych.", "Market and literature review, selection of chemical directions."),
            T("Przygotowanie bazy surowców, metod badawczych i próbek.", "Preparing raw materials, test methods and samples."),
            T("Walidacja procesu na dostępnej platformie drukarskiej i iteracja formulacji.", "Process validation on an available printing platform and formulation iteration."),
            T("Badania mechaniczne, reologiczne, termiczne i powtarzalności; wybór pierwszych kandydatów.", "Mechanical, rheological, thermal and repeatability testing; selection of first candidates."),
            T("Program testów z partnerami i wczesnymi użytkownikami.", "Test programme with partners and early users."),
            T("Dokumentacja, bezpieczeństwo chemiczne, konfekcjonowanie i ewentualne wprowadzenie do sprzedaży.", "Documentation, chemical safety, packaging and possible market introduction.")]
    NOW = ' class="now"'
    road_html = "".join(
        f'<li{NOW if i==0 else ""}><span class="stage">{L(T("Etap","Stage"))} {i+1}{(" – " + L(T("teraz","now"))) if i==0 else ""}</span>{e(L(r))}</li>'
        for i, r in enumerate(road))

    docs = [("docs/overview.md", T("Przegląd projektu", "Project overview"), T("Cel, zakres i status", "Goals, scope and status")),
            ("docs/technology-lms.md", T("Technologia LMS", "LMS technology"), T("Zasada działania, porównanie metod", "Principle, comparison of methods")),
            ("docs/research-methodology.md", T("Metodologia badań", "Research methodology"), T("Jak mierzymy i raportujemy", "How we measure and report")),
            ("docs/materials-roadmap.md", T("Roadmapa materiałów", "Materials roadmap"), T("Rodziny i statusy", "Families and statuses")),
            ("docs/safety-and-limitations.md", T("Bezpieczeństwo i ograniczenia", "Safety and limitations"), T("Czego jeszcze nie wiemy", "What is not yet known")),
            ("docs/sources.md", T("Źródła", "Sources"), T("Literatura i odniesienia", "Literature and references"))]
    if GITHUB_LIVE:
        docs_html = "".join(f'<li><a href="{GITHUB}/blob/main/{p}">{e(L(a))}<small>{e(L(b))}</small></a></li>' for p, a, b in docs)
    else:
        docs_html = "".join(f'<li><span class="soon">{e(L(a))}<small>{e(L(b))}</small></span></li>' for p, a, b in docs)
    gh_btn = f'<p style="margin-top:1.5rem"><a class="btn" href="{GITHUB}">{L(T("Repozytorium na GitHubie","Repository on GitHub"))}</a></p>' if GITHUB_LIVE else f'<p class="note" style="margin-top:1.5rem">{L(T("Repozytorium dokumentacji zostanie udostępnione wkrótce.","The documentation repository will be published soon."))}</p>'
    gh_cta = f'<a class="btn" href="{GITHUB}">{L(T("Zobacz dokumentację GitHub","See GitHub documentation"))}</a>' if GITHUB_LIVE else f'<a class="btn" href="#faq">{L(T("Najczęstsze pytania","FAQ"))}</a>'
    gh_foot = f'<a href="{GITHUB}">GitHub</a> · ' if GITHUB_LIVE else ""
    same_as = [GITHUB] if GITHUB_LIVE else []

    jsonld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": SITE + "/#org", "name": "HELIMAC", "url": SITE + "/",
         "logo": SITE + "/assets/img/logo-dark-600.webp", "email": EMAIL,
         "address": {"@type": "PostalAddress", "addressLocality": "Bydgoszcz", "addressCountry": "PL"},
         "sameAs": same_as},
        {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "HELIMAC MATERIALS",
         "inLanguage": ["pl", "en"], "publisher": {"@id": SITE + "/#org"}}]}, ensure_ascii=False)

    # ---------------- Materials page (content: owner package 1 Dec 2026, verified figures) ----------------
    cats = DATA["categories"]
    def mat_card2(m):
        return f"""<article class="card mat" data-cat="{m['category']}"><img class="mat-img" src="{m['image']}" width="640" height="480" loading="lazy" alt="">
<div class="body"><p class="mat-cat">{e(cats[m['category']][lang])}</p><h3>{e(m['family'])}</h3><p>{e(L(m['description']))}</p>
<dl><dt>{L(T('Potencjalne zastosowania','Potential applications'))}</dt><dd>{e(L(m['intended_applications']))}</dd>
<dt>{L(T('Badane parametry','Parameters under study'))}</dt><dd>{e(L(m['target_properties']))}</dd>
<dt>{L(T('Specyfikacja','Specification'))}</dt><dd>{L(T('Po walidacji','After validation'))}</dd></dl>
<div class="mat-foot"><span class="status">{e(st[m['status']][lang])}</span><a class="mat-cta" href="#{A('kontakt')}">{L(T('Zgłoś zainteresowanie','Register interest'))}</a></div></div></article>"""
    cards_all = "".join(mat_card2(m) for m in DATA["families"] if m["publication_approved"])
    counts = {}
    for m in DATA["families"]:
        counts[m["category"]] = counts.get(m["category"], 0) + 1
    chips = f'<button type="button" class="chip" aria-pressed="true" data-filter="all">{L(T("Wszystkie","All"))} <span>{len(DATA["families"])}</span></button>' + "".join(
        f'<button type="button" class="chip" aria-pressed="false" data-filter="{k}">{e(v[lang])} <span>{counts.get(k, 0)}</span></button>' for k, v in cats.items())
    progs = "".join(f'<li><strong>{e(p["name"])}</strong> – {e(p[lang])}</li>' for p in DATA["research_programmes"])

    decl = [("≤ 300 000 cP", T("deklarowana maksymalna lepkość materiału", "declared maximum material viscosity")),
            ("50 µm", T("deklarowane ustawienie wysokości warstwy", "declared layer height setting")),
            (L(T("od 999 USD", "from $999")), T("zapowiedziana cena przedsprzedażowa wersji monochromatycznej (MSRP 1 999 USD)", "announced pre-order price of the monochrome version (MSRP $1,999)"))]
    decl_html = "".join(f'<div class="decl-item"><span class="decl-val">{v}</span><span class="decl-lbl">{e(L(t))}</span></div>' for v, t in decl)

    ICON = {
        "home": '<path d="M4 12 L16 3 L28 12 V28 H4Z M12 28 V18 H20 V28"/>',
        "maker": '<path d="M6 26 L18 14 M16 6 a6 6 0 1 0 10 10 l-4 -4 l2 -2 l-4 -4 l-2 2Z"/>',
        "sme": '<path d="M3 28 V14 L11 18 V14 L19 18 V8 H27 V28Z M8 23 H11 M15 23 H18 M22 23 H25"/>',
        "lab": '<path d="M12 4 H20 M13 4 V13 L5 26 a2 2 0 0 0 2 3 H25 a2 2 0 0 0 2 -3 L19 13 V4 M9 20 H23"/>',
    }
    groups = [("home", T("Domowa pracownia", "Home studio"), T("Spersonalizowane, niekrytyczne części zamienne, osłony, uchwyty, organizery, modele i akcesoria.", "Custom non-safety-critical replacement parts, covers, holders, organisers, models and accessories.")),
              ("maker", T("Warsztat majsterkowicza", "Maker workshop"), T("Przyrządy montażowe, adaptery, jigi, prototypy obudów, elementy odporne na zużycie – po walidacji.", "Assembly fixtures, adapters, jigs, housing prototypes, wear-resistant parts – after validation.")),
              ("sme", T("Mała i średnia firma", "Small and medium business"), T("Krótkie serie, dostosowane oprzyrządowanie, osłony i komponenty, szybkie iteracje, produkcja na żądanie.", "Short runs, custom tooling, covers and components, fast iterations, on-demand production.")),
              ("lab", T("Laboratorium, edukacja, startup", "Lab, education, start-up"), T("Badania kompozytów, projektowanie materiałów, weryfikacja koncepcji, demonstratory.", "Composite research, material design, proof of concept, demonstrators."))]
    groups_html = "".join(f'<article class="card ug"><svg viewBox="0 0 32 32" aria-hidden="true" focusable="false">{ICON[k]}</svg><h3>{e(L(h))}</h3><p>{e(L(p))}</p></article>' for k, h, p in groups)

    tech4 = [("FDM / FFF", T("Wytłaczanie stopionego termoplastu", "Extruding molten thermoplastic"), T("dostępność, różne termoplasty, funkcjonalność", "availability, many thermoplastics, functionality"), T("widoczne warstwy, kierunkowość właściwości", "visible layers, directional properties")),
             ("SLA", T("Selektywne skanowanie żywicy światłem", "Selective light scanning of resin"), T("precyzja, gładkość", "precision, smooth surfaces"), T("zależność od reologii i układu podawania", "depends on rheology and resin supply")),
             ("DLP / LCD (MSLA)", T("Naświetlanie warstwy projekcją lub maską", "Exposing a layer by projection or mask"), T("detale, naświetlanie wielu elementów naraz", "detail, exposing many parts at once")
              , T("zwykle wymaga żywicy, która łatwo się rozpływa", "usually needs a resin that flows easily")),
             ("LMS", T("Aktywny transfer warstwy folią + naświetlanie", "Active layer transfer by film + exposure"), T("perspektywa szerszego zakresu lepkości i kompozytów", "prospect of a wider viscosity range and composites"), T("młody ekosystem; materiał, profil i kompatybilność wymagają walidacji", "young ecosystem; material, profile and compatibility need validation"))]
    rows4 = "".join(f'<tr{HL if n == "LMS" else ""}><th scope="row">{n}</th><td>{e(L(a))}</td><td>{e(L(b))}</td><td>{e(L(c))}</td></tr>' for n, a, b, c in tech4)

    road2 = [T("Analiza i dobór materiałów", "Formulation exploration"), T("Próbki laboratoryjne", "Laboratory screening"), T("Walidacja na urządzeniu", "Printer validation"),
             T("Powtarzalność partii i dokumentacja", "Repeatability and technical documentation"), T("Pilotaż rynkowy", "Pilot batches"), T("Sprzedaż po spełnieniu wymagań", "Commercial release subject to qualification")]
    road2_html = "".join(f'<li{NOW if i == 0 else ""}><span class="stage">{L(T("Etap","Stage"))} {i+1}{(" – " + L(T("teraz","now"))) if i == 0 else ""}</span>{e(L(r))}</li>' for i, r in enumerate(road2))

    faq = [(T("Czy LMS jest tym samym co SLA?", "Is LMS the same as SLA?"), T("LMS to proces stereolitografii (fotopolimeryzacji) z aktywnym podawaniem warstw. Nie wszystkie systemy SLA używają transportu żywicy folią.", "LMS is a form of stereolithography (photopolymerisation) with active layer delivery. Not all SLA processes use film-based resin transport.")),
           (T("Czy wysoka lepkość automatycznie oznacza większą wytrzymałość?", "Does higher viscosity mean higher strength?"), T("Nie. Wpływają na nią chemia sieci polimerowej, dyspersja napełniaczy, stopień utwardzenia, geometria i proces.", "No. Polymer network chemistry, filler dispersion, degree of cure, geometry and processing govern performance.")),
           (T("Czy żywice HELIMAC są już dostępne?", "Can I buy HELIMAC materials today?"), T("Nie. Katalog przedstawia kierunki rozwoju. Nie prowadzimy sprzedaży przed walidacją i przygotowaniem dokumentacji.", "No. The catalogue describes research directions, not available products. Nothing is sold before validation and documentation.")),
           (T("Czy zadziałają w każdej drukarce LMS?", "Will they work in every LMS printer?"), T("Nie jest to potwierdzone. Zbadamy kompatybilność sprzętową, chemiczną i materiałową, profile druku oraz ograniczenia kartridży.", "Not established. Hardware, chemical and material compatibility, print profiles and cartridge limitations must be validated.")),
           (T("Czy będzie można drukować w kolorze?", "Will colour printing be possible?"), T("Niektóre zapowiadane systemy nanoszą kolor podczas druku. Wymaga to zgodności materiału z tuszem i procesem. Nie obiecujemy koloru we wszystkich żywicach.", "Some announced systems apply colour during printing. This requires a resin compatible with the ink and process. We do not promise colour in all resins.")),
           (T("Czy wydruk wymaga mycia i doświetlania UV?", "Is post-curing required?"), T("Zwykle tak; metody i parametry zależą od materiału. Niektóre formulacje mogą wymagać dodatkowego utwardzania termicznego.", "Typically yes; methods depend on the material. Some formulations may require additional thermal post-curing.")),
           (T("Czy można otrzymać próbki?", "Can I test the materials?"), T("Planujemy pilotaż po udanych próbach. Już teraz można zgłosić zainteresowanie.", "A pilot is planned after successful validation. You can register interest now.")),
           (T("Czy to materiały bezpieczne do domu?", "Is resin printing safe at home?"), T("Nieutwardzone fotopolimery wymagają ochrony, wentylacji, prawidłowej utylizacji i przestrzegania karty charakterystyki (SDS). Wydruków nie należy traktować jako dopuszczonych do kontaktu z żywnością, medycyny, lotnictwa ani zastosowań bezpieczeństwa bez kwalifikacji.", "Uncured photopolymers require protection, ventilation, proper waste handling and compliance with the safety data sheet. Do not assume food-contact, medical, aviation or safety-critical suitability without qualification."))]
    faq_html = "".join(f'<details class="faq-item"><summary>{e(L(q))}</summary><p>{e(L(a))}</p></details>' for q, a in faq)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": L(q), "acceptedAnswer": {"@type": "Answer", "text": L(a)}} for q, a in faq]}, ensure_ascii=False)

    docs_section = f"""<!-- Docs -->
<section id="{A('dokumentacja')}" aria-labelledby="doc-h"><div class="wrap">
 <p class="kicker">GitHub</p>
 <h2 id="doc-h">{L(T('Otwarta dokumentacja badań','Open research documentation'))}</h2>
 <p class="lead">{L(T('Opis technologii, metod i statusu prac publikujemy na GitHubie. Receptury i dane wewnętrzne nie są publikowane.','We document technology, methods and project status publicly on GitHub. Formulations and internal data are not published.'))}</p>
 <ul class="doclinks">{docs_html}</ul>
 {gh_btn}
</div></section>

""" if GITHUB_LIVE else ""
    materials_html = f"""<nav class="subnav" aria-label="{L(T('Sekcje HELIMAC MATERIALS','HELIMAC MATERIALS sections'))}"><div class="wrap"><ul>{subnav}</ul></div></nav>
<script type="application/ld+json">{faq_ld}</script>
<!-- Hero -->
<section class="hero hero-grid-bg"><div class="wrap">
 <div class="hero-solo">
  <p class="kicker">HELIMAC MATERIALS – Advanced Photopolymers &amp; Composites</p>
  <h1>{L(T('Druk 3D wkracza w erę materiałów funkcjonalnych.','3D printing enters the age of functional materials.'))}</h1>
  <p class="lead">{L(T('Rozwijamy wysokolepkie fotopolimery i kompozyty z myślą o nowej generacji druku 3D. Chcemy, by materiały techniczne stały się dostępne nie tylko dla wielkiego przemysłu, lecz także dla konstruktorów, małych firm, pracowni i twórców.','We develop high-viscosity photopolymers and composites for the emerging generation of 3D printing. Our ambition is to make engineering materials accessible to workshops, makers, small businesses and research teams – not just large industrial facilities.'))}</p>
  <div class="cta-row">
   <a class="btn btn-primary" href="#{A('technologia')}">{L(T('Poznaj technologię LMS','Explore LMS'))}</a>
   <a class="btn" href="#{A('materialy')}">{L(T('Zobacz rozwijane materiały','Discover materials in development'))}</a>
   <a class="btn btn-quiet" href="#{A('kontakt')}">{L(T('Dołącz do społeczności','Join the community'))}</a>
  </div>
 </div>
 <figure class="hero-samples"><img src="/assets/img/materials/samples-1800.webp" srcset="/assets/img/materials/samples-900.webp 900w, /assets/img/materials/samples-1800.webp 1800w" sizes="(min-width: 1240px) 1140px, 100vw" width="1800" height="560" alt="{L(T('Wizualizacja 3D: rząd próbek schodkowych z różnymi wykończeniami powierzchni','3D visualisation: a row of stepped samples with different surface finishes'))}">
  <figcaption>{L(T('Wizualizacja koncepcyjna 3D, nie zdjęcie produktów','Conceptual 3D visualisation, not a product photo'))}</figcaption></figure>
 <div class="decl" aria-label="{L(T('Deklaracje producenta zapowiadanej platformy LMS','Manufacturer declarations for an announced LMS platform'))}">
  <div class="decl-row">{decl_html}</div>
  <p class="decl-note">{L(T('Deklaracje producenta zapowiadanej platformy LMS, stan na 1.12.2026','Manufacturer declarations for an announced LMS platform, as of 1 Dec 2026'))}<sup><a href="#{L(T('zr-1','src-1'))}">[1]</a></sup>. {L(T('To nie są wyniki HELIMAC i mogą ulec zmianie. Kompatybilność materiałów HELIMAC będzie weryfikowana eksperymentalnie.','These are not HELIMAC results and may change. Compatibility of HELIMAC materials will be verified experimentally.'))}</p>
 </div>
</div></section>

<!-- Breakthrough -->
<section class="light" id="{A('przelom')}" aria-labelledby="br-h"><div class="wrap">
 <p class="kicker">{L(T('Dlaczego LMS jest przełomem?','Why is LMS a breakthrough?'))}</p>
 <h2 id="br-h">{L(T('Technologia klasy przemysłowej w zasięgu znacznie większej liczby użytkowników.','Industrial-class technology within reach of far more users.'))}</h2>
 <div class="two-col">
  <div>
   <p>{L(T('Druk 3D jest obecny w domach i firmach od lat. Drukarki FDM oraz żywiczne umożliwiły szybkie tworzenie modeli, prototypów i części użytkowych. Jednak wiele klasycznych procesów żywicznych wymaga materiałów, które łatwo rozpływają się między warstwami. To ogranicza swobodę formulacji – szczególnie gdy chcemy użyć bardzo lepkich oligomerów, dużego udziału napełniaczy lub specyficznych kompozytów.','3D printing has been in homes and businesses for years. FDM and resin printers made models, prototypes and functional parts quick to produce. Yet many conventional resin processes need materials that flow easily between layers. That limits formulation freedom – especially for very viscous oligomers, high filler loadings or specific composites.'))}</p>
   <p>{L(T('Przemysł opracował już metody przetwarzania takich materiałów, m.in. VLM i Hot Lithography. Zmianą jest pojawianie się zapowiedzi urządzeń w cenach zbliżonych do zaawansowanego sprzętu desktopowego. Jeśli te zapowiedzi się spełnią, dostęp do technicznych fotopolimerów wyraźnie się poszerzy.','Industry has already developed ways to process such materials, including VLM and Hot Lithography. What is changing is that devices are being announced at prices close to advanced desktop equipment. If those announcements are fulfilled, access to engineering photopolymers will widen considerably.'))}</p>
  </div>
  <div class="access" aria-label="{L(T('Bariera wejścia','Barrier to entry'))}">
   <div class="access-col"><p class="access-k">{L(T('Dotąd','Until now'))}</p><p class="access-v">{L(T('Instalacje przemysłowe','Industrial installations'))}</p><p>{L(T('Wysokolepkie fotopolimery przetwarzane w systemach przemysłowych (np. VLM, Hot Lithography).','High-viscosity photopolymers processed on industrial systems (e.g. VLM, Hot Lithography).'))}</p></div>
   <div class="access-arrow" aria-hidden="true"></div>
   <div class="access-col hot"><p class="access-k">{L(T('Zapowiedzi 2026','Announced in 2026'))}</p><p class="access-v">{L(T('od 999 do 2 299 USD','$999 to $2,299'))}</p><p>{L(T('Zapowiadane urządzenia LMS: cena przedsprzedażowa wersji monochromatycznej i MSRP wersji kolorowej','Announced LMS devices: pre-order price of the monochrome version and MSRP of the colour version'))}<sup><a href="#{L(T('zr-1','src-1'))}">[1]</a></sup>.</p></div>
   <p class="access-note">{L(T('Różne urządzenia, zakresy i wyposażenie – to nie jest porównanie 1:1 ani wyliczenie oszczędności.','Different devices, scope and equipment – not a like-for-like comparison or a calculated saving.'))}</p>
  </div>
 </div>
 <p class="callout big">{L(T('Nie tylko jaki kształt możemy wykonać, ale jakie właściwości będzie miał gotowy przedmiot.','Not just what shape we can make, but what properties the finished part will have.'))}</p>

 <h3 id="{A('zastosowania')}" class="sub-h">{L(T('Cztery nowe grupy użytkowników','Four new groups of users'))}</h3>
 <div class="grid ug-grid">{groups_html}</div>
 <p class="note">{L(T('Wszystkie przykłady to potencjalne zastosowania. Części narażone na obciążenia, temperaturę, kontakt z żywnością, prądem lub skórą wymagają osobnej walidacji. „Domowa pracownia” oznacza wydzielone, wentylowane miejsce z właściwym postępowaniem z chemikaliami – nie stół w kuchni.','All examples are potential applications. Parts exposed to load, heat, food, electricity or skin contact require separate validation. A home studio means a dedicated, ventilated space with proper chemical handling – not the kitchen table.'))}</p>

 <h3 class="sub-h">{L(T('Dlaczego zmienia się ekonomia?','Why the economics change'))}</h3>
 <p>{L(T('Kiedy jednostkową część można wytworzyć cyfrowo, nie zawsze trzeba zamawiać kosztowną formę lub wykrojnik. Przy małych seriach i wariantach na zamówienie może to obniżyć czas i koszt wejścia. Druk nie zastępuje jednak formowania wtryskowego w każdym zastosowaniu, zwłaszcza w produkcji masowej.','When a single part can be made digitally, an expensive mould or die is not always needed. For short runs and custom variants this can cut lead time and entry cost. It does not replace injection moulding everywhere, especially in mass production.'))}</p>
</div></section>

<!-- Technology -->
<section id="{A('technologia')}" aria-labelledby="lms-h"><div class="wrap">
 <p class="kicker">{L(T('Technologia','Technology'))}</p>
 <h2 id="lms-h">{L(T('Czym jest LMS?','What is LMS?'))}</h2>
 <p class="lead">{L(T('LMS to <strong>Layered Membrane Stereolithography</strong>: odmiana fotopolimeryzacji, w której przezroczysta folia (membrana) tworzy zamkniętą, obracającą się pętlę. Na górze pętli nakładana jest cienka warstwa żywicy, folia przenosi ją w dół i układa na wydruku, a laser umieszczony wewnątrz pętli naświetla ją od góry przez folię. Stół przesuwa się w poziomie razem z folią, a folia wraca na górę po kolejną warstwę. Żywica nie musi sama rozlewać się w kadzi, dlatego proces może pracować z materiałami o konsystencji pasty.','LMS stands for <strong>Layered Membrane Stereolithography</strong>: a form of photopolymerisation in which a transparent film (membrane) forms a closed, rotating loop. A thin resin layer is applied at the top of the loop, the film carries it down and lays it onto the part, and a laser inside the loop cures it from above through the film. The table moves sideways together with the film, and the film returns to the top for the next layer. The resin never has to level by itself in a vat, so the process can handle paste-like materials.'))}</p>
 <div class="diagram lms"><figure class="lms-fig">{lms_svg}</figure><ol class="lms-steps">{steps_html}</ol></div>
 <p class="note">{L(T('Schemat poglądowy zasady działania, nie rysunek techniczny konkretnego urządzenia. Po druku: oczyszczenie, suszenie i dotwardzanie zgodnie z instrukcją materiału.','Illustrative diagram of the principle, not a technical drawing of a specific machine. After printing: cleaning, drying and post-curing according to the material instructions.'))}</p>

 <div class="factbox"><span class="val">300&nbsp;000&nbsp;cP<br><small>= 300 Pa·s</small></span>
  <p>{L(T('<strong>300 000 cP = 300 000 mPa·s = 300 Pa·s.</strong> Centypuaz (cP) to jednostka lepkości dynamicznej, nie gęstości. Woda ma ok. 1 cP w temperaturze pokojowej – materiały o lepkości setek tysięcy cP mogą przypominać gęste pasty (porównanie obrazowe, zależne od temperatury i szybkości ścinania). Wysoka lepkość nie zastępuje dobrego utwardzenia, dyspersji, adhezji międzywarstwowej ani testów.','<strong>300,000 cP = 300,000 mPa·s = 300 Pa·s.</strong> The centipoise (cP) is a unit of dynamic viscosity, not density. Water is about 1 cP at room temperature – materials of hundreds of thousands of cP can resemble thick pastes (an illustrative comparison that depends on temperature and shear rate). High viscosity is no substitute for good cure, dispersion, interlayer adhesion or testing.'))}</p></div>

 <h3 style="margin-top:3rem">{L(T('Porównanie procesów','Process comparison'))}</h3>
 <div class="table-wrap"><table>
  <caption class="visually-hidden">{L(T('Porównanie procesów druku 3D','Comparison of 3D printing processes'))}</caption>
  <thead><tr><th scope="col">{L(T('Proces','Process'))}</th><th scope="col">{L(T('Jak powstaje warstwa','How a layer is formed'))}</th><th scope="col">{L(T('Mocne strony','Strengths'))}</th><th scope="col">{L(T('Typowe ograniczenia','Typical limitations'))}</th></tr></thead>
  <tbody>{rows4}</tbody></table></div>
 <p class="note">{L(T('LMS jest odmianą fotopolimeryzacji, a nie przeciwieństwem wszystkich technologii SLA. HELIMAC MATERIALS nie jest twórcą technologii LMS i nie ma partnerstwa z żadnym producentem urządzeń.','LMS is a form of photopolymerisation, not the opposite of all SLA technologies. HELIMAC MATERIALS did not invent LMS and has no partnership with any machine manufacturer.'))}</p>
 {industrial_html}
</div></section>

<!-- Materials -->
<section class="light" id="{A('materialy')}" aria-labelledby="mat-h"><div class="wrap">
 <p class="kicker">{L(T('Materiały','Materials'))}</p>
 <h2 id="mat-h">{L(T('Projektujemy właściwości, nie tylko kolory.','We design properties, not just colours.'))}</h2>
 <p class="lead">{L(T('Rozwijamy czternaście rodzin materiałów o różnych celach: sztywność, udarność, elastyczność, odporność na ścieranie, stabilność wymiarowa, odprowadzanie ciepła, właściwości elektryczne i niska masa. Każda karta ma status <strong>„W rozwoju”</strong> – bez opublikowanej specyfikacji. Po walidacji udostępnimy warunki testów oraz karty TDS, SDS i profile druku tam, gdzie będzie to możliwe.','We are investigating fourteen material families with different goals: stiffness, impact resistance, flexibility, wear resistance, dimensional stability, heat transfer, electrical properties and low weight. Every card is <strong>“In development”</strong> – with no released specification. After validation we will publish test conditions and, where possible, TDS, SDS and print profiles.'))}</p>
 <div class="chips" role="group" aria-label="{L(T('Filtruj według kategorii','Filter by category'))}">{chips}</div>
 <div class="grid g4" id="mat-grid">{cards_all}</div>
 <div class="programmes"><h3>{L(T('Programy badawcze długoterminowe','Long-term research programmes'))}</h3><ul>{progs}</ul><p class="note">{L(T('Koncepcje badawcze, nie produkty gotowe do sprzedaży.','Research concepts, not finished products.'))}</p></div>
 <p class="note">{e(L(DATA['disclaimer']))} {L(T('Obrazy kart to koncepcyjne wizualizacje 3D: ta sama próbka schodkowa z umownym wykończeniem powierzchni. Nie pokazują rzeczywistego wyglądu, koloru ani mikrostruktury materiałów.','Card images are conceptual 3D visualisations: the same stepped sample with a symbolic surface finish. They do not show the real appearance, colour or microstructure of the materials.'))}</p>
</div></section>

<!-- R&D -->
<section id="{A('badania')}" aria-labelledby="rd-h"><div class="wrap">
 <p class="kicker">{L(T('R&D','R&D'))}</p>
 <h2 id="rd-h">{L(T('Od hipotezy do danych.','From hypothesis to data.'))}</h2>
 <p class="lead">{L(T('Badamy reologię (lepkość, tiksotropię, rozrzedzanie ścinaniem), fotoutwardzanie, dyspersję napełniaczy, skurcz, stabilność wymiarową i właściwości mechaniczne po wydruku. Nie publikujemy niezmierzonych wartości jako specyfikacji. Docelowo dla każdej formulacji chcemy udostępniać wyniki z określonych warunków prób.','Our work investigates rheology (viscosity, thixotropy, shear-thinning), photocuring, filler dispersion, shrinkage, dimensional stability and post-print mechanical properties. We do not publish unmeasured values as specifications. For every formulation we aim to publish results under defined test conditions.'))}</p>
 <ol class="process">{proc_html}</ol>
 <div class="grid g3" style="margin-top:2.5rem">
  <div class="card"><h3>{L(T('Dziennik badań','Research log'))}</h3><p>{L(T('Publiczne wpisy: data, cel, metoda, wyniki, liczba próbek, ograniczenia i następny krok. Pierwsze wpisy pojawią się po rozpoczęciu prób.','Public entries: date, goal, method, results, number of samples, limitations and next step. First entries will appear once testing begins.'))}</p></div>
  <div class="card"><h3>{L(T('Wynik, źródło czy hipoteza?','Result, source or hypothesis?'))}</h3><p>{L(T('Każdy wpis wyraźnie rozróżnia nasz pomiar, dane z literatury i założenie do sprawdzenia.','Every entry clearly separates our own measurement, literature data and assumptions to be tested.'))}</p></div>
  <div class="card"><h3>{L(T('Liczby z kontekstem','Numbers with context'))}</h3><p>{L(T('Każda liczba z datą i źródłem: deklaracja producenta albo wynik własnych badań z metodą i wersją materiału.','Every number with a date and source: a manufacturer declaration or our own result with method and material version.'))}</p></div>
 </div>
</div></section>

<!-- Roadmap -->
<section class="light" id="{A('roadmapa')}" aria-labelledby="rm-h"><div class="wrap">
 <p class="kicker">{L(T('Roadmapa','Roadmap'))}</p>
 <h2 id="rm-h">{L(T('Etapy rozwoju','Development stages'))}</h2>
 <p class="lead">{L(T('Kolejność prac, nie gwarantowane daty. Harmonogram zależy od dostępności urządzeń, surowców i wyników.','The order of work, not guaranteed dates. Timing depends on hardware availability, raw materials and results.'))}</p>
 <ol class="roadmap">{road2_html}</ol>
</div></section>

<!-- FAQ -->
<section class="light light-2" id="faq" aria-labelledby="faq-h"><div class="wrap">
 <p class="kicker">FAQ</p>
 <h2 id="faq-h">{L(T('Najczęstsze pytania','Frequently asked questions'))}</h2>
 <div class="faq">{faq_html}</div>
</div></section>

{docs_section}
<!-- Contact -->
<section id="{A('kontakt')}" aria-labelledby="ct-h"><div class="wrap contact-grid">
 <div>
  <p class="kicker">{L(T('Kontakt i społeczność','Contact and community'))}</p>
  <h2 id="ct-h">{L(T('Rozwijajmy nową generację materiałów razem.','Let’s develop the next generation of materials together.'))}</h2>
  <p class="lead">{L(T('HELIMAC MATERIALS to inicjatywa Tomasza Maciąga z Bydgoszczy – niezależna marka materiałów do nowej generacji druku 3D. Chcemy budować społeczność użytkowników, wymieniać doświadczenia i dostarczać materiały odpowiadające rzeczywistym potrzebom twórców i firm. Zgłoś zainteresowanie współpracą badawczą lub testami.','HELIMAC MATERIALS is an independent initiative founded by Tomasz Maciąg in Bydgoszcz, Poland – a materials brand for the next generation of 3D printing. We aim to build a community around functional photopolymers and develop materials for real needs of makers and companies. Register interest in research collaboration or testing.'))}</p>
  <div class="cta-row">
   <a class="btn btn-primary" href="mailto:{EMAIL}?subject={L(T('Propozycja%20wsp%C3%B3%C5%82pracy','Collaboration%20proposal'))}%20%E2%80%93%20HELIMAC%20MATERIALS">{L(T('Zaproponuj współpracę','Propose a collaboration'))}</a>
   {gh_cta}
  </div>
  <p style="margin-top:2rem">E-mail: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Bydgoszcz, {L(T('Polska','Poland'))}</p>
 </div>
 <form id="interest" novalidate>
  <div class="field"><label for="f-email">E-mail</label><input id="f-email" name="email" type="email" required autocomplete="email"><span class="error" id="f-email-err" hidden>{L(T('Podaj poprawny adres e-mail.','Enter a valid e-mail address.'))}</span></div>
  <div class="field"><label for="f-name">{L(T('Imię','Name'))} <span class="opt">({L(T('opcjonalnie','optional'))})</span></label><input id="f-name" name="name" type="text" autocomplete="given-name"></div>
  <div class="field"><label for="f-company">{L(T('Firma','Company'))} <span class="opt">({L(T('opcjonalnie','optional'))})</span></label><input id="f-company" name="company" type="text" autocomplete="organization"></div>
  <div class="field"><label for="f-topic">{L(T('Zainteresowanie','Interest'))}</label><select id="f-topic" name="topic">
   <option>{L(T('Testowanie materiałów','Material testing'))}</option><option>{L(T('Współpraca R&D','R&D collaboration'))}</option><option>{L(T('Materiały','Materials'))}</option><option>{L(T('Informacje','Information'))}</option></select></div>
  <div class="field"><label for="f-msg">{L(T('Wiadomość','Message'))}</label><textarea id="f-msg" name="message"></textarea></div>
  <label class="check"><input type="checkbox" name="updates" id="f-updates"> {L(T('Chcę otrzymywać informacje o postępach projektu (dobrowolnie, możesz zrezygnować w każdej chwili).','I would like to receive project updates (optional, you can opt out at any time).'))}</label>
  <p class="note" style="margin:0">{L(T('Formularz otworzy Twój program pocztowy z gotową wiadomością do '+EMAIL+'. Strona nie zapisuje ani nie wysyła danych. Twój adres i treść wiadomości wykorzystamy tylko do odpowiedzi oraz, jeśli zaznaczysz zgodę, do wysyłania informacji o postępach.','The form opens your e-mail app with a ready message to '+EMAIL+'. This website does not store or send any data. We use your address and message only to reply and, if you tick the box, to send project updates.'))}</p>
  <button class="btn btn-primary" type="submit">{L(T('Wyślij zgłoszenie','Send')) }</button>
  <p class="form-msg" id="form-msg" role="status" aria-live="polite"></p>
 </form>
</div></section>"""

    sources_html = "" if kind != "materials" else f""" <div class="sources"><strong>{L(T('Źródła','Sources'))}</strong><ol>
  <li id="{L(T('zr-1','src-1'))}">{L(T('Deklaracje producenta zapowiadanej platformy LMS: maksymalna lepkość materiału do 300 000 cP oraz ceny przedsprzedażowe i MSRP (LB1: 999 / 1 999 USD; LC1: 1 299 / 2 299 USD) – strona producenta, stan na 1.12.2026; ustawienie wysokości warstwy 50 µm – artykuł producenta z 5.11.2026.','Manufacturer declarations for an announced LMS platform: maximum material viscosity up to 300,000 cP and pre-order prices and MSRP (LB1: $999 / $1,999; LC1: $1,299 / $2,299) – manufacturer website, as of 1 Dec 2026; 50 µm layer height setting – manufacturer article of 5 Nov 2026.'))} {L(T('Punkt odniesienia, nie partnerstwo ani potwierdzona kompatybilność.','Reference only, not a partnership or confirmed compatibility.'))}</li>
  <li id="{L(T('zr-2','src-2'))}">{L(T('Przykład odrębnej technologii VLM','Example of a separate technology, VLM'))}: <a href="{SOURCE_VLM}">{SOURCE_VLM}</a></li>
 </ol></div>"""
    disc_html = f""" <p>{L(T('HELIMAC MATERIALS to niezależna inicjatywa badawczo-rozwojowa. Strona ma charakter informacyjny; nie prowadzimy sprzedaży. Nazwy producentów i technologii służą wyłącznie opisowi.','HELIMAC MATERIALS is an independent research and development initiative. This website is for information only; nothing is offered for sale. Manufacturer and technology names are used for description only.'))}</p>""" if kind != "project" else ""
    main_html = {"materials": materials_html, "home": home_main(lang, L) if kind == "home" else "", "project": project_main(lang, L) if kind == "project" else ""}[kind]

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="pl" href="{SITE}{path['pl']}">
<link rel="alternate" hreflang="en" href="{SITE}{path['en']}">
<link rel="alternate" hreflang="x-default" href="{SITE}{path['pl']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="HELIMAC MATERIALS">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og-{kind}-{lang}.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{'pl_PL' if lang=='pl' else 'en_GB'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b0d10">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/archivo-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body class="page-{kind}">
<a class="skip" href="#main">{L(T('Przejdź do treści','Skip to content'))}</a>
<header class="site-head"><div class="wrap">
 <a class="brand" href="{'/' if lang=='pl' else '/en/'}" aria-label="HELIMAC – {L(T('strona główna','home'))}">
  <img src="/assets/img/logo-dark-320.webp" srcset="/assets/img/logo-dark-320.webp 320w, /assets/img/logo-dark-600.webp 600w" sizes="92px" width="92" height="41" alt="HELIMAC">{brand_sub}</a>
 <nav class="nav" id="nav" aria-label="{L(T('Główne menu','Main menu'))}"><ul>{nav_items}</ul></nav>
 <div class="lang" aria-label="{L(T('Język','Language'))}">{lang_switch}</div>
 <button class="menu-btn" aria-expanded="false" aria-controls="nav">{L(T('Menu','Menu'))}</button>
</div></header>

<main id="main">
{main_html}
</main>

<footer class="site-foot"><div class="wrap">
{sources_html}
{disc_html}
 <div class="foot-row"><span>© 2026 Tomasz Maciąg · HELIMAC · Bydgoszcz</span><span>{gh_foot}<a href="mailto:{EMAIL}">{EMAIL}</a></span></div>
</div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def main():
    out = {("pl", "home"): WEB / "index.html", ("en", "home"): WEB / "en" / "index.html",
           ("pl", "materials"): WEB / "materials" / "index.html",
           ("pl", "project"): WEB / "projekt" / "index.html", ("en", "project"): WEB / "en" / "project" / "index.html", ("en", "materials"): WEB / "en" / "materials" / "index.html"}
    for (lang, kind), f in out.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(page(lang, kind), encoding="utf-8")
        print("built:", f)


if __name__ == "__main__":
    main()
