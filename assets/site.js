/* Cannabis Clinic Cardiff: enquiry helpers.
   1. Open / closed status (UK time, Mon-Fri 9am-5pm) and the out-of-hours note on the mobile bar.
   2. Callback form: checks, then shows a thank-you (preview only: not sent anywhere yet).
   3. Click tracking: pushes call / text / form events to dataLayer for GA4 (via Google Tag Manager at launch).
*/
(function () {
  window.dataLayer = window.dataLayer || [];
  function track(name, extra) {
    var e = { event: 'enquiry_' + name, page: location.pathname };
    for (var k in (extra || {})) e[k] = extra[k];
    window.dataLayer.push(e);
  }

  // 1. Opening hours, in UK time whatever the visitor's clock says
  function ukNow() {
    var parts = new Intl.DateTimeFormat('en-GB', {
      timeZone: 'Europe/London', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23'
    }).formatToParts(new Date());
    var o = {};
    parts.forEach(function (p) { o[p.type] = p.value; });
    return { day: o.weekday, mins: parseInt(o.hour, 10) * 60 + parseInt(o.minute, 10) };
  }
  var now = ukNow();
  var weekday = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'].indexOf(now.day) > -1;
  var open = weekday && now.mins >= 9 * 60 && now.mins < 17 * 60;
  document.documentElement.classList.add(open ? 'is-open' : 'is-closed');
  document.querySelectorAll('[data-open-status]').forEach(function (el) {
    el.textContent = open ? 'Open now. Lines close at 5pm.' : 'Closed now. Text us or leave your number.';
  });
  var note = document.querySelector('.mobile-cta .closed-note');
  if (note && !open) note.hidden = false;

  // 2. Callback forms
  document.querySelectorAll('form.cb-form').forEach(function (f) {
    var started = false;
    f.addEventListener('input', function () {
      if (!started) { started = true; track('form_start', { form: f.dataset.source }); }
    });
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var tel = f.querySelector('input[name="mobile"]');
      var digits = (tel.value || '').replace(/[^\d+]/g, '');
      var ok = f.checkValidity() && digits.replace(/\D/g, '').length >= 10;
      tel.setCustomValidity(digits.replace(/\D/g, '').length >= 10 ? '' : 'Please enter a UK mobile number');
      if (!ok) { f.reportValidity(); return; }
      var by = f.querySelector('input[name="contact_by"]:checked');
      track('form_submit', { form: f.dataset.source, contact_by: by ? by.value : '' });
      // At launch: send to the clinic's form service (Fillout / Make webhook) so it lands on the Monday board.
      f.querySelector('.cb-fields').hidden = true;
      f.querySelector('.cb-done').hidden = false;
    });
  });

  // 3. Call / text taps
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest('a');
    if (!a) return;
    var href = a.getAttribute('href') || '';
    if (href.indexOf('tel:') === 0) track('call_click', { open: open });
    else if (href.indexOf('sms:') === 0) track('text_click', { open: open });
    else if (a.dataset.track === 'callback-jump') track('callback_jump');
  });
})();
