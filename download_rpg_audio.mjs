import fs from 'fs';
import https from 'https';
import path from 'path';

const soundsDir = path.resolve('sounds');
if (!fs.existsSync(soundsDir)) {
  fs.mkdirSync(soundsDir, { recursive: true });
}

const baseUrl = 'https://raw.githubusercontent.com/Akaiko1/RaysAndMagic/master/assets/audio/';

const filesToDownload = [
  { name: 'sword_swing.ogg', url: baseUrl + 'combat/melee_swing_01.ogg' },
  { name: 'sword_swing2.ogg', url: baseUrl + 'combat/melee_swing_02.ogg' },
  { name: 'armor_hit.ogg', url: baseUrl + 'combat/monster_hit_plate_01.ogg' },
  { name: 'armor_hit2.ogg', url: baseUrl + 'combat/monster_hit_plate_02.ogg' },
  { name: 'unit_defeat.ogg', url: baseUrl + 'combat/enemy_death_01.ogg' },
  { name: 'victory_fanfare.ogg', url: baseUrl + 'progression/quest_complete_01.ogg' },
  { name: 'arena_theme.ogg', url: baseUrl + 'music/arena.ogg' }
];

function download(url, dest) {
  return new Promise((resolve, reject) => {
    https.get(url, (res) => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        return download(res.headers.location, dest).then(resolve).catch(reject);
      }
      if (res.statusCode !== 200) {
        return reject(new Error(`HTTP ${res.statusCode} for ${url}`));
      }
      const file = fs.createWriteStream(dest);
      res.pipe(file);
      file.on('finish', () => {
        file.close(() => resolve(dest));
      });
    }).on('error', reject);
  });
}

async function run() {
  console.log('Downloading Open Source Audio Dataset files...');
  for (const item of filesToDownload) {
    const dest = path.join(soundsDir, item.name);
    try {
      await download(item.url, dest);
      const size = (fs.statSync(dest).size / 1024).toFixed(1);
      console.log(`✓ ${item.name} (${size} KB)`);
    } catch (e) {
      console.error(`✗ ${item.name}: ${e.message}`);
    }
  }
  console.log('Open Source SFX dataset downloaded successfully!');
}

run();
