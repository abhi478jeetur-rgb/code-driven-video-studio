import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import path from 'node:path';

const PORT = 6767;
const ROOT = 'd:/Desktop/2D illustration maker';

const mimeTypes = {
  '.html': 'text/html',
  '.js': 'text/javascript',
  '.mjs': 'text/javascript',
  '.json': 'application/json',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.gif': 'image/gif',
  '.mp4': 'video/mp4',
  '.css': 'text/css',
  '.mp3': 'audio/mpeg',
  '.ogg': 'audio/ogg',
  '.gltf': 'model/gltf+json',
  '.bin': 'application/octet-stream'
};

const server = createServer(async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, OPTIONS');
  
  let cleanUrl = req.url.split('?')[0];
  if (cleanUrl === '/' || cleanUrl === '/world' || cleanUrl === '/moebius') {
    cleanUrl = '/moebius_world.html';
  } else if (cleanUrl === '/chess') {
    cleanUrl = '/index.html';
  }

  const filePath = path.join(ROOT, cleanUrl);
  try {
    const data = await readFile(filePath);
    const ext = path.extname(filePath).toLowerCase();
    const contentType = mimeTypes[ext] || 'application/octet-stream';
    res.writeHead(200, { 'Content-Type': contentType });
    res.end(data);
  } catch (err) {
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('404 Not Found: ' + cleanUrl);
  }
});

server.listen(PORT, '127.0.0.1', () => {
  console.log(`67js Local Web Server active at http://localhost:${PORT}/cyberpunk_train_viewer.html`);
});
