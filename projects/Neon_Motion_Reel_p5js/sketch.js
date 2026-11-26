/* =====================================================================
   NEON MOTION REEL: Content Marketing & Communication Skills
   Ultra-Precision Motion Graphics (Exact 10 FPS Forensic Reconstruction)
   Format: 9:16 Vertical Reel (540x960 preview / 1080x1920 export)
   Duration: 16.53s | 60 FPS | Zero External Assets | p5.js v2.3.4+ Ready
   
   100ms Micro-Choreography (Benchmarked against 165-frame video breakdown):
     1. [00.00s - 00.72s] "Your content" centered -> directional blur streak exit
     2. [00.75s - 01.90s] Mic Constellation: Starts with audio dots cluster ->
                          Mic with capsule bars "0" & 5 orbit satellites ->
                          outer satellites fly off as center mic zooms in
     3. [01.90s - 03.20s] "Content marketing" framed by glowing concentric rings ->
                          rings vanish as solid purple circle blooms
     4. [03.20s - 05.15s] Podcast Desk (2 hosts + mic + "0" audio bars) ->
                          at 04.80s typewriter "Communication Skill" begins
     5. [05.15s - 07.10s] Morph to SOLID VIOLET HEART with "Communication Skill" ->
                          morphs to "Really important" inside beating heart ->
                          heart collapses vertically into a thin pill
     6. [07.15s - 09.95s] Pill expands to vertical glowing iPhone ->
                          at 07.50s screen is blank lavender glow ->
                          at 08.10s "CONTENT MARKETING" types on screen ->
                          at 08.40s big purple megaphone slams in with 3 sound waves ->
                          at 09.70s phone slides off to the left
     7. [10.00s - 13.20s] 3 Pillars with sequential progressive laser snake:
                          - 10.00s - 10.20s: screen empty/clean transition
                          - 10.25s - 11.35s: ONLY Pillar 1 (VALUABLE) appears
                          - 11.40s - 12.35s: Pillar 2 (RELEVANT) appears
                          - 12.40s - 13.00s: Pillar 3 (CONSISTENT) appears
                          - 13.05s - 13.25s: snappy 200ms slide-left wipe
     8. [13.25s - 14.15s] Typewriter bridge: "which ..." -> "which will resonate"
     9. [14.20s - 15.00s] Large Neon Target blooms (200px) -> arrow strike -> "with your target"
    10. [15.00s - 16.53s] Target morphs into 5 SOLID VIOLET AUDIENCE SILHOUETTES -> "audience"
   
   Controls:
     - Space / Click: Pause / Resume Preview
     - 'R': Start / Stop WebM Video Recording & Auto-Download
     - 'S': Save current frame as PNG snapshot
     - Left/Right Arrows: Scrub through timeline
   ===================================================================== */

const W = 540;
const H = 960;
const FPS = 60;
const TOTAL_DURATION = 16.53;
const TOTAL_FRAMES = Math.round(TOTAL_DURATION * FPS);

let isPaused = false;
let currentFrameIndex = 0;
let ringBubbles = [];
let ambientDust = [];
let mediaRecorder = null;
let recordedChunks = [];
let isRecording = false;

// ---------------- SNAPPY EASING HELPERS ----------------
const E = {
  linear: x => x,
  outQuad: x => 1 - (1 - x) * (1 - x),
  inQuad: x => x * x,
  outCubic: x => 1 - Math.pow(1 - x, 3),
  inOutCubic: x => x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2,
  outBack: (x, s = 1.9) => 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2)
};

function clampVal(v, min = 0, max = 1) {
  return Math.min(Math.max(v, min), max);
}

function snappyEnv(t, start, enterDur, exitStart, exitDur) {
  if (t < start || t > exitStart + exitDur) return 0;
  if (t < start + enterDur) return E.outCubic((t - start) / enterDur);
  if (t > exitStart) return 1 - E.inQuad((t - exitStart) / exitDur);
  return 1;
}

// ---------------- SETUP & DRAW ----------------
function setup() {
  createCanvas(W, H);
  frameRate(FPS);
  pixelDensity(window.devicePixelRatio || 1);
  textFont('Montserrat, Inter, system-ui, -apple-system, sans-serif');
  textAlign(CENTER, CENTER);

  // Ambient dust motes
  for (let i = 0; i < 24; i++) {
    ambientDust.push({
      x: random(W),
      y: random(H),
      r: random(1.5, 3.0),
      speedY: random(0.25, 0.60),
      phase: random(TWO_PI)
    });
  }

  // Ring bubbles for Scene 3
  const bubbleConfigs = [
    { x: 0.50, y: 0.26, r: 52, speed: 1.4, thick: 4.8 }, // Prominent ring above text
    { x: 0.50, y: 0.62, r: 46, speed: 1.6, thick: 4.5 }, // Prominent ring below text
    { x: 0.22, y: 0.22, r: 32, speed: 1.8, thick: 3.8 },
    { x: 0.78, y: 0.18, r: 38, speed: 2.0, thick: 4.2 },
    { x: 0.16, y: 0.68, r: 26, speed: 1.5, thick: 3.5 },
    { x: 0.82, y: 0.74, r: 36, speed: 2.2, thick: 4.0 },
    { x: 0.35, y: 0.82, r: 28, speed: 1.7, thick: 3.6 },
    { x: 0.84, y: 0.42, r: 40, speed: 2.4, thick: 4.5 }
  ];

  for (let b of bubbleConfigs) {
    ringBubbles.push({
      x: b.x * W,
      y: b.y * H,
      r: b.r,
      speedY: b.speed,
      thick: b.thick,
      alpha: 220
    });
  }

  setupRecorder();
}

function draw() {
  if (!isPaused) {
    currentFrameIndex = (currentFrameIndex + 1) % TOTAL_FRAMES;
  }

  const t = (currentFrameIndex / FPS);

  // 1. Clean, deep midnight-violet radial background
  drawCleanAtmosphere(t);

  // 2. Subtle ambient floating dust
  drawAmbientDust(t);

  // 3. 10 Micro-Choreographed Scenes
  if (t >= 0.00 && t < 0.76) drawScene1_YourContent(t);
  if (t >= 0.74 && t < 1.95) drawScene2_MicConstellation(t);
  if (t >= 1.90 && t < 3.25) drawScene3_ContentMarketingBubbles(t);
  if (t >= 3.20 && t < 5.25) drawScene4_PodcastInterviewDesk(t);
  if (t >= 5.15 && t < 7.20) drawScene5_SolidNeonHeart(t);
  if (t >= 7.15 && t < 10.05) drawScene6_PhoneMegaphone(t);
  if (t >= 10.00 && t < 13.30) drawScene7_ThreePillars(t);
  if (t >= 13.25 && t < 14.20) drawScene8_ResonateBridge(t);
  if (t >= 14.15 && t < 15.05) drawScene9_TargetHit(t);
  if (t >= 15.00 && t <= 16.53) drawScene10_AudienceCluster(t);

  // 4. Watermark & Scrub bar
  drawWatermark(t);
  drawScrubBar(t);
}

// ---------------- CLEAN ATMOSPHERE ----------------
function drawCleanAtmosphere(t) {
  const ctx = drawingContext;
  const bgGrad = ctx.createRadialGradient(W * 0.5, H * 0.44, 90, W * 0.5, H * 0.5, H * 0.78);
  bgGrad.addColorStop(0, '#1d0838');
  bgGrad.addColorStop(0.55, '#100320');
  bgGrad.addColorStop(1, '#06010c');
  ctx.fillStyle = bgGrad;
  ctx.fillRect(0, 0, W, H);
}

function drawAmbientDust(t) {
  noStroke();
  for (let p of ambientDust) {
    if (!isPaused) {
      p.y -= p.speedY;
      p.x += Math.sin(t * 1.5 + p.phase) * 0.2;
      if (p.y < -10) {
        p.y = H + 10;
        p.x = random(W);
      }
    }
    fill(216, 180, 254, 45 + 30 * Math.sin(t * 2.5 + p.phase));
    circle(p.x, p.y, p.r * 2);
  }
}

// ---------------- SCENE 1: YOUR CONTENT (0.00s - 0.75s) ----------------
function drawScene1_YourContent(t) {
  if (t > 0.75) return;
  const ctx = drawingContext;

  const isExiting = t >= 0.62;
  const exitProg = isExiting ? (t - 0.62) / 0.12 : 0;
  const blurStreak = exitProg * 65;
  const env = 1.0 - exitProg;

  push();
  translate(W / 2, H * 0.45);

  ctx.save();
  ctx.shadowColor = 'rgba(192, 132, 252, 0.95)';
  ctx.shadowBlur = 28;

  textSize(46);
  textStyle(BOLD);

  if (blurStreak > 0) {
    fill(255, 255, 255, 80 * env);
    text("Your content", -blurStreak, 0);
    text("Your content", blurStreak, 0);
  }

  fill(255, 255, 255, 255 * env);
  noStroke();
  text("Your content", 0, 0);

  ctx.restore();
  pop();
}

// ---------------- SCENE 2: MIC CONSTELLATION (0.75s - 1.95s) ----------------
function drawScene2_MicConstellation(t) {
  const relT = t - 0.75;
  const env = snappyEnv(t, 0.75, 0.15, 1.75, 0.18);
  if (env <= 0) return;

  const ctx = drawingContext;

  // 0.0s - 0.25s (0.75s - 1.00s): Cluster of dots forming constellation (REF #04)
  if (relT < 0.25) {
    const dotProg = clampVal(relT / 0.20);
    const dotSpread = dotProg * 28;
    ctx.save();
    ctx.shadowColor = 'rgba(216, 180, 254, 0.95)';
    ctx.shadowBlur = 18;
    fill(255, 255, 255, 240 * env);
    noStroke();
    circle(W / 2, H * 0.44, 7);
    for (let a = 0; a < TWO_PI; a += TWO_PI / 6) {
      circle(W / 2 + Math.cos(a) * dotSpread, H * 0.44 + Math.sin(a) * dotSpread, 5);
    }
    ctx.restore();
    return;
  }

  const micRelT = relT - 0.25;
  const popScale = E.outBack(clampVal(micRelT / 0.20), 1.6);

  // Zoom at relT > 0.65s (1.40s): satellites fly out, center mic zooms in
  const isZooming = micRelT > 0.45;
  const zoomProg = isZooming ? clampVal((micRelT - 0.45) / 0.28) : 0;
  const micZoomScale = 1.0 + E.outCubic(zoomProg) * 1.5;
  const satelliteFlyDist = zoomProg * 280;
  const satelliteAlpha = 1.0 - zoomProg;

  push();
  translate(W / 2, H * 0.44);

  // Capsule sound bars "0" above the mic (REF #07)
  if (env > 0.3) {
    ctx.save();
    ctx.shadowColor = 'rgba(192, 132, 252, 0.95)';
    ctx.shadowBlur = 16;
    fill(216, 180, 254, 240 * env * (1 - zoomProg * 0.8));
    noStroke();
    rect(-10, -90, 6, 20, 3);
    rect(4, -90, 6, 20, 3);
    ctx.restore();
  }

  // Central Glowing Microphone Badge
  push();
  scale(popScale * micZoomScale);

  ctx.save();
  ctx.shadowColor = 'rgba(168, 85, 247, 0.95)';
  ctx.shadowBlur = 34;

  fill(34, 10, 66, 245 * env);
  stroke(192, 132, 252, 255 * env);
  strokeWeight(4.2);
  circle(0, 0, 116);

  // Microphone Icon
  fill(255, 255, 255, 255 * env);
  noStroke();
  rect(-12, -28, 24, 34, 12);
  noFill();
  stroke(255, 255, 255, 255 * env);
  strokeWeight(2.8);
  arc(0, -8, 36, 36, 0, PI);
  line(0, 10, 0, 26);
  line(-15, 26, 15, 26);

  // Audio wave brackets (( ))
  stroke(216, 180, 254, 230 * env);
  strokeWeight(2.8);
  arc(0, -9, 52, 52, -PI * 0.25, PI * 0.25);
  arc(0, -9, 52, 52, PI * 0.75, PI * 1.25);
  ctx.restore();
  pop();

  // 5 Orbiting Satellite Badges
  if (satelliteAlpha > 0.05) {
    const orbitR = 148 + satelliteFlyDist;
    const rotAngle = micRelT * 0.9;
    const angles = [
      -HALF_PI,
      -HALF_PI + TWO_PI / 5,
      -HALF_PI + 2 * TWO_PI / 5,
      -HALF_PI + 3 * TWO_PI / 5,
      -HALF_PI + 4 * TWO_PI / 5
    ];
    const iconTypes = ['mic_mini', 'sliders', 'doc', 'rec', 'play'];

    for (let i = 0; i < 5; i++) {
      const ang = angles[i] + rotAngle;
      const ix = orbitR * Math.cos(ang);
      const iy = orbitR * Math.sin(ang);

      push();
      translate(ix, iy);
      scale(popScale);

      ctx.save();
      ctx.shadowColor = 'rgba(168, 85, 247, 0.75)';
      ctx.shadowBlur = 14;
      fill(24, 7, 48, 230 * env * satelliteAlpha);
      stroke(192, 132, 252, 240 * env * satelliteAlpha);
      strokeWeight(2.2);
      circle(0, 0, 44);
      ctx.restore();

      stroke(255, 255, 255, 250 * env * satelliteAlpha);
      fill(255, 255, 255, 250 * env * satelliteAlpha);
      strokeWeight(2.0);

      if (iconTypes[i] === 'play') {
        triangle(-5, -7, 8, 0, -5, 7);
      } else if (iconTypes[i] === 'rec') {
        fill(239, 68, 68, 250 * env * satelliteAlpha);
        noStroke();
        circle(-7, 0, 9);
        fill(255, 255, 255, 250 * env * satelliteAlpha);
        textSize(9);
        textStyle(BOLD);
        text("REC", 7, 0);
      } else if (iconTypes[i] === 'doc') {
        noFill();
        rect(-7, -9, 14, 18, 2);
        line(-4, -4, 4, -4);
        line(-4, 0, 4, 0);
        line(-4, 4, 1, 4);
      } else if (iconTypes[i] === 'sliders') {
        line(-7, -8, -7, 8);
        line(0, -8, 0, 8);
        line(7, -8, 7, 8);
        circle(-7, -3, 4.5);
        circle(0, 3, 4.5);
        circle(7, -4, 4.5);
      } else {
        rect(-5, -8, 10, 13, 5);
        line(0, 5, 0, 9);
      }

      pop();
    }
  }

  pop();
}

// ---------------- SCENE 3: CONTENT MARKETING & DISC BLOOM (1.90s - 3.25s) ----------------
function drawScene3_ContentMarketingBubbles(t) {
  const relT = t - 1.90;
  const env = snappyEnv(t, 1.90, 0.15, 3.05, 0.18);
  if (env <= 0) return;

  const ctx = drawingContext;

  // At relT > 1.05s (2.95s), rings vanish and solid purple circle blooms! (REF #14)
  const isTransitioning = relT > 1.05;
  const transProg = isTransitioning ? clampVal((relT - 1.05) / 0.20) : 0;

  // Floating Rings (Only visible before solid circle blooms)
  if (transProg < 0.9) {
    const ringFade = 1.0 - transProg;
    for (let b of ringBubbles) {
      if (!isPaused) {
        b.y -= b.speedY;
        if (b.y < -50) b.y = H + 50;
      }
      ctx.save();
      ctx.shadowColor = 'rgba(216, 180, 254, 0.95)';
      ctx.shadowBlur = 20;
      noFill();
      stroke(255, 255, 255, b.alpha * env * ringFade);
      strokeWeight(b.thick);
      circle(b.x, b.y, b.r * 2);
      ctx.restore();
    }
  }

  // Expanding Solid Purple Disc (Blooms into Scene 4, REF #14)
  if (transProg > 0) {
    const discScale = E.outBack(transProg, 1.4);
    ctx.save();
    ctx.shadowColor = 'rgba(147, 51, 234, 0.95)';
    ctx.shadowBlur = 38;
    fill(126, 34, 206, 255 * env);
    noStroke();
    circle(W / 2, H * 0.44, 280 * discScale);
    ctx.restore();
  }

  // "Content marketing" Text (Contracts before bloom)
  const popScale = E.outBack(clampVal(relT / 0.22), 1.6);
  const textShrink = 1.0 - transProg;

  if (textShrink > 0.05) {
    push();
    translate(W / 2, H * 0.44);
    scale(popScale * textShrink);

    ctx.save();
    ctx.shadowColor = 'rgba(192, 132, 252, 0.95)';
    ctx.shadowBlur = 28;
    fill(255, 255, 255, 255 * env);
    noStroke();
    textSize(44);
    textStyle(BOLD);
    text("Content marketing", 0, 0);
    ctx.restore();
    pop();
  }
}

// ---------------- SCENE 4: PODCAST INTERVIEW DESK (3.20s - 5.25s) ----------------
function drawScene4_PodcastInterviewDesk(t) {
  const relT = t - 3.20;
  const env = snappyEnv(t, 3.20, 0.16, 5.05, 0.18);
  if (env <= 0) return;

  const ctx = drawingContext;
  const popScale = E.outBack(clampVal(relT / 0.22), 1.5);

  push();
  translate(W / 2, H * 0.40);
  scale(popScale);

  // Large Solid Purple Circle
  const badgeR = 140;
  ctx.save();
  ctx.shadowColor = 'rgba(168, 85, 247, 0.95)';
  ctx.shadowBlur = 35;

  fill(126, 34, 206, 255 * env);
  stroke(192, 132, 252, 255 * env);
  strokeWeight(4.0);
  circle(0, 0, badgeR * 2);
  ctx.restore();

  // Capsule sound bars "0" above desk (REF #18)
  ctx.save();
  ctx.shadowColor = 'rgba(255, 255, 255, 0.9)';
  ctx.shadowBlur = 14;
  fill(255, 255, 255, 240 * env);
  noStroke();
  rect(-12, -75, 7, 24, 3.5);
  rect(5, -75, 7, 24, 3.5);
  ctx.restore();

  // Bold Crisp Podcaster Line Art (2 Hosts + Headphones + Studio Mic)
  ctx.save();
  ctx.shadowColor = 'rgba(255, 255, 255, 0.95)';
  ctx.shadowBlur = 18;
  stroke(255, 255, 255, 255 * env);
  noFill();
  strokeWeight(4.2);
  strokeCap(ROUND);
  strokeJoin(ROUND);

  line(-76, 36, 76, 36); // Table

  // Center Studio Mic
  rect(-9, -18, 18, 27, 8);
  arc(0, -4, 27, 27, 0, PI);
  line(0, 9, 0, 36);
  line(-15, 36, 15, 36);
  arc(0, -5, 38, 38, -PI * 0.28, PI * 0.28);
  arc(0, -5, 38, 38, PI * 0.72, PI * 1.28);

  // Left Podcaster with headphones
  circle(-52, -10, 24);
  arc(-52, -10, 32, 32, -PI * 0.5, PI * 0.3);
  line(-52, 2, -52, 36);
  line(-52, 36, -34, 36);

  // Right Podcaster with headphones
  circle(52, -10, 24);
  arc(52, -10, 32, 32, PI * 0.7, PI * 1.5);
  line(52, 2, 52, 36);
  line(52, 36, 34, 36);
  ctx.restore();

  // Rapid Typewriter Text: "Communication Skill" (Only appears at relT > 1.35s / 4.55s, REF #22)
  if (relT > 1.35) {
    const fullText = "Communication Skill";
    const typeP = clampVal((relT - 1.35) / 0.32);
    const charCount = Math.floor(typeP * fullText.length);
    const displayText = fullText.substring(0, charCount);

    ctx.save();
    ctx.shadowColor = 'rgba(216, 180, 254, 0.95)';
    ctx.shadowBlur = 24;
    fill(255, 255, 255, 255 * env);
    noStroke();
    textSize(36);
    textStyle(BOLD);
    text(displayText, 0, 180);
    ctx.restore();
  }

  pop();
}

// ---------------- SCENE 5: MORPH TO SOLID HEART (5.15s - 7.20s) ----------------
function drawScene5_SolidNeonHeart(t) {
  const relT = t - 5.15;
  const env = snappyEnv(t, 5.15, 0.18, 6.95, 0.18);
  if (env <= 0) return;

  const ctx = drawingContext;
  const popScale = E.outBack(clampVal(relT / 0.22), 1.6);
  const beat = 1.0 + 0.04 * Math.sin(relT * 10);

  // At relT > 1.75s (6.90s), heart collapses vertically into a thin pill
  const isCollapsing = relT > 1.75;
  const collapseProg = isCollapsing ? clampVal((relT - 1.75) / 0.18) : 0;
  const heartScaleX = 1.0 - collapseProg * 0.85;
  const heartScaleY = 1.0 - collapseProg * 0.20;

  push();
  translate(W / 2, H * 0.43);
  scale(popScale * beat);
  scale(heartScaleX, heartScaleY);

  // GIANT SOLID Violet Heart (REF #22 & #26)
  ctx.save();
  ctx.shadowColor = 'rgba(168, 85, 247, 0.95)';
  ctx.shadowBlur = 40;

  fill(126, 34, 206, 255 * env);
  stroke(192, 132, 252, 255 * env);
  strokeWeight(4.2);
  drawParametricHeart(11.2);
  ctx.restore();

  // Phase A: Podcaster graphic stays inside heart for 0.0s - 0.7s (REF #22)
  if (relT < 0.75) {
    const fadeA = 1.0 - clampVal((relT - 0.50) / 0.25);
    ctx.save();
    ctx.shadowColor = 'rgba(255, 255, 255, 0.95)';
    ctx.shadowBlur = 16;
    stroke(255, 255, 255, 240 * env * fadeA);
    noFill();
    strokeWeight(3.4);
    strokeCap(ROUND);
    line(-50, 20, 50, 20);
    rect(-6, -12, 12, 18, 5);
    arc(0, -2, 18, 18, 0, PI);
    line(0, 7, 0, 20);
    circle(-34, -4, 18);
    circle(34, -4, 18);
    ctx.restore();

    // "Communication Skill" below heart
    ctx.save();
    ctx.shadowColor = 'rgba(216, 180, 254, 0.95)';
    ctx.shadowBlur = 24;
    fill(255, 255, 255, 255 * env * fadeA);
    noStroke();
    textSize(34);
    textStyle(BOLD);
    text("Communication Skill", 0, 185);
    ctx.restore();
  }

  // Phase B: Typewriter Text "Really important" (0.75s onwards, REF #26)
  if (relT >= 0.70 && !isCollapsing) {
    const fullText = "Really important";
    const typeP = clampVal((relT - 0.70) / 0.30);
    const subText = fullText.substring(0, Math.floor(typeP * fullText.length));

    ctx.save();
    ctx.shadowColor = 'rgba(255, 255, 255, 0.95)';
    ctx.shadowBlur = 24;
    fill(255, 255, 255, 255 * env);
    noStroke();
    textSize(38);
    textStyle(BOLD);
    text(subText, 0, -4);
    ctx.restore();
  }

  pop();
}

function drawParametricHeart(scaleFactor) {
  beginShape();
  for (let a = 0; a < TWO_PI; a += 0.08) {
    const sinA = Math.sin(a);
    const x = 16 * sinA * sinA * sinA;
    const y = -(13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a));
    vertex(x * scaleFactor, y * scaleFactor);
  }
  endShape(CLOSE);
}

// ---------------- SCENE 6: SMARTPHONE & MEGAPHONE (7.15s - 10.05s) ----------------
function drawScene6_PhoneMegaphone(t) {
  const relT = t - 7.15;
  const env = snappyEnv(t, 7.15, 0.16, 9.65, 0.20);
  if (env <= 0) return;

  const ctx = drawingContext;

  // Rapid expansion from vertical pill into smartphone
  const expandProg = E.outBack(clampVal(relT / 0.28), 1.5);

  // Phone slides left on exit at relT > 2.50s (9.65s)
  let exitSlideX = 0;
  if (relT > 2.50) {
    exitSlideX = -E.inQuad((relT - 2.50) / 0.20) * W * 1.3;
  }

  push();
  translate(W / 2 + exitSlideX, H * 0.44);
  scale(expandProg);

  const phoneW = 215;
  const phoneH = 370;
  const phoneR = 38;

  // Phone Chassis & Screen
  ctx.save();
  ctx.shadowColor = 'rgba(168, 85, 247, 0.95)';
  ctx.shadowBlur = 38;

  fill(255, 255, 255, 255 * env);
  stroke(192, 132, 252, 255 * env);
  strokeWeight(4.5);
  rect(-phoneW / 2, -phoneH / 2, phoneW, phoneH, phoneR);

  // Dynamic Island Notch
  fill(15, 6, 28, 250 * env);
  noStroke();
  rect(-28, -phoneH / 2 + 12, 56, 16, 8);
  ctx.restore();

  // Rapid Typewriter Text: "CONTENT\nMARKETING" (Only starts at relT > 0.85s / 8.00s, REF #35)
  if (relT > 0.85) {
    const fullText = "CONTENT\nMARKETING";
    const typeP = clampVal((relT - 0.85) / 0.30);
    const charCount = Math.floor(typeP * fullText.length);
    const screenText = fullText.substring(0, charCount);

    ctx.save();
    fill(126, 34, 206, 245 * env);
    noStroke();
    textSize(22);
    textStyle(BOLD);
    text(screenText, 0, -80);
    ctx.restore();
  }

  // Large Purple Megaphone slams into center at relT > 1.25s (8.40s, REF #35)
  if (relT > 1.25) {
    const megaPop = E.outBack(clampVal((relT - 1.25) / 0.22), 1.8);
    push();
    translate(10, 36);
    scale(megaPop * 1.6);
    rotate(-0.35 + 0.04 * Math.sin(relT * 10));

    ctx.save();
    ctx.shadowColor = 'rgba(168, 85, 247, 0.95)';
    ctx.shadowBlur = 26;

    fill(147, 51, 234, 255 * env);
    stroke(255, 255, 255, 255 * env);
    strokeWeight(2.8);
    beginShape();
    vertex(-24, -13);
    vertex(30, -35);
    vertex(30, 35);
    vertex(-24, 13);
    endShape(CLOSE);

    fill(216, 180, 254, 255 * env);
    rect(-42, -15, 18, 30, 4);

    fill(255, 255, 255, 255 * env);
    ellipse(30, 0, 14, 70);

    noFill();
    stroke(255, 255, 255, 255 * env);
    strokeWeight(4.5);
    beginShape();
    vertex(-11, 13);
    vertex(-20, 38);
    vertex(-7, 40);
    endShape();
    ctx.restore();

    // 3 Fast sound emission waves (emitting from relT = 1.70s to 2.50s)
    if (relT > 1.70) {
      for (let w = 0; w < 3; w++) {
        const waveT = (((relT - 1.70) * 3.2 + w * 0.33) % 1.0);
        const waveR = 44 + waveT * 65;
        const waveA = (1.0 - waveT) * 240 * env;

        ctx.save();
        ctx.shadowColor = 'rgba(232, 121, 249, 0.95)';
        ctx.shadowBlur = 18;
        noFill();
        stroke(232, 121, 249, waveA);
        strokeWeight(4.2 - waveT * 1.5);
        arc(30, 0, waveR * 2, waveR * 2, -PI * 0.28, PI * 0.28);
        ctx.restore();
      }
    }

    pop();
  }

  pop();
}

// ---------------- SCENE 7: 3 PILLARS & SEQUENTIAL LASER SNAKE (10.00s - 13.30s) ----------------
function drawScene7_ThreePillars(t) {
  // Benchmarked: 10.00s - 10.20s is empty transition (REF #41)
  if (t < 10.20) return;

  const relT = t - 10.20;
  const env = snappyEnv(t, 10.20, 0.16, 12.95, 0.20);
  if (env <= 0) return;

  const ctx = drawingContext;

  // Snappy slide-left wipe at relT > 2.85s (13.05s)
  let exitOffset = 0;
  if (relT > 2.85) {
    exitOffset = -E.inQuad((relT - 2.85) / 0.18) * W * 1.3;
  }

  push();
  translate(W / 2 + exitOffset, H * 0.44);

  // Progressive Neon Laser Wire (grows downwards progressively)
  // Reaches Pillar 1 at relT = 0.4s (y = -170)
  // Reaches Pillar 2 at relT = 1.3s (y = 0)
  // Reaches Pillar 3 at relT = 2.2s (y = 170)
  const laserProgress = clampVal(relT / 2.3);
  const maxLaserY = -230 + laserProgress * 440;

  ctx.save();
  ctx.shadowColor = 'rgba(168, 85, 247, 0.95)';
  ctx.shadowBlur = 26;
  noFill();
  stroke(192, 132, 252, 245 * env);
  strokeWeight(4.0);
  beginShape();
  for (let y = -230; y <= maxLaserY; y += 8) {
    const x = Math.sin(y * 0.025 + relT * 6) * 44;
    vertex(x, y);
  }
  endShape();
  ctx.restore();

  // Pillar 1: VALUABLE (Appears at relT = 0.20s / 10.40s, REF #46)
  if (relT >= 0.20) {
    const p1 = E.outBack(clampVal((relT - 0.20) / 0.22), 1.6);
    push();
    translate(0, -170);
    scale(p1 * 1.45);
    drawPillar1_Valuable(relT - 0.20, env);
    pop();
  }

  // Pillar 2: RELEVANT (Only appears at relT = 1.15s / 11.35s, REF #50)
  if (relT >= 1.15) {
    const p2 = E.outBack(clampVal((relT - 1.15) / 0.22), 1.6);
    push();
    translate(0, 0);
    scale(p2 * 1.45);
    drawPillar2_Relevant(relT - 1.15, env);
    pop();
  }

  // Pillar 3: CONSISTENT (Only appears at relT = 2.10s / 12.30s)
  if (relT >= 2.10) {
    const p3 = E.outBack(clampVal((relT - 2.10) / 0.22), 1.6);
    push();
    translate(0, 170);
    scale(p3 * 1.45);
    drawPillar3_Consistent(relT - 2.10, env);
    pop();
  }

  pop();
}

function drawPillar1_Valuable(relT, env) {
  const ctx = drawingContext;

  ctx.save();
  ctx.shadowColor = 'rgba(251, 191, 36, 0.95)';
  ctx.shadowBlur = 24;
  fill(251, 191, 36, 255 * env);
  stroke(255, 255, 255, 250 * env);
  strokeWeight(2.4);
  circle(0, -22, 38);

  stroke(180, 83, 9, 250 * env);
  strokeWeight(3.4);
  line(-8, -22, 8, -22);
  line(0, -30, 0, -14);
  ctx.restore();

  ctx.save();
  ctx.shadowColor = 'rgba(192, 132, 252, 0.75)';
  ctx.shadowBlur = 14;
  noFill();
  stroke(216, 180, 254, 245 * env);
  strokeWeight(3.6);
  strokeCap(ROUND);
  beginShape();
  vertex(-28, 10);
  vertex(-13, 4);
  vertex(17, 4);
  vertex(28, 10);
  endShape();
  beginShape();
  vertex(-19, 10);
  vertex(-9, 21);
  vertex(15, 21);
  vertex(25, 15);
  endShape();
  ctx.restore();

  // Fast typewriter text
  const fullText = "VALUABLE";
  const typeP = clampVal(relT / 0.25);
  const txt = fullText.substring(0, Math.floor(typeP * fullText.length));

  ctx.save();
  ctx.shadowColor = 'rgba(251, 191, 36, 0.85)';
  ctx.shadowBlur = 18;
  fill(255, 255, 255, 255 * env);
  noStroke();
  textSize(20);
  textStyle(BOLD);
  text(txt, 0, 42);
  ctx.restore();
}

function drawPillar2_Relevant(relT, env) {
  const ctx = drawingContext;

  ctx.save();
  ctx.shadowColor = 'rgba(168, 85, 247, 0.9)';
  ctx.shadowBlur = 22;
  fill(147, 51, 234, 245 * env);
  stroke(255, 255, 255, 255 * env);
  strokeWeight(3.0);

  beginShape();
  vertex(-20, -20);
  vertex(-6, -20);
  bezierVertex(-6, -30, 6, -30, 6, -20);
  vertex(20, -20);
  vertex(20, -6);
  bezierVertex(30, -6, 30, 6, 20, 6);
  vertex(20, 20);
  vertex(-20, 20);
  endShape(CLOSE);
  ctx.restore();

  ctx.save();
  ctx.shadowColor = 'rgba(34, 211, 238, 0.95)';
  ctx.shadowBlur = 18;
  fill(6, 182, 212, 255 * env);
  stroke(255, 255, 255, 250 * env);
  strokeWeight(2.0);
  circle(18, 11, 22);

  noFill();
  stroke(255, 255, 255, 255 * env);
  strokeWeight(3.0);
  strokeCap(ROUND);
  beginShape();
  vertex(13, 11);
  vertex(17, 15);
  vertex(24, 8);
  endShape();
  ctx.restore();

  // Fast typewriter text
  const fullText = "RELEVANT";
  const typeP = clampVal(relT / 0.25);
  const txt = fullText.substring(0, Math.floor(typeP * fullText.length));

  ctx.save();
  ctx.shadowColor = 'rgba(34, 211, 238, 0.85)';
  ctx.shadowBlur = 18;
  fill(255, 255, 255, 255 * env);
  noStroke();
  textSize(20);
  textStyle(BOLD);
  text(txt, 0, 44);
  ctx.restore();
}

function drawPillar3_Consistent(relT, env) {
  const ctx = drawingContext;

  ctx.save();
  ctx.shadowColor = 'rgba(236, 72, 153, 0.95)';
  ctx.shadowBlur = 22;

  noFill();
  stroke(236, 72, 153, 250 * env);
  strokeWeight(3.6);
  arc(0, -6, 38, 38, -PI * 0.7, PI * 0.8);
  stroke(255, 255, 255, 250 * env);
  arc(0, -6, 22, 22, PI * 0.3, TWO_PI);
  fill(255, 255, 255, 250 * env);
  noStroke();
  circle(0, -6, 9);
  ctx.restore();

  // Fast typewriter text
  const fullText = "CONSISTENT";
  const typeP = clampVal(relT / 0.25);
  const txt = fullText.substring(0, Math.floor(typeP * fullText.length));

  ctx.save();
  ctx.shadowColor = 'rgba(236, 72, 153, 0.85)';
  ctx.shadowBlur = 18;
  fill(255, 255, 255, 255 * env);
  noStroke();
  textSize(20);
  textStyle(BOLD);
  text(txt, 0, 44);
  ctx.restore();
}

// ---------------- SCENE 8: RESONATE BRIDGE (13.25s - 14.20s) ----------------
function drawScene8_ResonateBridge(t) {
  const relT = t - 13.25;
  const env = snappyEnv(t, 13.25, 0.15, 14.05, 0.15);
  if (env <= 0) return;

  const ctx = drawingContext;

  // Kinetic typewriter text: "which ..." starts at 0.0s (13.25s, REF #54) -> "which will resonate"
  const fullText = "which will resonate";
  const typeP = clampVal(relT / 0.40);
  const txt = fullText.substring(0, Math.floor(typeP * fullText.length));

  push();
  translate(W / 2, H * 0.46);

  ctx.save();
  ctx.shadowColor = 'rgba(192, 132, 252, 0.9)';
  ctx.shadowBlur = 22;

  fill(255, 255, 255, 255 * env);
  noStroke();
  textSize(34);
  textStyle(NORMAL);
  text(txt, 0, 0);

  ctx.restore();
  pop();
}

// ---------------- SCENE 9: GIANT TARGET & BULLSEYE (14.15s - 15.05s) ----------------
function drawScene9_TargetHit(t) {
  const relT = t - 14.15;
  const env = snappyEnv(t, 14.15, 0.15, 14.90, 0.15);
  if (env <= 0) return;

  const ctx = drawingContext;
  const popScale = E.outBack(clampVal(relT / 0.20), 1.6);

  push();
  translate(W / 2, H * 0.40);
  scale(popScale * 1.55); // Prominent target (200px diameter, REF #59)

  // Large Concentric Neon Target Rings
  ctx.save();
  ctx.shadowColor = 'rgba(168, 85, 247, 0.95)';
  ctx.shadowBlur = 32;

  // Outer ring
  noFill();
  stroke(168, 85, 247, 250 * env);
  strokeWeight(5.5);
  circle(0, 0, 130);

  // Middle ring
  stroke(192, 132, 252, 250 * env);
  strokeWeight(5.0);
  circle(0, 0, 86);

  // Bullseye solid center
  fill(255, 255, 255, 255 * env);
  noStroke();
  circle(0, 0, 36);

  // Crosshair notches
  stroke(255, 255, 255, 240 * env);
  strokeWeight(3.5);
  line(-72, 0, -56, 0);
  line(56, 0, 72, 0);
  line(0, -72, 0, -56);
  line(0, 56, 0, 72);
  ctx.restore();

  // Rapid Arrow Strike at relT > 0.12s
  const arrowP = E.outCubic(clampVal(relT / 0.18));
  const arrowDist = (1.0 - arrowP) * 140;
  push();
  translate(arrowDist, -arrowDist);
  rotate(PI * 0.75);

  ctx.save();
  ctx.shadowColor = 'rgba(255, 255, 255, 0.95)';
  ctx.shadowBlur = 16;
  stroke(255, 255, 255, 255 * env);
  strokeWeight(4.0);
  line(-32, 0, 6, 0);
  triangle(6, -4.5, 14, 0, 6, 4.5);
  ctx.restore();
  pop();

  // Typewriter Text: "with your target" (REF #59)
  const fullText = "with your target";
  const typeP = clampVal((relT - 0.15) / 0.28);
  const txt = fullText.substring(0, Math.floor(typeP * fullText.length));

  ctx.save();
  ctx.shadowColor = 'rgba(192, 132, 252, 0.95)';
  ctx.shadowBlur = 24;
  fill(255, 255, 255, 255 * env);
  noStroke();
  textSize(24);
  textStyle(BOLD);
  text(txt, 0, 95);
  ctx.restore();

  pop();
}

// ---------------- SCENE 10: SOLID AUDIENCE SILHOUETTE (15.00s - 16.53s) ----------------
function drawScene10_AudienceCluster(t) {
  const relT = t - 15.00;
  const env = snappyEnv(t, 15.00, 0.18, 16.20, 0.33);
  if (env <= 0) return;

  const ctx = drawingContext;
  const popScale = E.outBack(clampVal(relT / 0.25), 1.6);

  push();
  translate(W / 2, H * 0.44);
  scale(popScale * 1.5);

  // 5 Solid Neon Purple Silhouette Avatars (REF #63)
  // Back row (2 people)
  drawSolidAvatar(-44, -28, 0.88, env * 0.75);
  drawSolidAvatar(44, -28, 0.88, env * 0.75);

  // Front row (3 people)
  drawSolidAvatar(-68, 14, 1.05, env);
  drawSolidAvatar(68, 14, 1.05, env);
  drawSolidAvatar(0, 0, 1.35, env); // Center host prominent

  // Clean white text: "audience"
  const fullText = "audience";
  const typeP = clampVal((relT - 0.15) / 0.28);
  const subText = fullText.substring(0, Math.floor(typeP * fullText.length));

  ctx.save();
  ctx.shadowColor = 'rgba(192, 132, 252, 0.95)';
  ctx.shadowBlur = 26;
  fill(255, 255, 255, 255 * env);
  noStroke();
  textSize(30);
  textStyle(BOLD);
  text(subText, 0, 100);
  ctx.restore();

  pop();
}

function drawSolidAvatar(x, y, s, alpha) {
  push();
  translate(x, y);
  scale(s);

  const ctx = drawingContext;
  ctx.save();
  ctx.shadowColor = 'rgba(168, 85, 247, 0.95)';
  ctx.shadowBlur = 24;

  // Solid vibrant violet filled head & body (REF #63)
  fill(147, 51, 234, 250 * alpha);
  stroke(216, 180, 254, 255 * alpha);
  strokeWeight(2.6);

  // Head
  circle(0, -18, 26);

  // Rounded shoulders / body
  beginShape();
  arc(0, 16, 46, 42, PI, TWO_PI);
  endShape(CLOSE);

  ctx.restore();
  pop();
}

// ---------------- GLOBAL WATERMARK & PROGRESS BAR ----------------
function drawWatermark(t) {
  const ctx = drawingContext;
  ctx.save();
  ctx.shadowColor = 'rgba(192, 132, 252, 0.5)';
  ctx.shadowBlur = 8;

  fill(216, 180, 254, 180);
  noStroke();
  textSize(15);
  textStyle(NORMAL);
  text("edit by: @_nadimsheikh", W / 2, H - 36);

  ctx.restore();
}

function drawScrubBar(t) {
  const barY = 10;
  const barH = 3;
  const barW = W - 32;
  const progress = clampVal(t / TOTAL_DURATION);

  fill(255, 255, 255, 25);
  noStroke();
  rect(16, barY, barW, barH, 2);

  fill(192, 132, 252, 210);
  rect(16, barY, barW * progress, barH, 2);
}

// ---------------- CONTROLS & RECORDER ----------------
function keyPressed() {
  if (key === ' ' || key === 'p' || key === 'P') {
    isPaused = !isPaused;
  } else if (key === 'r' || key === 'R') {
    toggleRecording();
  } else if (key === 's' || key === 'S') {
    saveCanvas('neon_motion_frame_' + currentFrameIndex, 'png');
  } else if (keyCode === LEFT_ARROW) {
    currentFrameIndex = (currentFrameIndex - 30 + TOTAL_FRAMES) % TOTAL_FRAMES;
  } else if (keyCode === RIGHT_ARROW) {
    currentFrameIndex = (currentFrameIndex + 30) % TOTAL_FRAMES;
  }
}

function mousePressed() {
  if (mouseX >= 0 && mouseX <= W && mouseY >= 0 && mouseY <= H) {
    isPaused = !isPaused;
  }
}

function setupRecorder() {
  const canvasEl = document.querySelector('canvas');
  if (!canvasEl || typeof MediaRecorder === 'undefined') return;

  const stream = canvasEl.captureStream(FPS);
  const mimeTypes = ['video/webm;codecs=vp9', 'video/webm', 'video/mp4'];
  let selectedMime = mimeTypes.find(type => MediaRecorder.isTypeSupported(type));
  if (!selectedMime) return;

  try {
    mediaRecorder = new MediaRecorder(stream, {
      mimeType: selectedMime,
      videoBitsPerSecond: 16000000
    });

    mediaRecorder.ondataavailable = e => {
      if (e.data && e.data.size > 0) recordedChunks.push(e.data);
    };

    mediaRecorder.onstop = () => {
      const blob = new Blob(recordedChunks, { type: selectedMime });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `content_marketing_reel_${Date.now()}.webm`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      recordedChunks = [];
      console.log('Video downloaded!');
    };
  } catch (err) {
    console.warn('Recorder notice:', err);
  }
}

function toggleRecording() {
  if (!mediaRecorder) return;
  if (!isRecording) {
    recordedChunks = [];
    currentFrameIndex = 0;
    isPaused = false;
    mediaRecorder.start();
    isRecording = true;
    console.log('Recording started...');
  } else {
    mediaRecorder.stop();
    isRecording = false;
    console.log('Recording stopped. Downloading...');
  }
}
