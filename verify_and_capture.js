import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

async function main() {
  const chromePath = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
  const outDir = 'd:\\Desktop\\2D illustration maker\\screenshots';
  if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

  console.log('Launching Chrome with WebGL2...');
  const browser = await puppeteer.launch({
    executablePath: chromePath,
    headless: 'new',
    args: [
      '--use-gl=angle',
      '--use-angle=d3d11',
      '--enable-webgl',
      '--enable-features=Vulkan,DefaultANGLEVulkan,VulkanFromANGLE',
      '--no-sandbox',
      '--disable-setuid-sandbox',
      '--window-size=1920,1080'
    ],
    defaultViewport: { width: 1920, height: 1080 }
  });

  const page = await browser.newPage();

  const consoleLogs = [];
  page.on('console', msg => {
    const text = msg.text();
    consoleLogs.push(`[${msg.type()}] ${text}`);
    if (msg.type() === 'error') console.error('Browser ERROR:', text);
    else console.log('Browser:', text);
  });

  page.on('pageerror', err => {
    console.error('Browser PageError:', err.message);
  });

  console.log('Navigating to http://localhost:6767/ ...');
  await page.goto('http://localhost:6767/', { waitUntil: 'networkidle2', timeout: 30000 });

  // Wait 3.5 seconds for shaders and scene compilation
  await new Promise(r => setTimeout(r, 3500));

  console.log('Capturing [1] High-Angle Isometric View...');
  await page.evaluate(() => window.switchCamera('isometric'));
  await new Promise(r => setTimeout(r, 1200));
  await page.screenshot({ path: path.join(outDir, 'diorama_isometric.png') });

  console.log('Capturing [2] Perfect Top-Down View...');
  await page.evaluate(() => window.switchCamera('topdown'));
  await new Promise(r => setTimeout(r, 1200));
  await page.screenshot({ path: path.join(outDir, 'diorama_topdown.png') });

  console.log('Capturing [3] Ground-Level Front View...');
  await page.evaluate(() => window.switchCamera('front'));
  await new Promise(r => setTimeout(r, 1200));
  await page.screenshot({ path: path.join(outDir, 'diorama_front.png') });

  console.log('Capturing [4] Side Elevation View...');
  await page.evaluate(() => window.switchCamera('side'));
  await new Promise(r => setTimeout(r, 1200));
  await page.screenshot({ path: path.join(outDir, 'diorama_side.png') });

  console.log('Testing Chess Move: e2 -> e4...');
  await page.evaluate(() => {
    window.switchCamera('isometric');
    if (window.gameSync) {
      window.gameSync.executeMove('e2', 'e4');
    }
  });

  // Wait for march animation + AI countermove
  await new Promise(r => setTimeout(r, 2500));

  console.log('Capturing [5] Battle in Action...');
  await page.screenshot({ path: path.join(outDir, 'diorama_gameplay_action.png') });

  await browser.close();
  console.log('Verification completed successfully! All screenshots saved in:', outDir);
}

main().catch(err => {
  console.error('Error during capture:', err);
  process.exit(1);
});
