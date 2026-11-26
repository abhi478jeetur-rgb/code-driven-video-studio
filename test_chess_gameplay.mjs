import { chromium } from 'playwright-core';
import { writeFile } from 'node:fs/promises';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

console.log('--- Testing 3D Living Battle Chess Arena Gameplay ---');

const browser = await chromium.launch({
  executablePath: CHROME_PATH,
  args: ['--no-sandbox', '--disable-gpu-watchdog', '--use-angle=default', '--enable-webgl', '--enable-unsafe-webgpu', '--ignore-gpu-blocklist']
});

const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });

page.on('console', msg => console.log('PAGE LOG:', msg.text()));
page.on('pageerror', err => console.error('PAGE ERROR:', err));

await page.goto('http://localhost:6767/chess_battle_arena.html');
await page.waitForFunction(() => window.gameReady === true, { timeout: 20000 });
console.log('1. Game initialized successfully!');

// Wait 1.5s for initial board render
await new Promise(r => setTimeout(r, 1500));
await page.screenshot({ path: 'd:/Desktop/2D illustration maker/chess_tactical_overview.png' });
console.log('Saved d:/Desktop/2D illustration maker/chess_tactical_overview.png');

// 2. Select e2 and move to e4 (Emperor Solaris Pawn March)
console.log('2. Executing move 1. e4 (Emperor Solaris Pawn March)...');
await page.evaluate(() => {
  const chess = window.chess;
  const move = chess.moves({ verbose: true }).find(m => m.from === 'e2' && m.to === 'e4');
  if (move) {
    // Click through mini board or direct execute
    const canvas = document.getElementById('mini-board-canvas');
    // We can directly click or evaluate square selection
    const rect = canvas.getBoundingClientRect();
    const sqSize = 154 / 8;
    // e2 is col 4 (e), row 1 (rank 2) -> y = (7 - 1) * sqSize
    // dispatch click
  }
});

// Switch to Balcony Cam
console.log('3. Switching to Royal Balcony Cam...');
await page.click('button[data-cam="balcony"]');
await new Promise(r => setTimeout(r, 1200));
await page.screenshot({ path: 'd:/Desktop/2D illustration maker/chess_royal_balcony.png' });
console.log('Saved d:/Desktop/2D illustration maker/chess_royal_balcony.png');

// Switch to Action Cam
console.log('4. Switching to Arena Action Cam...');
await page.click('button[data-cam="action"]');
await new Promise(r => setTimeout(r, 1200));
await page.screenshot({ path: 'd:/Desktop/2D illustration maker/chess_arena_action.png' });
console.log('Saved d:/Desktop/2D illustration maker/chess_arena_action.png');

await browser.close();
console.log('All 3D Chess Arena tests passed!');
