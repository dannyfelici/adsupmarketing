// Census gap planner. All math runs in the browser; nothing is sent anywhere.
(function () {
  // Cost per admit by payer, from AdsUp client averages. Treated as planning
  // assumptions, shown to visitors only as a range.
  var CPA = { oon: 3500, inn: 2250, mcd: 750 };
  var BASE_ANSWER = 0.9;      // the CPA averages assume roughly 90% live answer
  var TYPICAL_RATE = 0.1;     // used when the visitor doesn't know their rate
  var $ = function (id) { return document.getElementById(id); };
  var mix = { oon: 40, inn: 45, mcd: 15 };
  var los = 28;

  function n(id) { var v = parseFloat($(id).value); return isFinite(v) && v > 0 ? v : 0; }
  function money(x) {
    if (x >= 1000) return '$' + (Math.round(x / 500) * 500 / 1000).toFixed(x < 10000 ? 1 : 0).replace(/\.0$/, '') + 'k';
    return '$' + Math.round(x / 50) * 50;
  }
  function set(id, txt) {
    var el = $(id);
    if (el.textContent !== txt) { el.textContent = txt; el.classList.remove('bump'); void el.offsetWidth; el.classList.add('bump'); }
  }

  // Keep the three payer sliders at 100% by rescaling the other two.
  function rebalance(changed) {
    var keys = ['oon', 'inn', 'mcd'];
    mix[changed] = +$(changed).value;
    var others = keys.filter(function (k) { return k !== changed; });
    var rest = 100 - mix[changed];
    var sum = mix[others[0]] + mix[others[1]];
    if (sum === 0) { mix[others[0]] = rest / 2; mix[others[1]] = rest / 2; }
    else { mix[others[0]] = rest * mix[others[0]] / sum; mix[others[1]] = rest - mix[others[0]]; }
    keys.forEach(function (k) { $(k).value = Math.round(mix[k]); });
  }

  function calc() {
    var beds = n('beds'), cur = n('cur'), tgt = n('tgt');
    var ans = +$('ans').value / 100;
    var unknown = $('unk').checked;
    $('rate').disabled = unknown;
    var rate = unknown ? TYPICAL_RATE : +$('rate').value / 100;

    var o = mix.oon / 100, i = mix.inn / 100, m = mix.mcd / 100;
    $('oonv').textContent = Math.round(mix.oon) + '%';
    $('innv').textContent = Math.round(mix.inn) + '%';
    $('mcdv').textContent = Math.round(mix.mcd) + '%';
    $('b1').style.flex = o; $('b2').style.flex = i; $('b3').style.flex = m;
    $('losv').textContent = los + ' days';
    $('ansv').textContent = Math.round(ans * 100) + '%';
    $('ratev').textContent = unknown ? '8–12%' : Math.round(rate * 100) + '%';

    var turns = 30 / los;
    var needAt = tgt * turns, needNow = cur * turns;
    var add = Math.max(0, needAt - needNow);
    var addR = Math.round(add);
    var qual = add / rate;
    var inbound = qual / ans;

    var blended = o * CPA.oon + i * CPA.inn + m * CPA.mcd;
    var answerDrag = Math.max(1, BASE_ANSWER / ans);
    var mid = add * blended * answerDrag;
    var lo = mid * 0.85, hi = mid * 1.2;
    if (unknown) { lo = mid * 0.75; hi = mid * 1.35; }

    set('oAdm', (addR > 0 ? '+' : '') + addR);
    set('oTgt', String(Math.round(tgt)));
    set('oCalls', String(Math.round(inbound)));
    set('oQual', String(Math.round(qual)));
    set('oNew', String(addR));
    set('oBud', add < 0.5 ? 'Hold steady' : money(lo) + ' – ' + money(hi));

    // Channel split by payer mix.
    var ppc = 0.6 * o + 0.45 * i + 0.2 * m;
    var local = 0.15 * o + 0.2 * i + 0.35 * m;
    if (los <= 10) { ppc += 0.08; local -= 0.04; }   // detox: urgent, same-day searches
    var seo = 1 - ppc - local;
    $('s1').style.flex = local; $('s2').style.flex = seo; $('s3').style.flex = ppc;
    $('p1').textContent = Math.round(local * 100) + '%';
    $('p2').textContent = Math.round(seo * 100) + '%';
    $('p3').textContent = Math.round(ppc * 100) + '%';

    // Insights.
    var out = [];
    if (tgt > beds && beds > 0) out.push(['warn', '!', 'Your target census is higher than your <b>' + beds + ' beds or slots</b>. Double-check the target, or plan for added capacity first.']);
    if (add < 0.5) out.push(['tip', '✓', 'You\'re at or above your target. Your marketing goal is to <b>hold about ' + Math.round(needNow) + ' admits a month</b> and protect your rankings and local visibility.']);
    if (ans < 0.9 && add >= 0.5) {
      var inb95 = qual / 0.95;
      var save = mid - add * blended * Math.max(1, BASE_ANSWER / 0.95);
      out.push(['warn', '!', 'Answering <b>95% of calls live</b> instead of ' + Math.round(ans * 100) + '% means you\'d need about <b>' + Math.round(inbound - inb95) + ' fewer calls</b> a month' + (save > 250 ? ', worth roughly <b>' + money(save) + ' a month</b> in spend' : '') + '. About 1 in 4 calls come after hours.']);
    }
    out.push(['info', 'i', 'A ' + los + '-day stay means each bed turns over about <b>' + turns.toFixed(1) + ' times a month</b>. Holding a census of ' + Math.round(tgt) + ' takes about <b>' + Math.round(needAt) + ' admits a month</b>, not just the new ones.']);
    if (m >= 0.4) out.push(['tip', '✓', 'With a large Medicaid share, <b>local search and your Google Business Profile</b> usually produce admits first, and at the lowest cost.']);
    else if (o >= 0.5) out.push(['info', 'i', 'Out-of-network admits cost the most to win. <b>Paid search</b> carries the early months while organic authority builds.']);
    out.push(['info', 'i', 'Expect paid search to produce calls within weeks, local search in <b>30 to 60 days</b>, and organic rankings in <b>3 to 6 months</b>.']);
    $('ins').innerHTML = out.slice(0, 4).map(function (x) {
      return '<div class="ins ' + x[0] + '"><span class="ic">' + x[1] + '</span><div>' + x[2] + '</div></div>';
    }).join('');

    window._plan = { addR: addR, inbound: Math.round(inbound), bud: $('oBud').textContent, tgt: Math.round(tgt) };
  }

  // Wire up the controls.
  [].forEach.call(document.querySelectorAll('#loc button'), function (b) {
    b.addEventListener('click', function () {
      [].forEach.call(document.querySelectorAll('#loc button'), function (x) { x.classList.remove('on'); x.setAttribute('aria-checked', 'false'); });
      b.classList.add('on'); b.setAttribute('aria-checked', 'true');
      los = +b.dataset.los; $('los').value = los; calc();
    });
  });
  $('los').addEventListener('input', function () { los = +this.value; calc(); });
  ['oon', 'inn', 'mcd'].forEach(function (k) { $(k).addEventListener('input', function () { rebalance(k); calc(); }); });
  ['beds', 'cur', 'tgt'].forEach(function (k) { $(k).addEventListener('input', calc); });
  ['ans', 'rate', 'unk'].forEach(function (k) { $(k).addEventListener('input', calc); });
  $('emailBtn').addEventListener('click', function () {
    var p = window._plan || {};
    var body = 'My census gap plan from AdsUp Marketing:%0A%0A' +
      'Target census: ' + p.tgt + '%0A' +
      'Additional admits needed per month: ' + p.addR + '%0A' +
      'Inbound calls needed per month: ' + p.inbound + '%0A' +
      'Suggested monthly investment: ' + encodeURIComponent(p.bud) + '%0A%0A' +
      'Planner: ' + encodeURIComponent(location.href);
    location.href = 'mailto:?subject=' + encodeURIComponent('My census gap plan') + '&body=' + body;
  });
  calc();
})();
