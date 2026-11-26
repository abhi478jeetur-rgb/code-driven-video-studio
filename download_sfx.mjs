import fs from 'fs';
import https from 'https';
import path from 'path';

const soundsDir = path.resolve('sounds');
if (!fs.existsSync(soundsDir)) {
  fs.mkdirSync(soundsDir, { recursive: true });
}

const files = [
  { name: 'Move.mp3', url: 'https://raw.githubusercontent.com/lichess-org/lila/master/public/sound/standard/Move.mp3' },
  { name: 'Capture.mp3', url: 'https://raw.githubusercontent.com/lichess-org/lila/master/public/sound/standard/Capture.mp3' },
  { name: 'Victory.mp3', url: 'https://raw.githubusercontent.com/lichess-org/lila/master/public/sound/standard/Victory.mp3' },
  { name: 'Defeat.mp3', url: 'https://raw.githubusercontent.com/lichess-org/lila/master/public/sound/standard/Defeat.mp3' },
  { name: 'GenericNotify.mp3', url: 'https://raw.githubusercontent.com/lichess-org/lila/master/public/sound/standard/GenericNotify.mp3' }
];

function download(url, dest) {
  return new Promise((resolve, reject) => {
    https.get(url, (res) => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        return download(res.headers.location, dest).then(resolve).catch(reject);
      }
      if (res.statusCode !== 200) {
        return reject(new Error(`Status ${res.statusCode} for ${url}`));
      }
      const file = fs.createWriteStream(dest);
      res.pipe(file);
      file.on('finish', () => {
        file.close(() => resolve(dest));
      });
    }).on('error', reject);
  });
}

async function main() {
  for (const item of files) {
    const dest = path.join(soundsDir, item.name);
    try {
      await download(item.url, dest);
      console.log(`Downloaded ${item.name} (${fs.statSync(dest).size} bytes)`);
    } catch (err) {
      console.error(`Failed ${item.name}: ${err.message}`);
    }
  }
}

main();
