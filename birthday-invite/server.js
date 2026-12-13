// Приглашение на день рождения: статика + API бронирования подарков.
// Без зависимостей — только встроенные модули Node.
import http from 'node:http';
import { readFile, writeFile, rename, mkdir, stat } from 'node:fs/promises';
import { createReadStream, readFileSync } from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const PUBLIC_DIR = path.join(ROOT, 'public');
const DATA_DIR = process.env.DATA_DIR || path.join(ROOT, 'data');
const DB_FILE = path.join(DATA_DIR, 'reservations.json');
const OVERRIDES_FILE = path.join(DATA_DIR, 'overrides.json');
const UPLOADS_DIR = path.join(DATA_DIR, 'uploads');
const PORT = Number(process.env.PORT) || 3000;
const ADMIN_KEY = process.env.ADMIN_KEY || '';

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.webp': 'image/webp',
  '.woff2': 'font/woff2',
  '.ico': 'image/x-icon',
};

// ---------- контент ----------

const content = JSON.parse(readFileSync(path.join(ROOT, 'content.json'), 'utf8'));
const template = readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const adminTemplate = readFileSync(path.join(ROOT, 'admin.html'), 'utf8');
const itemIds = new Set(content.wishlist.items.map((i) => i.id));

// Правки подарков из админки (название, цена, фото) лежат на томе и накладываются поверх content.json.
let overrides = {};
const items = () => content.wishlist.items.map((i) => ({ ...i, ...(overrides[i.id] || {}) }));

const esc = (s) =>
  String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);

function buildView() {
  const { child, event } = content;
  const start = new Date(event.start);
  const tz = event.timeZone;
  const fmt = (opts) => new Intl.DateTimeFormat('ru-RU', { timeZone: tz, ...opts }).format(start);
  const day = fmt({ day: 'numeric' });
  const month = fmt({ day: 'numeric', month: 'long' }).replace(/^\d+\s*/, '');
  const weekday = fmt({ weekday: 'long' });
  const time = fmt({ hour: '2-digit', minute: '2-digit' });
  const end = new Date(start.getTime() + (event.durationHours || 3) * 3600_000);
  const timeEnd = new Intl.DateTimeFormat('ru-RU', { timeZone: tz, hour: '2-digit', minute: '2-digit' }).format(end);
  const ll = `${event.lon},${event.lat}`;
  const name = child.name?.trim();
  const ageWord = ageInWords(child.age);

  return {
    age: child.age,
    title: child.nameDative ? `${child.nameDative} ${child.age} ${yearsWord(child.age)}! Приглашение на день рождения` : `Мне ${child.age}! Приглашение на день рождения`,
    description: `${content.hero.lead.replace(/\s*\n\s*/g, ' ')} · ${weekday[0].toUpperCase() + weekday.slice(1)}, ${day} ${month}, ${time}–${timeEnd} · Казань, ${event.place.replace(/^Пространство/, 'пространство')}`,
    ogAlt: `${child.nameDative || 'Мне'} ${child.age}! ${day} ${month}, ${time}–${timeEnd}`,
    kicker: content.hero.kicker,
    lead: content.hero.lead,
    signature: name ? `${name}, ${ageWord}` : `Мне ${ageWord}`,
    day,
    month,
    weekday,
    time,
    timeEnd,
    dateShort: `${day} ${month} · ${time}–${timeEnd}`,
    place: event.place,
    address: event.address,
    entrance: event.entrance || '',
    mapUrl: event.mapUrl,
    mapEmbed: `https://yandex.ru/map-widget/v1/?ll=${ll}&z=17&pt=${ll},pm2rdl`,
    map2gis: `https://2gis.ru/kazan/geo/${ll}`,
    wishIntro: content.wishlist.intro,
    wishHowto: content.wishlist.howto,
    shootTitle: content.photoshoot?.title || '',
    outroTitle: content.outro.title,
    outroText: content.outro.text,
  };
}

function yearsWord(n) {
  const m10 = n % 10, m100 = n % 100;
  if (m10 === 1 && m100 !== 11) return 'год';
  if (m10 >= 2 && m10 <= 4 && (m100 < 12 || m100 > 14)) return 'года';
  return 'лет';
}

function ageInWords(n) {
  const words = { 1: 'годик', 2: 'два года', 3: 'три года', 4: 'четыре года', 5: 'пять лет' };
  return words[n] || `${n} лет`;
}

const STORE_NAMES = { ozon: 'Ozon', wb: 'Wildberries', ym: 'Яндекс Маркет', other: 'Магазин' };

function storeOf(url) {
  const host = (() => { try { return new URL(url).hostname; } catch { return ''; } })();
  if (/ozon\./.test(host)) return 'ozon';
  if (/wildberries\.|wb\.ru/.test(host)) return 'wb';
  if (/market\.yandex|ya\.cc/.test(host)) return 'ym';
  return 'other';
}

function renderPlacePhotos() {
  return (content.event.photos || [])
    .map(
      (p, i) => `<figure class="place__photo reveal" style="--i:${i}">
            <picture><source srcset="/img/${esc(p.src)}.webp" type="image/webp"><img src="/img/${esc(p.src)}.jpg" alt="${esc(p.caption)}" loading="lazy"></picture>
            <figcaption><span>${i + 1}</span>${esc(p.caption)}</figcaption>
          </figure>`,
    )
    .join('\n          ');
}

function renderStory() {
  return content.story
    .map(
      (s, i) => `<figure class="polaroid reveal" style="--i:${i}">
          <picture><source srcset="/img/${esc(s.photo)}.webp" type="image/webp"><img src="/img/${esc(s.photo)}.jpg" alt="${esc(s.label)}" loading="lazy"></picture>
          <figcaption><span class="polaroid__label">${esc(s.label)}</span></figcaption>
        </figure>`,
    )
    .join('\n        ');
}

function renderWishlist() {
  return items()
    .map((item, i) => {
      const store = storeOf(item.url);
      const num = String(i + 1).padStart(2, '0');
      const media = item.image
        ? `<img src="${esc(item.image)}" alt="${esc(item.title)}" loading="lazy">`
        : `<span class="gift__num">${num}</span><svg class="gift__icon" viewBox="0 0 48 48" aria-hidden="true"><rect x="7" y="18" width="34" height="24" rx="3"/><rect x="4" y="12" width="40" height="8" rx="2"/><path d="M24 12v30M24 12c-3-6-12-8-12-2 0 3 6 2 12 2zM24 12c3-6 12-8 12-2 0 3-6 2-12 2z"/></svg>`;
      return `<article class="gift reveal" data-id="${esc(item.id)}" style="--i:${i}">
          <div class="gift__media gift__media--${i % 5}${item.image ? ' gift__media--photo' : ''}">
            ${media}
            <span class="chip chip--${store}">${STORE_NAMES[store]}</span>
            <span class="stamp" aria-hidden="true"></span>
          </div>
          <div class="gift__body">
            <h3 class="gift__title">${esc(item.title)}</h3>
            ${item.note ? `<p class="gift__note">${esc(item.note)}</p>` : ''}
            ${item.price ? `<p class="gift__price">${esc(item.price)}</p>` : ''}
            <div class="gift__actions">
              <a class="btn btn--small btn--ghost" href="${esc(item.url)}" target="_blank" rel="noopener">Посмотреть</a>
              <button class="btn btn--small btn--primary js-reserve" type="button">Я подарю</button>
            </div>
            <p class="gift__status" aria-live="polite"></p>
          </div>
        </article>`;
    })
    .join('\n        ');
}

function renderPage(req) {
  const view = buildView();
  const proto = String(req.headers['x-forwarded-proto'] || 'http').split(',')[0];
  const origin = `${proto}://${req.headers['x-forwarded-host'] || req.headers.host}`;
  const clientData = {
    event: content.event,
    title: view.title,
    wishlist: items().map(({ id, title }) => ({ id, title })),
  };
  const raw = {
    json: JSON.stringify(clientData).replace(/</g, '\\u003c'),
    storyHtml: renderStory(),
    placePhotosHtml: renderPlacePhotos(),
    shootRefsHtml: (content.photoshoot?.refs || [])
      .map(
        (r, i) => `<button class="ref reveal" type="button" style="--i:${i}" aria-label="Открыть референс ${i + 1}"><picture><source srcset="/img/${esc(r.src)}.webp" type="image/webp"><img src="/img/${esc(r.src)}.jpg" width="${r.w}" height="${r.h}" alt="Референс фотосессии ${i + 1}" loading="lazy"></picture></button>`,
      )
      .join(''),
    shootHtml: String(content.photoshoot?.text || '').split(/\n{2,}/).map((t) => `<p class="shoot__text">${esc(t)}</p>`).join(''),
    leadHtml: (() => {
      const lead = esc(content.hero.lead);
      const accent = esc(content.hero.leadAccent || '');
      const out = accent && lead.includes(accent) ? lead.replace(accent, `<span class="hl">${accent}</span>`) : lead;
      return out.replace(/\n/g, '<br>');
    })(),
    wishlistHtml: renderWishlist(),
  };
  return template.replace(/\{\{(\w+)\}\}/g, (_, key) => {
    if (key in raw) return raw[key];
    if (key === 'origin') return esc(origin);
    return esc(view[key]);
  });
}

// ---------- хранилище броней ----------

let db = {};
let writeQueue = Promise.resolve();

async function loadDb() {
  await mkdir(DATA_DIR, { recursive: true });
  try {
    db = JSON.parse(await readFile(DB_FILE, 'utf8'));
  } catch (err) {
    if (err.code !== 'ENOENT') console.error('Не удалось прочитать брони:', err);
    db = {};
  }
  await mkdir(UPLOADS_DIR, { recursive: true });
  try {
    overrides = JSON.parse(await readFile(OVERRIDES_FILE, 'utf8'));
  } catch (err) {
    if (err.code !== 'ENOENT') console.error('Не удалось прочитать правки подарков:', err);
    overrides = {};
  }
}

function saveJson(file, data) {
  const snapshot = JSON.stringify(data, null, 2);
  writeQueue = writeQueue.then(async () => {
    const tmp = `${file}.${process.pid}.tmp`;
    await writeFile(tmp, snapshot);
    await rename(tmp, file);
  });
  return writeQueue;
}

const persist = () => saveJson(DB_FILE, db);

const hashToken = (t) => crypto.createHash('sha256').update(String(t)).digest('hex');

function publicWishlist(token) {
  const mine = token ? hashToken(token) : null;
  return items().map((item) => {
    const r = db[item.id];
    return { id: item.id, reserved: Boolean(r), mine: Boolean(r && mine && r.tokenHash === mine) };
  });
}

// ---------- http ----------

function send(res, status, body, headers = {}) {
  const isJson = typeof body !== 'string' && !Buffer.isBuffer(body);
  res.writeHead(status, {
    'Content-Type': isJson ? MIME['.json'] : 'text/plain; charset=utf-8',
    'Cache-Control': 'no-store',
    ...headers,
  });
  res.end(isJson ? JSON.stringify(body) : body);
}

async function readJson(req, limit = 10_000) {
  let size = 0;
  const chunks = [];
  for await (const chunk of req) {
    size += chunk.length;
    if (size > limit) throw Object.assign(new Error('too large'), { status: 413 });
    chunks.push(chunk);
  }
  try {
    return JSON.parse(Buffer.concat(chunks).toString('utf8') || '{}');
  } catch {
    throw Object.assign(new Error('bad json'), { status: 400 });
  }
}

const validToken = (t) => typeof t === 'string' && t.length >= 16 && t.length <= 100;

async function handleApi(req, res, url) {
  const token = req.headers['x-guest-token'];

  if (req.method === 'GET' && url.pathname === '/api/wishlist') {
    return send(res, 200, { items: publicWishlist(validToken(token) ? token : null) });
  }

  if (req.method === 'POST' && url.pathname === '/api/reserve') {
    if (!validToken(token)) return send(res, 400, { error: 'no_token' });
    const { id, name } = await readJson(req);
    if (!itemIds.has(id)) return send(res, 404, { error: 'not_found' });
    if (db[id]) return send(res, 409, { error: 'taken', items: publicWishlist(token) });
    db[id] = {
      name: String(name || '').trim().slice(0, 80),
      tokenHash: hashToken(token),
      at: new Date().toISOString(),
    };
    await persist();
    return send(res, 200, { items: publicWishlist(token) });
  }

  if (req.method === 'POST' && url.pathname === '/api/release') {
    if (!validToken(token)) return send(res, 400, { error: 'no_token' });
    const { id } = await readJson(req);
    const r = db[id];
    if (!r) return send(res, 200, { items: publicWishlist(token) });
    if (r.tokenHash !== hashToken(token)) return send(res, 403, { error: 'not_yours' });
    delete db[id];
    await persist();
    return send(res, 200, { items: publicWishlist(token) });
  }

  if (req.method === 'POST' && url.pathname === '/api/admin/release') {
    if (!isAdmin(url)) return send(res, 403, { error: 'forbidden' });
    const { id } = await readJson(req);
    delete db[id];
    await persist();
    return send(res, 200, { ok: true });
  }

  if (req.method === 'POST' && url.pathname === '/api/admin/item') {
    if (!isAdmin(url)) return send(res, 403, { error: 'forbidden' });
    const body = await readJson(req, 6_000_000);
    if (!itemIds.has(body.id)) return send(res, 404, { error: 'not_found' });
    const next = { ...(overrides[body.id] || {}) };
    for (const field of ['title', 'price', 'note']) {
      if (typeof body[field] === 'string') next[field] = body[field].trim().slice(0, 200);
    }
    if (typeof body.imageData === 'string') {
      const m = body.imageData.match(/^data:image\/(jpeg|png|webp);base64,([A-Za-z0-9+/=]+)$/);
      if (!m) return send(res, 400, { error: 'bad_image' });
      const buf = Buffer.from(m[2], 'base64');
      if (buf.length > 4_000_000) return send(res, 413, { error: 'too_large' });
      const name = `${body.id}-${Date.now()}.${m[1] === 'jpeg' ? 'jpg' : m[1]}`;
      await writeFile(path.join(UPLOADS_DIR, name), buf);
      next.image = `/uploads/${name}`;
    } else if (typeof body.imageUrl === 'string') {
      const u = body.imageUrl.trim();
      if (u && !/^https:\/\/\S+$/.test(u)) return send(res, 400, { error: 'bad_url' });
      next.image = u;
    }
    overrides[body.id] = next;
    await saveJson(OVERRIDES_FILE, overrides);
    return send(res, 200, { item: items().find((i) => i.id === body.id) });
  }

  return send(res, 404, { error: 'not_found' });
}

function isAdmin(url) {
  const key = url.searchParams.get('key') || '';
  if (!ADMIN_KEY || key.length !== ADMIN_KEY.length) return false;
  return crypto.timingSafeEqual(Buffer.from(key), Buffer.from(ADMIN_KEY));
}

function renderAdmin() {
  const data = items().map((item) => {
    const r = db[item.id];
    return {
      id: item.id,
      title: item.title,
      price: item.price || '',
      note: item.note || '',
      url: item.url,
      image: item.image || '',
      reservedBy: r ? 'reserved' : null,
      reservedAt: r ? new Date(r.at).toLocaleString('ru-RU', { timeZone: content.event.timeZone }) : null,
    };
  });
  return adminTemplate.replace('{{json}}', () => JSON.stringify(data).replace(/</g, '\\u003c'));
}

async function serveUpload(req, res, name) {
  if (!/^[\w-]+\.(jpg|png|webp)$/.test(name)) return send(res, 404, 'Not found');
  const file = path.join(UPLOADS_DIR, name);
  try {
    const st = await stat(file);
    res.writeHead(200, {
      'Content-Type': MIME[path.extname(name)],
      'Content-Length': st.size,
      'Cache-Control': 'public, max-age=31536000, immutable',
    });
    if (req.method === 'HEAD') return res.end();
    createReadStream(file).pipe(res);
  } catch {
    send(res, 404, 'Not found');
  }
}

function renderIcs(req) {
  const { event } = content;
  const start = new Date(event.start);
  const end = new Date(start.getTime() + (event.durationHours || 3) * 3600_000);
  const stamp = (d) => d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
  const view = buildView();
  const location = [event.place, event.address, event.entrance].filter(Boolean).join(', ');
  const icsEsc = (s) => String(s).replace(/[\\;,]/g, (c) => `\\${c}`).replace(/\n/g, '\\n');
  const host = req.headers['x-forwarded-host'] || req.headers.host;
  return [
    'BEGIN:VCALENDAR',
    'VERSION:2.0',
    'PRODID:-//birthday-invite//RU',
    'CALSCALE:GREGORIAN',
    'BEGIN:VEVENT',
    `UID:birthday-${stamp(start)}@${host}`,
    `DTSTAMP:${stamp(new Date())}`,
    `DTSTART:${stamp(start)}`,
    `DTEND:${stamp(end)}`,
    `SUMMARY:${icsEsc(content.child.name ? `День рождения: ${content.child.name}` : 'День рождения')}`,
    `DESCRIPTION:${icsEsc(`${view.signature}! Ждём вас.`)}`,
    location ? `LOCATION:${icsEsc(location)}` : '',
    'BEGIN:VALARM',
    'TRIGGER:-P1D',
    'ACTION:DISPLAY',
    'DESCRIPTION:Завтра день рождения!',
    'END:VALARM',
    'END:VEVENT',
    'END:VCALENDAR',
  ]
    .filter(Boolean)
    .join('\r\n');
}

async function serveStatic(req, res, url) {
  const rel = decodeURIComponent(url.pathname);
  const file = path.normalize(path.join(PUBLIC_DIR, rel));
  if (!file.startsWith(PUBLIC_DIR + path.sep)) return send(res, 404, 'Not found');
  try {
    const st = await stat(file);
    if (!st.isFile()) return send(res, 404, 'Not found');
    const ext = path.extname(file);
    const long = /^\/(fonts|img)\//.test(rel);
    res.writeHead(200, {
      'Content-Type': MIME[ext] || 'application/octet-stream',
      'Content-Length': st.size,
      'Cache-Control': long ? 'public, max-age=604800' : 'public, max-age=300',
    });
    if (req.method === 'HEAD') return res.end();
    createReadStream(file).pipe(res);
  } catch {
    send(res, 404, 'Not found');
  }
}

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://localhost');
  try {
    if (url.pathname.startsWith('/api/')) return await handleApi(req, res, url);
    if (url.pathname === '/' && (req.method === 'GET' || req.method === 'HEAD')) {
      return send(res, 200, renderPage(req), { 'Content-Type': MIME['.html'], 'Cache-Control': 'no-cache' });
    }
    if (url.pathname === '/invite.ics') {
      return send(res, 200, renderIcs(req), {
        'Content-Type': 'text/calendar; charset=utf-8',
        'Content-Disposition': 'attachment; filename="birthday.ics"',
      });
    }
    if (url.pathname === '/admin') {
      if (!isAdmin(url)) return send(res, 404, 'Not found');
      return send(res, 200, renderAdmin(), { 'Content-Type': MIME['.html'] });
    }
    if (url.pathname.startsWith('/uploads/')) return await serveUpload(req, res, url.pathname.slice(9));
    if (url.pathname === '/healthz') return send(res, 200, 'ok');
    return await serveStatic(req, res, url);
  } catch (err) {
    if (!err.status) console.error(err);
    send(res, err.status || 500, { error: err.status ? err.message : 'server_error' });
  }
});

await loadDb();
server.listen(PORT, () => console.log(`Приглашение: http://localhost:${PORT}`));
