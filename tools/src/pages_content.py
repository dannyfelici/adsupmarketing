"""Copy for the interior pages built by tools/build_pages.py.

Source: "AdsUp Website - Interior Page Drafts (Round 2)" doc. Use {R} for the
path back to the site root inside links. Text in <span class="todo"> shows
highlighted on staging as something still to confirm.
"""

TABLE_CSS = """
.ptable{width:100%;border-collapse:separate;border-spacing:0;margin:8px 0 18px;background:#fff;border:1px solid #ECE5D9;border-radius:18px;overflow:hidden}
.ptable th,.ptable td{text-align:left;padding:14px 18px;font-size:16px;border-bottom:1px solid #ECE5D9}
.ptable th{background:#F6F1E8;font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:#5E6880}
.ptable tr:last-child td{border-bottom:0}
.ptable td b{font-size:20px;letter-spacing:-.02em}
.steps{counter-reset:s;list-style:none;padding:0!important}
.steps li{counter-increment:s;position:relative;padding-left:48px;margin-bottom:16px}
.steps li:before{content:counter(s);position:absolute;left:0;top:2px;width:32px;height:32px;border-radius:50%;background:#FFEDE6;color:#E2603F;font-weight:800;font-size:15px;display:grid;place-items:center}
.chan{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:22px 0}
.chan div{background:#fff;border:1px solid #ECE5D9;border-radius:18px;padding:18px 20px}
.chan b{display:block;font-size:17px;margin-bottom:6px}
.chan p{font-size:15px;line-height:1.55;margin:0}
.chan .dot{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:8px}
@media (max-width:700px){.chan{grid-template-columns:1fr}}
"""

ADDICTION = {
    "path": "addiction-treatment-marketing/",
    "title": "Addiction Treatment Marketing & Rehab Advertising | AdsUp",
    "description": "Rehab advertising and addiction treatment marketing from former treatment center operators. SEO, PPC, local, and call tracking measured in admits.",
    "service_name": "Addiction treatment marketing",
    "crumbs": [("Addiction treatment marketing", None)],
    "eyebrow": "Addiction treatment marketing",
    "h1": 'Addiction treatment marketing that\'s measured in <span class="serif">admits</span>',
    "lede": "Addiction treatment marketing has one job: get the right person to call, and make sure someone's there to answer. Rehab advertising, SEO, your Google Business Profile, and call tracking are all parts of that one job, and they only work when they work together.",
    "proof": [("80", "websites managed across 9 states"), ("331", 'top-3 rankings for "near me" searches'), ("1 in 4", "calls come after hours")],
    "toc": [("channels", "Channels work together"), ("bd", "BD and digital"), ("phone", "The phone"), ("payer", "Payer mix and cost"), ("legit", "Getting approved"), ("first30", "The first 30 days"), ("who", "Who we work with")],
    "css": TABLE_CSS,
    "body": """    <section id="channels">
      <p>We ran business development, admissions, and contact centers for treatment programs before we started AdsUp. So we don't stop at clicks. We measure opportunities and admits, and we help you fix whatever stands between a call and an admission.</p>
      <h2>Your marketing channels aren't separate projects</h2>
      <p>Most treatment centers buy marketing one channel at a time: an SEO vendor, a PPC vendor, someone for the website. Each one reports its own numbers, and before long the channels are competing for credit instead of working together. That's counterproductive, and it hides what's actually producing admits.</p>
      <p>Channels don't function in a vacuum. Someone sees your ad, reads an article a week later, checks your reviews on Google, and finally types your name into the browser. We plan every channel as one strategy.</p>
      <div class="chan">
        <div><b><span class="dot" style="background:#22B07D"></span>Local SEO and Google Business Profile</b><p>Own your backyard first. It's usually the fastest lever, and the one most programs overlook.</p></div>
        <div><b><span class="dot" style="background:#6FA4F0"></span>SEO and content</b><p>Pages for every level of care, insurance, and the questions families ask, mapped to the stages of change. <a href="{R}services/seo/">More on SEO</a></p></div>
        <div><b><span class="dot" style="background:#F2A48E"></span>Paid search</b><p>Google and Microsoft Ads that capture people ready to call today while organic authority builds.</p></div>
        <div><b><span class="dot" style="background:#1F6FE0"></span>Website</b><p>A fast, compliant site that makes calling or verifying insurance easy, live in 14 days.</p></div>
        <div><b><span class="dot" style="background:#0E1A33"></span>Call tracking</b><p>CallTrackingMetrics ties every call to its source, so you can see which channels produce admits. <a href="{R}services/call-tracking-vob-detection/">More on call tracking</a></p></div>
      </div>
    </section>

    <section id="bd">
      <h2>Business development and digital belong together</h2>
      <p>Here's an opinion not everyone in the industry shares: business development and digital marketing should work together, not compete for the same budget. Referral relationships send people to your website to check you out. Your website and reviews make those referrals convert. When BD and digital share the same picture of what's working, both get stronger.</p>
      <p>Because we've done business development ourselves, we can speak both languages and help your team connect them.</p>
    </section>

    <section id="phone">
      <div class="callout">
        <h2>The phone is where marketing pays off, or doesn't</h2>
        <p>The most common reason a campaign "stops working" isn't the campaign. It's the phone. About 1 in 4 calls to our clients come after hours. If those calls go to voicemail, or the admissions process puts up roadblocks, no amount of advertising can produce admits.</p>
        <p>We've sat in the admissions seat, so we can help. We'll tell you when calls are being missed, listen for where callers drop off, and recommend fixes. That might be after-hours coverage, an AI phone agent, or a smoother path from first call to assessment. We see it as a partnership: we're responsible for bringing in the right calls, and we help you make the most of them.</p>
      </div>
    </section>

    <section id="payer">
      <h2>Your payer mix changes the math, not the traffic</h2>
      <p>Owners often assume a commercial program needs more marketing than a Medicaid program. In our experience, once a site grows, call volume looks similar across commercial, in-network, out-of-network, and Medicaid programs. What changes is how much of that pipeline you can admit. In-network and Medicaid programs can accept more of the callers who reach them, so they get more value from the same traffic.</p>
      <p>That's why a small commercial PHP in a competitive market can need a bigger budget than a Medicaid residential program. Here's what cost per admit typically looks like across our clients:</p>
      <table class="ptable">
        <thead><tr><th>Payer</th><th>Typical cost per admit</th></tr></thead>
        <tbody>
          <tr><td>Commercial, out of network</td><td><b>About $3,500</b></td></tr>
          <tr><td>Commercial, in network</td><td><b>About $2,250</b></td></tr>
          <tr><td>Medicaid or state funded</td><td><b>About $750</b></td></tr>
        </tbody>
      </table>
      <p>These are averages across AdsUp clients, not guarantees. New markets, seasonality, and competition all move them. To see what your numbers might look like, try the <a href="{R}tools/budget-planner/">census gap planner</a>.</p>
    </section>

    <section id="legit">
      <h2>Getting approved to advertise</h2>
      <p>Google and Microsoft require addiction treatment advertisers to be LegitScript certified before ads can run. We help clients get certified and keep their accounts compliant with healthcare ad policies, so your campaigns don't stall before they start.</p>
    </section>

    <section id="first30">
      <h2>What the first 30 days look like</h2>
      <p>We treat the first 30 days as a sprint, because if a campaign shows no performance gains in 60 days, we don't expect a client to stay. Here's what happens:</p>
      <ol class="steps">
        <li><strong>Connect your tech stack.</strong> We set up hosting, domain, Google Search Console, Google Analytics, Google Tag Manager, CallTrackingMetrics, and Google Ads, and make sure they talk to each other in a HIPAA-compliant way.</li>
        <li><strong>Set a baseline.</strong> We record where your calls, opportunities, and admits stand today, so we can measure every change against it.</li>
        <li><strong>Start with local.</strong> We build out your Google Business Profile and fix your name, address, and phone number across listings.</li>
        <li><strong>Check in often.</strong> Frequent touchpoints during onboarding build trust, set expectations, and catch problems early.</li>
      </ol>
      <p>Our goal is a measurable pipeline within 60 days, as long as your core assets, especially your Google Business Profile, are set up properly.</p>
    </section>

    <section id="who">
      <h2>Who we work with</h2>
      <p>Most of our clients are owner-operated programs, not corporate groups, although we work with both. Many have used another marketing vendor and felt ignored because their budget wasn't big enough. We work with detox, residential, PHP, IOP, and outpatient programs, and with commercial, Medicaid, and Medicare payers. Program size and budget don't decide whether we're a fit.</p>
      <p>What does decide it is the relationship. We work best with providers who treat us as a partner, not a vendor, and who are open to feedback in both directions.</p>
    </section>
""",
    "faq_title": "Addiction treatment marketing FAQs",
    "faqs": [
        ("What are effective marketing ideas for a rehab facility?", "Start with the basics most facilities skip: a fully built Google Business Profile with real photos and steady reviews, answering every call 24/7, separate pages for each level of care and insurance, and call tracking that shows which channels produce admits. Then add paid search for people ready to call today and content for families earlier in the process."),
        ("How much should a rehab spend on marketing?", 'It depends on your payer mix, market, and census goals more than on program size. Use the <a href="{R}tools/budget-planner/">census gap planner</a> for a starting range, then we\'ll refine it with your real call data.'),
        ("How fast will we see admits?", "Our goal is a measurable pipeline within 60 days, led by local search. Organic rankings usually take 3 to 6 months."),
        ("Do you work with Medicaid programs?", "Yes. Programs that other agencies overlook are often our best partners."),
        ("Can you work alongside our business development team?", "Yes. We think BD and digital should work together, and we've done both jobs."),
    ],
    "related": [
        ("services/seo/", "Addiction treatment SEO", "Local first, then content that earns authority"),
        ("services/call-tracking-vob-detection/", "Call tracking and VOB detection", "Know which calls became admits"),
        ("services/ppc/", "Rehab PPC", "Google Ads managed for admits"),
        ("behavioral-health-marketing/", "Behavioral health marketing", "For mental-health-primary programs"),
    ],
    "cta_h2": 'Ready to see what your marketing <span class="serif">should be producing?</span>',
    "cta_p": "Book a strategy call. We'll look at your channels, your calls, and your market, and tell you where the fastest admits are likely to come from.",
}

BEHAVIORAL = {
    "path": "behavioral-health-marketing/",
    "title": "Behavioral Health & Mental Health Marketing for Treatment Programs | AdsUp",
    "description": "Mental health marketing for PHP, IOP, and residential programs. Content that meets people where they are, local SEO first, and results measured in admits.",
    "service_name": "Behavioral health marketing",
    "crumbs": [("Behavioral health marketing", None)],
    "eyebrow": "Behavioral health marketing",
    "h1": 'Mental health marketing for treatment programs, <span class="serif">not solo practices</span>',
    "lede": "Most mental health marketing advice is written for private-practice therapists trying to fill a caseload. Running a PHP, IOP, or residential mental health program is a different business, with levels of care, insurance, admissions, and a census to keep up. Your marketing should reflect that.",
    "proof": None,
    "toc": [("different", "How MH search differs"), ("how", "How we market MH"), ("budget", "Budget and payer mix")],
    "css": TABLE_CSS,
    "body": """    <section id="different">
      <p>AdsUp is a behavioral health marketing agency built by people who worked inside treatment programs. We build websites, content, local search, and paid campaigns for mental health programs, and we measure them in opportunities and admits.</p>
      <h2>Mental health doesn't search like substance use</h2>
      <p>Substance use disorder tends to be more visible. It affects someone's ability to function and disrupts the whole household, so families often lead the search. Mental health conditions can be more subtle. They still affect someone's day-to-day life, but people arrive at very different points: some are naming what they feel for the first time, and some are comparing programs after a recommendation from their therapist.</p>
      <p>That means a mental health program's site needs a wider range of content than a rehab's:</p>
      <div class="chan">
        <div><b><span class="dot" style="background:#F2A48E"></span>Early-stage content</b><p>For people trying to understand what they're experiencing, such as signs of depression, how anxiety affects work, or when to seek more support.</p></div>
        <div><b><span class="dot" style="background:#6FA4F0"></span>Comparison content</b><p>For people weighing options, such as PHP or IOP, in person or virtual, and what insurance covers.</p></div>
        <div><b><span class="dot" style="background:#1F6FE0"></span>Ready-to-act content</b><p>For people deciding now, such as program pages, schedules, and what the first day looks like.</p></div>
        <div><b><span class="dot" style="background:#22B07D"></span>Content for loved ones</b><p>Especially for adolescent and young adult programs.</p></div>
      </div>
      <p>We map each page to the stages of change, so someone finds a page that fits where they are, not just a page asking them to call.</p>
    </section>

    <section id="how">
      <h2>How we market mental health programs</h2>
      <ul class="checks">
        <li><strong>Local SEO first.</strong> People want care close to home, especially for day programs. A fully built Google Business Profile for each location, with accurate services, is usually the fastest lever.</li>
        <li><strong>Clear levels of care.</strong> Separate pages for PHP, IOP, virtual IOP, and residential care, with schedules, admission requirements, and what to expect.</li>
        <li><strong>Trust signals.</strong> Named clinicians, clinical reviewers, accreditations, and licensing. Google holds mental health content to "Your Money or Your Life" standards, and so do families.</li>
        <li><strong>Messaging without fear.</strong> No guarantees, no scare tactics, and no urgency the situation doesn't call for. Just clear, warm information that makes calling feel safe.</li>
        <li><strong>Paid search where it fits.</strong> Campaigns for searches with clear intent, such as "PHP for anxiety near me," with landing pages built for calls.</li>
        <li><strong>Privacy-first tracking.</strong> Call tracking and analytics set up so no protected health information reaches ad platforms. <a href="{R}services/call-tracking-vob-detection/">More on HIPAA call tracking</a></li>
      </ul>
    </section>

    <section id="budget">
      <h2>Budget depends on your payer mix</h2>
      <p>In our experience, call volume looks similar across commercial, in-network, and Medicaid mental health programs once a site grows. What changes is how much of that pipeline you can admit. A commercial PHP in a competitive market can need a bigger budget than a Medicaid residential program. The <a href="{R}tools/budget-planner/">census gap planner</a> gives you a starting range.</p>
    </section>
""",
    "faq_title": "Behavioral health marketing FAQs",
    "faqs": [
        ("What are examples of mental health marketing campaigns?", "Three that work well for treatment programs: a launch campaign for a new adolescent IOP that pairs location pages with parent-focused content; a Google Business Profile build-out for a new location, with services named for each city; and an insurance page for a PHP that answers \"Does my plan cover this?\" before the caller has to ask."),
        ("Do you work with private-practice therapists?", "Our focus is treatment programs with levels of care, such as PHP, IOP, and residential care. If you're a solo practice, we're probably not the best fit."),
        ("Do you market dual diagnosis programs?", 'Yes. Dual diagnosis programs need content for both audiences, and our <a href="{R}addiction-treatment-marketing/">addiction treatment marketing</a> and mental health work overlap there.'),
        ("How long until we see results?", "Local search often moves within 30 to 60 days, and organic rankings usually take 3 to 6 months. Our goal is a measurable pipeline within 60 days."),
    ],
    "related": [
        ("addiction-treatment-marketing/", "Addiction treatment marketing", "How every channel works together"),
        ("services/seo/", "Behavioral health SEO", "Content mapped to the stages of change"),
        ("services/call-tracking-vob-detection/", "Call tracking and VOB detection", "Know which calls became admits"),
        ("hipaa-compliant-marketing/", "HIPAA-compliant marketing", "Tracking without the risk"),
    ],
    "cta_h2": 'Ready to fill your program with <span class="serif">the right patients?</span>',
    "cta_p": "Book a strategy call. We'll review your site, your locations, and your market, and show you where the next admits are likely to come from.",
}

CALLS = {
    "path": "services/call-tracking-vob-detection/",
    "title": "HIPAA Call Tracking & VOB Detection for Treatment Centers | AdsUp",
    "description": "HIPAA call tracking for treatment centers, set up and run by former admissions leaders. Know which channels produce VOBs, opportunities, and admits.",
    "service_name": "HIPAA call tracking and VOB detection",
    "crumbs": [("Services", "#services"), ("Call tracking and VOB detection", None)],
    "eyebrow": "HIPAA call tracking",
    "h1": 'Know which calls became VOBs, and which became <span class="serif">admits</span>',
    "lede": "Call tracking software tells you how many calls came in. It doesn't tell you which ones mattered. We set up HIPAA call tracking for treatment centers, connect it to your marketing, and track every call through to the outcome that counts: a verification of benefits (VOB), a qualified opportunity, or an admit.",
    "proof": [("1 in 4", "calls to our clients come after hours"), ("80", "websites managed across 9 states"), ("BAA", "AdsUp signs business associate agreements")],
    "toc": [("hipaa", "What HIPAA requires"), ("ctm", "Why CTM"), ("scoring", "How calls get scored"), ("listen", "What we listen for"), ("reporting", "Reporting")],
    "css": TABLE_CSS,
    "body": """    <section id="hipaa">
      <p>We're not a software company. We're former admissions and contact center leaders who run the software for you.</p>
      <h2>What HIPAA call tracking has to get right</h2>
      <p>Every tracked call carries a caller ID, and often a recording and a transcript. For a treatment center, that's sensitive information. HIPAA-compliant call tracking means:</p>
      <ul class="checks">
        <li><strong>A business associate agreement (BAA)</strong> with your call tracking provider and with your agency. AdsUp signs BAAs.</li>
        <li><strong>Recordings and transcripts that stay in the call tracking platform</strong>, with access limited to the people who need it.</li>
        <li><strong>Nothing identifying reaches ad platforms.</strong> Google Ads and Analytics receive conversion signals, not caller details or what was said on the call.</li>
        <li><strong>Forms and chat held to the same standard</strong>, including insurance verification forms.</li>
      </ul>
    </section>

    <section id="ctm">
      <h2>Why we use CallTrackingMetrics</h2>
      <p>We run call tracking on CallTrackingMetrics (CTM) for most clients, because it's the best fit for treatment centers of the size we usually work with:</p>
      <ul class="checks">
        <li><strong>It's easier to use</strong>, for our team and for yours.</li>
        <li><strong>It now has number pools</strong>, which used to be CallRail's main advantage.</li>
        <li><strong>Its automation, integrations, and AI features are strong.</strong> Forms and chat are solid too.</li>
        <li><strong>It can run AI phone agents.</strong> Standalone AI receptionist vendors can charge $1,000 a month or more. CTM lets us offer after-hours AI coverage at a fraction of that.</li>
      </ul>
      <p>Invoca is a good fit for very large operations. CTM handles large operations too, and it works especially well for owner-operated programs.</p>
    </section>

    <section id="scoring">
      <h2>How calls get scored</h2>
      <p>Tracking a call is only useful if you know what happened on it. We sort calls into good opportunities, bad opportunities, and admits, and we send those outcomes back to Google Ads so campaigns learn to find more of the calls that turn into admits.</p>
      <p>Scoring is a shared job. Your admissions team knows the outcome of each call, so we ask your team to mark good and bad opportunities and admits. If your team isn't set up for that yet, we can use CTM's AI to identify call quality in the meantime. Either way, understanding call quality is essential to running an effective campaign.</p>
    </section>

    <section id="listen">
      <div class="callout">
        <h2>What we listen for on a call</h2>
        <p>We've spent years in admissions, so we listen to calls the way an admissions director would:</p>
        <div class="wd">
          <div>The brand, said clearly<span>Does the rep name the facility when they answer?</span></div>
          <div>A warm, open tone<span>Do they sound ready for a real conversation?</span></div>
          <div>Listening first<span>Callers share much of what the assessment needs in the first few minutes.</span></div>
          <div>Notes taken<span>Callers hate repeating themselves. Notes carry into the pre-admission assessment.</span></div>
        </div>
        <p style="margin-top:18px">We also listen for a clear path: the rep should guide the caller through clinical and financial fit without roadblocks. When we see patterns, like missed calls, long holds, or callers dropping off at the same step, we tell you and help you fix them.</p>
      </div>
    </section>

    <section id="reporting">
      <h2>Reporting at the facility level</h2>
      <p>We report on opportunities and admits by channel, for each facility. One thing surprises almost every owner: the "direct" channel. Direct traffic is usually people who already know your name. They saw an ad, read an article, or got a referral, then typed your URL or opened it from their browser history later.</p>
      <p>Owners want every admit tied to one channel, but people rarely search that neatly. We'll show you how to read direct traffic, and how your channels work together to produce it.</p>
    </section>
""",
    "faq_title": "Call tracking FAQs",
    "faqs": [
        ("Is call tracking HIPAA compliant?", "It can be. It requires a BAA with the provider, controlled access to recordings and transcripts, and keeping caller details out of ad platforms."),
        ("Do you work with CallRail?", "Yes, we can work in CallRail if you're already on it. For most treatment centers, we recommend CTM."),
        ("Who scores our calls?", "Your admissions team, ideally, because they know the outcomes. We can use CTM's AI to score call quality when that isn't possible."),
        ("Can you answer calls after hours?", 'We can set up a CTM AI phone agent to answer after-hours calls, collect basic information, and route urgent calls to your team. <span class="todo">Danny: confirm how you want to describe this publicly.</span>'),
    ],
    "related": [
        ("addiction-treatment-marketing/", "Addiction treatment marketing", "How every channel works together"),
        ("services/seo/", "Addiction treatment SEO", "Local first, then content"),
        ("services/ppc/", "Rehab PPC", "Google Ads managed for admits"),
        ("hipaa-compliant-marketing/", "HIPAA-compliant marketing", "Tracking without the risk"),
    ],
    "cta_h2": 'Find out what your calls are <span class="serif">really telling you</span>',
    "cta_p": "Book a strategy call. We'll look at how your calls are tracked today and where opportunities are slipping through.",
}

PAGES = [ADDICTION, BEHAVIORAL, CALLS]
