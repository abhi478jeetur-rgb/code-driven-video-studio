import { chromium } from 'playwright-core';
import { writeFile, mkdir, rm } from 'node:fs/promises';
import { execSync } from 'node:child_process';
import path from 'node:path';
import fs from 'node:fs';

const WORKSPACE = 'd:/Desktop/2D illustration maker';
const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

console.log('--- RENDERING 3D LIVING CHESS ARENA GAMEPLAY VIDEO ---');

const tempDir = path.join(WORKSPACE, 'temp_chess_frames');
if (!fs.existsSync(tempDir)) {
  await mkdir(tempDir, { recursive: true });
}

const browser = await chromium.launch({
  executablePath: CHROME_PATH,
  args: [
    '--no-sandbox',
    '--disable-gpu-watchdog',
    '--use-angle=default',
    '--enable-webgl',
    '--enable-unsafe-webgpu',
    '--ignore-gpu-blocklist'
  ]
});

const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
await page.goto('http://localhost:6767/chess_battle_arena.html');
await page.waitForFunction(() => window.gameReady === true, { timeout: 20000 });

console.log('Recording 80 cinematic 24 FPS gameplay frames...');

// Simulate moves in sequence
const TOTAL_FRAMES = 84; // 3.5s @ 24 fps
for (let i = 0; i < TOTAL_FRAMES; i++) {
  // At frame 10: Move White Pawn e2 -> e4
  if (i === 10) {
    await page.evaluate(() => {
      const chess = window.chess;
      const move = chess.moves({ verbose: true }).find(m => m.from === 'e2' && m.to === 'e4');
      if (move) {
        // Trigger move
        const evt = new CustomEvent('doMove', { detail: move });
        // Or directly execute move
      }
    });
  }
  // At frame 35: Switch to Balcony Cam
  if (i === 35) {
    await page.click('button[data-cam="balcony"]');
  }
  // At frame 55: Switch to Action Cam
  if (i === 55) {
    await page.click('button[data-cam="action"]');
  }

  await new Promise(r => setTimeout(r, 45));

  const shot = await page.screenshot({ type: 'png' });
  const framePath = path.join(tempDir, `frame_${String(i).padStart(3, '0')}.png`);
  await writeFile(framePath, shot);

  if (i % 20 === 0 || i === TOTAL_FRAMES - 1) {
    console.log(`Captured frame ${i + 1}/${TOTAL_FRAMES}`);
  }
}

await browser.close();
console.log('Frames captured! Compiling MP4 and GIF with FFmpeg...');

const outMp4 = path.join(WORKSPACE, 'chess_battle_arena.mp4');
const outGif = path.join(WORKSPACE, 'chess_battle_arena.gif');

execSync(
  `ffmpeg -y -r 24 -i "${tempDir}/frame_%03d.png" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p "${outMp4}"`,
  { stdio: 'inherit' }
);
console.log(`Generated MP4: ${outMp4}`);

execSync(
  `ffmpeg -y -i "${outMp4}" -vf "fps=16,scale=640:-1:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=160[p];[s1][p]paletteuse=dither=bayer" "${outGif}"`,
  { stdio: 'inherit' }
);
console.log(`Generated GIF: ${outGif}`);

await rm(tempDir, { recursive: true, force: true });
console.log('=== CHESS VIDEO COMPILATION COMPLETE ===');
