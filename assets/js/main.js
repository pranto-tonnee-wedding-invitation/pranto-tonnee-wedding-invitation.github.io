/* প্রান্ত ও তন্নী — বিবাহোত্তর সংবর্ধনা (no external libraries) */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const root = document.documentElement;
  const RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const EVENT = new Date('2027-01-09T18:00:00+06:00');
  const PHONE = '8801799591908'; // RSVP messages go to this WhatsApp number
  const ADDRESS = 'দ্য ক্যাফে রিও (The Cafe Rio), গুলশান-১, ঢাকা';
  const MAP_LINK = 'https://maps.app.goo.gl/JpM22k8oPQzrHsJF7';
  const BN = '০১২৩৪৫৬৭৮৯';
  const bn = (v) => String(v).replace(/\d/g, (d) => BN[d]);

  root.classList.add('js');

  /* ---------- opening cover ---------- */
  const cover = $('#cover');
  let opened = false;
  function openCover() {
    if (opened) return;
    opened = true;
    playSong();
    cover.classList.add('opening');                 // seal lifts, doors swing open
    const zoomAt = RM ? 0 : 1700;
    setTimeout(() => {
      cover.classList.add('zoom');                  // fly through the doorway
      root.classList.remove('is-locked');
      root.classList.add('is-ready');
      petals(26);
    }, zoomAt);
    setTimeout(() => {
      cover.classList.add('gone');
      const id = decodeURIComponent(location.hash.slice(1));
      const t = id && document.getElementById(id);
      if (t) t.scrollIntoView();
    }, zoomAt + (RM ? 300 : 1500));
  }
  cover.addEventListener('click', openCover);
  cover.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openCover(); } });
  cover.addEventListener('wheel', openCover, { passive: true });
  let ty = null;
  cover.addEventListener('touchstart', (e) => { ty = e.touches[0].clientY; }, { passive: true });
  cover.addEventListener('touchmove', (e) => { if (ty !== null && Math.abs(e.touches[0].clientY - ty) > 30) openCover(); }, { passive: true });
  cover.focus({ preventScroll: true });

  function petals(n) {
    if (RM) return;
    const box = document.createElement('div');
    box.className = 'petals';
    document.body.appendChild(box);
    const colors = ['#d9b8c1', '#a98390', '#eadbd5', '#c9a78f', '#b9c2b4'];
    for (let i = 0; i < n; i++) {
      const p = document.createElement('i');
      p.className = 'petal';
      p.style.left = `${Math.random() * 100}%`;
      p.style.background = colors[i % colors.length];
      p.style.setProperty('--dx', `${Math.round(Math.random() * 200 - 100)}px`);
      p.style.setProperty('--rot', `${Math.round(240 + Math.random() * 480)}deg`);
      p.style.animationDuration = `${(5 + Math.random() * 4).toFixed(2)}s`;
      p.style.animationDelay = `${(0.6 + Math.random() * 2.2).toFixed(2)}s`;
      box.appendChild(p);
    }
    setTimeout(() => box.remove(), 12000);
  }

  /* ---------- reveal on scroll ---------- */
  const io = 'IntersectionObserver' in window
    ? new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' })
    : null;
  $$('[data-r]').forEach((el) => (io ? io.observe(el) : el.classList.add('in')));

  /* ---------- countdown (Bangla digits) ---------- */
  (function countdown() {
    const u = { d: $('[data-u="d"]'), h: $('[data-u="h"]'), m: $('[data-u="m"]'), s: $('[data-u="s"]') };
    let timer = 0;
    const pad = (n) => bn(String(n).padStart(2, '0'));
    const tick = () => {
      let s = Math.max(0, Math.floor((EVENT - Date.now()) / 1000));
      u.d.textContent = pad(Math.floor(s / 86400)); s %= 86400;
      u.h.textContent = pad(Math.floor(s / 3600)); s %= 3600;
      u.m.textContent = pad(Math.floor(s / 60));
      u.s.textContent = pad(s % 60);
      if (EVENT - Date.now() <= 0) { $('#cdNote').textContent = 'আলহামদুলিল্লাহ, অনুষ্ঠান শুরু হয়েছে!'; clearInterval(timer); }
    };
    tick();
    timer = setInterval(tick, 1000);
  })();

  /* ---------- calendar: January 2027 ---------- */
  (function calendar() {
    const first = new Date(2027, 0, 1).getDay();
    let html = '<tr>', col = 0;
    for (let i = 0; i < first; i++) { html += '<td></td>'; col++; }
    for (let d = 1; d <= 31; d++) {
      html += d === 9 ? `<td class="day"><span>${bn(d)}</span></td>` : `<td>${bn(d)}</td>`;
      if (++col % 7 === 0 && d < 31) html += '</tr><tr>';
    }
    while (col % 7) { html += '<td></td>'; col++; }
    $('#calbody').innerHTML = `${html}</tr>`;
  })();

  /* ---------- calendar buttons ---------- */
  const TITLE = 'প্রান্ত ও তন্নীর বিবাহোত্তর সংবর্ধনা';
  const DETAILS = `ইনশাআল্লাহ, প্রান্ত ও তন্নীর বিবাহোত্তর সংবর্ধনায় আপনাকে সাদর আমন্ত্রণ। ম্যাপ: ${MAP_LINK}`;
  $('#gcal').href = 'https://calendar.google.com/calendar/render?action=TEMPLATE'
    + `&text=${encodeURIComponent(TITLE)}&dates=20270109T120000Z/20270109T160000Z`
    + `&location=${encodeURIComponent('The Cafe Rio (Gulshan-1), Dhaka')}&details=${encodeURIComponent(DETAILS)}`;
  $('#ics').addEventListener('click', () => {
    const esc = (t) => t.replace(/([,;\\])/g, '\\$1');
    const ics = [
      'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//PrantoTonnee//Wedding//BN', 'BEGIN:VEVENT',
      'UID:pranto-tonnee-20270109@wedding', 'DTSTAMP:20261128T000000Z',
      'DTSTART:20270109T120000Z', 'DTEND:20270109T160000Z',
      `SUMMARY:${esc(TITLE)}`, `LOCATION:${esc('The Cafe Rio (Gulshan-1), Dhaka')}`, `DESCRIPTION:${esc(DETAILS)}`,
      'BEGIN:VALARM', 'TRIGGER:-PT3H', 'ACTION:DISPLAY', `DESCRIPTION:${esc(TITLE)}`, 'END:VALARM',
      'END:VEVENT', 'END:VCALENDAR',
    ].join('\r\n');
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([ics], { type: 'text/calendar;charset=utf-8' }));
    a.download = 'pranto-tonnee.ics';
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  });

  /* ---------- toast / copy / share ---------- */
  let toastT = 0;
  function toast(msg) {
    const t = $('#toast');
    t.textContent = msg; t.classList.add('on');
    clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), 2600);
  }
  const copy = async (text) => { try { await navigator.clipboard.writeText(text); return true; } catch { return false; } };
  $('#copyAddr').addEventListener('click', async () => toast((await copy(ADDRESS)) ? 'ঠিকানা কপি হয়েছে ✓' : ADDRESS));
  $('#share').addEventListener('click', async () => {
    const url = location.href.split('#')[0];
    const data = { title: TITLE, text: 'প্রান্ত ও তন্নীর বিবাহোত্তর সংবর্ধনা · শনিবার, ৯ জানুয়ারি ২০২৭ · সন্ধ্যা ৬টা · দ্য ক্যাফে রিও, গুলশান-১', url };
    if (navigator.share) { try { await navigator.share(data); } catch { /* cancelled */ } return; }
    toast((await copy(url)) ? 'লিংক কপি হয়েছে ✓' : url);
  });

  /* ---------- RSVP → WhatsApp ---------- */
  (function rsvp() {
    const form = $('#rsvpForm'), thanks = $('#thanks'), out = $('#rGuests'), gf = $('#guestsField');
    let guests = 1;
    $$('.stepper button').forEach((b) => b.addEventListener('click', () => {
      guests = Math.min(15, Math.max(1, guests + Number(b.dataset.step)));
      out.textContent = `${bn(guests)} জন`;
    }));
    $$('.choice input').forEach((inp) => inp.addEventListener('change', () => {
      $$('.choice label').forEach((l) => l.classList.toggle('on', l.querySelector('input').checked));
      gf.classList.toggle('off', $('.choice input:checked').value === 'no');
    }));
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const nameEl = $('#rName'), name = nameEl.value.trim();
      if (!name) { nameEl.classList.add('err'); nameEl.focus(); toast('অনুগ্রহ করে আপনার নাম লিখুন'); return; }
      nameEl.classList.remove('err');
      const yes = $('.choice input:checked').value === 'yes';
      const wish = $('#rMsg').value.trim();
      const lines = [
        'আসসালামু আলাইকুম!',
        'প্রান্ত ও তন্নীর বিবাহোত্তর সংবর্ধনা (শনিবার, ৯ জানুয়ারি ২০২৭, সন্ধ্যা ৬টা)',
        '',
        `নাম: ${name}`,
        `উত্তর: ${yes ? 'ইনশাআল্লাহ, উপস্থিত থাকব' : 'দুঃখিত, উপস্থিত থাকতে পারছি না'}`,
      ];
      if (yes) lines.push(`মোট অতিথি: ${bn(guests)} জন`);
      if (wish) lines.push('', `দোয়া ও শুভেচ্ছা: ${wish}`);
      window.open(`https://wa.me/${PHONE}?text=${encodeURIComponent(lines.join('\n'))}`, '_blank', 'noopener');
      form.hidden = true; thanks.hidden = false;
      thanks.scrollIntoView({ block: 'center', behavior: RM ? 'auto' : 'smooth' });
    });
    $('#again').addEventListener('click', () => { thanks.hidden = true; form.hidden = false; });
  })();

  /* ---------- optional music (assets/audio/song.mp3) ---------- */
  const song = $('#song'), musicBtn = $('#music');
  let audioOk = false;
  song.addEventListener('canplay', () => { audioOk = true; musicBtn.hidden = false; if (opened && song.paused) playSong(); }, { once: true });
  song.load();
  function playSong() {
    if (!audioOk) return;
    song.volume = 0.6;
    song.play().then(() => musicBtn.classList.add('playing')).catch(() => {});
  }
  musicBtn.addEventListener('click', () => {
    if (song.paused) playSong(); else { song.pause(); musicBtn.classList.remove('playing'); }
  });
})();
