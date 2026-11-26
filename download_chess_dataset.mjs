import fs from 'fs';
import https from 'https';
import path from 'path';

const outDir = path.resolve('assets/chess_set');
const texDir = path.join(outDir, 'textures');
fs.mkdirSync(texDir, { recursive: true });

function downloadFile(url, dest) {
  return new Promise((resolve, reject) => {
    https.get(url, res => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        return downloadFile(res.headers.location, dest).then(resolve).catch(reject);
      }
      if (res.statusCode !== 200) {
        return reject(new Error(`Status ${res.statusCode} for ${url}`));
      }
      const stream = fs.createWriteStream(dest);
      res.pipe(stream);
      stream.on('finish', () => stream.close(() => resolve()));
    }).on('error', reject);
  });
}

async function run() {
  console.log('Fetching Poly Haven Chess Set manifest...');
  const res = await fetch('https://api.polyhaven.com/files/chess_set');
  const data = await res.json();
  const set1k = data.gltf['1k'].gltf;

  console.log('Downloading chess_set_1k.gltf...');
  await downloadFile(set1k.url, path.join(outDir, 'chess_set_1k.gltf'));

  for (const [filename, info] of Object.entries(set1k.include)) {
    const dest = path.join(outDir, filename);
    const parent = path.dirname(dest);
    if (!fs.existsSync(parent)) fs.mkdirSync(parent, { recursive: true });
    console.log(`Downloading ${filename} (${(info.size / 1024).toFixed(1)} KB)...`);
    await downloadFile(info.url, dest);
  }

  console.log('Done downloading Open Source Poly Haven Chess 3D Dataset!');
}

run().catch(console.error);
