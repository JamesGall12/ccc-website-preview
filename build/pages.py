"""Page text for the Cannabis Clinic Cardiff preview site.

Rules used throughout (from the website plan, Nov 2026; tightened 10 Dec 2026):
- Words a 12-year-old can follow. Short sentences, one idea each.
- Everyday words. If a medical word has to stay, explain it once in brackets.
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
SMS = "sms:+447450420420?&body=Hi%20Cannabis%20Clinic%20Cardiff%2C%20I%27ve%20just%20seen%20your%20website%20and%20I%27d%20like%20to%20find%20out%20if%20you%20can%20help%20me."

# ---------------------------------------------------------------- home
_home = open(os.path.join(os.path.dirname(__file__), "home_main.html")).read()
NAV_HOME_MAIN = _home

# ---------------------------------------------------------------- shared bits
CRISIS = """<div class="callout warn"><b>Need help right now?</b> We are not an emergency service. In an emergency, call 999. For urgent mental health help, call NHS 111 and choose option 2. Samaritans are free, day or night, on 116 123.</div>"""


def condition_page(slug, name, what, usual, extra=""):
    low = name if name in ("ADHD", "PTSD") else name.lower()
    return {
        "slug": slug,
        "title": "%s and medical cannabis | Cannabis Clinic Cardiff" % name,
        "desc": "%s: what it is, how it is usually treated in the UK, and when a specialist doctor may look at medical cannabis. Plain answers from Cannabis Clinic Cardiff." % name,
        "eyebrow": "What we help with",
        "h1": "%s and medical cannabis" % name,
        "crumb": '<a href="conditions.html">What we help with</a> &rsaquo; %s' % name,
        "lead": "What %s is, how it is usually treated, and where medical cannabis fits." % low,
        "body": """
<p class="answer"><b>In short:</b> in the UK, a specialist doctor can prescribe medical cannabis for %s. But only if the usual treatments haven't helped enough. It is not the first thing doctors try. Dr Howells reads your records and decides with you.</p>
%s
<h2>What is %s?</h2>
%s
<h2>How is it usually treated?</h2>
%s
<h2>Where does medical cannabis fit?</h2>
<p>Medical cannabis is not an approved (licensed) medicine for %s in the UK. So a specialist can only prescribe it if the usual treatments haven't worked well enough, or you couldn't take them.</p>
<p>There isn't much research yet. There are some small studies, but not the big ones doctors would like. So Dr Howells looks at each person on their own. He talks you through the good and bad points before anything is decided.</p>
<p>He may decide something else is better for you. If so, he will tell you.</p>
%s
<h2>What happens if you come to us?</h2>
<ol>
  <li>You have a free 5-minute chat with our team.</li>
  <li>You send us a summary from your GP. We help you get it.</li>
  <li>Dr Howells reads it, then talks to you by video.</li>
  <li>If he prescribes, you pick the pharmacy. We check in with you about every 3 months.</li>
</ol>
<p>See <a href="eligibility.html">who we can see</a> and <a href="prices.html">our fees</a>.</p>
%s
<div class="reviewed">This is general information, not medical advice. Checked by Dr Dave Howells, Consultant Psychiatrist. %s</div>
""" % (low, ph("Draft for Dr Howells to review"), low, what, usual, low, extra, CRISIS, ph("Review date to add")),
    }


PAGES = [
    {"slug": "index", "title": "Cannabis Clinic Cardiff | Medical cannabis clinic, online across the UK",
     "desc": "Cannabis Clinic Cardiff is a small, friendly medical cannabis clinic. See a specialist doctor by video from anywhere in the UK. Free 5-minute chat first."},

    # ------------------------------------------------------------ prices
    {"slug": "prices",
     "title": "Fees | Cannabis Clinic Cardiff",
     "desc": "Our fees in plain words. Free 5-minute chat. £250 for your first appointment, all back if you are not prescribed. Then £33.33 a month for check-ins and repeat prescriptions.",
     "eyebrow": "Fees", "h1": "Our fees, with no surprises",
     "lead": "The first chat is free. You only pay when you book to see the doctor. You pay for your medicine separately, at a pharmacy you choose.",
     "ticks": ["Free 5-minute chat", "All your money back if not prescribed", "Repeat prescriptions included", "You choose your pharmacy"],
     "body": """
%s
<div class="price-cards">
  <div class="fee"><span class="tag">Start here</span><h3>Free chat</h3><div class="amt">Free</div><p>A 5-minute call with our team. We check if we can help and explain each step.</p></div>
  <div class="fee main"><h3>First appointment</h3><div class="amt">£250 <small style="color:#CFE3DA">one-off</small></div><p>A full video appointment with Dr Howells, a senior doctor for mental health. If he doesn't prescribe, you get all £250 back.</p></div>
  <div class="fee"><h3>Monthly plan</h3><div class="amt">£33.33 <small>a month</small></div><p>This covers your care after that:</p><ul><li>A 30-minute check-in with Dr Howells, about every 3 months</li><li>Your repeat prescriptions each month</li><li>Letters to your GP</li><li>Help from our team when you need it</li></ul></div>
  <div class="fee"><h3>Grow Access Project</h3><div class="amt" style="font-size:28px">Cheaper medicine</div><p>If you get certain benefits, are a UK veteran, a student or have a Blue Light Card, your medicine may cost less. <a href="growaccessproject.html">See who can join</a>.</p></div>
</div>

<h2>What about the medicine?</h2>
<p>Your medicine is not part of our fees. You pay for it at the pharmacy.</p>
<p>We don't own a pharmacy. We don't make money from your medicine. You pick the UK pharmacy we send your prescription to. So you can compare prices, and switch whenever you like.</p>
<p>The price depends on what you are prescribed and which pharmacy you use. We explain it on the chat.</p>

<h2>When do I pay?</h2>
<p>The chat is free. You pay £250 when you book your first appointment with the doctor. The monthly plan starts after that, but only if Dr Howells prescribes.</p>

<h2>Why do we cost a bit more than some clinics?</h2>
<ul>
  <li>You see the same doctor every time.</li>
  <li>You can use any pharmacy you like.</li>
  <li>Your appointment isn't rushed. Dr Howells goes through your options and makes a plan with you.</li>
  <li>Everything is in your own online account: prescriptions, letters and history.</li>
</ul>
<p style="margin-top:18px">%s</p>
""" % ('<p class="answer"><b>In short:</b> the chat is free. Your first appointment is £250, and you get it all back if you are not prescribed. Then it is £33.33 a month for check-ins and repeat prescriptions. You pay for medicine at the pharmacy you choose.</p>',
       ph("Fees, refund wording and when the monthly plan starts: Sam to confirm"))},

    # ------------------------------------------------------------ how it works
    {"slug": "how-it-works",
     "title": "How it works | Cannabis Clinic Cardiff",
     "desc": "Four simple steps, all online: tell us about you, a free 5-minute chat, send your GP records, then see Dr Howells by video. Then a check-in about every 3 months.",
     "eyebrow": "How it works", "h1": "Four simple steps, all online",
     "lead": "Our team helps you at every step. If you get stuck, we call you and help.",
     "full": True,
     "body": """
<section class="steps"><div class="wrap">
  <div class="step-grid">
    <div class="step"><h3>Tell us about you</h3><p>Leave your name and number. It takes 1 minute. No GP referral needed.</p></div>
    <div class="step"><h3>We call you</h3><p>A free 5-minute chat. We answer your questions and tell you honestly if we can help.</p></div>
    <div class="step"><h3>Send your GP records</h3><p>A summary from your GP. Most people get it from the NHS App in 5 minutes.</p></div>
    <div class="step"><h3>See the doctor</h3><p>Dr Howells reads your records. Then he talks to you by video, from your home.</p></div>
  </div>
  <div class="center"><a class="btn btn-leaf" href="contact.html">Start with step 1</a></div>
</div></section>

<section class="records" id="records"><div class="wrap grid">
  <div>
    <div class="eyebrow" style="color:var(--leaf-2)">Help with step 3</div>
    <h2>Stuck on your records? We'll help.</h2>
    <p>Most people get stuck here. Here is the quickest way. Or call us and we'll do it with you.</p>
  </div>
  <div class="rec-list">
    <div class="rec"><b>England</b><span>NHS App, then Your health, then GP health record</span></div>
    <div class="rec"><b>Wales</b><span>NHS Wales App, then your GP record summary</span></div>
    <div class="rec"><b>Scotland and Northern Ireland</b><span>Ask your GP surgery for your Summary Care Record</span></div>
  </div>
</div></section>

<section class="fees"><div class="wrap">
  <div class="head"><div class="eyebrow">After your first appointment</div><h2>We stay with you</h2><p>If Dr Howells prescribes, here is what happens next. If he doesn't, you get all £250 back.</p></div>
  <div class="fee-grid">
    <div class="fee main"><h3>You pick the pharmacy</h3><p>We send your prescription to any UK pharmacy you choose.</p></div>
    <div class="fee"><h3>Monthly repeats</h3><p>Repeat prescriptions every month. No extra charge.</p></div>
    <div class="fee"><h3>Check-ins every 3 months</h3><p>A video call with Dr Howells. The same doctor each time.</p></div>
    <div class="fee"><h3>Your own online account</h3><p>Prescriptions, letters and history in one place.</p></div>
  </div>
  <p style="margin-top:24px;font-size:17px"><a href="prices.html" style="font-weight:800;color:var(--forest)">See our fees</a> &nbsp;·&nbsp; <a href="eligibility.html" style="font-weight:800;color:var(--forest)">Who we can see</a></p>
</div></section>
"""},

    # ------------------------------------------------------------ eligibility
    {"slug": "eligibility",
     "title": "Who we can see | Cannabis Clinic Cardiff",
     "desc": "Who we can see: adults in the UK with a diagnosed mental health condition, or a condition like ADHD or autism, who have tried other treatment. Free 5-minute chat.",
     "eyebrow": "Who we can see", "h1": "Can I be seen here?",
     "lead": "Most people find out on the free 5-minute chat. Here is what we look for, so you know before you call.",
     "full": True,
     "body": """
<section class="fees"><div class="wrap">
  <div class="head"><div class="eyebrow">What we look for</div><h2>Four things</h2></div>
  <div class="fee-grid">
    <div class="fee"><h3>18 or over</h3><p>And you live in the UK.</p></div>
    <div class="fee"><h3>A diagnosis</h3><p>A doctor has told you that you have a condition like anxiety, ADHD or PTSD. <a href="conditions.html">See the list</a>.</p></div>
    <div class="fee"><h3>Tried other treatment</h3><p>Like talking therapy or other medicines, and they haven't helped enough.</p></div>
    <div class="fee"><h3>Your GP records</h3><p>A summary from your GP. <a href="how-it-works.html#records">We show you how</a>.</p></div>
  </div>
  <p style="margin-top:24px;font-size:17px"><b>You don't need a GP referral.</b> You can come straight to us.</p>
</div></section>

<section><div class="wrap" style="max-width:820px">
  <h2>When we may not be able to help</h2>
  <p style="margin-top:12px;color:var(--muted)">Tell us on the chat if you have ever had psychosis or schizophrenia. Or bipolar disorder with psychosis or mania. Or a stroke or heart attack in the last 3 months. Dr Howells will look at it himself.</p>
  <p style="margin-top:10px">%s</p>
  <h2 style="margin-top:40px">Will I definitely get a prescription?</h2>
  <p style="margin-top:12px;color:var(--muted)">No. Dr Howells decides after reading your records and talking to you. If he doesn't prescribe, you get all £250 back.</p>
  %s
</div></section>
""" % (ph("Wording: Dr Howells to confirm"), CRISIS)},

    # ------------------------------------------------------------ conditions hub
    {"slug": "conditions",
     "title": "What we help with | Cannabis Clinic Cardiff",
     "desc": "Cannabis Clinic Cardiff sees adults with mental health conditions and conditions like ADHD and autism, including anxiety, depression, PTSD and sleep problems.",
     "eyebrow": "What we help with", "h1": "Who is this clinic for?",
     "lead": "Adults with mental health conditions, or conditions like ADHD and autism, when the usual treatments haven't helped enough.",
     "body": """
<p class="answer"><b>In short:</b> Dr Howells is a senior doctor for mental health (a consultant psychiatrist). He sees adults who have been diagnosed with a mental health condition, or a condition like ADHD or autism, and have tried other treatment. We are not a pain clinic.</p>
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
  <li>Problems with drugs or alcohol</li>
  <li>Dementia</li>
  <li>Other mental health conditions where treatment hasn't helped</li>
</ul>
<p>%s</p>
<p>Being on this list doesn't mean you will get a prescription. Dr Howells decides with you, after reading your records.</p>
<h2>Not sure if your condition fits?</h2>
<p>Ask us. The chat is free. We will tell you honestly if we can help or not.</p>
""" % ph("List from Dr Howells, 26 Oct. To confirm before launch, and whether drugs or alcohol and dementia stay")},

    condition_page("adhd", "ADHD",
        "<p>ADHD stands for attention deficit hyperactivity disorder. People with ADHD can find it hard to focus, stay organised or sit still. They may act before they think. Many adults only find out they have it later in life.</p>",
        "<p>In the UK, ADHD is usually treated with advice and support, talking therapy and medicines. The medicines include methylphenidate, lisdexamfetamine and atomoxetine. An ADHD specialist plans the treatment, using the NHS rules (called NICE guidance).</p>"),
    condition_page("anxiety", "Anxiety",
        "<p>Everyone worries sometimes. With an anxiety disorder, the worry is strong and doesn't go away. It gets in the way of daily life, like sleep, work and friendships. It can also make your body feel things, like a racing heart.</p>",
        "<p>In the UK, the first treatment is usually talking therapy, such as CBT (cognitive behavioural therapy), and self-help. Doctors also often use medicines, such as SSRIs. These are a type of antidepressant. Your GP can send you to NHS talking therapies.</p>"),
    condition_page("ptsd", "PTSD",
        "<p>PTSD stands for post-traumatic stress disorder. It can start after something very scary or upsetting happens. People may relive it, have nightmares, feel on edge, or stay away from things that remind them of it. Complex PTSD can follow something hard that went on for a long time.</p>",
        "<p>In the UK, the first treatment is usually talking therapy that focuses on what happened. Examples are trauma-focused CBT and EMDR. Some people are also offered medicines, such as some antidepressants.</p>"),

    # ------------------------------------------------------------ about
    {"slug": "about-us",
     "title": "About us | Cannabis Clinic Cardiff",
     "desc": "Cannabis Clinic Cardiff is a small, award-winning medical cannabis clinic in Barry, South Wales, started in 2021 by Dr Dave Howells and Sam Ashton. Registered with HIW.",
     "eyebrow": "About us", "h1": "A small clinic with a big heart",
     "lead": "Started in South Wales in 2021. Now we see people all over the UK, by video. You get the same friendly care from your first call.",
     "body": """
<img src="img/founders.jpg" alt="Dr Dave Howells and Sam Ashton, founders" style="border-radius:18px;margin-bottom:8px">
<h2>Our story</h2>
<p>Husband and wife Dr Dave Howells and Sam Ashton started Cannabis Clinic Cardiff in 2021. They wanted it to be easier and kinder to get help from a specialist doctor, without being judged.</p>
<p>We are a small team in Barry, South Wales. You talk to the same people each time, so you never have to start again.</p>
<p>In 2026, Dave was named Doctor of the Year and Sam won Best Customer Service at the Cannabis Council awards.</p>
<h2>Our team</h2>
<div class="profile"><img src="img/dave.jpg" alt="Dr Dave Howells"><div><h3 style="margin-top:0">Dr Dave Howells</h3><p class="muted">A senior doctor for mental health (consultant psychiatrist) and co-founder. Over 20 years in mental health. Doctor of the Year, Cannabis Industry Awards 2026.</p><p><a href="drdavehowells.html">More about Dave →</a></p></div></div>
<div class="profile"><img src="img/sam.jpg" alt="Sam Ashton"><div><h3 style="margin-top:0">Sam Ashton</h3><p class="muted">Chief Executive and co-founder. Best Customer Service, Cannabis Industry Awards 2026.</p><p><a href="samashton.html">More about Sam →</a></p></div></div>
<div class="profile"><img src="img/celyn.jpg" alt="Celyn, Executive Assistant"><div><h3 style="margin-top:0">Celyn</h3><p class="muted">Executive Assistant.</p><p>Celyn is usually the first person you'll talk to. She helps you through each step.</p></div></div>
<h2>Checked and registered</h2>
<ul>
  <li>We are registered with the health regulator in Wales, Healthcare Inspectorate Wales (HIW). Our number is HIW/00944.</li>
  <li>Cannabis Clinic Cardiff is a trading name of Canna Clinic Ltd, company number 13752555.</li>
  <li>Registered office: The Nave, Romilly Quarter, Porthkerry Road, Barry CF62 7BA. You can't visit us here. All appointments are by video.</li>
</ul>
<h2>Part of the community</h2>
<p>We live and work in South Wales. You'll see us at local events, talking about how medical cannabis care works.</p>
<img src="img/community-team.jpg" alt="The Cannabis Clinic Cardiff team at a community event" style="border-radius:18px;margin-top:16px">
"""},

    # ------------------------------------------------------------ Dave
    {"slug": "drdavehowells",
     "title": "Dr Dave Howells, Consultant Psychiatrist | Cannabis Clinic Cardiff",
     "desc": "Dr Dave Howells MBBCh PgDip MSc MRCPsych is a consultant psychiatrist with over 20 years in mental health, co-founder of Cannabis Clinic Cardiff and Doctor of the Year 2026.",
     "eyebrow": "Our team", "h1": "Dr Dave Howells", "crumb": '<a href="about-us.html">About us</a> &rsaquo; Dr Dave Howells',
     "lead": "A senior doctor for mental health (consultant psychiatrist) and co-founder. He is the doctor you see, every time.",
     "body": """
<div class="profile"><img src="img/dave.jpg" alt="Dr Dave Howells"><div><p class="answer" style="margin:0"><b>MBBCh, PgDip, MSc, MRCPsych.</b> These are his medical qualifications. Over 20 years in mental health. Doctor of the Year, Cannabis Industry Awards 2026.</p></div></div>
<h2>About Dave</h2>
<p>Dave became a doctor in Cardiff in 2001. He has worked in mental health for over 20 years. Since 2007 he has focused on mental health in older people. He has worked as a consultant psychiatrist in the NHS.</p>
<p>He also gives second opinions for Healthcare Inspectorate Wales. This role is called a Second Opinion Appointed Doctor (SOAD).</p>
<p>Dave started Cannabis Clinic Cardiff with Sam in 2021. He reads every patient's records himself. He is the doctor you talk to at your first appointment and at every check-in.</p>
<h2>Training in medical cannabis</h2>
<p>Dave has done a lot of training in medical cannabis, including with Dr Ethan Russo, a well-known expert. He holds the MD Certificate of Advanced Cannabis Pharmacology and Therapeutics.</p>
<h2>Groups he belongs to</h2>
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
<div class="profile"><img src="img/sam.jpg" alt="Sam Ashton"><div><p class="answer" style="margin:0"><b>Chief Executive and co-founder.</b> Best Customer Service, Cannabis Industry Awards 2026.</p></div></div>
<h2>About Sam</h2>
<p>Sam started Cannabis Clinic Cardiff in 2021 with her husband, Dr Dave Howells. She knows what it is like to be a patient. She wanted people to get specialist advice without being judged.</p>
<p>Before the clinic, Sam spent many years in hospitality and tourism. She ran teams and looked after customers. She brings that same care to every patient.</p>
<p>Sam often speaks at events. She also campaigns for fairer access for patients.</p>
<p style="margin-top:18px">%s</p>
""" % ph("Sam to check this wording")},

    # ------------------------------------------------------------ GAP
    {"slug": "growaccessproject",
     "title": "Grow Access Project | Cannabis Clinic Cardiff",
     "desc": "The Grow Access Project offers cheaper medicine to some patients, including people on means-tested benefits or PIP, UK veterans, students and Blue Light Card holders.",
     "eyebrow": "Fees", "h1": "Grow Access Project", "crumb": '<a href="prices.html">Fees</a> &rsaquo; Grow Access Project',
     "lead": "Cheaper medicine for people who need it most.",
     "body": """
<p class="answer"><b>In short:</b> you may get cheaper medicine through the Grow Access Project if you get certain benefits, are a UK veteran, a student or have a Blue Light Card.</p>
<h2>Who can join?</h2>
<ul>
  <li>People on means-tested benefits (benefits based on your income) or PIP</li>
  <li>UK veterans</li>
  <li>Blue Light Card holders</li>
  <li>University students</li>
</ul>
<p>You'll need proof, like a benefits letter or your card.</p>
<h2>How does it work?</h2>
<p>The Grow Access Project is run by a company called Grow Group. If you can join, you get some medicines for less when you use Pharmacy Space as your pharmacy.</p>
<p>It's up to you. You can still use any pharmacy. But the discount only works at Pharmacy Space.</p>
<p>Our own fees stay the same. See <a href="prices.html">our fees</a>.</p>
<p>Find out more on the <a href="https://www.growgroupplc.com" rel="noopener">Grow Group website</a>. %s</p>
""" % ph("Check the link and current scheme details")},

    # ------------------------------------------------------------ FAQ
    {"slug": "faq",
     "title": "FAQs | Cannabis Clinic Cardiff",
     "desc": "Plain answers to common questions about medical cannabis and Cannabis Clinic Cardiff: is it legal, cost, GP referral, records, driving, work and pharmacies.",
     "eyebrow": "FAQs", "h1": "Questions people ask us",
     "lead": "Can't see your question? Ask us on the free 5-minute chat.",
     "body": """
<h2>Getting started</h2>
<details open><summary>Is medical cannabis legal in the UK?</summary><p>Yes. Since November 2018, specialist doctors in the UK can prescribe it, when they think it is right for you. <a href="legal-safety.html">More on the law</a>.</p></details>
<details><summary>Do I need a referral from my GP?</summary><p>No. You can come straight to us. We do need a summary of your GP records. We help you get it.</p></details>
<details><summary>Can I get it on the NHS?</summary><p>For mental health, the NHS very rarely prescribes it. Most people who get it go to a private clinic like ours.</p></details>
<details><summary>Do I have to travel to Barry?</summary><p>No. You see the doctor by video, wherever you are in the UK. There is no clinic to visit.</p></details>
<details><summary>What happens on the free chat?</summary><p>A 5-minute phone call with our team. We answer your questions and explain the steps. No pressure, and nothing to pay.</p></details>
<details><summary>What records do I need?</summary><p>A summary of your GP records. In England, you can get it from the NHS App. In Wales, from the NHS Wales App. <a href="how-it-works.html">See how</a>.</p></details>
<details><summary>How long does it take?</summary><p>It mostly depends on how fast your records come in. Once we have them, we book you in with Dr Howells. %s</p></details>

<h2>Cost</h2>
<details><summary>How much does it cost?</summary><p>The chat is free. Your first appointment is £250, and you get it all back if you are not prescribed. Then it is £33.33 a month for check-ins and repeat prescriptions. <a href="prices.html">See our fees</a>.</p></details>
<details><summary>Is the medicine included?</summary><p>No. You pay for your medicine at the pharmacy. You pick the pharmacy, so you can compare prices.</p></details>
<details><summary>Is there help with costs?</summary><p>If you get certain benefits, are a UK veteran, a student or have a Blue Light Card, the <a href="growaccessproject.html">Grow Access Project</a> may help.</p></details>

<h2>Your appointment</h2>
<details><summary>Will I definitely get a prescription?</summary><p>No. The doctor decides after reading your records and talking to you. Sometimes something else is a better choice. If so, he will tell you.</p></details>
<details><summary>Will I see the same doctor each time?</summary><p>Yes. You see Dr Howells at your first appointment and at every check-in.</p></details>
<details><summary>Which pharmacy will my prescription go to?</summary><p>The one you choose. We don't own a pharmacy. We don't make money from your medicine. You can switch pharmacy whenever you like.</p></details>

<h2>Everyday life</h2>
<details><summary>Can I drive?</summary><p>It depends on your medicine. THC (one of the natural substances in cannabis) can affect your driving, and there is a legal limit. Talk to Dr Howells before you drive. <a href="legal-safety.html">More on driving</a>.</p></details>
<details><summary>What about drug tests at work?</summary><p>A drug test may pick up cannabis. Tell your employer about your prescription before the test. Talk to us if you are worried.</p></details>
<details><summary>Can I take it abroad?</summary><p>Laws are very different in other countries. We'd say don't take it abroad unless you really have to. And first check the law in every country you will go through.</p></details>
""" % ph("Typical time from enquiry to appointment: clinic to confirm")},

    # ------------------------------------------------------------ contact
    {"slug": "contact",
     "title": "Contact us | Cannabis Clinic Cardiff",
     "desc": "Check if Cannabis Clinic Cardiff can help you. Leave your name and number for a free 5-minute chat, or call 07450 420 420. Video appointments across the UK.",
     "eyebrow": "Start here", "h1": "Check if we can help you",
     "lead": "Leave your name and number. We call you for a free 5-minute chat. No pressure, and nothing to pay.",
     "full": True, "no_band": True, "no_hero": True,
     "body": """
<section class="chat fade-dark" id="callback" style="padding-top:40px">
  <div class="wrap grid">
    <div>
      <div class="crumbs"><a href="index.html">Home</a> &rsaquo; Check if we can help you</div>
      <div class="eyebrow" style="color:var(--leaf-2)">Start here</div>
      <h1 style="font-size:clamp(34px,5vw,52px)">Check if we can help you</h1>
      <p class="lead">Leave your name and number. A real person from our team will get back to you for a free 5-minute chat. No pressure, and nothing to pay.</p>
      {{CONTACT_BUTTONS}}
      <ul class="ticks" style="margin-top:22px"><li>Free, no pressure</li><li>No GP referral needed</li><li>See the doctor by video</li><li>You choose your pharmacy</li></ul>
    </div>
    {{CALLBACK_FORM}}
  </div>
  <div class="wrap">
    <p class="tiny" style="margin-top:28px">Prefer email? <a href="mailto:info@cannabiscliniccardiff.co.uk" style="color:#fff;font-weight:800">info@cannabiscliniccardiff.co.uk</a>. %s</p>
  </div>
</section>
<section class="page-body"><div class="wrap">
  <div class="callout"><b>We are a video clinic.</b> There is no clinic to visit. You see Dr Howells by video, wherever you are in the UK. Our office is in Barry, South Wales.</div>
  <p style="margin-top:18px">Healthcare professional? See <a href="referrals.html" style="font-weight:800;color:var(--forest)">how to refer a patient</a>.</p>
  %s
</div></section>
""" % ("Our phones are open Monday to Friday, 9am to 5pm.", CRISIS)},

    # ------------------------------------------------------------ referrals
    {"slug": "referrals",
     "title": "Referrals for healthcare professionals | Cannabis Clinic Cardiff",
     "desc": "How patients and healthcare professionals can refer to Cannabis Clinic Cardiff for a specialist mental health assessment for cannabis-based medicinal products.",
     "eyebrow": "Referrals", "h1": "Referring a patient",
     "lead": "Patients can come to us themselves. Healthcare professionals can refer, or call us first.",
     "body": """
<p class="answer"><b>In short:</b> patients don't need a referral. Professionals can refer by our form, email or phone. Please tell us the diagnosis, the treatments tried and the relevant history.</p>
<h2>Patients</h2>
<p>You can come straight to us. <a href="contact.html">Leave your details</a>, email <a href="mailto:info@cannabiscliniccardiff.co.uk">info@cannabiscliniccardiff.co.uk</a> or call <a href="%s">%s</a>. We'll explain how it works and check if we can help.</p>
<h2>Healthcare professionals</h2>
<p>Do you look after a patient with a mental health condition? You are welcome to call us first, to talk about whether an assessment could suit them.</p>
<h3>What to include in a referral</h3>
<ul>
  <li>Their main mental health diagnosis</li>
  <li>The treatments and therapies they have tried</li>
  <li>Their medical, mental health and medicine history. Include any reactions to medicines, and any illegal drug or shop-bought medicine use.</li>
</ul>
<p>Meeting the criteria for an assessment doesn't guarantee a prescription for a cannabis-based medicine.</p>
""" % (TEL, PHONE)},

    # ------------------------------------------------------------ medical cannabis
    {"slug": "medical-cannabis",
     "title": "What is medical cannabis? | Cannabis Clinic Cardiff",
     "desc": "Medical cannabis in the UK explained simply: what it is, who can prescribe it, the forms it comes in, how it differs from CBD in shops, and what it costs.",
     "eyebrow": "The basics", "h1": "What is medical cannabis?",
     "lead": "Simple answers to the questions people ask most, before they talk to a doctor.",
     "body": """
<p class="answer"><b>In short:</b> medical cannabis means medicines made from the cannabis plant, prescribed by a specialist doctor. It has been legal on prescription in the UK since November 2018. It is made to medical standards and comes from a pharmacy.</p>
<h2>Is it legal?</h2>
<p>Yes, with a prescription. Since 1 November 2018, specialist doctors in the UK can prescribe it. Only doctors on the GMC specialist register (the official list of specialist doctors) can decide to prescribe.</p>
<h2>What are cannabis-based medicines?</h2>
<p>They are medicines made from the cannabis plant. Doctors sometimes call them CBMPs. Most contain THC, CBD or both. These are two of the natural substances in the plant.</p>
<p>Most are not approved (licensed) medicines in the UK. So only a specialist can prescribe them, and only when other treatments haven't helped enough.</p>
<h2>What forms do they come in?</h2>
<ul>
  <li><b>Oils</b>, that you swallow.</li>
  <li><b>Dried flower</b>, used with a medical vaporiser (a device that heats it). You are not allowed to smoke it.</li>
</ul>
<p>Your doctor decides with you what, if anything, is right for you. He explains how to use it safely.</p>
<h2>Is it the same as CBD from a shop?</h2>
<p>No. CBD from a shop is not prescribed. It is not made to the same medical standards. Prescribed medicines are made to strict standards and come from a registered pharmacy.</p>
<h2>How do I get a prescription?</h2>
<p>You see a specialist doctor, usually at a private clinic. Here, that's Dr Howells, by video. <a href="how-it-works.html">See how it works</a>.</p>
<h2>How much does it cost?</h2>
<p>There are two parts: our fees for appointments, and the medicine, which you pay for at the pharmacy. You pick the pharmacy, so you can compare prices. <a href="prices.html">See our fees</a>.</p>
<p>Read more about <a href="legal-safety.html">the law, safety and side effects</a>.</p>
<p>%s</p>
""" % ph("Dr Howells to review")},

    # ------------------------------------------------------------ legal & safety
    {"slug": "legal-safety",
     "title": "Is medical cannabis legal and safe? | Cannabis Clinic Cardiff",
     "desc": "The law on prescribed medical cannabis in the UK, driving, work, travel, storage, side effects and who should not use it. Plain answers from Cannabis Clinic Cardiff.",
     "eyebrow": "Legal and safety", "h1": "Is it legal and safe?",
     "lead": "What the law says, and how to use a prescribed medicine safely every day.",
     "body": """
<p class="answer"><b>In short:</b> yes, it is legal when it is prescribed to you and you use it the way your doctor says. Like any medicine, it can have side effects. THC can affect your driving. Dr Howells goes through all of this with you.</p>
<h2>The law</h2>
<ul>
  <li>Your medicine is legal when it is prescribed to you and you use it the way your doctor says.</li>
  <li>Keep it in the pharmacy packaging, so it is clear it is prescribed.</li>
  <li>Only you can use it. Giving it to anyone else is a crime.</li>
  <li>If it is lost or stolen, tell the police and tell us. Lost medicine usually isn't replaced.</li>
  <li>If the police stop you, stay calm. Explain that you have a prescription. Not every officer has met a patient before. We can help if there is a problem.</li>
</ul>
<h2>Driving</h2>
<p>CBD on its own doesn't affect driving. THC can. There is a legal limit for THC in your blood, and it is easy to go over it. If you drive, talk to Dr Howells first.</p>
<h2>Work</h2>
<ul>
  <li>Never put yourself or others at risk at work, especially if your job involves safety.</li>
  <li>Drug tests at work may pick up cannabis. Tell your employer about your prescription before a test.</li>
  <li>If you are worried, talk to us and to your work's health team (occupational health).</li>
</ul>
<h2>Travel abroad</h2>
<p>Laws are very different around the world. We'd say don't take your medicine abroad unless you really have to. And first check the law in every country you will go through.</p>
<h2>Using it in public, and keeping it safe</h2>
<ul>
  <li>You can use a vaporiser where vaping is allowed. Please think about the people around you.</li>
  <li>Going to a big event? Tell them about your medicine first.</li>
  <li>Keep it locked away from children and pets, somewhere cool and out of the sun.</li>
</ul>
<h2>Side effects</h2>
<p>Side effects are usually milder with CBD and stronger with THC. The most common are a dry mouth, feeling dizzy and feeling sleepy. Less often, people feel anxious, sick or paranoid.</p>
<p>In rare cases, THC can cause psychosis (losing touch with what is real). Using a lot for a long time can cause very bad sickness.</p>
<p>Dr Howells starts with a small amount and goes up slowly. This keeps side effects as low as possible.</p>
<h2>Who should not use it</h2>
<ul>
  <li>People who are pregnant or breastfeeding.</li>
  <li>People who have had psychosis, or whose close family has had it, should not use THC.</li>
  <li>Some heart, stroke and liver problems need extra care.</li>
</ul>
<p>Medical cannabis can mix badly with other medicines. Dr Howells checks everything you take before he prescribes.</p>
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
