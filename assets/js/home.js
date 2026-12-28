/* Generated from the design canvas by tools/build_from_canvas.py. */
class Component extends DCLogic {
  state = { step: 0, qi: 0, mode: 'all', sel: null, live: false, tab: 0, faq: 0, pProcess: 1, pServices: 1, pWork: 0, wsel: 0, wHover: false, wUser: false, pStats: 1, pOps: 1, pRJ: 1 };

  componentDidMount() {
    this.els = this.els || {};
    this.onScroll = () => {
      if (this.raf) return;
      this.raf = requestAnimationFrame(() => { this.raf = null; this.measure(); });
    };
    window.addEventListener('scroll', this.onScroll, { passive: true, capture: true });
    window.addEventListener('resize', this.onScroll);
    this.timer = setInterval(() => { const n = (this.state.step + 1) % 5; this.setState({ step: n, qi: n === 0 ? (this.state.qi + 1) % 6 : this.state.qi }); }, 1800);
    this.fq = 0; this.did = 0;
    this.dropTimer = setInterval(() => this.addDrop(), 2600);
    // Demo websites rotate every 5 seconds until someone picks one or hovers the frame.
    this.wTimer = setInterval(() => { if (!this.state.wHover && !this.state.wUser) this.setState({ wsel: (this.state.wsel + 1) % 5 }); }, 5000);
    setTimeout(() => this.measure(), 60);
    setTimeout(() => {
      const de = document.documentElement;
      if (de.scrollHeight > window.innerHeight + 200 && window.innerHeight < 1400) this.measure();
    }, 300);
  }

  componentWillUnmount() {
    window.removeEventListener('scroll', this.onScroll, { capture: true });
    window.removeEventListener('resize', this.onScroll);
    clearInterval(this.timer);
    clearInterval(this.dropTimer);
    clearInterval(this.wTimer);
    if (this.buildRaf) cancelAnimationFrame(this.buildRaf);
    (this.dropTOs || []).forEach((x) => clearTimeout(x));
  }

  startBuild() {
    if (this.buildRaf) cancelAnimationFrame(this.buildRaf);
    const t0 = performance.now(), D = 4500;
    const tick = (now) => {
      const v = Math.min(1, (now - t0) / D);
      this.setState({ pBuild: v });
      if (v < 1) this.buildRaf = requestAnimationFrame(tick);
    };
    this.setState({ pBuild: 0, sel: null, phase: null, mode: 'all' });
    this.buildRaf = requestAnimationFrame(tick);
  }

  addDrop() {
    const FQ = [
      ['signs of alcoholism', 't'], ['alcohol detox near me', 'b'], ['PHP vs IOP', 'm'],
      ['is my drinking a problem', 't'], ['does insurance cover rehab', 'm'], ['rehab that takes my insurance', 'b'],
      ['what is dual diagnosis', 't'], ['suboxone clinic open now', 'b'], ['what to expect in detox', 'm'],
      ['how long does withdrawal last', 't'], ['inpatient rehab near me', 'b'], ['outpatient vs residential', 'm'],
      ['why can’t I stop drinking', 't'], ['IOP near me', 'b'], ['how long is inpatient rehab', 'm']
    ];
    const TOP = { t: 92, m: 228, b: 364 }, SP = { t: 30, m: 21, b: 12 };
    const q = FQ[this.fq++ % FQ.length];
    const id = ++this.did;
    const typ = (this.state.fm || 'adsup') === 'typical';
    const missed = typ && q[1] !== 'b';
    const tx = 50 + (Math.random() * 2 - 1) * SP[q[1]];
    const fromLeft = Math.random() < 0.5;
    const d = { id, q: q[0], band: q[1], x0: fromLeft ? -10 + Math.random() * 30 : 80 + Math.random() * 30, mx: 50 + (Math.random() * 2 - 1) * 26, tx, ty: TOP[q[1]] + Math.round(Math.random() * 14), missed, phase: 0 };
    const arr = (this.state.drops || []).slice(); arr[id % 6] = d; for (let i = 0; i < 6; i++) if (arr[i] === undefined) arr[i] = null;
    this.setState({ drops: arr });
    const upd = (patch) => this.setState({ drops: (this.state.drops || []).map((x) => x && x.id === id ? Object.assign({}, x, patch) : x) });
    this.dropTOs = (this.dropTOs || []).slice(-40);
    this.dropTOs.push(setTimeout(() => upd({ phase: 1 }), 80));
    this.dropTOs.push(setTimeout(() => upd({ phase: 2 }), 1350));
    this.dropTOs.push(setTimeout(() => {
      const c = Object.assign({ t: 0, m: 0, b: 0, adm: 0 }, this.state.fcnt || {});
      if (missed) c['miss' + q[1]] = (c['miss' + q[1]] || 0) + 1; else c[q[1]] += 1;
      if (!missed && q[1] === 'b' && Math.random() < 0.5) c.adm += 1;
      if (!missed && q[1] === 'm' && Math.random() < 0.2) c.adm += 1;
      this.setState({ fcnt: c, fflash: q[1] });
    }, 2700));
    this.dropTOs.push(setTimeout(() => upd({ phase: 3 }), 5700));
    this.dropTOs.push(setTimeout(() => this.setState({ drops: (this.state.drops || []).map((x) => x && x.id === id ? null : x) }), 7000));
  }

  measure() {
    const vh = window.innerHeight;
    const c = (v) => Math.max(0, Math.min(1, v));
    const r = (k) => this.els[k] ? this.els[k].getBoundingClientRect() : null;
    const sticky = (k) => { const b = r(k); return b ? c(-b.top / Math.max(1, b.height - vh)) : 1; };
    const reveal = (k) => { const b = r(k); return b ? c((vh - b.top) / (vh * 0.75)) : 1; };
    const bp = r('process');
    if (bp && !this.buildArmed) { this.buildArmed = true; if (bp.top > vh * 0.5) this.setState({ pBuild: 0 }); }
    if (bp && this.state.pBuild === 0 && !this.buildRaf && bp.top < vh * 0.55) this.startBuild();
    const stg = this.els.stage; const wScale = stg ? stg.clientWidth / 560 : 1;
    this.setState({ live: true, wScale, pWork: sticky('work'), pServices: reveal('services'), pStats: reveal('stats'), pOps: reveal('ops'), pRJ: reveal('rj') });
  }

  renderVals() {
    const s = this.state;
    const c = (v) => Math.max(0, Math.min(1, v));
    const ease = (t) => 1 - Math.pow(1 - t, 3);
    if (!this._refs) {
      const set = (k) => (el) => { if (!this.els) this.els = {}; this.els[k] = el; };
      this._refs = { process: set('process'), services: set('services'), work: set('work'), stage: set('stage'), stats: set('stats'), ops: set('ops'), rj: set('rj') };
    }

    // Hero journey
    const QUERIES = [
      ['dual diagnosis treatment near me', '2:07 AM', 'organic'],
      ['alcohol detox near me', '11:48 PM', 'paid'],
      ['rehab that takes my insurance', '1:15 AM', 'organic'],
      ['suboxone clinic near me', '7:32 AM', 'maps'],
      ['PHP for anxiety', '10:22 PM', 'paid'],
      ['inpatient rehab near me', '3:40 AM', 'maps']
    ];
    const SRC = { organic: ['Your service page ranks on Google', 'from organic search'], paid: ['Your ad shows at the top of Google', 'from Google Ads'], maps: ['Your profile shows in the map pack', 'from Google Maps'] };
    const qq = QUERIES[(s.qi || 0) % QUERIES.length];
    const admitSrc = SRC[qq[2]][1];
    const stepData = [
      ['Searches “' + qq[0] + '”', qq[1] + ' · ' + SRC[qq[2]][0]],
      ['Reads your program page', 'Written for the level of care they need'],
      ['Calls admissions', 'Tracked call: source and keyword captured'],
      ['Flagged as a true VOB', 'Insurance-qualified before admissions picks up'],
      ['Admits', 'Credited to the channel that earned it']
    ];
    const steps = stepData.map((d, i) => {
      const done = i < s.step, act = i === s.step;
      return {
        n: done ? '✓' : String(i + 1), title: d[0], meta: d[1],
        border: act ? '#1F6FE0' : '#EEF1F6',
        bg: act ? '#F1F6FF' : '#FFFFFF',
        op: act ? 1 : done ? 0.85 : 0.55,
        badge: act ? '#1F6FE0' : done ? '#E3F6EE' : '#F3EEE6',
        badgeText: act ? '#FFFFFF' : done ? '#1C7A5E' : '#5E6880'
      };
    });
    const admit = s.step === 4;

    // Process: channel system map
    const p = s.pBuild == null ? 1 : s.pBuild;
    const building = p < 1;
    const phase = p < 0.34 ? 0 : p < 0.67 ? 1 : 2;
    const phSel = s.phase == null ? null : s.phase;
    const PH = [
      { nodes: ['call', 'form', 'vob', 'adm', 'ads'], title: '01 · Triage', goal: 'Less guesswork', color: '#38C6F4', r: [0, 0.34], body: 'We fix broken forms, set up call tracking and VOB detection, and redirect wasted ad spend.', items: [['#EAF2FF', 'Tracked calls & forms', 'Every lead carries its source.'], ['#FFD2C4', 'VOB detection', 'Qualified calls get flagged first.'], ['#38C6F4', 'Google Ads cleanup', 'Negatives, geo, and schedules stop wasted spend.']] },
      { nodes: ['intent', 'seo', 'pages', 'lp', 'gbp', 'ads', 'call', 'form'], title: '02 · Treat', goal: 'More right inquiries', color: '#22D3A6', r: [0.34, 0.67], body: 'We build SEO pages, landing pages, and local profiles, and tune paid search to intent.', items: [['#22D3A6', 'Service pages & content', 'Built on the Recovery Journey.'], ['#38C6F4', 'Landing pages', 'One search, one page, one action.'], ['#FFB547', 'Google Business Profile', 'Wins “near me” searches.']] },
      { nodes: ['adm', 'rep', 'ads', 'seo', 'vob'], title: '03 · Transform', goal: 'Steady, confident growth', color: '#FF8A6B', r: [0.67, 1], body: 'Admit data flows back into bidding and content, so every channel gets smarter each month.', items: [['#FF8A6B', 'Reporting', 'Spend, calls, VOBs, and admits by source.'], ['#FF8A6B', 'Smart bidding', 'Trained on admits, not clicks.'], ['#22D3A6', 'Content priorities', 'Search terms show what to build next.']] }
    ];
    const phNodes = phSel == null ? null : PH[phSel].nodes;
    const KC = { paid: '#38C6F4', organic: '#22D3A6', local: '#FFB547', loop: '#FF8A6B', core: '#EAF2FF', vob: '#FFD2C4' };
    const KL = { paid: 'Paid', organic: 'Organic', local: 'Local', loop: 'Feedback', core: 'Tracking', vob: 'Our edge' };
    const N = {
      intent: [72, 270, 'core', 'Search intent', '“alcohol detox near me”', 0, 'Someone searches for care, often late at night. Paid ads, organic results, and the map pack all compete for that one moment, so you want to own all three.'],
      ads: [222, 110, 'paid', 'Google Ads', 'Search & Performance Max', 0.18, 'Google Ads puts you at the top today for high-intent searches. We split campaigns by level of care, daypart for late-night searchers, and block junk with negatives and geo rules.'],
      seo: [222, 270, 'organic', 'Organic SEO', 'Rankings for every level of care', 0.38, 'SEO earns rankings for every stage of the Recovery Journey. It takes longer to start, then lowers your cost per admit as it compounds.'],
      gbp: [222, 415, 'local', 'Google Business Profile', 'Map pack & “near me”', 0.56, 'Your Google Business Profile wins the map pack for “near me” searches. Many of these people call straight from Maps.'],
      lp: [372, 110, 'paid', 'PPC landing pages', 'One search, one page, one CTA', 0.5, 'Each ad group gets a landing page that matches the search, with one clear action: call admissions or verify insurance.'],
      pages: [372, 270, 'organic', 'Service pages & content', 'The Recovery Journey', 0.44, 'Pages built for the five jobs content does: recognize the problem, understand it, compare options, get into treatment, and stay well.'],
      form: [522, 190, 'core', 'Forms & VOB requests', 'For people not ready to call', 0.08, 'Insurance verification and contact forms capture people who aren’t ready to pick up the phone yet.'],
      call: [522, 350, 'core', 'Tracked calls', 'Source, keyword, recording', 0.04, 'Every call carries a tracking number in CallTrackingMetrics that records the source, campaign, and keyword.'],
      vob: [672, 270, 'vob', 'VOB detection', 'True · suspected · opportunity', 0.1, 'We read every inbound call against payer data and tag it as a true VOB, a suspected VOB, or an opportunity. Your team sees which calls are insurance-qualified before they spend time on them.'],
      adm: [822, 330, 'core', 'Admissions', 'Works qualified calls first', 0.14, 'Admissions runs the VOB and admits. Each outcome is tagged so it ties back to the channel that earned it.'],
      rep: [822, 90, 'loop', 'Reporting & feedback', 'Admits sent back to every channel', 0.72, 'One report you can read: spend, calls, VOBs, and admits by source. The same admit data flows back into bidding and content decisions.']
    };
    const ALL = ['paid', 'organic', 'local', 'loop', 'vob'];
    const E = [
      ['e1', 'intent', 'ads', ['paid', 'synergy'], 'paid', '', 'Captures the search with an ad at the top of the page.'],
      ['e2', 'intent', 'seo', ['organic', 'synergy'], 'organic', '', 'Earns a free listing that keeps working long after the click.'],
      ['e3', 'intent', 'gbp', ['local'], 'local', '“Near me” searches', 'Shows your location in the map pack.'],
      ['e4', 'ads', 'lp', ['paid', 'synergy'], 'paid', 'Ad → matched page', 'Sends each ad to a page that matches the exact search.', null, [297, 52]],
      ['e5', 'seo', 'pages', ['organic', 'synergy'], 'organic', 'A page per stage', 'Ranks the page built for that stage of the Recovery Journey.', null, [297, 222]],
      ['e6', 'gbp', 'pages', ['local'], 'local', 'Links to location page', 'Links to the matching location page on your site.'],
      ['e7', 'gbp', 'call', ['local'], 'local', 'Click-to-call from Maps', 'Lets people call admissions straight from Maps, tracked like every other call.'],
      ['e8', 'lp', 'form', ['paid'], 'paid', '', 'Captures insurance details from people not ready to call.'],
      ['e9', 'lp', 'call', ['paid'], 'paid', '', 'Puts a tracked phone number front and center.'],
      ['e10', 'pages', 'form', ['organic', 'local'], 'organic', '', 'Forms on every page catch after-hours visitors.'],
      ['e11', 'pages', 'call', ['organic', 'local'], 'organic', '', 'Every page carries a tracked number in the header.'],
      ['e12', 'form', 'vob', ALL, 'core', '', 'Form leads are checked against payer data before follow-up.'],
      ['e13', 'call', 'vob', ALL, 'core', '', 'Every tracked call is read and tagged by VOB tier.'],
      ['e17', 'vob', 'adm', ALL, 'vob', '', 'Admissions works true VOBs first, then suspected VOBs and opportunities.'],
      ['e14', 'adm', 'rep', ['loop', 'synergy', 'vob'], 'loop', 'Admits logged', 'VOB and admit outcomes are logged by source.'],
      ['e15', 'rep', 'ads', ['loop', 'synergy'], 'loop', 'Admits train smart bidding', 'Admits are imported as offline conversions, so bidding optimizes for admits, not clicks.', 'M822 90 C640 0 400 0 222 110', [520, 25]],
      ['e16', 'ads', 'seo', ['synergy', 'loop'], 'loop', 'Search terms ⇄ content gaps', 'Paid search terms show which pages SEO should build next. Once a term ranks, its budget moves to new terms.']
    ];
    const MODES = [
      ['all', 'Full system', '#EAF2FF', 'Every channel feeds the same tracked phone line, the same call qualification, and the same admit data. That’s how you see which dollar produced which admission.', [['#38C6F4', 'Paid search', 'Wins the click today.'], ['#22D3A6', 'Organic & local', 'Wins the click for free, and keeps winning.'], ['#FFD2C4', 'Call qualification', 'Flags insurance-qualified calls before admissions picks up.'], ['#FF8A6B', 'Feedback', 'Ties every admit to its source and feeds it back.']]],
      ['paid', 'Paid search', '#38C6F4', 'Paid search built on the same data and patient-journey thinking as everything else we do. Matched landing pages turn clicks into tracked calls, and admit data trains the bidding.', [['#38C6F4', 'Google Ads', 'Campaigns split by level of care, with dayparting for late-night searchers.'], ['#38C6F4', 'Landing pages', 'One search, one page, one action.'], ['#FF8A6B', 'Admit data', 'Imported back so bidding chases admits, not clicks.']]],
      ['organic', 'Organic search', '#22D3A6', 'SEO builds a page for every stage of the Recovery Journey. Rankings compound over time and lower your blended cost per admit.', [['#22D3A6', 'SEO', 'Rankings for the searches families actually make.'], ['#22D3A6', 'Service pages & content', 'Written for the person searching at 2am, not for search engines.'], ['#EAF2FF', 'Tracked numbers', 'Organic calls are measured just like paid ones.']]],
      ['local', 'Local & maps', '#FFB547', 'Your Google Business Profile wins “near me” searches and sends calls straight to admissions, plus visitors to a page built for that city.', [['#FFB547', 'Google Business Profile', 'Wins the map pack for “near me” searches.'], ['#FFB547', 'Calls from Maps', 'Tracked like every other call.'], ['#22D3A6', 'Location pages', 'Your profile links to a page built for that city.']]],
      ['synergy', 'Paid + organic together', '#FF8A6B', 'Paid and organic share one keyword strategy. Paid tests fast, organic makes the winners permanent, and admit data decides where budget goes.', [['#38C6F4', 'Test with paid', 'Paid search shows which terms produce admits within weeks.'], ['#22D3A6', 'Build with organic', 'Winning terms become SEO pages.'], ['#FF8A6B', 'Shift the budget', 'As a page ranks, paid budget moves to new terms.']]],
      ['vob', 'Call qualification', '#FFD2C4', 'Every inbound call and form is read against payer data and tagged as a true VOB, a suspected VOB, or an opportunity, so your admissions team spends its time on the right calls.', [['#EAF2FF', 'Track', 'Every call and form carries its source.'], ['#FFD2C4', 'Qualify', 'Each lead gets a VOB tier before anyone picks up.'], ['#FF8A6B', 'Report', 'Cost per VOB and cost per admit, by channel.']]],
      ['loop', 'Feedback loop', '#FF8A6B', 'Admissions outcomes flow back into the system. That’s what turns marketing from guesswork into a machine that improves every month.', [['#EAF2FF', 'Track', 'Every call and form carries its source.'], ['#FF8A6B', 'Log outcomes', 'Admissions tags each VOB and admit.'], ['#FF8A6B', 'Feed back', 'Admits train Google Ads bidding, and search terms guide content.']]]
    ];
    const mode = s.mode || 'all';
    const sel = s.sel || null;
    const edgeOn = (e) => sel ? (e[1] === sel || e[2] === sel) : phNodes ? (phNodes.includes(e[1]) && phNodes.includes(e[2])) : (mode === 'all' || e[3].includes(mode));
    const onNodes = {};
    E.forEach((e) => { if (edgeOn(e)) { onNodes[e[1]] = 1; onNodes[e[2]] = 1; } });
    if (sel) onNodes[sel] = 1;
    if (!sel && phNodes) phNodes.forEach((k) => { onNodes[k] = 1; });
    const focus = !!sel || phNodes != null || mode !== 'all';
    const built = (k) => p >= N[k][5];
    const edges = E.map((e) => {
      const a = N[e[1]], b = N[e[2]];
      let d = e[7];
      if (!d) {
        if (a[0] === b[0]) d = 'M' + a[0] + ' ' + a[1] + ' L' + b[0] + ' ' + b[1];
        else { const mx = (a[0] + b[0]) / 2; d = 'M' + a[0] + ' ' + a[1] + ' C' + mx + ' ' + a[1] + ' ' + mx + ' ' + b[1] + ' ' + b[0] + ' ' + b[1]; }
      }
      const f = c((p - Math.max(a[5], b[5]) - 0.02) / 0.08);
      const on = edgeOn(e);
      return { d, color: KC[e[4]], glow: KC[e[4]] + '99', off: (1 - f).toFixed(3), baseOp: f > 0 ? 1 : 0, op: on ? 0.95 : 0.12, flow: on && f >= 1 ? 0.75 : 0, dur: (1.6 + (e[0].length % 3) * 0.4) + 's' };
    });
    const edgeLabels = E.filter((e) => e[5]).map((e) => {
      const a = N[e[1]], b = N[e[2]];
      const m = e[8] || [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
      const f = c((p - Math.max(a[5], b[5]) - 0.02) / 0.08);
      return { text: e[5], color: KC[e[4]], left: (m[0] / 9).toFixed(2), top: (m[1] / 5).toFixed(2), op: focus && edgeOn(e) && f >= 1 ? 1 : 0 };
    });
    const gnodes = Object.keys(N).map((k) => {
      const n = N[k], b = built(k), on = !!onNodes[k] || !focus, me = sel === k;
      return {
        left: (n[0] / 9).toFixed(2), top: (n[1] / 5).toFixed(2), title: n[3], sub: n[4], kindLabel: KL[n[2]], color: KC[n[2]],
        pressed: me ? 'true' : 'false', pick: () => this.setState({ sel: me ? null : k }),
        scale: !b ? 0.92 : me ? 1.06 : 1,
        op: !b ? 0.22 : on ? 1 : 0.32,
        bg: me ? '#24407F' : b ? '#1B3062' : '#152752',
        border: b && on ? KC[n[2]] + (me ? '' : '99') : 'rgba(120,170,255,0.14)',
        shadow: me ? '0 0 0 4px ' + KC[n[2]] + '33, 0 18px 40px -14px ' + KC[n[2]] + 'AA' : b && on ? '0 14px 34px -18px ' + KC[n[2]] + '99' : 'none'
      };
    });
    const modes = MODES.map((m) => {
      const act = !sel && phSel == null && mode === m[0];
      return { label: m[1], dot: m[2], pressed: act ? 'true' : 'false', pick: () => this.setState({ mode: m[0], sel: null, phase: null }), bg: act ? '#FFFFFF' : 'rgba(255,255,255,0.06)', color: act ? '#0F1B33' : '#D5DEEE', border: act ? '#FFFFFF' : 'rgba(255,255,255,0.18)' };
    });
    let panel;
    if (sel) {
      const n = N[sel];
      const items = E.filter((e) => e[1] === sel || e[2] === sel).map((e) => {
        const other = e[1] === sel ? e[2] : e[1];
        return { color: KC[e[4]], name: N[other][3], text: e[6] };
      });
      panel = { kicker: KL[n[2]] + ' · selected', color: KC[n[2]], title: n[3], body: n[6], listLabel: 'Works with', items, hint: 'Click another box to compare.' };
    } else if (phSel != null) {
      const P = PH[phSel];
      panel = { kicker: 'Phase', color: P.color, title: P.title.replace(/^\d+ · /, '') + ': ' + P.goal.toLowerCase(), body: P.body, listLabel: 'What we do', items: P.items.map((i) => ({ color: i[0], name: i[1], text: i[2] })), hint: 'Click a box in the map to see what it connects to.' };
    } else {
      const m = MODES.find((x) => x[0] === mode);
      panel = { kicker: 'How it works', color: m[2], title: m[1], body: m[3], listLabel: 'The moving parts', items: m[4].map((i) => ({ color: i[0], name: i[1], text: i[2] })), hint: 'Click any box in the map to see what it connects to.' };
    }
    const phases = PH.map((P, i) => {
      const on = (!sel && phSel === i) || (building && phase === i);
      return { title: P.title, goal: P.goal, body: P.body, color: P.color, w: Math.round(c((p - P.r[0]) / (P.r[1] - P.r[0])) * 100),
        pressed: phSel === i ? 'true' : 'false', pick: () => this.setState({ phase: phSel === i ? null : i, sel: null, mode: 'all' }),
        bg: on ? 'rgba(255,255,255,0.08)' : 'transparent', border: on ? P.color : 'rgba(255,255,255,0.12)', op: building && i > phase ? 0.45 : 1 };
    });



    // Services reveal
    const ps = s.live ? s.pServices : 1;
    const tints = [['#E8F1FF', '#1E63C9'], ['#E3F6EE', '#1C7A5E'], ['#FDECE7', '#C24A2E'], ['#EEF0FF', '#4B4FC9'], ['#FFF4DE', '#9A5B00'], ['#E8F1FF', '#1E63C9']];
    const svcData = [
      ['SEO', 'Keep the beds full', 'SEO & content on the Recovery Journey', 'We write for the person searching at 2am, not for search engines. Every page does one job on the path from noticing a problem to staying well.', 'Content mapped to five stages of care', 'span 2'],
      ['VOB', 'Stop chasing calls that go nowhere', 'VOB detection', 'We read every tracked call and tag it as a true VOB, a suspected VOB, or an opportunity, so your team knows which calls are insurance-qualified first.', 'Admissions time spent on the right calls', 'span 2'],
      ['PPC', 'Get patients who convert, not just traffic', 'Paid search & landing pages', 'Built on the same data and patient-journey thinking as everything else we do: dedicated landing pages, late-night dayparting, and ads written for someone in crisis.', 'Optimized for cost per admit', 'auto'],
      ['WEB', 'Rank above the facility down the street', 'Technical SEO & clean-code sites', 'We fix the plumbing: fast clean-code sites, accurate listings, and structure Google can read, so content and ads actually convert.', 'Design to live site in 14 days', 'auto'],
      ['AUTH', 'Make Google trust us', 'Authority & editorial trust', 'Health content is held to a higher trust bar. Editorial standards and earned links build the credibility Google looks for.', 'Credibility that compounds', 'auto'],
      ['TEAM', 'Help my staff sound like experts', 'Admissions training content', 'Plain-language guides that help intake staff spot caller cues and know when to suggest a specific program.', 'Better conversations on every call', 'auto']
    ];
    const services = svcData.map((d, i) => {
      const o = ease(c((ps - i * 0.08) * 2.2));
      return { code: d[0], problem: d[1], title: d[2], body: d[3], proof: d[4], span: d[5], tint: tints[i][0], ink: tints[i][1], op: o.toFixed(3), y: Math.round((1 - o) * 40) };
    });

    // Search funnel
    const fm = s.fm || 'adsup';
    const typ = fm === 'typical';
    const cnt = s.fcnt || { t: 0, m: 0, b: 0, miss: 0, adm: 0 };
    const flash = s.fflash || '';
    const BAND = {
      t: { tag: 'TOFU · AWARENESS', title: '“Something’s wrong”', stages: 'Recognize the problem · Understand what’s happening', caught: 'SEO guides, self-assessments, and signs-and-symptoms pages', on: '#DCEBFD', ink: '#0F3F8C' },
      m: { tag: 'MOFU · CONSIDERATION', title: '“What are my options?”', stages: 'Understand the options', caught: 'Level-of-care comparisons, insurance pages, and retargeting ads', on: '#A9C8F7', ink: '#0F2F6B' },
      b: { tag: 'BOFU · DECISION', title: '“I need help now”', stages: 'Get into treatment', caught: 'Google Ads, landing pages, Google Business Profile, and tracked calls', on: '#1F6FE0', ink: '#FFFFFF' }
    };
    const fb = {};
    ['t', 'm', 'b'].forEach((k) => {
      const off = typ && k !== 'b';
      fb[k] = { bg: off ? '#EEE9E1' : BAND[k].on, ink: off ? '#8A8F9C' : BAND[k].ink, tag: off ? '#8A8F9C' : (k === 'b' ? '#D6E6FF' : '#1E63C9') };
    });
    const fcards = ['t', 'm', 'b'].map((k) => {
      const off = typ && k !== 'b';
      const hit = flash === k;
      return {
        tag: BAND[k].tag, title: BAND[k].title, stages: BAND[k].stages, caught: off ? 'Nothing. These searches go to a competitor.' : BAND[k].caught,
        pill: off ? 'Missed ' + (cnt['miss' + k] || 0) : 'Caught ' + cnt[k],
        pillBg: off ? '#F6DDD3' : '#E3F6EE', pillInk: off ? '#9A3416' : '#1C7A5E',
        bg: off ? '#F7F4EF' : '#FFFFFF', border: hit ? (off ? '#F06A4D' : '#1F6FE0') : '#ECE5D9',
        tagInk: off ? '#8A8F9C' : '#1E63C9', titleInk: off ? '#8A8F9C' : '#0F1B33'
      };
    });
    const dropArr = s.drops || [];
    const drops = Array.from({ length: 6 }, (_, i) => {
      const d = dropArr[i];
      if (!d) return { q: '', left: '50', top: -130, op: 0, opDur: 0, scale: 1, dur: 0, ease: 'linear', border: '#FFFFFF', ink: '#0F1B33', deco: 'none' };
      let left = d.x0, top = -130, op = 0, scale = 1, dur = 0, ease = 'linear';
      if (d.phase >= 1) { left = d.mx; top = 28; op = 1; dur = 1.1; ease = 'cubic-bezier(.2,.6,.4,1)'; }
      if (d.phase >= 2) { left = d.missed ? (d.tx < 50 ? -6 : 106) : d.tx; top = d.missed ? d.ty + 40 : d.ty; op = d.missed ? 0.75 : 1; dur = 1.3; ease = 'cubic-bezier(.5,0,.75,.4)'; }
      if (d.phase >= 3) { if (d.missed) { top = d.ty + 260; op = 0; } else { top = d.ty + 18; op = 0; scale = 0.8; } dur = 1.2; ease = 'ease-in'; }
      const bad = d.missed && d.phase >= 2;
      return { q: d.q, left: left.toFixed(1), top: Math.round(top), op, opDur: d.phase >= 1 ? 0.5 : 0, scale, dur, ease,
        border: bad ? '#F06A4D' : (d.band === 'b' ? '#1F6FE0' : d.band === 'm' ? '#6E9BE0' : '#9EC2F5'),
        ink: bad ? '#9A3416' : '#0F1B33', deco: bad ? 'line-through' : 'none' };
    });
    const setFm = (v) => () => this.setState({ fm: v, fcnt: { t: 0, m: 0, b: 0, miss: 0, adm: 0 }, drops: [], fflash: '' });
    const fmVals = {
      fmAdsup: setFm('adsup'), fmTypical: setFm('typical'),
      fmAdsupOn: typ ? 'false' : 'true', fmTypicalOn: typ ? 'true' : 'false',
      fmAdsupBg: typ ? 'transparent' : '#0F1B33', fmAdsupInk: typ ? '#3B465F' : '#FFFFFF',
      fmTypicalBg: typ ? '#C24A2E' : 'transparent', fmTypicalInk: typ ? '#FFFFFF' : '#3B465F',
      fmMsg: typ ? 'Most agencies only bid on the bottom of the funnel. By the time someone searches “near me,” a competitor has already earned their trust.' : 'Every search has a page or an ad waiting for it, so you’re the name they trust before they’re ready to call.',
      fmMsgInk: typ ? '#9A3416' : '#1C7A5E',
      fAdmits: String(cnt.adm)
    };

    // Platforms
    const pfData = [
      ['GS', 'Google Search', 'Organic search', '#E8F1FF', '#1E63C9'], ['B', 'Bing', 'Organic search', '#E8F1FF', '#1E63C9'],
      ['GBP', 'Google Business Profile', 'Local & maps', '#FFF4DE', '#9A5B00'], ['GA', 'Google Ads', 'Paid search', '#E8F1FF', '#1E63C9'],
      ['M', 'Meta', 'Social', '#EEF0FF', '#4B4FC9'], ['MA', 'Meta Ads', 'Paid social', '#EEF0FF', '#4B4FC9'],
      ['CTM', 'CallTrackingMetrics', 'Call tracking', '#FDECE7', '#C24A2E'], ['GA4', 'Google Analytics 4', 'Analytics', '#E3F6EE', '#1C7A5E'],
      ['GSC', 'Google Search Console', 'Search data', '#E3F6EE', '#1C7A5E']
    ];
    // Logo files live in assets/img/platforms/. Leave a slug out of PF_LOGOS and the tile shows initials instead.
    const PF_LOGOS = window.PF_LOGOS || {};
    const slug = (n) => n.toLowerCase().replace(/[^a-z0-9]+/g, '-');
    const platforms = pfData.concat(pfData).map((d) => {
      const logo = PF_LOGOS[slug(d[1])];
      return { mark: d[0], name: d[1], role: d[2], tint: logo ? '#FFFFFF' : d[3], ink: d[4], logo: logo ? 'assets/img/platforms/' + logo : '', hasLogo: !!logo, noLogo: !logo };
    });

    // Websites showcase
    const ws = s.wsel || 0;
    const auto = !s.wHover && !s.wUser;
    const sites = [
      ['A', 'Detox & residential', 'Photo-led hero with a 24/7 admissions bar', 'SUD', 'larkspurrecovery.com'],
      ['B', 'Mental health PHP/IOP', 'A self check-in that starts the conversation', 'MH', 'tidewell.com'],
      ['C', 'Dual diagnosis', 'Program finder that routes to the right level of care', 'DUAL', 'quarryhillwellness.com'],
      ['D', 'Outpatient MAT clinic', 'Mobile-first booking for same-week visits', 'MAT', 'bramblecresthealth.com'],
      ['E', 'Supportive housing', 'Editorial, home-like feel with a tour CTA', 'SLE', 'willethouse.com']
    ].map((d, i) => {
      const on = i === ws;
      return {
        isA: d[0] === 'A', isB: d[0] === 'B', isC: d[0] === 'C', isD: d[0] === 'D', isE: d[0] === 'E',
        title: d[1], sub: d[2], tag: d[3], url: d[4],
        pressed: on ? 'true' : 'false', hidden: on ? 'false' : 'true',
        pick: () => this.setState({ wsel: i, wUser: true }),
        bg: on ? '#FFFFFF' : 'rgba(255,255,255,0.45)', border: on ? '#1F6FE0' : '#E2DACC',
        shadow: on ? '0 18px 36px -22px rgba(31,111,224,0.55)' : 'none',
        tagBg: on ? '#E8F0FD' : '#FBF8F3', tagColor: on ? '#1E63C9' : '#5E6880',
        prog: on && auto && this._wTick === ws ? 100 : 0, progT: on && auto ? 5 : 0,
        op: on ? 1 : 0, dy: on ? 0 : 14
      };
    });
    // Restart the progress bar on each new slide: render at 0 first, then grow to 100.
    if (this._wTick !== ws) { const t = ws; setTimeout(() => { this._wTick = t; this.setState({}); }, 40); }
    const wUrl = sites[ws].url;
    const workX = 0;

    // Stats
    const pst = ease(s.live ? s.pStats : 1);
    const c1 = String(Math.round(14 * pst));
    const c2 = (26.5 * pst).toFixed(1);
    const c3 = String(Math.round(331 * pst));
    const c4 = (pst >= 1 ? 3.4 : 3.4 * pst).toFixed(1);

    // Tabs
    const tabData = [
      ['Substance use', 'Substance use primary', 'Marketing for every level of care, from detox and residential to PHP and IOP, with keyword strategy mapped to each one.', ['Level-of-care pages that match intent', 'Paid search split by detox, residential, and outpatient', 'Insurance and VOB paths built into every page'], ['alcohol detox near me', 'residential rehab [CITY]', 'IOP for addiction']],
      ['Mental health', 'Mental health primary', 'Keyword strategy that brings higher-quality calls and more verifications of benefits.', ['Condition pages for anxiety, depression, trauma, and more', 'PHP and IOP positioning families understand', 'Call scoring to separate real inquiries from noise'], ['PHP for anxiety', 'mental health IOP near me', 'depression treatment program']],
      ['Dual diagnosis', 'Dual diagnosis', 'Reach people with co-occurring conditions, and the people who don’t know they have one yet.', ['Content clusters that connect symptoms to care', 'Education-first pages that build trust', 'Retargeting for longer decision cycles'], ['dual diagnosis treatment', 'drinking to cope with anxiety', 'co-occurring disorder rehab']],
      ['Outpatient MAT', 'Outpatient MAT clinics', 'Dignified, person-first brand positioning that reduces stigma from the first click.', ['Local SEO for every clinic location', 'Clear, judgment-free appointment paths', 'Google Business Profiles that convert'], ['suboxone clinic near me', 'MAT program [CITY]', 'methadone alternatives']],
      ['Supportive housing', 'Supportive housing', 'Standalone sober living or housing paired with PHP and IOP programs.', ['Referral-friendly pages for clinicians', 'Clear house rules, pricing, and availability', 'Paths that connect housing to your clinical program'], ['sober living [CITY]', 'recovery housing near me', 'sober living with IOP']]
    ];
    const tabs = tabData.map((d, i) => {
      const on = s.tab === i;
      return { label: d[0], pressed: on ? 'true' : 'false', pick: () => this.setState({ tab: i }), bg: on ? '#0F1B33' : '#FFFFFF', color: on ? '#FFFFFF' : '#0F1B33', border: on ? '#0F1B33' : '#D9D2C5' };
    });
    const td = tabData[s.tab];
    const tab = { title: td[1], body: td[2], points: td[3], queries: td[4] };

    // Team
    const po = s.live ? s.pOps : 1;
    const team = [
      ['Danny Felici', 'Partner · 10+ years across BD, admissions, contact center, and digital', '#DCE7F7'],
      ['James Hull', 'Partner · Former treatment center owner', '#F6DDD3']
    ].map((d, i) => { const o = ease(c((po - i * 0.12) * 2)); return { name: d[0], role: d[1], tone: d[2], op: o.toFixed(3), x: Math.round((1 - o) * 30) }; });

    // FAQ
    const faqData = [
      ['How do you measure success?', 'Qualified calls, conversions, admissions, and census. Clicks and traffic are inputs, not results.'],
      ['How are you different from other agencies?', 'We’re former owners and operators. We build around what fills census, and you never have to explain your industry to us.'],
      ['Do you replace our existing marketing setup?', 'No. We enhance what’s working, fix what’s broken, and connect it so every channel is measured the same way.'],
      ['What services do you offer?', 'Web design and development, SEO, PPC, social media, content, local citations, call tracking, conversion rate optimization, and admissions workflow support.'],
      ['How fast will we see results?', 'Quick wins typically land in 30–60 days, usually from local search. Sustainable growth builds over 3–6 months.']
    ];
    const faqs = faqData.map((d, i) => {
      const open = s.faq === i;
      return { q: d[0], a: d[1], open, rot: open ? 45 : 0, border: open ? '#1F6FE0' : '#ECE5D9', toggle: () => this.setState({ faq: open ? -1 : i }) };
    });

    return {
      steps, admitSrc, journeyPct: (s.step + 1) * 20, admitOp: admit ? 1 : 0, admitY: admit ? 0 : 14, admitScale: admit ? 1 : 0.9,
      platforms, refRJ: this._refs.rj, fb, fcards, drops, ...fmVals,
      refProcess: this._refs.process, refServices: this._refs.services, refWork: this._refs.work, refStage: this._refs.stage, wScale: s.wScale || 1, wUrl, wHoverOn: () => this.setState({ wHover: true }), wHoverOff: () => this.setState({ wHover: false }), refStats: this._refs.stats, refOps: this._refs.ops,
      processH: 'auto', workH: 'auto',
      phases, replayBuild: () => this.startBuild(),
      edges, edgeLabels, gnodes, modes, panel, hasSel: !!sel || phSel != null, clearSel: () => this.setState({ sel: null, phase: null }),
      services, sites, workX, c1, c2, c3, c4, tabs, tab, team, faqs
    };
  }
}
