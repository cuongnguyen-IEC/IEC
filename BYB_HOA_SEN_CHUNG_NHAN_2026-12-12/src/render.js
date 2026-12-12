// Xuất PDF + PNG cho mẫu chứng nhận và 1 pager.
// Cách chạy (từ thư mục gốc gói):  node src/render.js [scale]
// Cần Playwright + Chromium. scale mặc định = 2 (PNG sắc nét); dùng 1 để kiểm tra nhanh.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const ROOT = path.resolve(__dirname, '..');
const OUT = path.join(ROOT, 'output');
const scale = Number(process.argv[2] || 2);
const MM = 96 / 25.4; // px trên mỗi mm ở 96 dpi

const jobs = [
  // mẫu chứng nhận render trước: 1 pager nhúng ảnh PNG của nó
  { src: '02_mau_chung_nhan.html', out: '02_Mau_Chung_nhan_tham_du_BYB_HSU', w: 297, h: 210 },
  { src: '01_one_pager_de_xuat.html', out: '01_One_pager_BYB_HSU_Chung_nhan_tham_du', w: 210, h: 297 },
];

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  for (const j of jobs) {
    const file = path.join(__dirname, j.src);
    if (!fs.existsSync(file)) { console.log('bỏ qua (chưa có):', j.src); continue; }
    const ctx = await browser.newContext({
      viewport: { width: Math.round(j.w * MM), height: Math.round(j.h * MM) },
      deviceScaleFactor: scale,
    });
    const page = await ctx.newPage();
    await page.goto('file://' + file, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    // kiểm tra tràn trang: nội dung không được vượt khổ giấy
    const over = await page.evaluate(() => {
      const p = document.querySelector('.page');
      const r = p.getBoundingClientRect();
      const bad = [];
      p.querySelectorAll('*').forEach(el => {
        const b = el.getBoundingClientRect();
        if (b.width && (b.bottom > r.bottom + 0.5 || b.right > r.right + 0.5)) bad.push(el.className || el.tagName);
      });
      return { bad: [...new Set(bad)].slice(0, 10), sh: document.documentElement.scrollHeight, h: r.height };
    });
    console.log(j.src, 'tràn:', over.bad.length ? over.bad.join(', ') : 'không', '| scrollH', over.sh, '/ trang', Math.round(over.h));
    await page.screenshot({ path: path.join(OUT, j.out + '.png'), fullPage: false });
    await page.pdf({ path: path.join(OUT, j.out + '.pdf'), width: j.w + 'mm', height: j.h + 'mm', printBackground: true, pageRanges: '1' });
    await ctx.close();
  }
  await browser.close();
})();
