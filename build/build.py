"""Builds the Cannabis Clinic Cardiff preview site.

Run from the repository root:  python3 build/build.py
Writes one .html file per page into the repository root. Edit page text in
build/pages.py, the shared header, footer and side card here.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from pages import PAGES, NAV_HOME_MAIN  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHONE = "07450 420 420"
TEL = "tel:+447450420420"
SMS = "sms:+447450420420?&body=Hey%2C%20I%20just%20found%20your%20service%20online.%20I%27m%20just%20looking%20to%20see%20how%20it%20all%20works%2C%20thanks%21"
EMAIL = "info@cannabiscliniccardiff.co.uk"
PORTAL = "https://portal.canna-clinic.co.uk/login"

HEAD = """<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="icon" href="img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Nunito:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<div class="demo-note">Design preview. Not live. Wording marked in yellow is waiting for the clinic to confirm.</div>
"""

NAV = """<div class="strip"><div class="wrap">
  <span>Registered with Healthcare Inspectorate Wales</span>
  <span>See the doctor by video, anywhere in the UK</span>
  <span>Free 10-minute chat with our team</span>
</div></div>

<header>
  <div class="wrap nav">
    <a class="brand" href="index.html"><img src="img/logo.png" alt="Cannabis Clinic Cardiff"><span><span class="n">Cannabis Clinic</span><span class="c">CARDIFF</span></span></a>
    <button class="burger" aria-label="Open menu" onclick="document.querySelector('.menu').classList.toggle('open')">&#9776;</button>
    <ul class="menu">
      <li class="has-drop"><button onclick="this.parentElement.classList.toggle('open')">About us</button>
        <ul class="drop">
          <li><a href="about-us.html">Our story and team<small>A small clinic in South Wales, since 2021</small></a></li>
          <li><a href="drdavehowells.html">Dr Dave Howells<small>The consultant psychiatrist you'll see</small></a></li>
          <li><a href="legal-safety.html">Is it legal and safe?<small>The law, driving, work and travel</small></a></li>
        </ul>
      </li>
      <li class="has-drop"><button onclick="this.parentElement.classList.toggle('open')">How it works</button>
        <ul class="drop">
          <li><a href="how-it-works.html">The four steps<small>From your first question to seeing the doctor</small></a></li>
          <li><a href="eligibility.html">Who we can see<small>What you need before you start</small></a></li>
          <li><a href="medical-cannabis.html">What is medical cannabis?<small>Plain answers to the basics</small></a></li>
          <li><a href="referrals.html">For healthcare professionals<small>How to refer a patient</small></a></li>
        </ul>
      </li>
      <li><a href="conditions.html">What we help with</a></li>
      <li><a href="prices.html">Fees</a></li>
      <li><a href="faq.html">FAQs</a></li>
      <li><a href="{portal}">Patient login</a></li>
      <li class="cta"><a class="btn btn-leaf" href="contact.html">Check if we can help</a></li>
    </ul>
  </div>
</header>
""".format(portal=PORTAL)

ASIDE = """<aside class="aside">
  <div class="cta-card">
    <h3>Check if we can help you</h3>
    <p>Leave your name and number. We call you for a free 10-minute chat. No pressure, nothing to pay.</p>
    <a class="btn btn-leaf" href="contact.html">Check if we can help</a>
    <a class="ph" href="{tel}">Or call {phone}</a><span style="display:block;text-align:center;color:#CFE3DA;font-size:14px;margin-top:4px">Monday to Friday, 9am to 5pm</span>
    <ul><li>See the doctor by video</li><li>No GP referral needed</li><li>You choose your pharmacy</li></ul>
  </div>
  <div class="trust-card">
    <div class="row"><img src="img/google.png" alt="Google">4.8 out of 5</div>
    <div class="row"><img src="img/trustpilot.png" alt="Trustpilot">4.2 out of 5</div>
    <small>Doctor of the Year and Best Customer Service, Cannabis Industry Awards 2026</small>
    <small>Registered with Healthcare Inspectorate Wales (HIW/00944)</small>
  </div>
</aside>""".format(tel=TEL, phone=PHONE)

CTA_BAND = """<section class="cta-band">
  <div class="wrap">
    <div>
      <h2>Not sure if we can help? Ask us.</h2>
      <p>A free 10-minute chat with our team. We tell you honestly if we can help or not.</p>
    </div>
    <div class="btns"><a class="btn btn-leaf" href="contact.html">Check if we can help</a><a class="btn btn-ghost only-phone" href="{sms}">Text us</a><a class="btn btn-ghost" href="{tel}">Call {phone}</a></div>
  </div>
</section>""".format(tel=TEL, phone=PHONE, sms=SMS)

FOOTER = """<footer>
  <div class="wrap">
    <div class="grid">
      <div>
        <a class="brand" href="index.html"><img src="img/logo.png" alt="Cannabis Clinic Cardiff"><span><span class="n" style="color:#fff">Cannabis Clinic</span><span class="c">CARDIFF</span></span></a>
        <p style="margin-top:14px;max-width:320px">Medical cannabis care, made simple. We see patients by video across the UK, from our team in Barry, South Wales.</p>
      </div>
      <div><h4>About</h4><ul><li><a href="about-us.html">Our story and team</a></li><li><a href="drdavehowells.html">Dr Dave Howells</a></li><li><a href="samashton.html">Sam Ashton</a></li><li><a href="legal-safety.html">Is it legal and safe?</a></li><li><a href="growaccessproject.html">Grow Access Project</a></li></ul></div>
      <div><h4>Patients</h4><ul><li><a href="how-it-works.html">How it works</a></li><li><a href="eligibility.html">Who we can see</a></li><li><a href="conditions.html">What we help with</a></li><li><a href="prices.html">Fees</a></li><li><a href="faq.html">FAQs</a></li><li><a href="medical-cannabis.html">What is medical cannabis?</a></li><li><a href="{portal}">Patient login</a></li></ul></div>
      <div><h4>Contact</h4><ul><li><a href="{tel}">Call or text {phone}</a></li><li>Monday to Friday, 9am to 5pm</li><li><a href="mailto:{email}">{email}</a></li><li>Video appointments only. There is no clinic to visit.</li><li><a href="referrals.html">For healthcare professionals</a></li><li><a href="contact.html">Check if we can help</a></li></ul></div>
    </div>
    <div class="legal">
      <span>Cannabis Clinic Cardiff is a trading name of Canna Clinic Ltd, company number 13752555. Registered office: The Nave, Romilly Quarter, Porthkerry Road, Barry CF62 7BA. Registered with Healthcare Inspectorate Wales, HIW/00944.</span>
      <span><a href="privacypolicy.html">Privacy</a> &middot; <a href="policy.html">Policies</a> &middot; <a href="complaints-policy.html">Complaints</a></span>
    </div>
  </div>
</footer>
<div class="mobile-cta"><a class="btn btn-leaf" href="{sms}">Text us</a><a class="btn btn-outline" href="{tel}">Call us</a></div>
</body>
</html>
""".format(portal=PORTAL, tel=TEL, phone=PHONE, email=EMAIL, sms=SMS)


def hero(p):
    ticks = ""
    if p.get("ticks"):
        ticks = '<ul class="ticks">' + "".join("<li>%s</li>" % t for t in p["ticks"]) + "</ul>"
    crumbs = '<div class="crumbs"><a href="index.html">Home</a> &rsaquo; %s</div>' % p.get("crumb", p["h1"])
    return """<section class="page-hero"><div class="wrap">
  %s
  <div class="eyebrow">%s</div>
  <h1>%s</h1>
  <p class="lead">%s</p>
  %s
  <div class="hero-trust"><span>Google 4.8</span><span>Trustpilot 4.2</span><span>Award-winning care</span></div>
</div></section>""" % (crumbs, p["eyebrow"], p["h1"], p["lead"], ticks)


def render(p):
    out = HEAD.format(title=p["title"], desc=p["desc"]) + NAV + "<main>\n"
    if p["slug"] == "index":
        out += NAV_HOME_MAIN
    else:
        if not p.get("no_hero"):
            out += hero(p)
        if p.get("full"):
            out += p["body"]
        else:
            out += '<section class="page-body"><div class="wrap grid"><div class="prose">%s</div>%s</div></section>' % (p["body"], ASIDE)
        if not p.get("no_band"):
            out += CTA_BAND
    foot = FOOTER
    if p["slug"] == "contact":
        foot = foot.replace(foot[foot.index('<div class="mobile-cta">'):foot.index("</body>")], "")
    out += "\n</main>\n" + foot
    return out


def main():
    for p in PAGES:
        html = render(p)
        with open(os.path.join(ROOT, p["slug"] + ".html"), "w") as f:
            f.write(html)
    # link check
    files = {p["slug"] + ".html" for p in PAGES}
    bad = set()
    for p in PAGES:
        for href in re.findall(r'href="([^"#:]+\.html)', render(p)):
            if href not in files:
                bad.add((p["slug"], href))
    print("built", len(PAGES), "pages")
    if bad:
        print("BROKEN LINKS:", sorted(bad))


if __name__ == "__main__":
    main()
