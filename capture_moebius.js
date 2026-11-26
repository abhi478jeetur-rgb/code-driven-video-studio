import puppeteer from 'puppeteer-core';
import path from 'path';
import fs from 'fs';

async function main() {
  const chromePath = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
  const outDir = 'd:\\Desktop\\2D illustration maker\\moebius_renders';
  if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

  console.log('Launching Chrome to verify Moebius Three.js prototype...');
  const browser = await puppeteer.launch({
    executablePath: chromePath,
    headless: 'new',
    args: [
      '--use-gl=angle',
      '--use-angle=d3d11',
      '--enable-webgl',
      '--no-sandbox',
      '--window-size=1920,1080'
    ],
    defaultViewport: { width: 1920, height: 1080 }
  });

  const page = await browser.newPage();
  page.on('console', msg => {
    if (msg.type() === 'error') console.error('Browser ERROR:', msg.text());
    else console.log('Browser:', msg.text());
  });

  await page.goto('http://localhost:6767/moebius_prototype.html', { waitUntil: 'networkidle2' });
  await new Promise(r => setTimeout(r, 2000));

  console.log('Capturing [1] Viaduct Overlook with Colossus (Image 2 View)...');
  await page.evaluate(() => {
    document.querySelector('[data-cam="viaduct"]').click();
  });
  await new Promise(r => setTimeout(r, 1200));
  await page.screenshot({ path: path.join(outDir, 'moebius_colossus_overlook.png') });

  console.log('Capturing [2] Monumental Arch Approach (Image 1 View)...');
  await page.evaluate(() => {
    document.querySelector('[data-cam="arch"]').click();
  });
  await new Promise(r => setTimeout(r, 1200));
  await page.screenshot({ path: path.join(outDir, 'moebius_arch_view.png') });

  console.log('Capturing [3] Third-Person Running...');
  await page.evaluate(() => {
    document.querySelector('[data-cam="thirdperson"]').click();
  });
  await new Promise(r => setTimeout(r, 1200));
  await page.screenshot({ path: path.join(outDir, 'moebius_thirdperson.png') });

  await browser.close();
  console.log('Moebius renders saved successfully in:', outDir);
}

main().catch(err => {
  console.error('Error during capture:', err);
  process.exit(1);
});
