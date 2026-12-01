// HELIMAC MATERIALS — mobile menu + contact form (opens the user's mail app; no data is sent to any server)
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus(); }
    });
  }

  var form = document.getElementById('interest');
  if (!form) return;
  var pl = document.documentElement.lang === 'pl';
  var TO = 'kontakt@helimac.pl';
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var email = form.email.value.trim();
    var err = document.getElementById('f-email-err');
    var ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    err.hidden = ok;
    form.email.setAttribute('aria-invalid', ok ? 'false' : 'true');
    if (!ok) { form.email.focus(); return; }
    var lines = [
      (pl ? 'E-mail: ' : 'E-mail: ') + email,
      (pl ? 'Imię: ' : 'Name: ') + form.name.value.trim(),
      (pl ? 'Firma: ' : 'Company: ') + form.company.value.trim(),
      (pl ? 'Zainteresowanie: ' : 'Interest: ') + form.topic.value,
      (pl ? 'Zgoda na informacje o postępach: ' : 'Consent to project updates: ') + (form.updates.checked ? (pl ? 'TAK' : 'YES') : (pl ? 'NIE' : 'NO')),
      '',
      form.message.value.trim().slice(0, 3000)
    ];
    var subject = 'HELIMAC MATERIALS – ' + form.topic.value;
    var href = 'mailto:' + TO + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
    var msg = document.getElementById('form-msg');
    msg.textContent = pl
      ? 'Otwieramy Twój program pocztowy. Wiadomość zostanie wysłana dopiero, gdy klikniesz „Wyślij” w programie pocztowym. Jeśli nic się nie otworzyło, napisz na ' + TO + '.'
      : 'Opening your e-mail app. The message is sent only when you press “Send” there. If nothing opened, write to ' + TO + '.';
    window.location.href = href;
  });
})();

// Catalogue filter (progressive enhancement: without JS all cards are visible)
(function () {
  var chips = document.querySelectorAll('.chip[data-filter]');
  var cards = document.querySelectorAll('#mat-grid .mat');
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      var f = c.getAttribute('data-filter');
      chips.forEach(function (x) { x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
      cards.forEach(function (card) { card.hidden = !(f === 'all' || card.getAttribute('data-cat') === f); });
    });
  });
})();
