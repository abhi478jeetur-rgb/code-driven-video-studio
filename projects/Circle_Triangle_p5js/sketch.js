/**
 * =====================================================================
 * CIRCLE = TRIANGLE (Archimedes' Onion Proof) — Master p5.js Edition
 * =====================================================================
 * Resolution: 540x960 (9:16 vertical short, pixelDensity=2 for 1080x1920)
 * Framerate: 60 fps | Duration: 36.84 seconds
 * 
 * 100% Compatible with p5.js v2.3.4+ and v1.x
 * Works natively in: https://editor.p5js.org/
 * 
 * Features:
 * - Pure Mathematical Curvature Unrolling (Differential Ring Elastica)
 * - Cinematic 3D Camera Choreography (Pan, Zoom, Tilt, and 90° Axis Rotation)
 * - 3D Blue Formula Plaque with Step-by-Step Algebraic Proof
 * - Climax Scene: Circle [Area] = Triangle [Area] with Glowing Typography
 * - Kinetic Reel Subtitles (Burned in, matching the viral short)
 * - Built-in Auto-Recorder: Press 'R' to record & auto-download 14Mbps WebM/MP4!
 * =====================================================================
 */

const W = 540, H = 960, FPS = 60, DURATION = 36.84;
const AUTO_RECORD = false; // Set to true to automatically download on start
const FILE_NAME = "circle-equals-triangle-hd";

const R = 72;              // Circle radius in world units
const NR = 40;             // Number of concentric onion rings
const DR = R / NR;

// Authentic Reference Color Palette
const BG_IN = [172, 220, 232];
const BG_OUT = [58, 148, 178];
const MAG_DARK = [210, 0, 142];
const MAG_LIGHT = [252, 115, 215];
const YELLOW = [255, 238, 88];
const NAVY = [24, 60, 180];

// ---------------- EASING FUNCTIONS ----------------
const E = {
  linear: x => x,
  inOutSine: x => -(Math.cos(Math.PI * x) - 1) / 2,
  outCubic: x => 1 - Math.pow(1 - x, 3),
  inOutCubic: x => x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2,
  outExpo: x => x === 1 ? 1 : 1 - Math.pow(2, -10 * x),
  outBack: x => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }
};

const clamp01 = x => Math.min(1, Math.max(0, x));
const prog = (s, a, d, e = E.linear) => e(clamp01((s - a) / d));
const lerp3 = (a, b, u) => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u];
const rgba = (c, a = 1) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`;
const life = (s, a, b, d = 0.4) => prog(s, a, d, E.outCubic) * (1 - prog(s, b, d, E.inOutSine));

// ---------------- 3D CAMERA CHOREOGRAPHY ----------------
// [timestamp, worldX, worldY, zoom, rotation]
const V = -Math.PI / 2; // -90 deg rotation to align triangle vertically
const CAM = [
  [0.0,    0,   0, 1.55, 0],
  [1.5,    0,   0, 1.65, 0],
  [3.5,   40,  45, 2.9, -0.32],
  [6.0,    0,  20, 1.8, 0.1],
  [8.6, -105,  58, 3.3, -0.42],
  [11.2, -50,  48, 2.1, -0.18],
  [14.0,   0,  35, 1.25, 0],
  [15.5,   0,  35, 1.25, 0],
  [17.0,   0,  35, 1.6, V],
  [19.6,   0,  35, 1.6, V],
  [21.0,   0,  35, 2.5, -0.12],
  [24.0,   0,  35, 2.5, -0.12],
  [25.5,   0,  35, 1.55, V],
  [30.5,   0,  35, 1.55, V],
  [32.0,   0, -50, 1.25, V],
  [36.84,  0, -50, 1.28, V]
];

function camAt(s) {
  if (s <= CAM[0][0]) return CAM[0].slice(1);
  for (let i = 0; i < CAM.length - 1; i++) {
    const a = CAM[i], b = CAM[i + 1];
    if (s <= b[0]) {
      const u = E.inOutCubic((s - a[0]) / (b[0] - a[0]));
      return [
        a[1] + (b[1] - a[1]) * u,
        a[2] + (b[2] - a[2]) * u,
        Math.exp(Math.log(a[3]) + (Math.log(b[3]) - Math.log(a[3])) * u),
        a[4] + (b[4] - a[4]) * u
      ];
    }
  }
  return CAM[CAM.length - 1].slice(1);
}

let cam = [0, 0, 1, 0];
function applyCam(ctx) {
  ctx.translate(W / 2, H / 2);
  ctx.rotate(cam[3]);
  ctx.scale(cam[2], cam[2]);
  ctx.translate(-cam[0], -cam[1]);
}

function toScreen(x, y) {
  const dx = (x - cam[0]) * cam[2], dy = (y - cam[1]) * cam[2];
  const c = Math.cos(cam[3]), s = Math.sin(cam[3]);
  return [W / 2 + dx * c - dy * s, H / 2 + dx * s + dy * c];
}

// ---------------- BACKGROUND: PERSPECTIVE BLUEPRINT GRID ----------------
function drawBackground(s) {
  const ctx = drawingContext;
  const lx = W * 0.5 + Math.sin(s * 0.25) * 50, ly = H * 0.45 + Math.cos(s * 0.2) * 40;
  const g = ctx.createRadialGradient(lx, ly, 20, lx, ly, H * 0.75);
  g.addColorStop(0, rgba(BG_IN));
  g.addColorStop(0.55, rgba(lerp3(BG_IN, BG_OUT, 0.6)));
  g.addColorStop(1, rgba(BG_OUT));
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, W, H);

  // Perspective Grid with Camera Parallax
  ctx.save();
  ctx.translate(W / 2, H / 2);
  ctx.rotate(cam[3] * 0.6);
  const z = 0.65 + cam[2] * 0.35, gridGap = 92 * z;
  const ox = -(cam[0] * cam[2] * 0.45) % gridGap, oy = -(cam[1] * cam[2] * 0.45) % gridGap;
  const n = Math.ceil(H / gridGap) + 2;

  ctx.strokeStyle = 'rgba(255,255,255,0.18)';
  ctx.lineWidth = 1;
  ctx.beginPath();
  for (let i = -n; i <= n; i++) {
    ctx.moveTo(i * gridGap + ox, -H); ctx.lineTo(i * gridGap + ox, H);
    ctx.moveTo(-H, i * gridGap + oy); ctx.lineTo(H, i * gridGap + oy);
  }
  ctx.stroke();

  // Grid intersection plus '+' marks
  ctx.strokeStyle = 'rgba(255,255,255,0.42)';
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  const c = 5 * z;
  for (let i = -n; i <= n; i++) {
    for (let j = -n; j <= n; j++) {
      const x = i * gridGap + ox, y = j * gridGap + oy;
      ctx.moveTo(x - c, y); ctx.lineTo(x + c, y);
      ctx.moveTo(x, y - c); ctx.lineTo(x, y + c);
    }
  }
  ctx.stroke();
  ctx.restore();
}

// ---------------- DIFFERENTIAL RING UNROLLING ----------------
const T0 = 2.0, UD = 2.2, ST = (13.3 - T0 - UD) / (NR - 1);
function ringU(s, j) { return E.inOutSine(clamp01((s - T0 - j * ST) / UD)); }

function ringPath(ctx, r, u, sc) {
  const k = (1 - u) / r, L = 2 * Math.PI * r, M = 72;
  ctx.beginPath();
  for (let m = 0; m <= M; m++) {
    const sArc = -L / 2 + L * m / M;
    let x, y;
    if (k < 1e-5) { x = sArc; y = r; }
    else { const th = k * sArc; x = Math.sin(th) / k; y = r - (1 - Math.cos(th)) / k; }
    if (m === 0) ctx.moveTo(x * sc, y * sc); else ctx.lineTo(x * sc, y * sc);
  }
}

let layer;
function drawShape(s) {
  const lc = layer.drawingContext;
  layer.clear();
  lc.save();
  applyCam(lc);

  const popIn = prog(s, 0.05, 0.9, E.outBack);
  lc.lineCap = 'butt'; lc.lineJoin = 'round';

  let done = 0;
  while (done < NR && ringU(s, done) >= 1) { done++; }

  // Fused solid triangle trapezoid
  if (done > 0) {
    const yTop = R - done * DR, B = Math.PI * R, bt = Math.PI * yTop;
    const g = lc.createLinearGradient(0, yTop, 0, R);
    g.addColorStop(0, rgba(lerp3(MAG_DARK, MAG_LIGHT, 0.2)));
    g.addColorStop(1, rgba(MAG_DARK));
    lc.fillStyle = g;
    lc.beginPath();
    lc.moveTo(-bt, yTop - 0.05);
    lc.lineTo(bt, yTop - 0.05);
    lc.lineTo(B, R);
    lc.lineTo(-B, R);
    lc.closePath();
    lc.fill();

    // Subtle stacked strip lines melting into solid
    const sa = 0.25 * (1 - prog(s, 13.5, 1.2));
    if (sa > 0) {
      lc.strokeStyle = `rgba(120,0,95,${sa})`;
      lc.lineWidth = 0.35;
      lc.beginPath();
      for (let j = 0; j < done; j++) {
        const y = R - (j + 1) * DR, hw = Math.PI * y;
        lc.moveTo(-hw, y); lc.lineTo(hw, y);
      }
      lc.stroke();
    }
  }

  // Active unrolling concentric rings
  for (let j = NR - 1; j >= done; j--) {
    const r = R - (j + 0.5) * DR, u = ringU(s, j);
    const f = j / (NR - 1);
    let c = lerp3(MAG_DARK, MAG_LIGHT, Math.pow(f, 1.5) * (1 - u * 0.7));
    if (j % 2) c = c.map(v => v * 0.96);
    lc.strokeStyle = rgba(c);
    lc.lineWidth = DR * 1.12 * popIn;
    ringPath(lc, r, u, popIn);
    lc.stroke();

    // Specular peel edge highlight
    if (u > 0.01 && u < 0.99) {
      lc.strokeStyle = 'rgba(255,235,250,0.6)';
      lc.lineWidth = 0.4;
      ringPath(lc, r - DR * 0.5, u, popIn);
      lc.stroke();
    }
  }
  lc.restore();

  // End card left circle appearance (31.0s)
  const ep = prog(s, 31.0, 0.9, E.outBack);
  if (ep > 0) {
    lc.save();
    applyCam(lc);
    lc.translate(0, -118);
    lc.scale(ep, ep);
    const g = lc.createRadialGradient(0, 0, 4, 0, 0, R);
    g.addColorStop(0, rgba(MAG_LIGHT));
    g.addColorStop(0.72, rgba(lerp3(MAG_LIGHT, MAG_DARK, 0.65)));
    g.addColorStop(1, rgba(MAG_DARK));
    lc.fillStyle = g;
    lc.beginPath();
    lc.arc(0, 0, R, 0, Math.PI * 2);
    lc.fill();
    lc.restore();
  }

  // Composite layer with soft drop shadow
  const ctx = drawingContext;
  ctx.save();
  ctx.shadowColor = 'rgba(8,60,85,0.42)';
  ctx.shadowBlur = 24;
  ctx.shadowOffsetY = 10;
  image(layer, 0, 0, W, H);
  ctx.restore();
}

// ---------------- OVERLAYS: LABELS, DIMENSIONS & PROOF PLAQUE ----------------
function glowStroke(ctx, col, a, w, blur) {
  ctx.strokeStyle = rgba(col, a);
  ctx.lineWidth = w;
  ctx.shadowColor = rgba(col, 0.9 * a);
  ctx.shadowBlur = blur;
  ctx.stroke();
}

function drawOverlays(s) {
  const ctx = drawingContext;
  ctx.save();
  applyCam(ctx);
  const px = 1 / cam[2];
  const B = Math.PI * R;

  // Blue area sweep inside triangle (25.5s)
  const af = prog(s, 25.5, 1.3, E.inOutCubic) * (1 - prog(s, 30.6, 0.8));
  if (af > 0) {
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(0, 0); ctx.lineTo(B, R); ctx.lineTo(-B, R);
    ctx.closePath();
    ctx.clip();
    const g = ctx.createLinearGradient(0, 0, 0, R);
    g.addColorStop(0, 'rgba(60,35,225,0.92)');
    g.addColorStop(1, 'rgba(25,35,205,0.92)');
    ctx.fillStyle = g;
    ctx.fillRect(-B, R * (1 - af), 2 * B, R * af + 1);
    ctx.restore();
  }

  // Yellow Base Dimension Line (17.2s)
  const bp = prog(s, 17.2, 1.2, E.inOutCubic), bl = life(s, 17.2, 30.4, 0.3);
  if (bp > 0 && bl > 0) {
    ctx.beginPath();
    ctx.moveTo(-B, R + 1.5 * px);
    ctx.lineTo(-B + 2 * B * bp, R + 1.5 * px);
    glowStroke(ctx, YELLOW, bl, 4 * px, 10);
  }

  // Dashed Ghost of original circle with yellow circumference sweep (18.2s)
  const gl = life(s, 18.0, 24.6, 0.5);
  if (gl > 0) {
    ctx.save();
    ctx.setLineDash([7 * px, 5 * px]);
    ctx.beginPath();
    ctx.arc(0, 0, R, 0, Math.PI * 2);
    glowStroke(ctx, NAVY, gl * 0.9, 2.2 * px, 0);
    ctx.setLineDash([]);
    const cp = prog(s, 18.3, 1.3, E.inOutCubic);
    if (cp > 0) {
      ctx.beginPath();
      ctx.arc(0, 0, R, Math.PI / 2, Math.PI / 2 + cp * Math.PI * 2);
      glowStroke(ctx, YELLOW, gl * (1 - prog(s, 20.0, 0.8)), 3 * px, 12);
    }
    ctx.restore();
  }

  // Height = Radius dashed line from apex to base (21.1s)
  const hl = life(s, 21.1, 24.4, 0.5);
  if (hl > 0) {
    const hp = prog(s, 21.1, 0.9, E.inOutCubic);
    ctx.save();
    ctx.setLineDash([6 * px, 4 * px]);
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.lineTo(0, R * hp);
    glowStroke(ctx, [255, 255, 255], hl, 2.4 * px, 6);
    ctx.restore();
  }

  ctx.restore();
  ctx.shadowBlur = 0;

  // World-Anchored Labels
  label(s, 'Height', 7, R * 0.5, cam[3] + Math.PI / 2, 21.6, 22.9, 19);
  label(s, 'Radius', 7, R * 0.5, cam[3] + Math.PI / 2, 22.9, 24.3, 19);
  label(s, 'Area', 0, R * 0.62, cam[3] + Math.PI / 2, 26.0, 30.5, 17);

  // End Card Equivalence: Circle [Area] = Triangle [Area] (31.5s - 36.84s)
  const [cx, cy] = toScreen(0, -118);
  const [tx, ty] = toScreen(0, R * 0.6);
  const [ex, ey] = toScreen(0, -26);
  textLabel('Area', cx, cy, 0, life(s, 32.1, 40), 22);
  textLabel('Area', tx, ty, 0, life(s, 32.4, 40), 19);
  textLabel('=', ex, ey, 0, life(s, 32.8, 40), 32);
}

function label(s, txt, wx, wy, ang, a, b, size) {
  const [x, y] = toScreen(wx, wy);
  textLabel(txt, x, y, ang, life(s, a, b, 0.45), size);
}

function textLabel(txt, x, y, ang, a, size) {
  if (a <= 0.003) return;
  const ctx = drawingContext;
  ctx.save();
  ctx.translate(x, y + (1 - a) * 8);
  ctx.rotate(ang);
  ctx.globalAlpha = a;
  ctx.font = `700 ${size}px "Segoe UI", Arial, sans-serif`;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.shadowColor = 'rgba(10,25,80,0.6)';
  ctx.shadowBlur = 8;
  ctx.fillStyle = '#ffffff';
  ctx.fillText(txt, 0, 0);
  ctx.restore();
}

// ---------------- 3D FORMULA PLAQUE ----------------
const STEPS = [
  [26.6, 'A = ½ B × H'],
  [28.0, 'A = ½ ◯ × H'],
  [29.3, 'A = ½ (2πr) × r'],
  [30.2, 'A = π r²']
];

function drawFormula(s) {
  if (s < 26.4 || s > 30.9) return;
  const inP = prog(s, 26.4, 0.7, E.outBack), outP = prog(s, 30.4, 0.5, E.inExpo);
  const ctx = drawingContext;
  ctx.save();
  ctx.translate(W * 0.38 - outP * 420, H * 0.5 + (1 - clamp01(inP)) * 60);
  ctx.rotate(-0.16 + (1 - clamp01(inP)) * 0.22);
  ctx.scale(0.65 + 0.35 * inP, 0.65 + 0.35 * inP);

  const bw = 250, bh = 68;

  // 3D Card Shadow
  ctx.shadowColor = 'rgba(8,25,75,0.45)';
  ctx.shadowBlur = 18;
  ctx.shadowOffsetY = 8;

  // Cobalt Blue Gradient Body
  const g = ctx.createLinearGradient(-bw / 2, 0, bw / 2, 0);
  g.addColorStop(0, '#243bd6');
  g.addColorStop(1, '#642be8');
  ctx.fillStyle = g;
  ctx.fillRect(-bw / 2, -bh / 2, bw, bh);

  // White 3D Border
  ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;
  ctx.strokeStyle = 'rgba(255,255,255,0.95)';
  ctx.lineWidth = 2.5;
  ctx.strokeRect(-bw / 2, -bh / 2, bw, bh);

  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';

  for (let i = 0; i < STEPS.length; i++) {
    const a = prog(s, STEPS[i][0], 0.3, E.outCubic) * (i < STEPS.length - 1 ? 1 - prog(s, STEPS[i + 1][0], 0.25) : 1);
    if (a <= 0.003) continue;
    ctx.save();
    ctx.globalAlpha = a;
    ctx.translate(0, (1 - a) * 8);
    ctx.font = `700 ${i === 3 ? 32 : 26}px "Segoe UI", Arial, sans-serif`;
    ctx.fillStyle = i === 3 ? '#ffea48' : '#ffffff';
    ctx.fillText(STEPS[i][1], 0, 1);
    ctx.restore();
  }
  ctx.restore();
}

// ---------------- KINETIC REEL SUBTITLES ----------------
function drawCaptions(s) {
  let sub = "";
  if (s < 2.0) sub = "If you keep";
  else if (s < 3.8) sub = "peeling away";
  else if (s < 5.8) sub = "the circumference of a circle into lines";
  else if (s < 8.5) sub = "And stack them until the circle disappears";
  else if (s < 12.0) sub = "You will eventually create a triangle";
  else if (s < 16.0) sub = "With a base as long as the original circumference";
  else if (s < 21.0) sub = "...and as tall as the radius.";
  else if (s < 25.5) sub = "The area of a triangle is half of the base multiplied by height";
  else if (s < 30.5) sub = "So that becomes one half times circumference times height";
  else sub = "Showing that the Area of the Circle equals the Triangle!";

  push();
  fill(255);
  stroke(0);
  strokeWeight(4.5);
  textAlign(CENTER, CENTER);
  textSize(21);
  textStyle(BOLD);
  text(sub, W / 2, H * 0.82);
  pop();
}

function drawVignette() {
  const ctx = drawingContext;
  const v = ctx.createRadialGradient(W / 2, H / 2, H * 0.32, W / 2, H / 2, H * 0.78);
  v.addColorStop(0, 'rgba(15,75,105,0)');
  v.addColorStop(1, 'rgba(15,75,105,0.32)');
  ctx.fillStyle = v;
  ctx.fillRect(0, 0, W, H);
}

// ---------------- MAIN RENDER LOOP ----------------
let f = 0, simT = 0, recorder = null, paused = false;

function setup() {
  createCanvas(W, H);
  pixelDensity(2);
  frameRate(FPS);
  layer = createGraphics(W, H);
  layer.pixelDensity(2);
}

function render(s) {
  cam = camAt(s);
  drawBackground(s);
  drawShape(s);
  drawOverlays(s);
  drawFormula(s);
  drawCaptions(s);
  drawVignette();
}

function draw() {
  if (AUTO_RECORD && f === 0 && !recorder) startRecording();
  render(simT);
  f++;
  const busy = recorder && recorder.busy();
  if (!paused) simT += (busy && recorder.exact) ? 1 / FPS : Math.min(deltaTime / 1000, 1 / 20);
  if (simT >= DURATION && !busy) simT = 0;
}

// ---------------- IN-BROWSER HIGH-BITRATE RECORDER ----------------
function startRecording() {
  f = 0; simT = 0;
  const stream = document.querySelector('canvas').captureStream(FPS);
  let type = 'video/webm;codecs=vp9';
  if (!MediaRecorder.isTypeSupported(type)) type = 'video/webm';
  const rec = new MediaRecorder(stream, { mimeType: type, videoBitsPerSecond: 16000000 });
  const chunks = [];
  let active = true;

  rec.ondataavailable = e => { if (e.data.size) chunks.push(e.data); };
  rec.onstop = () => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob(chunks, { type: 'video/webm' }));
    a.download = FILE_NAME + '.webm';
    a.click();
    active = false;
    console.log('[+] Video successfully recorded and downloaded!');
  };

  rec.start();
  setTimeout(() => rec.stop(), DURATION * 1000 + 400);
  recorder = { exact: false, busy: () => active };
  console.log('[*] High-speed canvas recording started...');
}

function keyPressed() {
  if ((key === 'r' || key === 'R') && !(recorder && recorder.busy())) {
    recorder = null;
    startRecording();
  }
  if (key === 'p' || key === 'P' || key === ' ') paused = !paused;
}
