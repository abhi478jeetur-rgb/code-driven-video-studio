import puppeteer from 'puppeteer-core';
import path from 'path';
import fs from 'fs';
import { execSync } from 'child_process';

async function main() {
  const chromePath = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
  const outDir = 'd:\\Desktop\\2D illustration maker\\moebius_world_renders';
  if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

  console.log('Launching Chrome to verify combined Three.js + 67.js Moebius World...');
  const browser = await puppeteer.launch({
    executablePath: chromePath,
    headless: 'new',
    args: ['--use-gl=angle', '--use-angle=d3d11', '--enable-webgl', '--no-sandbox', '--window-size=1920,1080'],
    defaultViewport: { width: 1920, height: 1080 }
  });

  const page = await browser.newPage();
  page.on('console', msg => {
    if (msg.type() === 'error') console.error('Browser ERROR:', msg.text());
    else console.log('Browser:', msg.text());
  });

  await page.goto('http://localhost:6767/', { waitUntil: 'networkidle2' });
  await new Promise(r => setTimeout(r, 2000));

  console.log('Capturing [1] Colossus Overlook (Walk Mode)...');
  await page.screenshot({ path: path.join(outDir, 'world_colossus_overlook.png') });

  console.log('Testing 6-DOF Fly Mode (Press F)...');
  await page.keyboard.press('KeyF');
  await new Promise(r => setTimeout(r, 800));

  console.log('Flying camera up and forward...');
  await page.keyboard.down('KeyW');
  await page.keyboard.down('Space');
  await new Promise(r => setTimeout(r, 1500));
  await page.keyboard.up('KeyW');
  await page.keyboard.up('Space');

  console.log('Capturing [2] Free Flight Drone Perspective...');
  await page.screenshot({ path: path.join(outDir, 'world_free_flight.png') });

  console.log('Testing Camera Preset: Grand Archway...');
  await page.evaluate(() => {
    document.querySelector('[data-cam="arch"]').click();
  });
  await new Promise(r => setTimeout(r, 1400));
  await page.screenshot({ path: path.join(outDir, 'world_grand_archway.png') });

  console.log('Testing Lighting Preset: Twilight Dune...');
  await page.evaluate(() => {
    document.getElementById('btn-lighting').click();
    document.getElementById('btn-lighting').click(); // switch to twilight
  });
  await new Promise(r => setTimeout(r, 1200));
  await page.screenshot({ path: path.join(outDir, 'world_twilight_dune.png') });

  // Record 40 frames for smooth animated GIF
  console.log('Recording 40 gameplay frames for animated GIF...');
  const framesDir = 'd:\\Desktop\\2D illustration maker\\world_frames';
  if (!fs.existsSync(framesDir)) fs.mkdirSync(framesDir, { recursive: true });

  await page.evaluate(() => {
    document.getElementById('btn-mode-walk').click();
    document.querySelector('[data-cam="viaduct"]').click();
  });
  await new Promise(r => setTimeout(r, 800));

  await page.keyboard.down('KeyW');
  for (let i = 0; i < 40; i++) {
    const pad = String(i).padStart(3, '0');
    await page.screenshot({ path: path.join(framesDir, `frame_${pad}.png`) });
    await new Promise(r => setTimeout(r, 70));
  }
  await page.keyboard.up('KeyW');

  await browser.close();

  console.log('Compiling MP4 & GIF...');
  const outMp4 = 'd:\\Desktop\\2D illustration maker\\moebius_world_showcase.mp4';
  const outGif = 'd:\\Desktop\\2D illustration maker\\moebius_world_showcase.gif';
  execSync(`ffmpeg -y -framerate 14 -i "world_frames/frame_%03d.png" -c:v libx264 -pix_fmt yuv420p "${outMp4}"`);
  execSync(`ffmpeg -y -i "${outMp4}" -vf "fps=12,scale=720:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" "${outGif}"`);

  console.log('All verification renders & videos completed successfully!');
}

main().catch(console.error);
