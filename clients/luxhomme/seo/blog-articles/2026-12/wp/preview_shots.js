// Превью черновика на витрине: открываем опубликованную статью и подменяем заголовок, обложку и текст на черновик.
// usage: node preview_shots.js <post.json> <cover_url|placeholder> <out_prefix>  (placeholder: песочная заглушка вместо обложки)
const { chromium } = require('playwright');
const fs = require('fs');
const [postFile, cover, out] = process.argv.slice(2);
const post = JSON.parse(fs.readFileSync(postFile, 'utf8'));
const PH = 'data:image/svg+xml;utf8,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="1000"><rect width="2400" height="1000" fill="#8C8F78"/><text x="1500" y="520" font-family="Arial" font-size="56" fill="#EFEEEB" text-anchor="middle">Здесь будет обложка</text></svg>');
const coverSrc = cover === 'placeholder' ? PH : cover;
const html = post.content.replace(/<!-- \/?wp:html -->/g, '');
const BASE = 'https://luxhomme.store/blog/chto-podarit-mame-na-den-materi';

async function shot(viewport, file, isMobile) {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport, deviceScaleFactor: 1, isMobile, hasTouch: isMobile, javaScriptEnabled: false });
  const page = await ctx.newPage();
  await page.goto(BASE, { waitUntil: 'domcontentloaded', timeout: 180000 });
  await page.evaluate(() => {
    // без JS React не переносит потоковые блоки (div hidden id="S:N") на место заглушек (template id="B:N"): делаем это вручную
    document.querySelectorAll('div[hidden][id^="S:"]').forEach(seg => {
      const tpl = document.getElementById('B:' + seg.id.slice(2));
      if (!tpl) return;
      while (seg.firstChild) tpl.parentNode.insertBefore(seg.firstChild, tpl);
      tpl.remove(); seg.remove();
    });
  });
  const info = await page.evaluate(({ html, title, cover }) => {
    const art = document.querySelector('[class*="articleHtml"]');
    if (!art) return 'no articleHtml';
    art.innerHTML = html;
    const h1 = document.querySelector('h1'); if (h1) h1.textContent = title;
    document.querySelectorAll('[class*="heroBannerBg"] img, img[class*="heroBannerBg"]').forEach(i => { i.src = cover; i.removeAttribute('srcset'); });
    // баннер cookie и блок «Товары из статьи» (витрина соберёт его сама по ссылкам статьи)
    document.querySelectorAll('[class*="cookie"], [class*="Cookie"]').forEach(e => e.style.display = 'none');
    for (const el of document.querySelectorAll('h2, h3, h4, p, span, div')) {
      if (el.textContent.trim() === 'Товары из статьи') { let b = el.closest('section') || el.parentElement.parentElement; b.style.display = 'none'; break; }
    }
    document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
    document.querySelectorAll('[class*="Loader-module"]').forEach(e => e.remove());
    for (const el of [document.documentElement, document.body]) { el.style.overflow = 'visible'; el.style.height = 'auto'; }
    // нижняя панель навигации на телефоне (fixed) в полноразмерном скриншоте оказывается посреди страницы
    document.querySelectorAll('nav, div').forEach(e => { const cs = getComputedStyle(e); if (cs.position === 'fixed' && e.getBoundingClientRect().bottom >= window.innerHeight - 2 && e.getBoundingClientRect().height < 120) e.style.display = 'none'; });
    return 'ok';
  }, { html, title: post.title, cover: coverSrc });
  await page.waitForTimeout(2500);
  await page.evaluate(() => { document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }); });
  for (let t = 0; t < 60; t++) {
    const left = await page.evaluate(() => [...document.images].filter(i => i.src && !(i.complete && i.naturalWidth > 0)).length);
    if (!left) break;
    await page.waitForTimeout(1000);
  }
  await page.waitForTimeout(1500);
  // только статья: от верха страницы до конца текста статьи (без «Товаров из статьи» от чужой статьи и подвала)
  const bottom = await page.evaluate(() => { const a = document.querySelector('[class*="articleHtml"]'); return a ? Math.ceil(a.getBoundingClientRect().bottom + window.scrollY + 32) : 0; });
  const width = page.viewportSize().width;
  await page.screenshot(bottom ? { path: file, fullPage: true, clip: { x: 0, y: 0, width, height: bottom } } : { path: file, fullPage: true });
  await browser.close();
  return info;
}

(async () => {
  console.log('desktop', await shot({ width: 1280, height: 900 }, `${out}_desktop.png`, false));
  console.log('mobile', await shot({ width: 390, height: 844 }, `${out}_mobile.png`, true));
})();
