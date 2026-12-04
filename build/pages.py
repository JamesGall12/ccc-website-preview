"""Page text for the Cannabis Clinic Cardiff preview site.

Rules used throughout (from the website plan, Nov 2026):
- Plain words a 12-year-old can follow. Short sentences.
- No claims about what the medicine does, no product promotion, no dosing.
- Every page answers: is this for me, what does it cost, what happens next.
- One main action: "Check if we can help" (contact.html).
"""
import os


def ph(text):
    """Yellow 'to confirm' tag."""
    return '<span class="placeholder">%s</span>' % text


PHONE = "07450 420 420"
TEL = "tel:+447450420420"
SMS = "sms:+447450420420?&body=Hey%2C%20I%20just%20found%20your%20service%20online.%20I%27m%20just%20looking%20to%20see%20how%20it%20all%20works%2C%20thanks%21"

# ---------------------------------------------------------------- home
_home = open(os.path.join(os.path.dirname(__file__), "home_main.html")).read()
_swaps = [
    ('<div class="kicker"><b>Cannabis Clinic Cardiff</b> · a medical cannabis clinic for the whole UK</div>\n      <h1>Medical cannabis care,<br>made simple.</h1>',
     '<h1><span class="kicker" style="display:block;font-family:Nunito,system-ui,sans-serif;letter-spacing:0;line-height:1.4"><b>Cannabis Clinic Cardiff</b> · a medical cannabis clinic for the whole UK</span>Medical cannabis care,<br>made simple.</h1>'),
    ('<a class="cond" href="#"><h3>ADHD</h3>', '<a class="cond" href="adhd.html"><h3>ADHD</h3>'),
    ('<a class="cond" href="#"><h3>Anxiety</h3>', '<a class="cond" href="anxiety.html"><h3>Anxiety</h3>'),
    ('<a class="cond" href="#"><h3>PTSD</h3>', '<a class="cond" href="ptsd.html"><h3>PTSD</h3>'),
    ('<a class="cond" href="#"><h3>Depression</h3>', '<a class="cond" href="conditions.html"><h3>Depression</h3>'),
    ('<a class="cond" href="#"><h3>Sleep problems</h3>', '<a class="cond" href="conditions.html"><h3>Sleep problems</h3>'),
    ('<a class="cond" href="#"><h3>Autism</h3>', '<a class="cond" href="conditions.html"><h3>Autism</h3>'),
    ('<span class="go">Read about depression →</span>', '<span class="go">See all conditions →</span>'),
    ('<span class="go">Read about sleep →</span>', '<span class="go">See all conditions →</span>'),
    ('<span class="go">Read about autism →</span>', '<span class="go">See all conditions →</span>'),
    ('https://www.cannabiscliniccardiff.co.uk/prices', 'prices.html'),
    ('<div class="role">Pharmacist, co-founder</div>', '<div class="role">Chief Executive, co-founder</div>'),
    ('<p>A specialist doctor for mental health, with over 20 years of experience. Dave reads your records himself and is the doctor you talk to.</p>',
     '<p>A specialist doctor for mental health, with over 20 years of experience. Dave reads your records himself and is the doctor you talk to.</p><p style="margin-top:10px"><a href="drdavehowells.html" style="font-weight:800;color:var(--forest)">More about Dave →</a></p>'),
    ('<p>Sam started the clinic to make this kind of care kinder and easier to get.</p>',
     '<p>Sam started the clinic to make this kind of care kinder and easier to get.</p><p style="margin-top:10px"><a href="samashton.html" style="font-weight:800;color:var(--forest)">More about Sam →</a></p>'),
    ('<div class="center"><a class="btn btn-forest" href="#chat">Check if we can help you</a></div>',
     '<div class="center"><a class="btn btn-forest" href="#chat">Check if we can help you</a> <a class="btn btn-outline" href="how-it-works.html">More on how it works</a></div>'),
    ('Can\'t see your question? Ask us on the free chat.</p>',
     'Can\'t see your question? Ask us on the free chat, or <a href="faq.html" style="font-weight:800;color:var(--forest)">see all FAQs</a>.</p>'),
    ('I\'m happy for Cannabis Clinic Cardiff to call me. See our privacy notice.',
     'I\'m happy for Cannabis Clinic Cardiff to call me. See our <a href="privacypolicy.html">privacy notice</a>.'),
]
for a, b in _swaps:
    assert a in _home, a[:60]
    _home = _home.replace(a, b)
NAV_HOME_MAIN = _home

# ---------------------------------------------------------------- shared bits
STEPS = """<div class="step-grid" style="margin-top:22px">
  <div class="step"><h3>Tell us about you</h3><p>Fill in a short form. It takes 1 minute.</p></div>
  <div class="step"><h3>We call you</h3><p>A free 10-minute chat. Ask us anything you like.</p></div>
  <div class="step"><h3>Send your health records</h3><p>A summary from your GP. We show you how to get it.</p></div>
  <div class="step"><h3>See the doctor</h3><p>Dr Howells reads your records. Then you talk to him by video, from home.</p></div>
</div>"""

RECORDS = """<table class="simple">
  <tr><th>Where you live</th><th>Quickest way to get your GP summary</th></tr>
  <tr><td><b>England</b></td><td>NHS App, then Your health, then GP health record</td></tr>
  <tr><td><b>Wales</b></td><td>NHS Wales App, then your GP record summary</td></tr>
  <tr><td><b>Scotland and Northern Ireland</b></td><td>Ask your GP reception for your Summary Care Record</td></tr>
</table>"""

CRISIS = """<div class="callout warn"><b>If you need help right now</b>, we are not an emergency service. Call 999 in an emergency. Call NHS 111 and choose option 2 for urgent mental health help. Samaritans are free, day or night, on 116 123.</div>"""


def condition_page(slug, name, what, usual, extra=""):
    return {
        "slug": slug,
        "title": "%s and medical cannabis | Cannabis Clinic Cardiff" % name,
        "desc": "%s: what it is, the usual treatments in the UK, and when a specialist may consider a cannabis-based medicine. Plain answers from Cannabis Clinic Cardiff." % name,
        "eyebrow": "What we help with",
        "h1": "%s and medical cannabis" % name,
        "crumb": '<a href="conditions.html">What we help with</a> &rsaquo; %s' % name,
        "lead": "What %s is, how it is usually treated in the UK, and when a specialist doctor may look at a cannabis-based medicine." % name.lower() if name != "ADHD" and name != "PTSD" else "What %s is, how it is usually treated in the UK, and when a specialist doctor may look at a cannabis-based medicine." % name,
        "body": """
<p class="answer"><b>The short answer:</b> a specialist doctor in the UK can prescribe a cannabis-based medicine for %s, but only when the usual treatments have not helped enough. It is not a first treatment, and the research is still limited. Dr Howells decides with you, after reading your records.</p>
%s
<h2>What is %s?</h2>
%s
<h2>How is it usually treated?</h2>
%s
<h2>Where does medical cannabis fit?</h2>
<p>Cannabis-based medicines are not licensed for %s in the UK. That means a specialist can only prescribe one when the licensed treatments have not worked well enough for you, or you could not take them.</p>
<p>The research is still limited. There are small studies, but not yet the large trials doctors would like. That's why Dr Howells looks at each person on their own, and talks you through the possible benefits and risks before anything is decided.</p>
<p>He may decide another option is better for you. If so, he will tell you.</p>
%s
<h2>What happens if you come to us?</h2>
<ol>
  <li>You have a free 10-minute chat with our team.</li>
  <li>You send us a summary of your GP records. We help you get it.</li>
  <li>Dr Howells reads your records, then talks to you by video.</li>
  <li>If he prescribes, you choose the pharmacy. We stay with you for reviews about every 3 months.</li>
</ol>
<p>See <a href="eligibility.html">who we can see</a> and <a href="prices.html">our fees</a>.</p>
%s
<div class="reviewed">Written for people thinking about treatment. It is general information, not medical advice. Reviewed by Dr Dave Howells, Consultant Psychiatrist. %s</div>
""" % (name if name in ("ADHD", "PTSD") else name.lower(), ph("Draft for Dr Howells to review"), name if name in ("ADHD", "PTSD") else name.lower(), what, usual, name if name in ("ADHD", "PTSD") else name.lower(), extra, CRISIS, ph("Review date to add")),
    }


PAGES = [
    {"slug": "index", "title": "Cannabis Clinic Cardiff | Medical cannabis clinic, online across the UK",
     "desc": "Cannabis Clinic Cardiff is a small, friendly medical cannabis clinic. See a specialist doctor by video from anywhere in the UK. Free 10-minute chat first."},

    # ------------------------------------------------------------ prices
    {"slug": "prices",
     "title": "Fees | Cannabis Clinic Cardiff",
     "desc": "Our fees, in plain words. Free 10-minute chat, £250 first consultation with a full refund if you are not prescribed, then £33.33 a month for reviews and repeat prescriptions.",
     "eyebrow": "Fees", "h1": "Our fees, with no surprises",
     "lead": "The first chat is free. You only pay when you book to see the doctor. Your medicine is paid for separately, at the pharmacy you choose.",
     "ticks": ["Free 10-minute chat", "Full refund if not prescribed", "Repeat prescriptions included", "You choose your pharmacy"],
     "body": """
%s
<div class="price-cards">
  <div class="fee"><span class="tag">Start here</span><h3>Chat and eligibility check</h3><div class="amt">Free</div><p>A 10-minute call with our team. We check if we can help and explain every step.</p></div>
  <div class="fee main"><h3>First consultation</h3><div class="amt">£250 <small style="color:#CFE3DA">one-off</small></div><p>A full video appointment with Dr Howells, a consultant psychiatrist. If he does not prescribe, you get the £250 back in full.</p></div>
  <div class="fee"><h3>Monthly plan</h3><div class="amt">£33.33 <small>a month</small></div><p>Covers your ongoing care:</p><ul><li>A 30-minute review with Dr Howells, about every 3 months</li><li>Your repeat prescriptions each month</li><li>Letters to your GP</li><li>Help from our team whenever you need it</li></ul></div>
  <div class="fee"><h3>Grow Access Project</h3><div class="amt" style="font-size:28px">Lower-cost medicine</div><p>If you get certain benefits, are a UK veteran, a student or have a Blue Light Card, you may get discounted medicine. <a href="growaccessproject.html">See who can join</a>.</p></div>
</div>

<h2>What about the medicine?</h2>
<p>Your medicine is paid for separately, at the pharmacy. It is not part of our fees.</p>
<p>We don't own a pharmacy, and we don't make money from your medicine. You choose which UK pharmacy we send your prescription to. That means you can compare prices and service, and change pharmacy whenever you like.</p>
<p>How much your medicine costs depends on what is prescribed and which pharmacy you use. We talk you through it on the chat.</p>

<h2>When do I pay?</h2>
<p>Nothing is paid for the chat. You pay the £250 when you book your first consultation. The monthly plan starts after your first consultation, if Dr Howells prescribes.</p>

<h2>Why do we cost a bit more than some clinics?</h2>
<ul>
  <li>You see the same specialist each time, not a different doctor.</li>
  <li>You can use any pharmacy you like.</li>
  <li>Your consultation is thorough. Dr Howells goes through your options and makes a plan around you.</li>
  <li>Everything is in your own patient portal: prescriptions, documents and history.</li>
</ul>
<p style="margin-top:18px">%s</p>
""" % ('<p class="answer"><b>In short:</b> free chat, then £250 for your first consultation (refunded in full if you are not prescribed), then £33.33 a month for reviews and repeat prescriptions. Medicine is paid separately, at the pharmacy you choose.</p>',
       ph("Fees, refund wording and when the monthly plan starts: Sam to confirm"))},

    # ------------------------------------------------------------ how it works
    {"slug": "how-it-works",
     "title": "How it works | Cannabis Clinic Cardiff",
     "desc": "Four simple steps, all online: tell us about you, a free 10-minute chat, send your GP records, then see Dr Howells by video. Then reviews about every 3 months.",
     "eyebrow": "How it works", "h1": "Four simple steps, all online",
     "lead": "Our team helps you at every step. If you get stuck, we call you and talk you through it.",
     "full": True,
     "body": """
<section class="steps"><div class="wrap">
  <div class="step-grid">
    <div class="step"><h3>Tell us about you</h3><p>Leave your name and number. It takes 1 minute. No GP referral needed.</p></div>
    <div class="step"><h3>We call you</h3><p>A free 10-minute chat. We answer your questions and tell you honestly if we can help.</p></div>
    <div class="step"><h3>Send your GP records</h3><p>A summary from your GP. Most people get it from the NHS App in five minutes.</p></div>
    <div class="step"><h3>See the doctor</h3><p>Dr Howells reads your records, then talks to you by video, from home.</p></div>
  </div>
  <div class="center"><a class="btn btn-leaf" href="contact.html">Start with step 1</a></div>
</div></section>

<section class="records" id="records"><div class="wrap grid">
  <div>
    <div class="eyebrow" style="color:var(--leaf-2)">Step 3 help</div>
    <h2>Stuck on your records? We'll help.</h2>
    <p>This is where most people get stuck. Here's the quickest way. Or call us and we'll do it with you.</p>
  </div>
  <div class="rec-list">
    <div class="rec"><b>England</b><span>NHS App, then Your health, then GP health record</span></div>
    <div class="rec"><b>Wales</b><span>NHS Wales App, then your GP record summary</span></div>
    <div class="rec"><b>Scotland and Northern Ireland</b><span>Ask your GP reception for your Summary Care Record</span></div>
  </div>
</div></section>

<section class="fees"><div class="wrap">
  <div class="head"><div class="eyebrow">After your first appointment</div><h2>We stay with you</h2><p>If Dr Howells prescribes, here's what happens next. If he doesn't, your £250 is refunded in full.</p></div>
  <div class="fee-grid">
    <div class="fee main"><h3>You choose the pharmacy</h3><p>We send your prescription to any UK pharmacy you pick.</p></div>
    <div class="fee"><h3>Monthly repeats</h3><p>Repeat prescriptions every month, at no extra charge.</p></div>
    <div class="fee"><h3>Reviews every 3 months</h3><p>A video check-in with Dr Howells, the same doctor each time.</p></div>
    <div class="fee"><h3>Your own portal</h3><p>Prescriptions, documents and history in one place.</p></div>
  </div>
  <p style="margin-top:24px;font-size:17px"><a href="prices.html" style="font-weight:800;color:var(--forest)">See our fees</a> &nbsp;·&nbsp; <a href="eligibility.html" style="font-weight:800;color:var(--forest)">Who we can see</a></p>
</div></section>
"""},

    # ------------------------------------------------------------ eligibility
    {"slug": "eligibility",
     "title": "Who we can see | Cannabis Clinic Cardiff",
     "desc": "Who can be seen at Cannabis Clinic Cardiff: adults in the UK with a diagnosed mental health or neurodivergent condition who have tried other treatments. Free eligibility chat.",
     "eyebrow": "Who we can see", "h1": "Can I be seen here?",
     "lead": "Most people find out on the free 10-minute chat. Here's what we look for, so you know before you call.",
     "full": True,
     "body": """
<section class="fees"><div class="wrap">
  <div class="head"><div class="eyebrow">What we look for</div><h2>Four things</h2></div>
  <div class="fee-grid">
    <div class="fee"><h3>18 or over</h3><p>And living anywhere in the UK.</p></div>
    <div class="fee"><h3>A diagnosis</h3><p>From a doctor, for a condition like anxiety, ADHD or PTSD. <a href="conditions.html">See the list</a>.</p></div>
    <div class="fee"><h3>Tried other treatment</h3><p>Such as talking therapy or licensed medicines, and they haven't helped enough.</p></div>
    <div class="fee"><h3>Your GP records</h3><p>A summary from your GP. <a href="how-it-works.html#records">We show you how</a>.</p></div>
  </div>
  <p style="margin-top:24px;font-size:17px"><b>You don't need a GP referral.</b> You can come straight to us.</p>
</div></section>

<section><div class="wrap" style="max-width:820px">
  <h2>When we may not be able to help</h2>
  <p style="margin-top:12px;color:var(--muted)">If you've had psychosis, schizophrenia, or bipolar disorder with psychosis or mania, or a stroke or heart attack in the last 3 months, tell us on the chat. Dr Howells will look at it himself.</p>
  <p style="margin-top:10px">%s</p>
  <h2 style="margin-top:40px">Will I definitely get a prescription?</h2>
  <p style="margin-top:12px;color:var(--muted)">No. Dr Howells decides after reading your records and talking to you. If he doesn't prescribe, your £250 is refunded in full.</p>
  %s
</div></section>
""" % (ph("Wording: Dr Howells to confirm"), CRISIS)},

    # ------------------------------------------------------------ conditions hub
    {"slug": "conditions",
     "title": "What we help with | Cannabis Clinic Cardiff",
     "desc": "Cannabis Clinic Cardiff sees adults with mental health and neurodivergent conditions, including anxiety, depression, PTSD, ADHD, autism and sleep problems.",
     "eyebrow": "What we help with", "h1": "Who is this clinic for?",
     "lead": "We see adults with mental health and neurodivergent conditions, when the usual treatments haven't helped enough.",
     "body": """
<p class="answer"><b>In short:</b> Dr Howells is a consultant psychiatrist. He sees adults with a diagnosed mental health or neurodivergent condition who have already tried other treatments. We are not a pain clinic.</p>
<h2>Conditions Dr Howells sees</h2>
<ul class="cond-list">
  <li><a href="adhd.html">ADHD</a><span>Read more →</span></li>
  <li><a href="anxiety.html">Anxiety</a><span>Read more →</span></li>
  <li><a href="ptsd.html">PTSD and complex PTSD</a><span>Read more →</span></li>
  <li>Depression</li>
  <li>Long-term sleep problems (insomnia)</li>
  <li>Autism</li>
  <li>OCD</li>
  <li>Tourette's syndrome</li>
  <li>Eating disorders</li>
  <li>Personality disorders</li>
  <li>Substance misuse</li>
  <li>Dementia and related conditions</li>
  <li>Other mental health conditions that haven't responded to treatment</li>
</ul>
<p>%s</p>
<p>Being on this list doesn't mean you will be prescribed. Dr Howells decides with you, after reading your records.</p>
<h2>Not sure if your condition fits?</h2>
<p>Ask us. The chat is free, and we will tell you honestly if we can help or not.</p>
""" % ph("List from Dr Howells, 26 Oct. To confirm before launch, and whether substance misuse and dementia stay")},

    condition_page("adhd", "ADHD",
        "<p>ADHD stands for attention deficit hyperactivity disorder. People with ADHD can find it hard to focus, stay organised or sit still. They may act quickly without thinking. Many adults are only diagnosed later in life.</p>",
        "<p>In the UK, ADHD is usually treated with support and advice, talking therapy, and licensed medicines. These include stimulant medicines such as methylphenidate and lisdexamfetamine, and other medicines such as atomoxetine. Treatment is planned with an ADHD specialist, following NICE guidance.</p>"),
    condition_page("anxiety", "Anxiety",
        "<p>Everyone feels worried sometimes. With an anxiety disorder, the worry is strong, lasts a long time and gets in the way of everyday life. It can affect sleep, work and relationships. It can also cause physical feelings, like a racing heart.</p>",
        "<p>In the UK, anxiety is usually treated first with talking therapies, such as cognitive behavioural therapy (CBT), and self-help. Medicines such as SSRIs (a type of antidepressant) are also often used. Your GP can refer you to NHS talking therapies.</p>"),
    condition_page("ptsd", "PTSD",
        "<p>PTSD (post-traumatic stress disorder) can happen after something very frightening or distressing. People may relive what happened, have nightmares, feel on edge, or avoid things that remind them of it. Complex PTSD can follow trauma that went on for a long time.</p>",
        "<p>In the UK, PTSD is usually treated first with trauma-focused talking therapies, such as trauma-focused CBT or EMDR. Some people are also offered medicines, such as certain antidepressants.</p>"),

    # ------------------------------------------------------------ about
    {"slug": "about-us",
     "title": "About us | Cannabis Clinic Cardiff",
     "desc": "Cannabis Clinic Cardiff is a small, award-winning medical cannabis clinic in Barry, South Wales, founded in 2021 by Dr Dave Howells and Sam Ashton. Registered with HIW.",
     "eyebrow": "About us", "h1": "A small clinic with a big heart",
     "lead": "Founded in South Wales in 2021. Today we see patients all over the UK, by video, with the same personal care from your first call.",
     "body": """
<img src="img/founders.jpg" alt="Dr Dave Howells and Sam Ashton, founders" style="border-radius:18px;margin-bottom:8px">
<h2>Our story</h2>
<p>Cannabis Clinic Cardiff was founded in 2021 by husband and wife Dr Dave Howells and Sam Ashton. They wanted it to be easier and kinder for people to get help from a specialist doctor, without feeling judged.</p>
<p>We are a small team in Barry, South Wales. You speak to the same people each time, so you never have to start again from the beginning.</p>
<div class="chips"><span>Supporting choice</span><span>Giving respect</span><span>Compassion and kindness</span></div>
<h2>Our team</h2>
<div class="profile"><img src="img/dave.jpg" alt="Dr Dave Howells"><div><h3 style="margin-top:0">Dr Dave Howells</h3><p class="muted">Consultant Psychiatrist and co-founder. Over 20 years in mental health. Doctor of the Year, Cannabis Industry Awards 2026.</p><p><a href="drdavehowells.html">More about Dave →</a></p></div></div>
<div class="profile"><img src="img/sam.jpg" alt="Sam Ashton"><div><h3 style="margin-top:0">Sam Ashton</h3><p class="muted">Chief Executive and co-founder. Best Customer Service, Cannabis Industry Awards 2026.</p><p><a href="samashton.html">More about Sam →</a></p></div></div>
<p><b>Celyn</b>, Executive Assistant, is usually the first person you'll speak to. Celyn guides you through every step.</p>
<h2>Regulated and registered</h2>
<ul>
  <li>Registered with Healthcare Inspectorate Wales (HIW), registration number HIW/00944.</li>
  <li>Cannabis Clinic Cardiff is a trading name of Canna Clinic Ltd, company number 13752555.</li>
  <li>Registered office: The Nave, Romilly Quarter, Porthkerry Road, Barry CF62 7BA. This is not a clinic you can visit: all appointments are by video.</li>
</ul>
<h2>Part of the community</h2>
<p>We live and work in South Wales. You'll find us at local events, talking to people about how medical cannabis care works.</p>
<img src="img/community-team.jpg" alt="The Cannabis Clinic Cardiff team at a community event" style="border-radius:18px;margin-top:16px">
"""},

    # ------------------------------------------------------------ Dave
    {"slug": "drdavehowells",
     "title": "Dr Dave Howells, Consultant Psychiatrist | Cannabis Clinic Cardiff",
     "desc": "Dr Dave Howells MBBCh PgDip MSc MRCPsych is a consultant psychiatrist with over 20 years in mental health, co-founder of Cannabis Clinic Cardiff and Doctor of the Year 2026.",
     "eyebrow": "Our team", "h1": "Dr Dave Howells", "crumb": '<a href="about-us.html">About us</a> &rsaquo; Dr Dave Howells',
     "lead": "Consultant Psychiatrist and co-founder. The doctor you see, every time.",
     "body": """
<div class="profile"><img src="img/dave.jpg" alt="Dr Dave Howells"><div><p class="answer" style="margin:0"><b>MBBCh, PgDip, MSc, MRCPsych.</b> Over 20 years in mental health. Doctor of the Year at the Cannabis Industry Awards 2026.</p></div></div>
<h2>About Dave</h2>
<p>Dave qualified as a doctor in Cardiff in 2001. He has worked in mental health for over 20 years, and has specialised in old age psychiatry since 2007. He has worked as a consultant psychiatrist in the NHS.</p>
<p>He is also a Second Opinion Appointed Doctor (SOAD) for Healthcare Inspectorate Wales.</p>
<p>Dave co-founded Cannabis Clinic Cardiff in 2021. He reads every patient's records himself, and he is the doctor you talk to at your first appointment and your reviews.</p>
<h2>Training in cannabis-based medicines</h2>
<p>Dave has had extensive training in cannabis-based medicines, including with Dr Ethan Russo, and holds the MD Certificate of Advanced Cannabis Pharmacology and Therapeutics.</p>
<h2>Memberships</h2>
<ul>
  <li>Royal College of Psychiatrists</li>
  <li>UK Medical Cannabis Clinicians Society</li>
  <li>Society of Cannabis Clinicians</li>
  <li>Association of Cannabinoid Specialists</li>
  <li>British Association for Psychopharmacology</li>
</ul>
<p style="margin-top:18px">%s</p>
""" % ph("GMC number and link to the GMC register: to add")},

    # ------------------------------------------------------------ Sam
    {"slug": "samashton",
     "title": "Sam Ashton, Chief Executive | Cannabis Clinic Cardiff",
     "desc": "Sam Ashton is Chief Executive and co-founder of Cannabis Clinic Cardiff, and won Best Customer Service at the Cannabis Industry Awards 2026.",
     "eyebrow": "Our team", "h1": "Sam Ashton", "crumb": '<a href="about-us.html">About us</a> &rsaquo; Sam Ashton',
     "lead": "Chief Executive and co-founder. Sam started the clinic to make this kind of care kinder and easier to get.",
     "body": """
<div class="profile"><img src="img/sam.jpg" alt="Sam Ashton"><div><p class="answer" style="margin:0"><b>Chief Executive and co-founder.</b> Best Customer Service at the Cannabis Industry Awards 2026.</p></div></div>
<h2>About Sam</h2>
<p>Sam co-founded Cannabis Clinic Cardiff in 2021 with her husband, Dr Dave Howells. She knows what it is like to be a patient, and she wanted people to be able to get specialist advice without feeling judged.</p>
<p>Before the clinic, Sam spent many years in hospitality and tourism, running teams and looking after customers. She brings that same care to every patient.</p>
<p>Sam speaks regularly at industry events and conferences, and campaigns for fair access for patients.</p>
<p style="margin-top:18px">%s</p>
""" % ph("Sam to check this wording")},

    # ------------------------------------------------------------ GAP
    {"slug": "growaccessproject",
     "title": "Grow Access Project | Cannabis Clinic Cardiff",
     "desc": "The Grow Access Project offers discounted medicine to eligible patients, including people on means-tested benefits or PIP, UK veterans, students and Blue Light Card holders.",
     "eyebrow": "Fees", "h1": "Grow Access Project", "crumb": '<a href="prices.html">Fees</a> &rsaquo; Grow Access Project',
     "lead": "Lower-cost medicine for people who need it most.",
     "body": """
<p class="answer"><b>In short:</b> if you are on certain benefits, a UK veteran, a student or have a Blue Light Card, you may be able to get discounted medicine through the Grow Access Project.</p>
<h2>Who can join?</h2>
<ul>
  <li>People getting means-tested benefits or PIP</li>
  <li>UK veterans</li>
  <li>Blue Light Card holders</li>
  <li>University students</li>
</ul>
<p>You'll need proof, such as a benefits letter or your card.</p>
<h2>How does it work?</h2>
<p>The Grow Access Project is run by Grow Group. Eligible patients can get a range of medicines at a discount, when they use Pharmacy Space as their pharmacy.</p>
<p>It's your choice. You can still use any pharmacy you like. The discount only applies at Pharmacy Space.</p>
<p>Our fees for consultations and reviews stay the same. See <a href="prices.html">our fees</a>.</p>
<p>Find out more on the <a href="https://www.growgroupplc.com" rel="noopener">Grow Group website</a>. %s</p>
""" % ph("Check the link and current scheme details")},

    # ------------------------------------------------------------ FAQ
    {"slug": "faq",
     "title": "FAQs | Cannabis Clinic Cardiff",
     "desc": "Plain answers to common questions about medical cannabis and Cannabis Clinic Cardiff: is it legal, cost, GP referral, records, driving, work and pharmacies.",
     "eyebrow": "FAQs", "h1": "Questions people ask us",
     "lead": "Can't see your question? Ask us on the free 10-minute chat.",
     "body": """
<h2>Getting started</h2>
<details open><summary>Is medical cannabis legal in the UK?</summary><p>Yes. Since November 2018, specialist doctors in the UK can prescribe cannabis-based medicines when they think it is right for a patient. <a href="legal-safety.html">More on the law</a>.</p></details>
<details><summary>Do I need a referral from my GP?</summary><p>No. You can come straight to us. We do need a summary of your GP records, and we help you get it.</p></details>
<details><summary>Can I get it on the NHS?</summary><p>For mental health conditions, it is very rarely prescribed on the NHS. Most people who are prescribed it go to a private clinic like ours.</p></details>
<details><summary>Do I have to travel to Barry?</summary><p>No. You see the doctor by video, wherever you are in the UK. There is no clinic to visit.</p></details>
<details><summary>What happens on the free chat?</summary><p>A 10-minute phone call with our team. We answer your questions and explain the steps. No pressure, and nothing to pay.</p></details>
<details><summary>What records do I need?</summary><p>A summary of your GP records. In England you can get it from the NHS App, in Wales from the NHS Wales App. <a href="how-it-works.html">See how</a>.</p></details>
<details><summary>How long does it take?</summary><p>Most of the time depends on how quickly your records arrive. Once we have them, we book your appointment with Dr Howells. %s</p></details>

<h2>Cost</h2>
<details><summary>How much does it cost?</summary><p>The chat is free. Your first consultation is £250, refunded in full if you are not prescribed. Then it's £33.33 a month for reviews and repeat prescriptions. <a href="prices.html">See our fees</a>.</p></details>
<details><summary>Is the medicine included?</summary><p>No. You pay for your medicine at the pharmacy. You choose the pharmacy, so you can compare prices.</p></details>
<details><summary>Is there help with costs?</summary><p>If you are on certain benefits, a UK veteran, a student or have a Blue Light Card, the <a href="growaccessproject.html">Grow Access Project</a> may help.</p></details>

<h2>Your appointment</h2>
<details><summary>Will I definitely get a prescription?</summary><p>No. The doctor decides after reading your records and talking to you. Sometimes another treatment is a better choice, and he will tell you if so.</p></details>
<details><summary>Will I see the same doctor each time?</summary><p>Yes. You see Dr Howells at your first appointment and at your reviews.</p></details>
<details><summary>Which pharmacy will my prescription go to?</summary><p>The one you choose. We don't own a pharmacy and we don't make money from your medicine. You can change pharmacy whenever you like.</p></details>

<h2>Everyday life</h2>
<details><summary>Can I drive?</summary><p>It depends on your medicine. THC can affect your driving, and there is a legal limit. Talk to Dr Howells before you drive. <a href="legal-safety.html">More on driving</a>.</p></details>
<details><summary>What about drug tests at work?</summary><p>A test may pick up cannabis. Tell your employer about your prescription before a test, and talk to us if you are worried.</p></details>
<details><summary>Can I take it abroad?</summary><p>Laws are very different in other countries. We advise not taking it abroad unless you really need to, and only after checking the law everywhere you'll travel through.</p></details>
""" % ph("Typical time from enquiry to appointment: clinic to confirm")},

    # ------------------------------------------------------------ contact
    {"slug": "contact",
     "title": "Contact us | Cannabis Clinic Cardiff",
     "desc": "Check if Cannabis Clinic Cardiff can help you. Leave your name and number for a free 10-minute chat, or call 07450 420 420. Video appointments across the UK.",
     "eyebrow": "Start here", "h1": "Check if we can help you",
     "lead": "Leave your name and number. We call you for a free 10-minute chat. No pressure, and nothing to pay.",
     "full": True, "no_band": True, "no_hero": True,
     "body": """
<section class="chat" style="padding-top:40px">
  <div class="wrap grid">
    <div>
      <div class="crumbs"><a href="index.html">Home</a> &rsaquo; Check if we can help you</div>
      <div class="eyebrow" style="color:var(--leaf-2)">Start here</div>
      <h1 style="font-size:clamp(34px,5vw,52px)">Check if we can help you</h1>
      <p class="lead">Leave your name and number. A real person from our team calls you for a free 10-minute chat. No pressure, and nothing to pay.</p>
      <ul class="ticks" style="margin-top:22px"><li>Free, no pressure</li><li>No GP referral needed</li><li>See the doctor by video</li><li>You choose your pharmacy</li></ul>
    </div>
    <form onsubmit="event.preventDefault();alert('Design preview only: this form is not connected yet.')">
      <label>First name<input required autocomplete="given-name"></label>
      <label>Mobile number<input required type="tel" autocomplete="tel"></label>
      <label>Email (optional)<input type="email" autocomplete="email"></label>
      <label>Best time to call<select><option>Morning</option><option>Afternoon</option><option>Any time</option></select></label>
      <label>How did you hear about us?<select><option>Google</option><option>Facebook or Instagram</option><option>A friend or family member</option><option>My GP or another professional</option><option>An AI tool like ChatGPT</option><option>Other</option></select></label>
      <label class="consent"><input type="checkbox" required> I'm happy for Cannabis Clinic Cardiff to call me. See our <a href="privacypolicy.html">privacy notice</a>.</label>
      <button class="btn btn-leaf" type="submit">Call me back</button>
    </form>
  </div>
  <div class="wrap">
    <p class="lead" style="margin-top:28px"><a class="btn btn-leaf only-phone" href="%s" style="margin:0 8px 12px 0">Text us instead</a><br class="only-phone">Rather talk now? Call <a href="%s" style="color:#fff;font-weight:800">%s</a> or email <a href="mailto:info@cannabiscliniccardiff.co.uk" style="color:#fff;font-weight:800">info@cannabiscliniccardiff.co.uk</a></p>
    <p class="tiny">%s</p>
  </div>
</section>
<section class="page-body"><div class="wrap">
  <div class="callout"><b>We are a video clinic.</b> There is no clinic to visit. You see Dr Howells by video, wherever you are in the UK. Our registered office is in Barry, South Wales.</div>
  <p style="margin-top:18px">Healthcare professional? See <a href="referrals.html" style="font-weight:800;color:var(--forest)">how to refer a patient</a>.</p>
  %s
</div></section>
""" % (SMS, TEL, PHONE, "Lines are open Monday to Friday, 9am to 5pm. Leave your details any time and we call you back on the next working day. " + ph("Form to be connected to the clinic's enquiry form at launch"), CRISIS)},

    # ------------------------------------------------------------ referrals
    {"slug": "referrals",
     "title": "Referrals for healthcare professionals | Cannabis Clinic Cardiff",
     "desc": "How patients and healthcare professionals can refer to Cannabis Clinic Cardiff for a specialist mental health assessment for cannabis-based medicinal products.",
     "eyebrow": "Referrals", "h1": "Referring a patient",
     "lead": "Patients can refer themselves. Healthcare professionals are welcome to refer, or to talk to us first.",
     "body": """
<p class="answer"><b>In short:</b> patients don't need a referral. Professionals can refer through our contact form, by email or by phone. Please include the diagnosis, treatments tried and relevant history.</p>
<h2>Patients</h2>
<p>You can come straight to us. <a href="contact.html">Leave your details</a>, email <a href="mailto:info@cannabiscliniccardiff.co.uk">info@cannabiscliniccardiff.co.uk</a> or call <a href="%s">%s</a>. We'll talk you through the process and check if we can help.</p>
<h2>Healthcare professionals</h2>
<p>If you have clinical responsibility for a patient with a mental health condition, you are welcome to call us first to talk about whether an assessment may be suitable.</p>
<h3>What to include in a referral</h3>
<ul>
  <li>The primary mental health diagnosis</li>
  <li>Treatments and therapies already tried</li>
  <li>Past medical, psychiatric and medication history, including sensitivities, and any illicit or over-the-counter drug use</li>
</ul>
<p>Meeting the criteria for an assessment does not guarantee a prescription for a cannabis-based medicinal product.</p>
""" % (TEL, PHONE)},

    # ------------------------------------------------------------ medical cannabis
    {"slug": "medical-cannabis",
     "title": "What is medical cannabis? | Cannabis Clinic Cardiff",
     "desc": "Medical cannabis in the UK explained simply: what it is, who can prescribe it, the forms it comes in, how it differs from CBD shop products, and what it costs.",
     "eyebrow": "The basics", "h1": "What is medical cannabis?",
     "lead": "Plain answers to the questions people ask most, before they speak to a doctor.",
     "body": """
<p class="answer"><b>In short:</b> medical cannabis means medicines made from the cannabis plant, prescribed by a specialist doctor. It has been legal on prescription in the UK since November 2018. It is made to medical standards and supplied by a pharmacy.</p>
<h2>Is it legal?</h2>
<p>Yes, on prescription. Since 1 November 2018, specialist doctors in the UK can prescribe cannabis-based medicines. Only doctors on the GMC specialist register can make the decision to prescribe.</p>
<h2>What are cannabis-based medicines?</h2>
<p>They are medicines made from the cannabis plant. Doctors often call them CBMPs (cannabis-based medicinal products). Most contain THC, CBD or both. These are two of the natural substances in the plant.</p>
<p>Most are not licensed medicines in the UK. That's why they can only be prescribed by a specialist, when licensed treatments haven't helped enough.</p>
<h2>What forms do they come in?</h2>
<ul>
  <li><b>Oils</b>, taken by mouth.</li>
  <li><b>Dried flower</b>, used with a medical vaporiser. Smoking is not allowed.</li>
</ul>
<p>Your doctor decides with you what, if anything, is right for you, and explains how to use it safely.</p>
<h2>Is it the same as CBD from a shop?</h2>
<p>No. Shop CBD products are not prescribed and are not made to the same medical standards. Prescribed medicines are made to strict quality standards and supplied by a registered pharmacy.</p>
<h2>How do I get a prescription?</h2>
<p>You see a specialist doctor, usually at a private clinic. At Cannabis Clinic Cardiff, that's Dr Howells, a consultant psychiatrist, by video. <a href="how-it-works.html">See how it works</a>.</p>
<h2>How much does it cost?</h2>
<p>There are two parts: the clinic's fees for appointments, and the medicine itself, paid at the pharmacy. With us, you choose the pharmacy, so you can compare prices. <a href="prices.html">See our fees</a>.</p>
<p>Read more about <a href="legal-safety.html">the law, safety and side effects</a>.</p>
<p>%s</p>
""" % ph("Dr Howells to review")},

    # ------------------------------------------------------------ legal & safety
    {"slug": "legal-safety",
     "title": "Is medical cannabis legal and safe? | Cannabis Clinic Cardiff",
     "desc": "The law on prescribed medical cannabis in the UK, driving, work, travel, storage, side effects and who should not use it. Plain answers from Cannabis Clinic Cardiff.",
     "eyebrow": "Legal and safety", "h1": "Is it legal and safe?",
     "lead": "What the law says, and how to use a prescribed medicine safely in everyday life.",
     "body": """
<p class="answer"><b>In short:</b> yes, it is legal when it is prescribed to you and you use it as your doctor tells you. Like any medicine it can have side effects, and THC can affect your driving. Dr Howells goes through all of this with you.</p>
<h2>The law</h2>
<ul>
  <li>Your medicine is legal when it is prescribed to you and used as your doctor directs.</li>
  <li>Keep it in the pharmacy packaging, so it is clear it is prescribed.</li>
  <li>Only you can use it. Giving it to anyone else is a criminal offence.</li>
  <li>If it is lost or stolen, tell the police and let us know. Lost medicine is not usually replaced.</li>
  <li>If the police stop you, stay calm and explain you have a prescription. Not every officer has met a patient before. We can help if you have any problems.</li>
</ul>
<h2>Driving</h2>
<p>CBD on its own does not affect driving. THC can. There is a legal limit for THC in your blood, and it is easy to go over it. If you drive, talk to Dr Howells before you start.</p>
<h2>Work</h2>
<ul>
  <li>Never put yourself or others at risk at work, especially in safety-critical jobs.</li>
  <li>Workplace drug tests may pick up cannabis. Tell your employer about your prescription before a test.</li>
  <li>If you're worried, talk to us and your occupational health team.</li>
</ul>
<h2>Travel abroad</h2>
<p>Laws are very different around the world. We advise not taking your medicine abroad unless you really need to, and only after checking the law in every country you'll pass through.</p>
<h2>Using it in public and storing it</h2>
<ul>
  <li>You can use a vaporiser where vaping is allowed. Please be considerate of others.</li>
  <li>Before a big event or venue, let them know about your prescribed medicine.</li>
  <li>Store it securely, away from children and pets, somewhere cool and out of sunlight.</li>
</ul>
<h2>Side effects</h2>
<p>Side effects are usually milder with CBD and stronger with THC. The most common are a dry mouth, dizziness and feeling sleepy. Less often, people feel anxious, sick or paranoid. Rarely, THC can cause psychosis, and long-term heavy use can cause severe sickness.</p>
<p>Dr Howells starts with a low amount and increases slowly, to keep side effects to a minimum.</p>
<h2>Who should not use it</h2>
<ul>
  <li>People who are pregnant or breastfeeding.</li>
  <li>People who have had psychosis, or have a close family member who has, should not use THC.</li>
  <li>Some heart, stroke and liver conditions need extra care.</li>
</ul>
<p>Cannabis-based medicines can interact with other medicines. Dr Howells checks everything you take before he prescribes.</p>
<p>%s</p>
""" % ph("Dr Howells to review")},

    # ------------------------------------------------------------ legal placeholders
    {"slug": "privacypolicy", "title": "Privacy policy | Cannabis Clinic Cardiff",
     "desc": "How Cannabis Clinic Cardiff collects, uses and protects your personal information.",
     "eyebrow": "Legal", "h1": "Privacy policy", "lead": "How we collect, use and protect your information.",
     "body": "<p>%s</p><p>Until then, read the <a href=\"https://www.cannabiscliniccardiff.co.uk/privacypolicy\">current privacy policy</a>.</p>" % ph("The clinic's current privacy policy is copied across word for word at launch")},
    {"slug": "policy", "title": "Policies | Cannabis Clinic Cardiff",
     "desc": "Cannabis Clinic Cardiff's policies, including data governance and our zero tolerance policy.",
     "eyebrow": "Legal", "h1": "Our policies", "lead": "How we look after your records, and how we expect everyone to be treated.",
     "body": "<p>%s</p><p>Until then, read the <a href=\"https://www.cannabiscliniccardiff.co.uk/policy\">current policies</a>.</p>" % ph("The current GDPR data governance and zero tolerance policies are copied across word for word at launch")},
    {"slug": "complaints-policy", "title": "Complaints policy | Cannabis Clinic Cardiff",
     "desc": "How to make a complaint to Cannabis Clinic Cardiff and what happens next.",
     "eyebrow": "Legal", "h1": "Complaints policy", "lead": "If something has gone wrong, we want to hear about it and put it right.",
     "body": "<p>%s</p><p>Until then, read the <a href=\"https://www.cannabiscliniccardiff.co.uk/complaints-policy\">current complaints policy</a>.</p>" % ph("The clinic's current complaints policy is copied across word for word at launch")},
]
