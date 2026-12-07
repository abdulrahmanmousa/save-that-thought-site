// Landing page: headline experiment, privacy-safe page counts, and the waitlist form.
// Counts go to our own endpoint and carry no identifiers, no cookies and no IP storage.
(function () {
  var nav = document.getElementById('nav');
  if (nav) {
    var onScroll = function () { nav.classList.toggle('scrolled', window.scrollY > 8); };
    onScroll(); window.addEventListener('scroll', onScroll, { passive: true });
    var menu = document.getElementById('menu');
    if (menu) menu.addEventListener('click', function () {
      var open = nav.classList.toggle('open'); menu.setAttribute('aria-expanded', String(open));
    });
    nav.querySelectorAll('.nav-links a').forEach(function (a) { a.addEventListener('click', function () { nav.classList.remove('open'); }); });
  }
  var rev = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rev.forEach(function (el) { io.observe(el); });
  } else rev.forEach(function (el) { el.classList.add('in'); });

  var ENDPOINT = 'https://nqvyshoatatriuushwcp.supabase.co/functions/v1/waitlist';
  var lang = document.documentElement.lang === 'ar' ? 'ar' : 'en';
  var params = new URLSearchParams(location.search);
  // ?ref=reddit-adhd style source tags, so each channel's sign-ups can be counted (business/EXPERIMENTS.md).
  var source = (params.get('ref') || params.get('utm_source') || (document.referrer ? new URL(document.referrer).hostname : 'direct'))
    .toLowerCase().replace(/[^a-z0-9_.-]/g, '').slice(0, 40) || 'direct';

  // Experiment E1: which promise makes people join? Variant is sticky per browser; ?v= forces one.
  var VARIANTS = {
    en: {
      a: { h: 'Say it messy.<br>Find it sorted.', l: "Tap once and say what's on your mind. Save That Thought writes it up cleanly, files it in the right folder, and sets the reminder you mentioned. No typing, no organizing." },
      b: { h: 'Brain dump out loud.<br>It sorts itself.', l: "For busy brains that lose ideas between tabs, rooms and meetings. Ramble for as long as you like: it's written up, put in the right folder, and on your Today list when it's due." },
      c: { h: 'Stop typing notes.<br>Just say them.', l: "Typing a to-do takes a minute. Saying it takes three seconds. Save That Thought writes it up, puts it in the right folder and sets the reminder, in English or Arabic." },
    },
    ar: {
      a: { h: 'قلها كما تأتي.<br>تجدها مرتّبة.', l: 'اضغط مرة وقل ما في بالك. يكتبها التطبيق بشكل نظيف، ويضعها في المجلد الصحيح، ويضبط التذكير الذي ذكرته. بلا كتابة ولا ترتيب.' },
      b: { h: 'فضفض بصوتك.<br>وهي تترتب وحدها.', l: 'للأفكار التي تضيع بين العمل والمشاوير. تكلم براحتك، فتُكتب الفكرة وتوضع في مكانها وتظهر في مهام اليوم في موعدها.' },
      c: { h: 'توقف عن كتابة الملاحظات.<br>قلها فقط.', l: 'كتابة مهمة تأخذ دقيقة، وقولها يأخذ ثلاث ثوانٍ. يكتبها التطبيق ويضعها في المجلد الصحيح ويضبط التذكير، بالعربية أو الإنجليزية.' },
    },
  };
  var variant = params.get('v');
  try {
    if (!VARIANTS[lang][variant]) variant = localStorage.getItem('stt_v');
  } catch (e) {}
  if (!VARIANTS[lang][variant]) variant = ['a', 'b', 'c'][Math.floor(Math.random() * 3)];
  try { localStorage.setItem('stt_v', variant); } catch (e) {}
  var h = document.getElementById('headline'), l = document.getElementById('lede');
  if (h && l) { h.innerHTML = VARIANTS[lang][variant].h; l.textContent = VARIANTS[lang][variant].l; }

  function count(event) {
    var body = JSON.stringify({ event: event, variant: variant, source: source, lang: lang });
    try {
      if (navigator.sendBeacon) navigator.sendBeacon(ENDPOINT + '?kind=event', new Blob([body], { type: 'text/plain' }));
      else fetch(ENDPOINT + '?kind=event', { method: 'POST', body: body, keepalive: true }).catch(function () {});
    } catch (e) {}
  }
  count('view');
  document.querySelectorAll('[data-cta]').forEach(function (a) {
    a.addEventListener('click', function () { count(a.getAttribute('data-cta')); });
  });
  var pricing = document.getElementById('pricing');
  if (pricing && 'IntersectionObserver' in window) {
    var seen = false;
    new IntersectionObserver(function (es) { if (!seen && es[0].isIntersecting) { seen = true; count('pricing_view'); } }, { threshold: 0.4 }).observe(pricing);
  }
  document.querySelectorAll('.faq details').forEach(function (d) {
    d.addEventListener('toggle', function () { if (d.open) count('faq_open'); });
  });

  var form = document.getElementById('form');
  if (!form) return;
  var ok = document.getElementById('ok'), err = document.getElementById('err');
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    err.style.display = 'none';
    var f = new FormData(form);
    var email = String(f.get('email') || '').trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      err.textContent = lang === 'ar' ? 'اكتب إيميل صحيح.' : 'Please enter a valid email.';
      err.style.display = 'block';
      return;
    }
    var payload = {
      email: email, interest: f.get('interest'), segment: f.get('segment') || null, note: f.get('note') || null,
      website: f.get('website') || '', lang: lang, source: source + '.' + variant,
    };
    var btn = form.querySelector('button[type=submit]');
    btn.disabled = true;
    fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) })
      .then(function (r) { if (!r.ok) throw new Error(String(r.status)); return r.json(); })
      .then(function () {
        ok.style.display = 'block';
        form.querySelectorAll('input,select,textarea,button').forEach(function (x) { x.disabled = true; });
      })
      .catch(function () {
        // Endpoint not reachable: fall back to email so no sign-up is lost.
        btn.disabled = false;
        var subject = encodeURIComponent('Save That Thought early access (' + payload.interest + ')');
        var bodyText = encodeURIComponent('Please add me to the list.\nPlatform: ' + payload.interest + '\nAbout me: ' + (payload.segment || '-') + '\n' + (payload.note || ''));
        err.innerHTML = (lang === 'ar' ? 'مقدرناش نحفظ ده دلوقتي. ' : "We couldn't save that just now. ") +
          '<a href="mailto:abdomousa20102011@gmail.com?subject=' + subject + '&body=' + bodyText + '">' +
          (lang === 'ar' ? 'ابعتلنا إيميل وهنضيفك بنفسنا' : "Email us and we'll add you by hand") + '</a>.';
        err.style.display = 'block';
      });
  });
})();
