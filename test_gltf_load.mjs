import { chromium } from 'playwright';

async function test() {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  
  page.on('console', msg => console.log('BROWSER LOG:', msg.text()));
  page.on('pageerror', err => console.error('BROWSER ERROR:', err.message));

  await page.goto('http://localhost:6767/');
  
  const result = await page.evaluate(async () => {
    try {
      const { loadGltf } = await import('67js/addons/gltf');
      const asset = await loadGltf('/assets/chess_set/chess_set_1k.gltf');
      return {
        partsCount: asset.parts.length,
        partNames: asset.parts.map(p => p.name)
      };
    } catch(e) {
      return { error: e.message, stack: e.stack };
    }
  });

  console.log('Result:', JSON.stringify(result, null, 2));
  await browser.close();
}

test();
