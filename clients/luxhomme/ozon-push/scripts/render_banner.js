// Баннер пуша Ozon 900×450, JPG до 512 КБ.
// usage: node render_banner.js <config.json> <out.jpg>
// config: {bg, logo, title, subtitle, discount, offer, code, until}
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = process.argv[3];
const base = path.dirname(path.resolve(process.argv[2]));
const uri = p => 'data:image/' + (p.endsWith('.png') ? 'png' : 'jpeg') + ';base64,' + fs.readFileSync(path.resolve(base, p)).toString('base64');
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:900px;height:450px;overflow:hidden;font-family:Inter,sans-serif}
.bg{position:absolute;inset:0;background:url(${uri(cfg.bg)}) center/cover}
.sh{position:absolute;inset:0;background:linear-gradient(90deg,rgba(28,28,26,.9) 0%,rgba(28,28,26,.82) 36%,rgba(28,28,26,.35) 52%,rgba(28,28,26,0) 64%)}
.l{position:absolute;left:40px;top:34px;width:400px}
.logo{width:150px;display:block}
h1{margin-top:44px;color:#fff;font-weight:800;font-size:50px;line-height:1.02;letter-spacing:-.5px}
h2{margin-top:8px;color:#DDD7C1;font-weight:600;font-size:32px;line-height:1.1}
.chip{margin-top:30px;display:inline-flex;align-items:stretch;background:#EFEEEB;border-radius:16px;overflow:hidden}
.d{background:#6B743F;color:#fff;font-weight:800;font-size:34px;padding:12px 16px;display:flex;align-items:center}
.t{padding:9px 18px 9px 14px;color:#2A2A2A;display:flex;flex-direction:column;justify-content:center}
.t small{font-size:14px;font-weight:500;line-height:1.2}
.t b{font-size:23px;font-weight:800;letter-spacing:.5px;margin-top:2px}
.u{margin-top:14px;color:#DDD7C1;font-size:16px;font-weight:500}
</style></head><body><div class="bg"></div><div class="sh"></div><div class="l">
<img class="logo" src="${uri(cfg.logo)}">
<h1>${esc(cfg.title)}</h1><h2>${esc(cfg.subtitle)}</h2>
<div class="chip"><div class="d">${esc(cfg.discount)}</div><div class="t"><small>${esc(cfg.offer)}</small><b>${esc(cfg.code)}</b></div></div>
<div class="u">${esc(cfg.until)}</div></div></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 450 } });
  await p.setContent(html, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
  for (const q of [92, 88, 84, 80, 75]) {
    const buf = await p.screenshot({ type: 'jpeg', quality: q });
    if (buf.length <= 512 * 1024 || q === 75) { fs.writeFileSync(out, buf); console.log(out, q, Math.round(buf.length / 1024) + ' КБ'); break; }
  }
  await b.close();
})();
