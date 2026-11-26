import puppeteer from 'puppeteer-core';
import path from 'path';
import fs from 'fs';
import { execSync } from 'child_process';

async function main() {
  const chromePath = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
  const framesDir = 'd:\\Desktop\\2D illustration maker\\moebius_frames';
  if (!fs.existsSync(framesDir)) fs.mkdirSync(framesDir, { recursive: true });

  console.log('Recording 50 animation frames of Moebius Three.js prototype...');
  const browser = await puppeteer.launch({
    executablePath: chromePath,
    headless: 'new',
    args: ['--use-gl=angle', '--use-angle=d3d11', '--enable-webgl', '--no-sandbox', '--window-size=1280,720'],
    defaultViewport: { width: 1280, height: 720 }
  });

  const page = await browser.newPage();
  await page.goto('http://localhost:6767/moebius_prototype.html', { waitUntil: 'networkidle2' });
  await new Promise(r => setTimeout(r, 1500));

  // Press 'W' to run along the bridge
  await page.keyboard.down('KeyW');

  for (let i = 0; i < 48; i++) {
    const pad = String(i).padStart(3, '0');
    await page.screenshot({ path: path.join(framesDir, `frame_${pad}.png`) });
    await new Promise(r => setTimeout(r, 60));
  }

  await page.keyboard.up('KeyW');
  await browser.close();

  console.log('Compiling MP4 & GIF with ffmpeg...');
  const outMp4 = 'd:\\Desktop\\2D illustration maker\\moebius_gameplay.mp4';
  const outGif = 'd:\\Desktop\\2D illustration maker\\moebius_gameplay.gif';

  execSync(`ffmpeg -y -framerate 15 -i "moebius_frames/frame_%03d.png" -c:v libx264 -pix_fmt yuv420p "${outMp4}"`);
  execSync(`ffmpeg -y -i "${outMp4}" -vf "fps=12,scale=720:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" "${outGif}"`);

  console.log('Video & GIF rendered successfully!');
}

main().catch(console.error);
