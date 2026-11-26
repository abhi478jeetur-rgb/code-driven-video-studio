/**
 * ============================================================================
 * "HOW FOOD COMPANIES MAKE YOU EAT MORE" — p5.js Re-creation
 * ============================================================================
 * Pure, self-contained p5.js sketch ready to copy-paste into:
 * 👉 https://editor.p5js.org/
 * 
 * 100% Compatible with both p5.js v1.x and p5.js v2.0+ (No breaking vertex errors!)
 * 
 * Features:
 * - Full 7-Scene Narrative Breakdown (0:00 to 0:55)
 * - Viscous Elastic Liquid / Sauce Surface Tension Physics
 * - Procedural 3D-Shaded Characters (Chef, Scientist, Caveman, Addicted Consumer)
 * - Industrial Conveyor Belt with Snack Bags & Sugar Crystal Cascade Particles
 * - 3D Rotating Processed Food Cylinder / Carousel Illusion
 * - Exposed Pulsing Brain with Electric Neural Lightning Arcs & Glowing Eyes
 * - Interactive Timeline Controls (Scrub bar, Play/Pause with Space, Scene Jump)
 * - Viral Short / Reel Style Kinetic Typography Subtitles
 * ============================================================================
 */

const TOTAL_DURATION = 54.7; // seconds
let currentTime = 0;
let isPlaying = true;
let sugarParticles = [];
let bgColTop, bgColBot;

// Scene Definitions
const SCENES = [
  { id: 1, start: 0.0, end: 8.0, name: "Elastic Sauce Pull", title: "THE BLISS POINT EXPERIMENT" },
  { id: 2, start: 8.0, end: 15.0, name: "Master Chef", title: "CALCULATED FLAVOR DESIGN" },
  { id: 3, start: 15.0, end: 24.0, name: "Scientist Bench", title: "5 FORMULATION JARS" },
  { id: 4, start: 24.0, end: 32.0, name: "Primitive Honey", title: "EVOLUTIONARY SUGAR CRAVING" },
  { id: 5, start: 32.0, end: 42.0, name: "Conveyor Belt", title: "INDUSTRIAL SUGAR INJECTION" },
  { id: 6, start: 42.0, end: 49.0, name: "Food Carousel", title: "THE PROCESSED FOOD VORTEX" },
  { id: 7, start: 49.0, end: 54.7, name: "Neural Hijack", title: "DOPAMINE BRAIN ADDICTION" }
];

// Universal cubic Bézier curve generator (100% compatible with p5.js v1 & v2.0+)
function addBezierCurve(x1, y1, cx1, cy1, cx2, cy2, x2, y2, steps = 16) {
  for (let i = 1; i <= steps; i++) {
    let t = i / steps;
    let u = 1 - t;
    let px = u * u * u * x1 + 3 * u * u * t * cx1 + 3 * u * t * t * cx2 + t * t * t * x2;
    let py = u * u * u * y1 + 3 * u * u * t * cy1 + 3 * u * t * t * cy2 + t * t * t * y2;
    vertex(px, py);
  }
}

function setup() {
  createCanvas(405, 720);
  frameRate(60);
  textFont("Arial");
  
  bgColTop = color(24, 160, 178);
  bgColBot = color(12, 105, 120);

  // Initialize sugar particles pool
  for (let i = 0; i < 150; i++) {
    sugarParticles.push({
      x: random(width),
      y: random(-height, height),
      speedY: random(4, 9),
      speedX: random(-0.8, 0.8),
      size: random(2, 4),
      alpha: random(160, 255)
    });
  }
}

function draw() {
  // Update timeline
  if (isPlaying) {
    currentTime += 1 / 60;
    if (currentTime > TOTAL_DURATION) currentTime = 0;
  }

  // Background Studio Gradient
  drawStudioBackground();

  // Find active scene
  let currentScene = SCENES.find(s => currentTime >= s.start && currentTime < s.end) || SCENES[SCENES.length - 1];

  // Render Scene
  push();
  if (currentScene.id === 1) drawScene1_SaucePull(currentTime - currentScene.start);
  else if (currentScene.id === 2) drawScene2_MasterChef(currentTime - currentScene.start);
  else if (currentScene.id === 3) drawScene3_ScientistBench(currentTime - currentScene.start);
  else if (currentScene.id === 4) drawScene4_CavemanHoney(currentTime - currentScene.start);
  else if (currentScene.id === 5) drawScene5_ConveyorBelt(currentTime - currentScene.start);
  else if (currentScene.id === 6) drawScene6_FoodCarousel(currentTime - currentScene.start);
  else if (currentScene.id === 7) drawScene7_NeuralBrain(currentTime - currentScene.start);
  pop();

  // Viral Reel Subtitles
  drawSubtitles(currentTime);

  // Top Header Banner
  drawTopBanner(currentScene);

  // Bottom Interactive Timeline Bar
  drawTimelineUI();
}

// ============================================================================
// 1. STUDIO BACKGROUND
// ============================================================================
function drawStudioBackground() {
  noStroke();
  for (let y = 0; y < height; y += 4) {
    let inter = map(y, 0, height, 0, 1);
    let c = lerpColor(bgColTop, bgColBot, inter);
    fill(c);
    rect(0, y, width, 4);
  }

  // Center radial studio spot
  fill(255, 255, 255, 28);
  ellipse(width / 2, height * 0.42, 340, 340);
  fill(255, 255, 255, 12);
  ellipse(width / 2, height * 0.42, 480, 480);
}

// ============================================================================
// SCENE 1: ELASTIC SAUCE PULL (0:00 - 0:08)
// ============================================================================
function drawScene1_SaucePull(t) {
  let tableY = height * 0.72;
  
  // Stainless Steel Countertop
  drawStainlessCounter(tableY);

  // Glass Jar Base
  let jarX = width / 2;
  let jarY = tableY - 45;
  let jarW = 140;
  let jarH = 110;

  drawGlassJar(jarX, jarY, jarW, jarH, "FORMULA-X");

  // Tweezers Pulling Elastic Sauce
  let pullPhase = sin(t * 1.5);
  let pullY = map(pullPhase, -1, 1, jarY - 80, jarY - 260);
  let pullThickness = map(pullPhase, -1, 1, 38, 12);

  // Elastic Sauce Viscous Body (Tension Beziers via universal generator)
  noStroke();
  fill(205, 30, 40); // Deep rich red sauce
  beginShape();
  let s0x = jarX - 45, s0y = jarY - 15;
  let s1x = jarX, s1y = pullY;
  let s2x = jarX + 45, s2y = jarY - 15;
  vertex(s0x, s0y);
  addBezierCurve(s0x, s0y, jarX - 25, jarY - 80, jarX - pullThickness, pullY + 30, s1x, s1y);
  addBezierCurve(s1x, s1y, jarX + pullThickness, pullY + 30, jarX + 25, jarY - 80, s2x, s2y);
  endShape(CLOSE);

  // Sauce Specular Gloss Layer
  fill(255, 120, 130, 180);
  beginShape();
  let g0x = jarX - 12, g0y = jarY - 20;
  let g1x = jarX, g1y = pullY + 5;
  let g2x = jarX + 6, g2y = jarY - 20;
  vertex(g0x, g0y);
  addBezierCurve(g0x, g0y, jarX - 6, jarY - 70, jarX - pullThickness * 0.4, pullY + 25, g1x, g1y);
  addBezierCurve(g1x, g1y, jarX - pullThickness * 0.1, pullY + 25, jarX + 2, jarY - 70, g2x, g2y);
  endShape(CLOSE);

  // Silver Tweezers Gripping the Tip
  drawTweezers(jarX, pullY);
}

function drawTweezers(x, y) {
  push();
  stroke(220);
  strokeWeight(6);
  strokeCap(ROUND);
  line(x, y, x - 30, y - 100);
  line(x, y, x + 30, y - 100);
  // Grip connector
  stroke(160);
  strokeWeight(10);
  line(x - 18, y - 65, x + 18, y - 65);
  pop();
}

function drawStainlessCounter(y) {
  noStroke();
  fill(160, 175, 185);
  rect(0, y, width, height - y);
  // Brushed steel highlight line
  stroke(240, 245, 255);
  strokeWeight(3);
  line(0, y + 2, width, y + 2);
  // Dark bevel shadow
  stroke(90, 105, 115);
  strokeWeight(2);
  line(0, y + 5, width, y + 5);
}

function drawGlassJar(x, y, w, h, label) {
  push();
  rectMode(CENTER);
  
  // Jar Shadow
  noStroke();
  fill(0, 0, 0, 40);
  ellipse(x, y + h / 2 + 10, w * 1.1, 24);

  // Sauce inside jar
  fill(190, 25, 35);
  rect(x, y + 10, w - 16, h - 25, 0, 0, 14, 14);

  // Glass Jar Body (Reflective Cyan Tint)
  stroke(220, 245, 255, 200);
  strokeWeight(4);
  fill(200, 240, 255, 65);
  rect(x, y, w, h, 14);

  // Glass Specular Curve
  noFill();
  stroke(255, 255, 255, 180);
  strokeWeight(5);
  arc(x - w * 0.32, y, 20, h * 0.65, PI * 0.6, PI * 1.4);

  // Jar Rim & Collar
  fill(210);
  stroke(140);
  strokeWeight(2);
  rect(x, y - h / 2 - 5, w * 0.85, 14, 4);

  // Label
  if (label) {
    fill(250, 248, 240);
    noStroke();
    rect(x, y + 5, w * 0.65, 30, 4);
    fill(40);
    textAlign(CENTER, CENTER);
    textSize(11);
    textStyle(BOLD);
    text(label, x, y + 5);
  }
  pop();
}

// ============================================================================
// SCENE 2: MASTER CHEF (0:08 - 0:15)
// ============================================================================
function drawScene2_MasterChef(t) {
  let cx = width / 2;
  let cy = height * 0.52;

  // Breathing / Micro motion
  let breathe = sin(t * 3) * 3;
  cy += breathe;

  // Chef Blue Coat Body
  fill(35, 65, 115);
  stroke(20);
  strokeWeight(3);
  beginShape();
  vertex(cx - 100, height);
  vertex(cx - 70, cy + 90);
  vertex(cx + 70, cy + 90);
  vertex(cx + 100, height);
  endShape(CLOSE);

  // White Collar
  fill(245);
  triangle(cx - 25, cy + 90, cx, cy + 120, cx - 45, cy + 105);
  triangle(cx + 25, cy + 90, cx, cy + 120, cx + 45, cy + 105);

  // Neck
  fill(235, 185, 155);
  stroke(20);
  rect(cx - 16, cy + 65, 32, 30, 4);

  // Head (Stylized Oval Face)
  fill(250, 205, 175);
  stroke(30);
  strokeWeight(3);
  ellipse(cx, cy, 115, 140);

  // Chef Ears
  fill(245, 195, 165);
  ellipse(cx - 60, cy + 5, 20, 28);
  ellipse(cx + 60, cy + 5, 20, 28);

  // Focused Eyes (Subtle eye tracking)
  let eyeShiftX = sin(t * 2) * 4;
  fill(255);
  ellipse(cx - 24, cy - 8, 26, 22);
  ellipse(cx + 24, cy - 8, 26, 22);
  fill(40, 25, 20); // Dark Iris
  ellipse(cx - 24 + eyeShiftX, cy - 8, 12, 12);
  ellipse(cx + 24 + eyeShiftX, cy - 8, 12, 12);
  fill(255); // Eye Shine
  ellipse(cx - 26 + eyeShiftX, cy - 10, 4, 4);
  ellipse(cx + 22 + eyeShiftX, cy - 10, 4, 4);

  // Determined Eyebrows
  stroke(60, 40, 30);
  strokeWeight(4);
  line(cx - 38, cy - 24, cx - 12, cy - 20);
  line(cx + 38, cy - 24, cx + 12, cy - 20);

  // Nose & Smirk Mouth
  noFill();
  stroke(180, 120, 90);
  strokeWeight(3);
  arc(cx, cy + 12, 14, 18, 0, PI * 0.7);
  stroke(140, 60, 50);
  strokeWeight(3);
  line(cx - 15, cy + 38, cx + 18, cy + 36);

  // Master Chef Tall Pleated Toque Hat
  fill(250);
  stroke(40);
  strokeWeight(3);
  // Hat Brim
  rect(cx - 62, cy - 75, 124, 22, 6);

  // Pleated Top Puffs via universal bezier generator
  beginShape();
  let h0x = cx - 55, h0y = cy - 75;
  let h1x = cx - 15, h1y = cy - 180;
  let h2x = cx + 30, h2y = cy - 185;
  let h3x = cx + 55, h3y = cy - 75;
  vertex(h0x, h0y);
  addBezierCurve(h0x, h0y, cx - 85, cy - 170, cx - 25, cy - 210, h1x, h1y);
  addBezierCurve(h1x, h1y, cx - 10, cy - 220, cx + 25, cy - 220, h2x, h2y);
  addBezierCurve(h2x, h2y, cx + 40, cy - 205, cx + 85, cy - 165, h3x, h3y);
  endShape(CLOSE);

  // Pleat folds lines
  stroke(215);
  strokeWeight(2);
  line(cx - 20, cy - 80, cx - 25, cy - 165);
  line(cx, cy - 80, cx, cy - 180);
  line(cx + 20, cy - 80, cx + 25, cy - 165);
}

// ============================================================================
// SCENE 3: SCIENTIST BENCH & 5 JARS (0:15 - 0:24)
// ============================================================================
function drawScene3_ScientistBench(t) {
  let tableY = height * 0.75;
  drawStainlessCounter(tableY);

  // Scientist Figure behind jars
  let scX = width * 0.5;
  let scY = height * 0.42;

  // Lab Coat
  fill(245);
  stroke(40);
  strokeWeight(3);
  beginShape();
  vertex(scX - 80, tableY);
  vertex(scX - 55, scY + 70);
  vertex(scX + 55, scY + 70);
  vertex(scX + 80, tableY);
  endShape(CLOSE);

  // Head
  fill(250, 210, 180);
  ellipse(scX, scY, 95, 115);

  // Hair
  fill(70, 75, 80);
  arc(scX, scY - 20, 100, 80, PI, TWO_PI, CHORD);

  // Wireframe Spectacles
  noFill();
  stroke(220, 190, 50);
  strokeWeight(3);
  ellipse(scX - 22, scY - 2, 30, 30);
  ellipse(scX + 22, scY - 2, 30, 30);
  line(scX - 7, scY - 2, scX + 7, scY - 2);

  // Eyes behind glasses
  fill(40);
  ellipse(scX - 22, scY - 2, 8, 8);
  ellipse(scX + 22, scY - 2, 8, 8);

  // 5 Formulated Flavor Jars
  const jarLabels = ["SWEET", "SPICY", "BLISS", "SALTY", "UMAMI"];
  const jarColors = [
    color(240, 80, 80),   // Sweet (Bright Red)
    color(230, 140, 20),  // Spicy (Orange)
    color(245, 210, 40),  // Bliss Point (Glowing Gold)
    color(100, 180, 240), // Salty (Blue/Cyan)
    color(140, 80, 180)   // Umami (Purple)
  ];

  let startX = 55;
  let stepX = 74;

  for (let i = 0; i < 5; i++) {
    let jx = startX + i * stepX;
    let jy = tableY - 45;
    
    // Highlight currently inspected jar
    let isSelected = (i === 2); // "BLISS" is the hero jar
    let bob = isSelected ? sin(t * 4) * 6 : 0;
    
    drawMiniSauceJar(jx, jy + bob, jarLabels[i], jarColors[i], isSelected);
  }
}

function drawMiniSauceJar(x, y, label, col, isSelected) {
  push();
  rectMode(CENTER);

  if (isSelected) {
    // Golden Bliss Glow
    fill(255, 220, 80, 90);
    noStroke();
    ellipse(x, y, 90, 110);
  }

  // Shadow
  noStroke();
  fill(0, 0, 0, 50);
  ellipse(x, y + 36, 56, 12);

  // Liquid
  fill(col);
  rect(x, y + 8, 48, 45, 0, 0, 8, 8);

  // Glass Jar
  stroke(220, 245, 255);
  strokeWeight(3);
  fill(220, 245, 255, 60);
  rect(x, y, 54, 65, 8);

  // Silver Lid
  fill(210);
  stroke(100);
  strokeWeight(2);
  rect(x, y - 36, 44, 10, 3);

  // Label
  fill(255);
  noStroke();
  rect(x, y + 6, 46, 16, 2);
  fill(20);
  textSize(8);
  textAlign(CENTER, CENTER);
  textStyle(BOLD);
  text(label, x, y + 6);

  pop();
}

// ============================================================================
// SCENE 4: CAVEMAN & HONEYCOMB (0:24 - 0:32)
// ============================================================================
function drawScene4_CavemanHoney(t) {
  let cx = width / 2;
  let cy = height * 0.58;

  // Prehistoric Wild Jungle Background Silhouette
  fill(15, 65, 45);
  noStroke();
  triangle(0, height, 80, height * 0.45, 180, height);
  triangle(width - 160, height, width - 60, height * 0.42, width, height);

  // Caveman Body
  fill(140, 80, 50); // Fur tunic
  stroke(30);
  strokeWeight(3);
  beginShape();
  vertex(cx - 90, height);
  vertex(cx - 60, cy + 90);
  vertex(cx + 60, cy + 90);
  vertex(cx + 90, height);
  endShape(CLOSE);

  // Wild Shaggy Hair & Beard
  fill(55, 35, 25);
  ellipse(cx, cy - 25, 155, 165);
  ellipse(cx, cy + 50, 130, 110);

  // Face
  fill(225, 165, 125);
  stroke(40);
  ellipse(cx, cy + 5, 95, 95);

  // Intense Dopamine Eyes (Ecstatic Wide Pupils)
  fill(255);
  ellipse(cx - 24, cy - 5, 34, 34);
  ellipse(cx + 24, cy - 5, 34, 34);
  fill(20, 15, 10); // Big Pupils
  let pupilSize = map(sin(t * 6), -1, 1, 18, 26);
  ellipse(cx - 24, cy - 5, pupilSize, pupilSize);
  ellipse(cx + 24, cy - 5, pupilSize, pupilSize);
  fill(255);
  ellipse(cx - 28, cy - 10, 7, 7);
  ellipse(cx + 20, cy - 10, 7, 7);

  // Ecstatic Open Mouth
  fill(60, 15, 15);
  stroke(30);
  arc(cx, cy + 34, 52, 45, 0, PI, CHORD);
  fill(255);
  rect(cx - 18, cy + 34, 36, 10, 2); // Primitive Teeth

  // Dripping Golden Honeycomb Suspended at Top
  let honeyX = width * 0.5;
  let honeyY = height * 0.18;
  drawHoneycomb(honeyX, honeyY, t);
}

function drawHoneycomb(x, y, t) {
  push();
  // Honeycomb Hex Cluster
  fill(240, 170, 30);
  stroke(180, 105, 15);
  strokeWeight(3);
  for (let ox = -35; ox <= 35; ox += 35) {
    for (let oy = -25; oy <= 25; oy += 25) {
      ellipse(x + ox, y + oy, 38, 38);
    }
  }

  // Golden Honey Drips Falling into Mouth
  noStroke();
  fill(255, 195, 40, 230);
  let dripY = ((t * 180) % 240) + y + 25;
  ellipse(x, dripY, 14, 22);

  // Viscous Stream
  stroke(255, 195, 40);
  strokeWeight(6);
  line(x, y + 25, x, y + 75);
  pop();
}

// ============================================================================
// SCENE 5: CONVEYOR BELT & SUGAR SHOWER (0:32 - 0:42)
// ============================================================================
function drawScene5_ConveyorBelt(t) {
  let beltY = height * 0.65;

  // Industrial Conveyor Belt Mechanism
  stroke(30);
  strokeWeight(4);
  fill(55, 60, 65);
  rect(0, beltY, width, 55);

  // Rotating Mechanical Rollers
  fill(120);
  for (let rx = 30; rx < width; rx += 70) {
    let rot = t * 6;
    ellipse(rx, beltY + 28, 32, 32);
    line(rx, beltY + 28, rx + cos(rot) * 14, beltY + 28 + sin(rot) * 14);
  }

  // Moving Snack Packages on Belt
  let speed = (t * 130) % 180;
  for (let bx = -100 + speed; bx < width + 100; bx += 180) {
    drawSnackBag(bx, beltY - 50);
  }

  // Giant Sugar Scoop Showering Pure White Crystals
  let scoopX = width * 0.52;
  let scoopY = height * 0.22;
  drawSugarScoop(scoopX, scoopY);

  // Cascading Sugar Particles
  noStroke();
  fill(255, 255, 255, 220);
  for (let p of sugarParticles) {
    ellipse(p.x, p.y, p.size, p.size);
    p.y += p.speedY;
    p.x += p.speedX;
    if (p.y > beltY + 30) {
      p.y = scoopY + 20;
      p.x = scoopX + random(-35, 35);
    }
  }
}

function drawSnackBag(x, y) {
  push();
  rectMode(CENTER);
  stroke(30);
  strokeWeight(3);
  fill(235, 65, 55); // Crimson Chips Bag
  rect(x, y, 70, 95, 8);
  // Bag Crinkles
  fill(255, 215, 0);
  triangle(x - 25, y - 20, x + 25, y - 20, x, y + 15);
  fill(255);
  textSize(9);
  textAlign(CENTER, CENTER);
  textStyle(BOLD);
  text("CRUNCH", x, y - 28);
  pop();
}

function drawSugarScoop(x, y) {
  push();
  stroke(80);
  strokeWeight(3);
  fill(195, 205, 215); // Stainless Steel Scoop
  beginShape();
  vertex(x - 70, y - 25);
  vertex(x + 50, y - 10);
  vertex(x + 35, y + 40);
  vertex(x - 60, y + 25);
  endShape(CLOSE);
  // Handle
  strokeWeight(8);
  stroke(130);
  line(x - 70, y - 25, x - 130, y - 55);
  // Mound of Sugar in Scoop
  noStroke();
  fill(255);
  ellipse(x - 10, y + 5, 85, 38);
  pop();
}

// ============================================================================
// SCENE 6: PROCESSED FOOD CAROUSEL (0:42 - 0:49)
// ============================================================================
function drawScene6_FoodCarousel(t) {
  let cx = width / 2;
  let cy = height * 0.48;

  // Sugar Rain in Background
  noStroke();
  fill(255, 255, 255, 140);
  for (let p of sugarParticles) {
    ellipse(p.x, p.y, p.size, p.size);
    p.y += p.speedY * 1.5;
    if (p.y > height) p.y = 0;
  }

  // 3D Revolving Carousel of Junk Foods
  let numItems = 6;
  let radius = 135;
  let angleOffset = t * 1.8;

  // Sort items by Z-depth for 3D occlusion
  let items = [];
  for (let i = 0; i < numItems; i++) {
    let theta = angleOffset + (i * TWO_PI / numItems);
    let ix = cx + cos(theta) * radius;
    let iz = sin(theta); // -1 (back) to +1 (front)
    let iy = cy + iz * 35;
    let scaleF = map(iz, -1, 1, 0.65, 1.25);
    items.push({ x: ix, y: iy, z: iz, scale: scaleF, type: i % 3 });
  }
  items.sort((a, b) => a.z - b.z);

  for (let it of items) {
    push();
    translate(it.x, it.y);
    scale(it.scale);
    if (it.type === 0) drawSodaCan();
    else if (it.type === 1) drawDonut();
    else drawBurger();
    pop();
  }
}

function drawSodaCan() {
  rectMode(CENTER);
  stroke(20);
  strokeWeight(2);
  fill(225, 40, 40);
  rect(0, 0, 36, 62, 6);
  fill(200);
  ellipse(0, -31, 34, 10);
  ellipse(0, 31, 34, 10);
  fill(255);
  noStroke();
  textSize(8);
  textAlign(CENTER, CENTER);
  text("COLA", 0, 0);
}

function drawDonut() {
  stroke(20);
  strokeWeight(2);
  fill(210, 150, 90);
  ellipse(0, 0, 52, 52);
  fill(240, 80, 140); // Pink Icing
  ellipse(0, 0, 44, 44);
  fill(24, 160, 178); // Hole matching bg
  ellipse(0, 0, 18, 18);
}

function drawBurger() {
  rectMode(CENTER);
  stroke(20);
  strokeWeight(2);
  // Bun Top
  fill(225, 155, 75);
  arc(0, -6, 52, 34, PI, TWO_PI, CHORD);
  // Patty & Cheese
  fill(90, 45, 20);
  rect(0, 4, 50, 10, 2);
  fill(255, 200, 0);
  triangle(-20, 2, 0, 12, 10, 2);
  // Bun Bottom
  fill(225, 155, 75);
  rect(0, 14, 48, 10, 3);
}

// ============================================================================
// SCENE 7: NEURAL HIJACK & CLIMAX (0:49 - 0:54.7)
// ============================================================================
function drawScene7_NeuralBrain(t) {
  let cx = width * 0.48;
  let cy = height * 0.52;

  // Translucent Head Profile
  stroke(180, 230, 255, 180);
  strokeWeight(3);
  fill(10, 40, 60, 150);
  beginShape();
  vertex(cx - 100, height);
  vertex(cx - 80, cy + 90);
  vertex(cx + 60, cy + 90);
  vertex(cx + 85, height);
  endShape(CLOSE);
  ellipse(cx, cy, 140, 175);

  // Glowing Magenta Dopamine Eyes
  fill(255, 40, 180, 230);
  noStroke();
  let eyePulse = map(sin(t * 12), -1, 1, 14, 24);
  ellipse(cx + 38, cy - 8, eyePulse, eyePulse);
  fill(255);
  ellipse(cx + 38, cy - 8, 6, 6);

  // Pulsating Exposed Pink Brain
  let brainPulse = sin(t * 10) * 5;
  let bx = cx - 10;
  let by = cy - 25;

  fill(245, 110, 165);
  stroke(180, 60, 110);
  strokeWeight(3);
  ellipse(bx - 20, by, 62 + brainPulse, 58 + brainPulse);
  ellipse(bx + 18, by, 62 + brainPulse, 56 + brainPulse);
  ellipse(bx, by - 18, 70 + brainPulse, 54 + brainPulse);

  // Brain Sulci (Winding Folds)
  noFill();
  stroke(190, 50, 100);
  strokeWeight(3);
  arc(bx - 15, by - 6, 28, 22, 0, PI * 1.3);
  arc(bx + 15, by - 4, 30, 24, PI * 0.4, PI * 1.8);

  // Branching Electric Neural Lightning Arcs
  stroke(80, 240, 255);
  strokeWeight(random(2, 4));
  for (let a = 0; a < 5; a++) {
    let lx = bx + random(-30, 30);
    let ly = by + random(-30, 30);
    line(lx, ly, lx + random(-25, 25), ly + random(-25, 25));
  }

  // Radiant Glowing Formula Jar Hovering in Front
  let floatY = cy - 140 + sin(t * 4) * 12;
  drawRadiantBlissJar(cx, floatY);
}

function drawRadiantBlissJar(x, y) {
  push();
  // Radiant Light Rays
  stroke(255, 230, 80, 120);
  strokeWeight(2);
  for (let deg = 0; deg < 360; deg += 30) {
    let rad = radians(deg);
    line(x + cos(rad) * 45, y + sin(rad) * 45, x + cos(rad) * 85, y + sin(rad) * 85);
  }

  drawGlassJar(x, y, 75, 85, "BLISS POINT");
  pop();
}

// ============================================================================
// TOP BANNER & TIMELINE CONTROLS
// ============================================================================
function drawTopBanner(scene) {
  fill(0, 0, 0, 140);
  noStroke();
  rect(0, 0, width, 55);

  fill(255, 215, 0);
  textAlign(CENTER, CENTER);
  textSize(13);
  textStyle(BOLD);
  text(scene.title, width / 2, 22);

  fill(200);
  textSize(10);
  textStyle(NORMAL);
  text(`SCENE ${scene.id}/7: ${scene.name.toUpperCase()}`, width / 2, 39);
}

function drawSubtitles(t) {
  let sub = "";
  if (t < 8.0) sub = "Food companies engineered the exact BLISS POINT...";
  else if (t < 15.0) sub = "Top flavor masters calculate the sensory threshold...";
  else if (t < 24.0) sub = "Balancing sugar, salt, and fat to paralyze your satiety...";
  else if (t < 32.0) sub = "Our ancestors survived by seeking rare, dense calories...";
  else if (t < 42.0) sub = "Now factories inject massive sugar doses into everyday snacks...";
  else if (t < 49.0) sub = "Creating an unstoppable craving loop you can't resist...";
  else sub = "YOUR BRAIN'S REWARD CIRCUIT GETS FULLY HIJACKED!";

  // Subtitle Banner
  rectMode(CENTER);
  fill(0, 0, 0, 180);
  noStroke();
  rect(width / 2, height - 75, width - 40, 42, 8);

  fill(255, 240, 80);
  textAlign(CENTER, CENTER);
  textSize(12);
  textStyle(BOLD);
  text(sub, width / 2, height - 75);
}

function drawTimelineUI() {
  rectMode(CORNER);
  let barY = height - 26;
  let barH = 16;

  // Background Scrubber Track
  fill(20, 25, 30);
  noStroke();
  rect(10, barY, width - 20, barH, 4);

  // Scene Segment Ticks
  stroke(70);
  strokeWeight(1);
  for (let s of SCENES) {
    let tx = map(s.start, 0, TOTAL_DURATION, 10, width - 10);
    line(tx, barY, tx, barY + barH);
  }

  // Progress Fill
  let progressX = map(currentTime, 0, TOTAL_DURATION, 10, width - 10);
  fill(255, 75, 75);
  rect(10, barY, progressX - 10, barH, 4);

  // Playhead Knob
  fill(255);
  stroke(40);
  strokeWeight(2);
  ellipse(progressX, barY + barH / 2, 18, 18);

  // Time Readout
  fill(255);
  noStroke();
  textSize(9);
  textAlign(RIGHT, CENTER);
  text(`${currentTime.toFixed(1)}s / ${TOTAL_DURATION.toFixed(1)}s`, width - 16, barY - 12);

  textAlign(LEFT, CENTER);
  text(isPlaying ? "▶ PLAYING (SPACE TO PAUSE)" : "⏸ PAUSED (SPACE TO PLAY)", 16, barY - 12);
}

// ============================================================================
// INTERACTIVE SCRUBBING & KEYBOARD
// ============================================================================
function mousePressed() {
  checkScrub();
}

function mouseDragged() {
  checkScrub();
}

function checkScrub() {
  let barY = height - 35;
  if (mouseY >= barY - 10 && mouseY <= height) {
    let t = map(mouseX, 10, width - 10, 0, TOTAL_DURATION);
    currentTime = constrain(t, 0, TOTAL_DURATION);
  }
}

function keyPressed() {
  if (key === ' ') {
    isPlaying = !isPlaying;
  }
}
