import { chromium } from 'playwright-core';
import { writeFile } from 'node:fs/promises';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

console.log('Testing 3D Chess Arena initial render via Playwright...');

const browser = await chromium.launch({
  executablePath: CHROME_PATH,
  args: ['--no-sandbox', '--disable-gpu-watchdog', '--use-angle=default', '--enable-webgl', '--enable-unsafe-webgpu', '--ignore-gpu-blocklist']
});

const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });

const html = `<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <script type="importmap">
  {
    "imports": {
      "67js": "/node_modules/67js/build/67.module.js",
      "67js/addons/agent-scene": "/node_modules/67js/build/agent-scene.js"
    }
  }
  </script>
</head>
<body style="margin:0; background:#080a14; overflow:hidden;">
  <canvas id="c" width="1920" height="1080"></canvas>
  <script type="module">
    try {
      const { Renderer67 } = await import('67js');
      const { createAgentScene, loadAllAgentSceneModules } = await import('67js/addons/agent-scene');
      await loadAllAgentSceneModules();

      const res = await fetch('/chess_arena_scene.json');
      const recipe = await res.json();
      const scene = createAgentScene(recipe);
      window.scene = scene;

      const canvas = document.getElementById('c');
      const renderer = new Renderer67(canvas, scene.parts, {
        samples: 4,
        memoryBudgetMiB: 512,
        hdr: true,
        depth: true,
        world: scene.environment.world,
        environment: scene.environment
      });
      window.renderer = renderer;

      // Tactical overview looking across board toward balcony
      renderer.render({
        eye: [0, 16.0, 18.5],
        target: [0, 1.5, -2.5],
        up: [0, 1, 0],
        near: 0.2,
        far: 450,
        fov: 50,
        environment: scene.environment,
        effects: scene.effects,
        exposure: scene.effects.exposure,
        time: 1.0
      });

      window.renderedReady = true;
      console.log('Chess Arena render completed!');
    } catch (err) {
      console.error('Chess Arena render failed:', err);
    }
  </script>
</body>
</html>`;

await page.route('http://localhost:6767/test_chess_render.html', route => {
  route.fulfill({ contentType: 'text/html', body: html });
});

await page.goto('http://localhost:6767/test_chess_render.html');
await page.waitForFunction(() => window.renderedReady === true, { timeout: 20000 });
await new Promise(r => setTimeout(r, 600));

const screenshot = await page.screenshot();
await writeFile('d:/Desktop/2D illustration maker/chess_arena_preview.png', screenshot);
console.log('Saved d:/Desktop/2D illustration maker/chess_arena_preview.png');

await browser.close();
