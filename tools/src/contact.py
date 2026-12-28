"""The Book a strategy call page (/contact/), built by tools/build_pages.py.

The form asks about the business only: never about patients. On staging it
doesn't send anywhere. Set FORM_ENDPOINT in the page script once a form
service (for example, a CallTrackingMetrics FormReactor) is chosen.
"""

CSS = """
.cwrap{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:40px;align-items:start;padding:8px 0 100px}
.form{background:#fff;border:1px solid #ECE5D9;border-radius:28px;padding:34px}
.prog{display:flex;gap:8px;margin-bottom:26px}
.prog div{flex:1}
.prog i{display:block;height:5px;border-radius:999px;background:#EEE7DC;overflow:hidden}
.prog i b{display:block;height:100%;width:0;background:#1F6FE0;transition:width .35s ease}
.prog span{display:block;font-size:12px;font-weight:700;color:#8A93A6;margin-top:8px}
.prog .done span,.prog .on span{color:#0F1B33}
.prog .done i b,.prog .on i b{width:100%}
.step{display:none}
.step.on{display:block;animation:fade .3s ease}
@keyframes fade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.step h2{font-size:28px;letter-spacing:-.02em;margin:0 0 6px}
.step>p{font-size:16px;color:#5E6880;margin:0 0 22px;line-height:1.55}
.q{margin-bottom:22px}
.q>label,.q>.lbl{display:block;font-size:15px;font-weight:800;color:#0F1B33;margin-bottom:8px}
.q .opt{font-weight:600;color:#8A93A6;font-size:13px}
.q small{display:block;font-size:13px;color:#5E6880;margin:-4px 0 8px}
.q input[type=text],.q input[type=email],.q input[type=tel],.q input[type=url],.q select,.q textarea{width:100%;font:inherit;font-size:16px;color:#0F1B33;padding:13px 14px;border:1.5px solid #E3DACB;border-radius:14px;background:#FBF8F3}
.q textarea{min-height:96px;resize:vertical;line-height:1.5}
.q input:focus,.q select:focus,.q textarea:focus{outline:none;border-color:#1F6FE0;background:#fff}
.q .err{display:none;color:#C2421F;font-size:13px;font-weight:700;margin-top:6px}
.q.bad .err{display:block}
.q.bad input,.q.bad select{border-color:#E2603F}
.row2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips label{cursor:pointer}
.chips input{position:absolute;opacity:0;pointer-events:none}
.chips span{display:inline-block;padding:10px 15px;border-radius:999px;border:1.5px solid #E3DACB;background:#FBF8F3;font-size:14.5px;font-weight:700;color:#2C3854;transition:all .15s ease}
.chips input:checked+span{background:#0F1B33;border-color:#0F1B33;color:#fff}
.chips input:focus-visible+span{outline:3px solid #9DC0F5;outline-offset:2px}
.vendor{border-left:3px solid #FFD2C4;padding-left:18px;margin-left:2px}
.nav[hidden]{display:none!important}
.nav{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:10px;padding-top:22px;border-top:1px solid #ECE5D9}
.nav button{font:inherit;cursor:pointer}
.back{background:none;border:0;color:#2C3854;font-weight:700;font-size:15px}
.next{background:#1F6FE0;color:#fff;border:0;border-radius:999px;font-weight:800;font-size:16px;padding:14px 26px}
.next:hover{background:#185ABF}
.privacy{display:flex;gap:10px;align-items:flex-start;background:#FFF6EC;border:1px solid #F6DCC4;border-radius:14px;padding:12px 14px;font-size:13.5px;line-height:1.5;color:#6A4A2E;margin-bottom:22px}
.done-box{text-align:center;padding:30px 10px}
.done-box .ok{width:64px;height:64px;border-radius:50%;background:#22B07D;color:#fff;display:grid;place-items:center;font-size:30px;margin:0 auto 18px}
.done-box h2{font-size:32px;margin:0 0 10px}
.done-box p{font-size:17px;color:#2C3854;line-height:1.6;max-width:520px;margin:0 auto 12px}
.side{position:sticky;top:100px;display:flex;flex-direction:column;gap:16px}
.side .box{background:#fff;border:1px solid #ECE5D9;border-radius:22px;padding:24px}
.side .dark{background:#0E1A33;color:#EAF2FF;border:0}
.side h3{font-size:18px;margin:0 0 12px}
.side ol{padding-left:20px;margin:0}
.side li{font-size:15px;line-height:1.55;color:#2C3854;margin-bottom:10px}
.side .dark p{color:#C3CCDD;font-size:15px;line-height:1.6;margin:0 0 14px}
.side .dark a{color:#fff;font-weight:800;font-size:20px;text-decoration:none}
.staging{display:block;margin-top:14px;font-size:12.5px;color:#8A93A6}
@media (max-width:980px){.cwrap{grid-template-columns:1fr}.side{position:static}}
@media (max-width:600px){.form{padding:22px}.row2{grid-template-columns:1fr}.prog span{font-size:10.5px}}
"""


def chips(name, options, kind="checkbox"):
    return '<div class="chips">' + "".join(
        f'<label><input type="{kind}" name="{name}" value="{o}"><span>{o}</span></label>' for o in options
    ) + "</div>"


MAIN = f"""<main>
<section class="hero" style="padding-bottom:28px">
  <div class="wrap">
    <div class="crumbs"><a href="{{R}}">Home</a> &nbsp;/&nbsp; Book a strategy call</div>
    <span class="eyebrow">Strategy call</span>
    <h1>Tell us what's going on, and we'll come <span class="serif">prepared.</span></h1>
    <p class="lede">A few questions about your program and your marketing so far. They take about 3 minutes, and they mean your strategy call starts with your situation, not a sales pitch.</p>
  </div>
</section>

<div class="wrap cwrap">
  <form class="form" id="f" novalidate>
    <div class="prog" aria-hidden="true">
      <div class="on"><i><b></b></i><span>You</span></div>
      <div><i><b></b></i><span>Your program</span></div>
      <div><i><b></b></i><span>Why now</span></div>
      <div><i><b></b></i><span>Goals</span></div>
    </div>

    <!-- STEP 1 -->
    <fieldset class="step on" data-step="0" style="border:0;padding:0;margin:0">
      <h2>About you</h2>
      <p>So we know who we're talking to.</p>
      <div class="row2">
        <div class="q" data-req><label for="name">Your name</label><input type="text" id="name" name="name" autocomplete="name"><div class="err">Add your name.</div></div>
        <div class="q" data-req><label for="role">Your role</label>
          <select id="role" name="role"><option value="">Choose one</option><option>Owner or operator</option><option>Executive director or CEO</option><option>Marketing director</option><option>Business development</option><option>Admissions director</option><option>Other</option></select><div class="err">Choose your role.</div></div>
      </div>
      <div class="row2">
        <div class="q" data-req><label for="facility">Facility or company name</label><input type="text" id="facility" name="facility" autocomplete="organization"><div class="err">Add your facility name.</div></div>
        <div class="q"><label for="site">Website <span class="opt">(optional)</span></label><input type="url" id="site" name="website" placeholder="yourfacility.com"></div>
      </div>
      <div class="row2">
        <div class="q" data-req data-type="email"><label for="email">Work email</label><input type="email" id="email" name="email" autocomplete="email"><div class="err">Add a valid email.</div></div>
        <div class="q" data-req data-type="phone"><label for="phone">Phone</label><input type="tel" id="phone" name="phone" autocomplete="tel" placeholder="(555) 555-0100"><div class="err">Add a phone number so we can reach you.</div></div>
      </div>
    </fieldset>

    <!-- STEP 2 -->
    <fieldset class="step" data-step="1" style="border:0;padding:0;margin:0">
      <h2>Your program</h2>
      <p>A rough picture is fine. We'll get into detail on the call.</p>
      <div class="q"><span class="lbl">Levels of care you offer</span>{chips("levels", ["Detox", "Residential", "PHP", "IOP", "Outpatient", "MAT", "Sober living"])}</div>
      <div class="q"><span class="lbl">Primary focus</span>{chips("focus", ["Substance use", "Mental health", "Dual diagnosis"], "radio")}</div>
      <div class="q"><span class="lbl">Payers you accept</span>{chips("payers", ["Commercial, out of network", "Commercial, in network", "Medicaid", "Medicare", "Private pay"])}</div>
      <div class="row2">
        <div class="q"><label for="locs">Number of locations</label><select id="locs" name="locations"><option value="">Choose one</option><option>1</option><option>2 to 3</option><option>4 to 10</option><option>More than 10</option><option>Opening my first</option></select></div>
        <div class="q"><label for="states">State or states <span class="opt">(optional)</span></label><input type="text" id="states" name="states" placeholder="NJ, FL"></div>
      </div>
    </fieldset>

    <!-- STEP 3 -->
    <fieldset class="step" data-step="2" style="border:0;padding:0;margin:0">
      <h2>Why now?</h2>
      <p>What made you start looking? Honest answers help us skip straight to what matters.</p>
      <div class="q"><span class="lbl">What's prompting the search? <span class="opt">Choose all that apply</span></span>{chips("prompt", ["Census is down", "Calls have dropped", "Lots of calls, not enough admits", "Rankings dropped", "Unhappy with our current vendor", "Opening a new program or location", "Can't tell what's working", "Starting marketing for the first time", "Something else"])}</div>
      <div class="q" data-req><label for="who">Who handles your marketing today?</label>
        <select id="who" name="current_marketing"><option value="">Choose one</option><option value="agency">An agency</option><option value="freelancer">A freelancer or consultant</option><option value="inhouse">Our own team</option><option value="mix">A mix of the above</option><option value="none">No one right now</option></select><div class="err">Choose one.</div></div>
      <div class="vendor" id="vendor" hidden>
        <div class="q"><label for="tenure">How long have you worked with them?</label><select id="tenure" name="vendor_tenure"><option value="">Choose one</option><option>Less than 6 months</option><option>6 to 12 months</option><option>1 to 2 years</option><option>More than 2 years</option></select></div>
        <div class="q"><label for="like">What do you like about your current setup?</label><small>What would you want to keep if you switched?</small><textarea id="like" name="vendor_likes" placeholder="For example: they're responsive, our Google Ads finally have good leads…"></textarea></div>
        <div class="q"><span class="lbl">What isn't working? <span class="opt">Choose all that apply</span></span>{chips("vendor_issues", ["Leads, but not admits", "Unclear reporting", "Slow to respond", "Don't understand treatment", "Too expensive for what we get", "Results have stalled", "Channels don't work together", "Locked into a contract"])}</div>
        <div class="q"><label for="wrong">Anything else that's frustrating you? <span class="opt">(optional)</span></label><textarea id="wrong" name="vendor_frustrations" placeholder="The more specific, the better."></textarea></div>
        <div class="q"><label for="contract">Are you under contract?</label><select id="contract" name="contract"><option value="">Choose one</option><option>No, month to month</option><option>Yes, ending within 3 months</option><option>Yes, more than 3 months left</option><option>Not sure</option></select></div>
      </div>
    </fieldset>

    <!-- STEP 4 -->
    <fieldset class="step" data-step="3" style="border:0;padding:0;margin:0">
      <h2>Your goals</h2>
      <p>What would make the next 6 months a win?</p>
      <div class="q"><span class="lbl">Top goals <span class="opt">Choose up to 3</span></span>{chips("goals", ["More admits", "Higher census", "Better quality calls", "Grow a specific payer", "Launch a new location", "Clear reporting on what works", "A new website", "Rank in our local market"])}</div>
      <div class="q"><label for="win">In your own words, what does success look like 6 months from now?</label><textarea id="win" name="success" placeholder="For example: census at 30 instead of 22, and knowing which channel the admits came from."></textarea></div>
      <div class="row2">
        <div class="q"><label for="budget">Monthly marketing budget</label><select id="budget" name="budget"><option value="">Choose one</option><option>Under $5,000</option><option>$5,000 to $10,000</option><option>$10,000 to $25,000</option><option>$25,000 to $50,000</option><option>More than $50,000</option><option>Not sure yet</option></select><small style="margin:8px 0 0">Not sure? Try the <a href="{{R}}tools/budget-planner/">census gap planner</a>.</small></div>
        <div class="q"><label for="when">When would you like to start?</label><select id="when" name="timeline"><option value="">Choose one</option><option>As soon as possible</option><option>Within 30 days</option><option>In 60 to 90 days</option><option>Just exploring</option></select></div>
      </div>
      <div class="q"><label for="heard">How did you hear about us? <span class="opt">(optional)</span></label><select id="heard" name="referral_source"><option value="">Choose one</option><option>Referral from another provider</option><option>Google search</option><option>LinkedIn</option><option>Conference or event</option><option>Other</option></select></div>
      <div class="privacy"><span aria-hidden="true">🔒</span><span>Please don't include patient names or any patient information. This form is only about your business.</span></div>
    </fieldset>

    <div class="step" data-step="4" id="done">
      <div class="done-box">
        <div class="ok" aria-hidden="true">✓</div>
        <h2>Thanks, <span id="doneName">we've got it</span>.</h2>
        <p>A partner will reach out within one business day to schedule your strategy call. We'll review your site and your market before we talk.</p>
        <p>Need us sooner? Call <a href="tel:+15615995331">(561) 599-5331</a>.</p>
        <span class="staging">Staging preview: this form doesn't send anywhere yet.</span>
      </div>
    </div>

    <div class="nav" id="navrow">
      <button type="button" class="back" id="back" hidden>← Back</button>
      <span></span>
      <button type="button" class="next" id="next">Continue</button>
    </div>
  </form>

  <aside class="side">
    <div class="box">
      <h3>What happens next</h3>
      <ol>
        <li>A partner reads your answers, not a sales rep.</li>
        <li>We look at your website, Google Business Profile, and market before the call.</li>
        <li>On a 30-minute call, we tell you where admits are likely slipping and what we'd do first.</li>
      </ol>
    </div>
    <div class="box dark">
      <h3 style="color:#fff">Rather talk now?</h3>
      <p>Call us directly. You'll reach someone who's worked in admissions.</p>
      <a href="tel:+15615995331">(561) 599-5331</a>
    </div>
  </aside>
</div>
</main>"""

SCRIPT = r"""<script>
// Strategy call form: 4 steps, light validation, vendor questions shown only
// when someone else handles marketing today. Nothing is sent on staging.
(function(){
  var FORM_ENDPOINT = ''; // Set to the form service URL before launch.
  var f = document.getElementById('f');
  var steps = [].slice.call(f.querySelectorAll('.step'));
  var bars = [].slice.call(f.querySelectorAll('.prog > div'));
  var back = document.getElementById('back'), next = document.getElementById('next');
  var cur = 0, LAST = 3;

  function show(i){
    cur = i;
    steps.forEach(function(s){ s.classList.toggle('on', +s.dataset.step === i); });
    bars.forEach(function(b, n){ b.classList.toggle('done', n < i); b.classList.toggle('on', n === i); });
    back.hidden = i === 0 || i > LAST;
    document.getElementById('navrow').hidden = i > LAST;
    next.textContent = i === LAST ? 'Request my strategy call' : 'Continue';
    var top = f.getBoundingClientRect().top + window.scrollY - 110;
    if (window.scrollY > top) window.scrollTo({top: top, behavior: 'smooth'});
  }

  function valid(i){
    var ok = true, first = null;
    [].forEach.call(steps[i].querySelectorAll('.q[data-req]'), function(q){
      if (q.closest('[hidden]')) return;
      var el = q.querySelector('input,select,textarea');
      var v = (el.value || '').trim();
      var bad = !v || (q.dataset.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) || (q.dataset.type === 'phone' && v.replace(/\D/g, '').length < 10);
      q.classList.toggle('bad', bad);
      if (bad) { ok = false; if (!first) first = el; }
    });
    if (first) first.focus();
    return ok;
  }

  // Show the vendor questions only when an agency, freelancer, or mix handles marketing.
  var who = document.getElementById('who'), vendor = document.getElementById('vendor');
  who.addEventListener('change', function(){ vendor.hidden = ['agency','freelancer','mix'].indexOf(who.value) < 0; });

  // Limit goals to 3.
  f.addEventListener('change', function(e){
    if (e.target.name === 'goals') {
      var on = f.querySelectorAll('input[name=goals]:checked');
      if (on.length > 3) e.target.checked = false;
    }
    var q = e.target.closest && e.target.closest('.q.bad'); if (q) q.classList.remove('bad');
  });
  f.addEventListener('input', function(e){ var q = e.target.closest('.q.bad'); if (q) q.classList.remove('bad'); });


  // CTM FormReactor takes flat fields: its own caller fields, plus one custom
  // field per answer. Multi-select answers become one comma-separated string.
  // The custom field API names must match the custom fields created in CTM.
  function toCtm(d){
    var j = function(v){ return [].concat(v || []).join(', '); };
    var digits = (d.phone || '').replace(/\D/g, '');
    if (digits.length === 11 && digits[0] === '1') digits = digits.slice(1);
    return {
      caller_name: d.name || '', email: d.email || '', phone_number: digits, country_code: '1',
      visitor_sid: (window.__ctm && __ctm.config && __ctm.config.sid) || '',
      custom_fields: {
        su_role: j(d.role), su_facility: j(d.facility), su_website: j(d.website),
        su_levels_of_care: j(d.levels), su_focus: j(d.focus), su_payers: j(d.payers),
        su_locations: j(d.locations), su_states: j(d.states),
        su_why_now: j(d.prompt), su_current_marketing: ({agency: 'An agency', freelancer: 'A freelancer or consultant', inhouse: 'Our own team', mix: 'A mix', none: 'No one right now'})[d.current_marketing] || '',
        su_vendor_tenure: j(d.vendor_tenure), su_vendor_likes: j(d.vendor_likes),
        su_vendor_issues: j(d.vendor_issues), su_vendor_frustrations: j(d.vendor_frustrations),
        su_contract: j(d.contract), su_goals: j(d.goals), su_success: j(d.success),
        su_budget: j(d.budget), su_timeline: j(d.timeline), su_referral_source: j(d.referral_source)
      }
    };
  }

  back.addEventListener('click', function(){ show(cur - 1); });
  next.addEventListener('click', function(){
    if (!valid(cur)) return;
    if (cur < LAST) return show(cur + 1);
    var data = {};
    new FormData(f).forEach(function(v, k){ data[k] = data[k] ? [].concat(data[k], v) : v; });
    var payload = toCtm(data);
    if (FORM_ENDPOINT) fetch(FORM_ENDPOINT, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload)});
    window._ctmPayload = payload;
    window._lastSubmission = data;
    var n = (data.name || '').trim().split(' ')[0];
    if (n) document.getElementById('doneName').textContent = n;
    show(LAST + 1);
  });
  f.addEventListener('submit', function(e){ e.preventDefault(); });
})();
</script>"""

PAGE = {
    "raw": True,
    "path": "contact/",
    "title": "Book a Strategy Call | AdsUp Marketing",
    "description": "Tell us about your treatment program and your marketing so far. A partner will review your site and market before your 30-minute strategy call.",
    "css": CSS,
    "main": MAIN,
    "script": SCRIPT,
}
