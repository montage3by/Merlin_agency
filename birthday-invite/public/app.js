(() => {
  const data = window.__INVITE__;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  document.documentElement.classList.add('js');

  /* ---------- появление при скролле ---------- */
  const io = new IntersectionObserver(
    (entries) => entries.forEach((e) => e.isIntersecting && (e.target.classList.add('is-in'), io.unobserve(e.target))),
    { threshold: 0.12, rootMargin: '0px 0px -40px 0px' },
  );
  $$('.reveal').forEach((el) => io.observe(el));

  /* ---------- обратный отсчёт ---------- */
  const start = new Date(data.event.start).getTime();
  const plural = (n, [one, few, many]) => {
    const m10 = n % 10, m100 = n % 100;
    if (m10 === 1 && m100 !== 11) return one;
    if (m10 >= 2 && m10 <= 4 && (m100 < 12 || m100 > 14)) return few;
    return many;
  };
  const labels = {
    days: ['день', 'дня', 'дней'],
    hours: ['час', 'часа', 'часов'],
    minutes: ['минута', 'минуты', 'минут'],
    seconds: ['секунда', 'секунды', 'секунд'],
  };
  function tick() {
    const diff = start - Date.now();
    if (diff <= 0) {
      $('.countdown__grid').hidden = true;
      $('.countdown__done').hidden = false;
      return;
    }
    const parts = {
      days: Math.floor(diff / 864e5),
      hours: Math.floor(diff / 36e5) % 24,
      minutes: Math.floor(diff / 6e4) % 60,
      seconds: Math.floor(diff / 1e3) % 60,
    };
    for (const [k, v] of Object.entries(parts)) {
      $(`[data-cd="${k}"]`).textContent = String(v).padStart(2, '0');
      $(`[data-cd-label="${k}"]`).textContent = plural(v, labels[k]);
    }
    setTimeout(tick, 1000 - (Date.now() % 1000));
  }
  tick();

  /* ---------- календарь: Android → Google Calendar, остальные → .ics ---------- */
  if (/android/i.test(navigator.userAgent)) {
    const s = new Date(data.event.start);
    const e = new Date(s.getTime() + (data.event.durationHours || 3) * 36e5);
    const f = (d) => d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
    const q = new URLSearchParams({
      action: 'TEMPLATE',
      text: data.title,
      dates: `${f(s)}/${f(e)}`,
      location: data.event.address ? [data.event.place, data.event.address].filter(Boolean).join(', ') : '',
    });
    $$('.js-calendar').forEach((a) => {
      a.href = `https://calendar.google.com/calendar/render?${q}`;
      a.target = '_blank';
      a.rel = 'noopener';
    });
  }

  /* ---------- вишлист ---------- */
  const TOKEN_KEY = 'invite-guest-token';
  let token = localStorage.getItem(TOKEN_KEY);
  if (!token) {
    token = crypto.randomUUID ? crypto.randomUUID() : `${Date.now()}-${Math.random().toString(36).slice(2)}-${Math.random().toString(36).slice(2)}`;
    localStorage.setItem(TOKEN_KEY, token);
  }
  const api = async (path, body) => {
    const res = await fetch(path, {
      method: body ? 'POST' : 'GET',
      headers: { 'Content-Type': 'application/json', 'X-Guest-Token': token },
      body: body ? JSON.stringify(body) : undefined,
    });
    const json = await res.json().catch(() => ({}));
    return { ok: res.ok, status: res.status, ...json };
  };

  const cards = new Map($$('.gift').map((el) => [el.dataset.id, el]));

  function applyState(items) {
    if (!items) return;
    for (const { id, reserved, mine } of items) {
      const el = cards.get(id);
      if (!el) continue;
      el.classList.toggle('is-mine', mine);
      el.classList.toggle('is-reserved', reserved && !mine);
      const status = $('.gift__status', el);
      if (mine) {
        status.innerHTML = 'Этот подарок за вами · <button type="button" class="js-release">передумал(а)</button>';
      } else if (reserved) {
        status.textContent = 'Этот подарок уже кто-то выбрал';
      } else {
        status.textContent = '';
      }
    }
  }

  const refresh = () => api('/api/wishlist').then((r) => applyState(r.items)).catch(() => {});
  refresh();
  document.addEventListener('visibilitychange', () => document.visibilityState === 'visible' && refresh());

  const dialog = $('#reserveDialog');
  const form = $('#reserveForm');
  const errorBox = $('.sheet__error', dialog);
  let currentId = null;

  $('#gifts').addEventListener('click', async (e) => {
    const card = e.target.closest('.gift');
    if (!card) return;
    if (e.target.closest('.js-reserve')) {
      currentId = card.dataset.id;
      $('#reserveTitle').textContent = $('.gift__title', card).textContent;
      errorBox.hidden = true;
      dialog.showModal();
    }
    if (e.target.closest('.js-release')) {
      const btn = e.target.closest('.js-release');
      btn.disabled = true;
      const r = await api('/api/release', { id: card.dataset.id });
      applyState(r.items);
      toast(r.ok ? 'Бронь снята, подарок снова свободен' : 'Не получилось снять бронь, попробуйте ещё раз');
    }
  });

  $('[data-close]', dialog).addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (e) => e.target === dialog && dialog.close());

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const submit = $('[type=submit]', form);
    submit.disabled = true;
    try {
      const r = await api('/api/reserve', { id: currentId });
      applyState(r.items);
      if (r.ok) {
        dialog.close();
        toast('Готово! Подарок записан за вами 🎁');
        confetti();
      } else if (r.status === 409) {
        errorBox.textContent = 'Ой, этот подарок только что кто-то выбрал. Посмотрите другие!';
        errorBox.hidden = false;
      } else {
        throw new Error();
      }
    } catch {
      errorBox.textContent = 'Что-то пошло не так. Проверьте интернет и попробуйте ещё раз.';
      errorBox.hidden = false;
    } finally {
      submit.disabled = false;
    }
  });

  /* ---------- галерея: полноэкранный просмотр ---------- */
  const lb = $('#lightbox');
  const lbTrack = $('#lbTrack');
  let lbCount = 0;
  const lbIndex = () => Math.round(lbTrack.scrollLeft / (lbTrack.clientWidth || 1));
  const lbUpdate = () => { $('#lbCount').textContent = `${lbIndex() + 1} / ${lbCount}`; };
  const lbGo = (i, smooth = true) => {
    const n = Math.max(0, Math.min(lbCount - 1, i));
    lbTrack.scrollTo({ left: n * lbTrack.clientWidth, behavior: smooth ? 'smooth' : 'instant' });
  };

  $$('[data-gallery]').forEach((gallery) => {
    gallery.addEventListener('click', (e) => {
      const item = e.target.closest('figure, .ref');
      const img = item && item.querySelector('img');
      if (!img) return;
      const imgs = $$('img', gallery);
      lbCount = imgs.length;
      lbTrack.replaceChildren(
        ...imgs.map((src) => {
          const slide = document.createElement('div');
          slide.className = 'lb__slide';
          const big = document.createElement('img');
          big.src = src.currentSrc || src.src;
          big.alt = src.alt;
          slide.append(big);
          return slide;
        }),
      );
      $('#lbTitle').textContent = gallery.dataset.gallery;
      $('[data-lb-prev]', lb).hidden = lbCount < 2;
      $('[data-lb-next]', lb).hidden = lbCount < 2;
      lb.showModal();
      document.documentElement.style.overflow = 'hidden';
      requestAnimationFrame(() => { lbGo(imgs.indexOf(img), false); lbUpdate(); });
    });
  });
  lbTrack.addEventListener('scroll', () => requestAnimationFrame(lbUpdate), { passive: true });
  $('[data-lb-prev]', lb).addEventListener('click', () => lbGo(lbIndex() - 1));
  $('[data-lb-next]', lb).addEventListener('click', () => lbGo(lbIndex() + 1));
  $('[data-lb-close]', lb).addEventListener('click', () => lb.close());
  lb.addEventListener('click', (e) => e.target.classList.contains('lb__slide') && lb.close());
  lb.addEventListener('close', () => { document.documentElement.style.overflow = ''; });
  lb.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') lbGo(lbIndex() + 1);
    if (e.key === 'ArrowLeft') lbGo(lbIndex() - 1);
  });
  addEventListener('resize', () => lb.open && lbGo(lbIndex(), false));

  /* ---------- тост ---------- */
  let toastTimer;
  function toast(text) {
    const el = $('#toast');
    el.textContent = text;
    el.classList.add('is-on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove('is-on'), 3200);
  }

  /* ---------- конфетти ---------- */
  function confetti() {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const canvas = $('#confetti');
    const ctx = canvas.getContext('2d');
    const dpr = Math.min(devicePixelRatio || 1, 2);
    const W = (canvas.width = innerWidth * dpr);
    const H = (canvas.height = innerHeight * dpr);
    const colors = ['#ff6b4a', '#ffd166', '#a9d4f5', '#bfdcab', '#ffc6d3', '#2b1d14'];
    const parts = Array.from({ length: 160 }, () => ({
      x: W / 2 + (Math.random() - 0.5) * W * 0.2,
      y: H * 0.65,
      vx: (Math.random() - 0.5) * 22 * dpr,
      vy: (-Math.random() * 22 - 10) * dpr,
      w: (6 + Math.random() * 6) * dpr,
      h: (8 + Math.random() * 10) * dpr,
      r: Math.random() * Math.PI,
      vr: (Math.random() - 0.5) * 0.4,
      c: colors[(Math.random() * colors.length) | 0],
    }));
    let frame = 0;
    (function draw() {
      ctx.clearRect(0, 0, W, H);
      for (const p of parts) {
        p.vy += 0.55 * dpr;
        p.vx *= 0.985;
        p.x += p.vx;
        p.y += p.vy;
        p.r += p.vr;
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate(p.r);
        ctx.fillStyle = p.c;
        ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h * Math.abs(Math.cos(p.r * 2)));
        ctx.restore();
      }
      if (++frame < 160) requestAnimationFrame(draw);
      else ctx.clearRect(0, 0, W, H);
    })();
  }
})();
