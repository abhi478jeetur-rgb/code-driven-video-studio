// Pure p5.js 2D Illustration Engine - Master Calibrated Scene
// Pixel-accurate mathematical vector recreation matching original animation cel.

let canvasW = 433;
let canvasH = 242;

function setup() {
  createCanvas(canvasW, canvasH);
  pixelDensity(2);
  noLoop();
}

function draw() {
  background(7, 19, 25);

  // 1. Cinematic Atmospheric Background
  drawBackground();

  // 2. Father Base Body & Suit
  drawFatherSuit();

  // 3. Father Head, Face & Features
  drawFatherHead();

  // 4. Mother Base Body & Dress
  drawMotherDress();

  // 5. Mother Head, Face & Features
  drawMotherHead();

  // 6. Interlocking Hands (Clasp)
  drawClaspingHands();

  // 7. Mother's Handbag
  drawHandbag();

  // 8. Baby & Swaddle
  drawBaby();

  // 9. Foreground Smartphone & Hand Silhouette
  drawForegroundSilhouette();
}

// ==========================================
// 1. BACKGROUND ATMOSPHERE
// ==========================================
function drawBackground() {
  let ctx = drawingContext;
  let bgGrad = ctx.createRadialGradient(220, 130, 20, 220, 130, 260);
  bgGrad.addColorStop(0, '#1c424c');
  bgGrad.addColorStop(0.5, '#102731');
  bgGrad.addColorStop(1, '#061217');

  ctx.fillStyle = bgGrad;
  ctx.fillRect(0, 0, width, height);

  // Subtle atmospheric stardust
  randomSeed(42);
  noStroke();
  fill(80, 120, 135, 90);
  for (let i = 0; i < 40; i++) {
    let rx = random(width);
    let ry = random(height);
    let rsize = random(0.8, 1.8);
    ellipse(rx, ry, rsize, rsize);
  }
}

// ==========================================
// 2. FATHER SUIT & BODY
// ==========================================
function drawFatherSuit() {
  // Suit jacket
  fill('#143743');
  noStroke();
  beginShape();
  vertex(125, 120);
  bezierVertex(135, 95, 155, 90, 166, 88);
  vertex(196, 88);
  bezierVertex(208, 90, 220, 98, 235, 118);
  vertex(235, 242);
  vertex(120, 242);
  endShape(CLOSE);

  // Lapel Crease / Shadow
  fill('#0e2730');
  beginShape();
  vertex(166, 88);
  vertex(174, 125);
  vertex(162, 160);
  vertex(155, 120);
  endShape(CLOSE);

  // Shirt Collar Wings (Crisp White/Ivory)
  fill('#ece5de');
  // Left collar wing
  beginShape();
  vertex(166, 88);
  vertex(177, 118);
  vertex(177, 95);
  endShape(CLOSE);

  // Right collar wing
  beginShape();
  vertex(196, 88);
  vertex(185, 118);
  vertex(185, 95);
  endShape(CLOSE);

  // Neck tie
  fill('#0e1d24');
  beginShape();
  vertex(177, 95);
  vertex(185, 95);
  vertex(186, 104);
  vertex(184, 126);
  vertex(181, 130);
  vertex(178, 126);
  vertex(176, 104);
  endShape(CLOSE);
}

// ==========================================
// 3. FATHER HEAD & FACIAL FEATURES
// ==========================================
function drawFatherHead() {
  // Neck skin
  fill('#e9a794');
  noStroke();
  beginShape();
  vertex(166, 68);
  vertex(184, 68);
  vertex(186, 92);
  vertex(166, 92);
  endShape(CLOSE);

  // Neck sharp diagonal shadow
  fill('#0a1318');
  beginShape();
  vertex(166, 68);
  vertex(178, 70);
  vertex(172, 92);
  vertex(166, 92);
  endShape(CLOSE);

  // Left ear
  fill('#e9a794');
  ellipse(158, 44, 7, 12);

  // Face Skin & Jawline
  fill('#e9a794');
  beginShape();
  vertex(162, 30);
  vertex(160, 52);
  vertex(171, 75); // Chin corner left
  vertex(179, 75); // Chin corner right
  vertex(192, 60);
  vertex(195, 30);
  bezierVertex(190, 22, 168, 22, 162, 30);
  endShape(CLOSE);

  // Father Hair (Solid rich chestnut brown with modern styled part)
  fill('#5c2d24');
  beginShape();
  vertex(160, 32);
  bezierVertex(165, 18, 178, 15, 192, 17);
  bezierVertex(202, 22, 206, 32, 204, 48);
  vertex(199, 48);
  vertex(197, 34);
  bezierVertex(192, 26, 180, 25, 174, 30);
  vertex(160, 32);
  endShape(CLOSE);

  // Spectacles / Glasses
  let ctx = drawingContext;
  let lensGrad = ctx.createLinearGradient(165, 32, 195, 48);
  lensGrad.addColorStop(0, 'rgba(255, 255, 255, 0.95)');
  lensGrad.addColorStop(1, 'rgba(235, 205, 195, 0.75)');

  // Left Lens
  ctx.fillStyle = lensGrad;
  stroke('#111111');
  strokeWeight(1.3);
  ellipse(173, 40, 15, 15);

  // Right Lens
  ellipse(189, 40, 15, 15);

  // Glasses Bridge
  line(180.5, 40, 181.5, 40);

  // Pupils
  fill('#111111');
  noStroke();
  ellipse(173, 40, 3, 3);
  ellipse(189, 40, 3, 3);

  // Nose shadow / bridge
  stroke('#9e5445');
  strokeWeight(1.1);
  line(181, 44, 181, 49);

  // Moustache / Straight Resolute Lip
  stroke('#111111');
  strokeWeight(1.6);
  line(177, 55, 185, 55);
}

// ==========================================
// 4. MOTHER DRESS & BODY
// ==========================================
function drawMotherDress() {
  fill('#183742');
  noStroke();
  beginShape();
  vertex(232, 120);
  bezierVertex(245, 105, 260, 102, 275, 105);
  bezierVertex(290, 102, 310, 105, 330, 125);
  vertex(345, 242);
  vertex(230, 242);
  endShape(CLOSE);

  // Dress folds / shade
  fill('#112932');
  beginShape();
  vertex(268, 125);
  vertex(260, 242);
  vertex(245, 242);
  vertex(255, 130);
  endShape(CLOSE);
}

// ==========================================
// 5. MOTHER HEAD, FACE & FEATURES
// ==========================================
function drawMotherHead() {
  // Neck Skin
  fill('#e9a794');
  noStroke();
  beginShape();
  vertex(274, 88);
  vertex(292, 88);
  vertex(288, 118);
  vertex(270, 118);
  endShape(CLOSE);

  // Neck dark diagonal shadow
  fill('#091116');
  beginShape();
  vertex(282, 88);
  vertex(292, 88);
  vertex(288, 118);
  vertex(278, 118);
  endShape(CLOSE);

  // Peter Pan Rounded White Collar
  fill('#ece5de');
  beginShape();
  vertex(264, 112);
  bezierVertex(262, 120, 274, 124, 278, 116);
  bezierVertex(282, 124, 294, 120, 292, 112);
  vertex(278, 112);
  endShape(CLOSE);

  // Necklace Chain & Pendant
  stroke('#caa265');
  strokeWeight(0.8);
  noFill();
  bezier(272, 116, 275, 124, 281, 124, 284, 116);
  fill('#d9b172');
  stroke('#96733c');
  strokeWeight(0.5);
  ellipse(278, 123, 4.5, 4.5);

  // Mother Face Oval
  fill('#e9a794');
  noStroke();
  beginShape();
  vertex(268, 65);
  bezierVertex(275, 52, 295, 50, 303, 62);
  bezierVertex(308, 75, 302, 95, 288, 104); // Chin tip
  bezierVertex(278, 98, 270, 85, 268, 65);
  endShape(CLOSE);

  // Mother Bob Haircut (Smooth chestnut brown framing the face)
  fill('#783c31');
  beginShape();
  vertex(266, 62);
  bezierVertex(275, 46, 300, 45, 314, 56);
  bezierVertex(324, 68, 326, 88, 324, 112); // Right outer tip
  vertex(314, 115); // Outward flare tip
  bezierVertex(316, 95, 310, 75, 303, 66);
  bezierVertex(292, 60, 278, 62, 270, 72);
  vertex(264, 106); // Left inner tip
  bezierVertex(260, 92, 262, 75, 266, 62);
  endShape(CLOSE);

  // Pearl Earring
  fill('#ffffff');
  stroke('#dddddd');
  strokeWeight(0.4);
  ellipse(266, 92, 4, 4);

  // Closed Smiling Eyes (Happy Arcs)
  noFill();
  stroke('#2b120c');
  strokeWeight(1.4);
  strokeCap(ROUND);
  bezier(276, 77, 279, 74, 283, 74, 286, 77);
  bezier(292, 77, 295, 74, 299, 74, 302, 77);

  // Stylized Nose
  stroke('#9e5445');
  strokeWeight(1.1);
  noFill();
  beginShape();
  vertex(290, 78);
  vertex(292, 85);
  vertex(289, 87);
  endShape();

  // Warm closed smile
  stroke('#3d140e');
  strokeWeight(1.3);
  noFill();
  bezier(284, 92, 288, 96, 294, 96, 298, 92);
}

// ==========================================
// 6. CLASPING HANDS
// ==========================================
function drawClaspingHands() {
  fill('#e9a794');
  noStroke();

  beginShape();
  vertex(255, 140);
  vertex(235, 150);
  vertex(228, 162);
  vertex(245, 162);
  vertex(265, 152);
  endShape(CLOSE);

  fill('#d89582');
  ellipse(232, 156, 12, 10);
  fill('#e9a794');
  ellipse(230, 154, 10, 8);
}

// ==========================================
// 7. MOTHER HANDBAG
// ==========================================
function drawHandbag() {
  // Bag body (Rich Mahogany Leather)
  fill('#5a1a14');
  noStroke();
  beginShape();
  vertex(298, 202);
  bezierVertex(296, 225, 300, 235, 310, 238);
  vertex(344, 238);
  bezierVertex(350, 235, 350, 222, 348, 202);
  endShape(CLOSE);

  // Bag front flap
  fill('#6e221b');
  beginShape();
  vertex(297, 202);
  vertex(349, 202);
  vertex(346, 218);
  vertex(324, 224);
  vertex(300, 218);
  endShape(CLOSE);

  // Golden Buckle / Clasp at (323, 220)
  fill('#d4af6a');
  stroke('#8c6828');
  strokeWeight(0.5);
  rect(320, 218, 6, 8, 1.5);
  fill('#42130e');
  noStroke();
  rect(322, 221, 2, 3);

  // Leather Strap looping over forearm
  stroke('#4a1510');
  strokeWeight(2.5);
  noFill();
  bezier(305, 202, 290, 175, 305, 165, 320, 185);
  bezier(320, 185, 335, 170, 345, 180, 342, 202);
}

// ==========================================
// 8. BABY & SWADDLE (Full Organic Wrap)
// ==========================================
function drawBaby() {
  // Swaddle Wrap: x from 145 to 228, y from 124 to 175
  fill('#fa7738');
  noStroke();
  beginShape();
  vertex(145, 150);
  bezierVertex(143, 130, 165, 122, 188, 124);
  bezierVertex(210, 126, 228, 135, 228, 155);
  bezierVertex(228, 172, 205, 176, 178, 175);
  bezierVertex(155, 174, 146, 164, 145, 150);
  endShape(CLOSE);

  // Swaddle wrap fold/crease
  stroke('#d6581c');
  strokeWeight(1.4);
  noFill();
  bezier(150, 145, 165, 160, 185, 168, 215, 160);

  // Baby Face nestled inside swaddle hood: x in [184, 221], y in [126, 163]
  fill('#f8b6a3');
  noStroke();
  ellipse(202, 145, 26, 24);

  // Sleeping Closed Eye (Sweet downward curved arc)
  stroke('#421810');
  strokeWeight(1.2);
  strokeCap(ROUND);
  noFill();
  bezier(200, 144, 204, 147, 208, 145, 211, 142);

  // Tiny button nose bump
  fill('#ea9885');
  noStroke();
  ellipse(211, 146, 2, 2);

  // Sweet sleeping mouth curve
  stroke('#421810');
  strokeWeight(1.0);
  noFill();
  bezier(205, 152, 207, 154, 210, 153, 211, 151);

  // Classic Anime Specular Cheek Highlight Dot at (193, 148)
  fill('#ffffff');
  noStroke();
  ellipse(193, 148, 5, 5);

  // Father's hands cradling baby
  fill('#e9a794');
  noStroke();
  beginShape();
  vertex(156, 165);
  vertex(174, 164);
  bezierVertex(178, 167, 176, 172, 170, 173);
  vertex(154, 172);
  endShape(CLOSE);

  // Finger separation lines
  stroke('#c4806f');
  strokeWeight(1.0);
  line(160, 166, 160, 172);
  line(166, 165, 166, 172);
}

// ==========================================
// 9. FOREGROUND SMARTPHONE SILHOUETTE
// ==========================================
function drawForegroundSilhouette() {
  fill('#06090c');
  noStroke();

  // Smartphone body angled across the view
  beginShape();
  vertex(0, 0);
  vertex(135, 0);
  vertex(92, 78);
  vertex(0, 78);
  endShape(CLOSE);

  // Gripping Hand / Thumb & Fingers
  beginShape();
  vertex(92, 78);
  bezierVertex(96, 82, 102, 92, 98, 102); // Finger knuckle 1
  bezierVertex(94, 110, 88, 118, 85, 130); // Finger knuckle 2
  bezierVertex(82, 142, 78, 155, 68, 168); // Palm / wrist
  vertex(0, 168);
  vertex(0, 78);
  endShape(CLOSE);
}
