// Render a self-contained HTML brief to an A4 PDF.
// Usage: node render.js <input.html> <output.pdf>
// The running footer text is read from <meta name="brief-footer" content="..."> in the HTML.
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const [htmlArg, pdfArg] = process.argv.slice(2);
  if (!htmlArg || !pdfArg) {
    console.error('Usage: node render.js <input.html> <output.pdf>');
    process.exit(2);
  }
  const html = path.resolve(htmlArg);
  const pdf = path.resolve(pdfArg);
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    const blocked = [];
    await page.route('**/*', (route) => {
      const url = route.request().url();
      if (url.startsWith('file:') || url.startsWith('data:')) return route.continue();
      blocked.push(url);
      return route.abort();
    });
    await page.goto('file://' + html, { waitUntil: 'load' });
    const footer = await page.evaluate(() => {
      const m = document.querySelector('meta[name="brief-footer"]');
      return m ? m.getAttribute('content') : document.title;
    });
    const overflow = await page.evaluate(() => {
      const w = document.documentElement.clientWidth;
      return [...document.querySelectorAll('body *')]
        .filter((e) => !e.closest('svg') && e.getBoundingClientRect().right > w + 1)
        .map((e) => e.tagName + (e.className ? '.' + e.className : ''));
    });
    const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
    await page.pdf({
      path: pdf,
      format: 'A4',
      printBackground: true,
      displayHeaderFooter: true,
      margin: { top: '12mm', bottom: '15mm', left: '14mm', right: '14mm' },
      headerTemplate: '<span></span>',
      footerTemplate:
        '<div style="width:100%;margin:0 14mm;padding-top:1.5mm;border-top:0.5pt solid #c9ced3;' +
        'font-family:Helvetica,Arial,sans-serif;font-size:7pt;color:#5b6570;display:flex;justify-content:space-between;">' +
        '<span>' + esc(footer) + '</span>' +
        '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>',
    });
    if (blocked.length) console.warn('Blocked network requests:', blocked);
    if (overflow.length) console.warn('Elements wider than the page:', overflow);
    console.log('Wrote ' + pdf);
  } finally {
    await browser.close();
  }
})().catch((e) => { console.error(e); process.exit(1); });
