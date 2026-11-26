import cv2
import numpy as np
import os
import subprocess

BASE_DIR = r"d:\Desktop\2D illustration maker\projects\Family_Vector_Illustration"
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def extract_clean_polygon(mask, epsilon=1.0):
    # Morphological close to ensure solid shape without pinholes
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    closed = cv2.morphologyEx(mask.astype(np.uint8)*255, cv2.MORPH_CLOSE, kernel)
    contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_TC89_L1)
    if not contours:
        return ""
    # Get largest contour
    c = max(contours, key=cv2.contourArea)
    approx = cv2.approxPolyDP(c, epsilon, True)
    if len(approx) < 3:
        return ""
    pts = approx.reshape(-1, 2)
    d = f"M {pts[0][0]},{pts[0][1]}"
    for p in pts[1:]:
        d += f" L {p[0]},{p[1]}"
    d += " Z"
    return d

def main():
    img = cv2.imread(os.path.join(BASE_DIR, "clean_ref_upright.png"))
    h, w, _ = img.shape
    print(f"Loaded upright image: {w}x{h}")

    # Build semantic layers dictionary
    layers = []

    # 1. Background
    # We define a rich radial gradient directly in SVG

    # 2. Father Suit Jacket
    mask_f_suit = np.zeros((h, w), dtype=bool)
    # Father suit is dark teal in region x: 130..230, y: 80..242
    roi_f_suit = (img[:,:,2] > 10) & (img[:,:,2] < 35) & (img[:,:,1] > 35) & (img[:,:,1] < 75) & (img[:,:,0] > 40) & (img[:,:,0] < 80)
    mask_f_suit[80:242, 130:235] = roi_f_suit[80:242, 130:235]
    d_f_suit = extract_clean_polygon(mask_f_suit, 1.2)
    if d_f_suit:
        layers.append({"id": "father-suit", "fill": "#143743", "d": d_f_suit})

    # 3. Father Shirt Collar & Neck
    # White collar
    mask_f_collar = np.zeros((h, w), dtype=bool)
    roi_f_collar = (img[:,:,2] > 200) & (img[:,:,1] > 175) & (img[:,:,0] > 160)
    mask_f_collar[85:125, 160:205] = roi_f_collar[85:125, 160:205]
    d_f_collar = extract_clean_polygon(mask_f_collar, 0.8)
    if d_f_collar:
        layers.append({"id": "father-collar", "fill": "#e8dfd8", "d": d_f_collar})

    # Father Tie
    mask_f_tie = np.zeros((h, w), dtype=bool)
    roi_f_tie = (img[:,:,2] < 35) & (img[:,:,1] < 50) & (img[:,:,0] < 60)
    mask_f_tie[95:130, 175:188] = roi_f_tie[95:130, 175:188]
    d_f_tie = extract_clean_polygon(mask_f_tie, 0.8)
    if d_f_tie:
        layers.append({"id": "father-tie", "fill": "#0e1e26", "d": d_f_tie})

    # Father Neck Shadow (triangular dark shadow under jaw)
    mask_f_neck_sh = np.zeros((h, w), dtype=bool)
    roi_f_neck_sh = (img[:,:,2] < 40) & (img[:,:,1] < 40) & (img[:,:,0] < 40)
    mask_f_neck_sh[60:90, 160:185] = roi_f_neck_sh[60:90, 160:185]
    d_f_neck_sh = extract_clean_polygon(mask_f_neck_sh, 1.0)
    if d_f_neck_sh:
        layers.append({"id": "father-neck-shadow", "fill": "#0a1318", "d": d_f_neck_sh})

    # Father Face Skin & Jaw
    mask_f_face = np.zeros((h, w), dtype=bool)
    roi_f_face = (img[:,:,2] > 180) & (img[:,:,1] > 110) & (img[:,:,0] > 90) & (img[:,:,0] < 160)
    mask_f_face[25:80, 160:215] = roi_f_face[25:80, 160:215]
    d_f_face = extract_clean_polygon(mask_f_face, 1.0)
    if d_f_face:
        layers.append({"id": "father-face", "fill": "#e69b88", "d": d_f_face})

    # Father Hair
    mask_f_hair = np.zeros((h, w), dtype=bool)
    roi_f_hair = (img[:,:,2] > 60) & (img[:,:,2] < 140) & (img[:,:,1] > 30) & (img[:,:,1] < 80) & (img[:,:,0] < 70)
    mask_f_hair[15:55, 175:228] = roi_f_hair[15:55, 175:228]
    d_f_hair = extract_clean_polygon(mask_f_hair, 1.0)
    if d_f_hair:
        layers.append({"id": "father-hair", "fill": "#64332b", "d": d_f_hair})

    # 4. Mother Dress
    mask_m_dress = np.zeros((h, w), dtype=bool)
    roi_m_dress = (img[:,:,2] > 15) & (img[:,:,2] < 40) & (img[:,:,1] > 40) & (img[:,:,1] < 85) & (img[:,:,0] > 45) & (img[:,:,0] < 90)
    mask_m_dress[100:242, 230:350] = roi_m_dress[100:242, 230:350]
    d_m_dress = extract_clean_polygon(mask_m_dress, 1.2)
    if d_m_dress:
        layers.append({"id": "mother-dress", "fill": "#183742", "d": d_m_dress})

    # Mother Collar
    mask_m_collar = np.zeros((h, w), dtype=bool)
    roi_m_collar = (img[:,:,2] > 200) & (img[:,:,1] > 180) & (img[:,:,0] > 150)
    mask_m_collar[100:125, 260:285] = roi_m_collar[100:125, 260:285]
    d_m_collar = extract_clean_polygon(mask_m_collar, 0.8)
    if d_m_collar:
        layers.append({"id": "mother-collar", "fill": "#ebe2db", "d": d_m_collar})

    # Mother Face Skin
    mask_m_face = np.zeros((h, w), dtype=bool)
    roi_m_face = (img[:,:,2] > 180) & (img[:,:,1] > 115) & (img[:,:,0] > 90) & (img[:,:,0] < 160)
    mask_m_face[50:110, 260:325] = roi_m_face[50:110, 260:325]
    d_m_face = extract_clean_polygon(mask_m_face, 1.0)
    if d_m_face:
        layers.append({"id": "mother-face", "fill": "#e89e8b", "d": d_m_face})

    # Mother Hair Bob
    mask_m_hair = np.zeros((h, w), dtype=bool)
    roi_m_hair = (img[:,:,2] > 70) & (img[:,:,2] < 150) & (img[:,:,1] > 35) & (img[:,:,1] < 90) & (img[:,:,0] < 80)
    mask_m_hair[45:115, 255:345] = roi_m_hair[45:115, 255:345]
    d_m_hair = extract_clean_polygon(mask_m_hair, 1.0)
    if d_m_hair:
        layers.append({"id": "mother-hair", "fill": "#783c31", "d": d_m_hair})

    # Mother Neck Shadow
    mask_m_neck_sh = np.zeros((h, w), dtype=bool)
    roi_m_neck_sh = (img[:,:,2] < 45) & (img[:,:,1] < 45) & (img[:,:,0] < 45)
    mask_m_neck_sh[90:120, 275:300] = roi_m_neck_sh[90:120, 275:300]
    d_m_neck_sh = extract_clean_polygon(mask_m_neck_sh, 1.0)
    if d_m_neck_sh:
        layers.append({"id": "mother-neck-shadow", "fill": "#0a1318", "d": d_m_neck_sh})

    # Mother Arm & Clasp Hands
    mask_hands = np.zeros((h, w), dtype=bool)
    roi_hands = (img[:,:,2] > 170) & (img[:,:,1] > 100) & (img[:,:,0] > 80) & (img[:,:,0] < 150)
    mask_hands[110:190, 200:265] = roi_hands[110:190, 200:265]
    d_hands = extract_clean_polygon(mask_hands, 1.0)
    if d_hands:
        layers.append({"id": "clasping-hands", "fill": "#e39785", "d": d_hands})

    # 5. Handbag Body & Strap
    mask_bag = np.zeros((h, w), dtype=bool)
    roi_bag = (img[:,:,2] > 60) & (img[:,:,2] < 120) & (img[:,:,1] < 40) & (img[:,:,0] < 40)
    mask_bag[130:210, 315:395] = roi_bag[130:210, 315:395]
    d_bag = extract_clean_polygon(mask_bag, 1.0)
    if d_bag:
        layers.append({"id": "handbag-body", "fill": "#581b16", "d": d_bag})

    # 6. Baby Swaddle (Orange Blanket)
    mask_swaddle = np.zeros((h, w), dtype=bool)
    roi_swaddle = (img[:,:,2] > 190) & (img[:,:,1] > 80) & (img[:,:,1] < 170) & (img[:,:,0] < 90)
    mask_swaddle[115:180, 140:230] = roi_swaddle[115:180, 140:230]
    d_swaddle = extract_clean_polygon(mask_swaddle, 1.0)
    if d_swaddle:
        layers.append({"id": "baby-swaddle", "fill": "#fa7738", "d": d_swaddle})

    # Baby Face Skin
    mask_b_face = np.zeros((h, w), dtype=bool)
    roi_b_face = (img[:,:,2] > 210) & (img[:,:,1] > 130) & (img[:,:,0] > 110) & (img[:,:,0] < 180)
    mask_b_face[130:170, 175:215] = roi_b_face[130:170, 175:215]
    d_b_face = extract_clean_polygon(mask_b_face, 0.8)
    if d_b_face:
        layers.append({"id": "baby-face", "fill": "#f4ad9b", "d": d_b_face})

    # 7. Foreground Silhouette (Phone & Hand)
    mask_sil = np.zeros((h, w), dtype=bool)
    roi_sil = (img[:,:,2] < 25) & (img[:,:,1] < 25) & (img[:,:,0] < 25)
    mask_sil[0:165, 0:150] = roi_sil[0:165, 0:150]
    d_sil = extract_clean_polygon(mask_sil, 1.2)
    if d_sil:
        layers.append({"id": "silhouette-foreground", "fill": "#080c10", "d": d_sil})

    # Build Master SVG with explicit fine details
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" shape-rendering="geometricPrecision">
  <defs>
    <!-- Cinematic Background Gradient -->
    <radialGradient id="bgVignette" cx="50%" cy="50%" r="75%">
      <stop offset="0%" stop-color="#1c414c" />
      <stop offset="55%" stop-color="#102731" />
      <stop offset="100%" stop-color="#061217" />
    </radialGradient>
    
    <!-- Spectacle Lens Glow -->
    <linearGradient id="lensGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.9" />
      <stop offset="100%" stop-color="#f2cfc5" stop-opacity="0.7" />
    </linearGradient>
  </defs>

  <!-- L0: Atmospheric Night Sky -->
  <rect width="{w}" height="{h}" fill="url(#bgVignette)" />

  <!-- L1: Semantic Character & Prop Layers -->
'''
    for lay in layers:
        svg += f'  <path id="{lay["id"]}" fill="{lay["fill"]}" d="{lay["d"]}" />\n'

    # Add Fine Vector Detailing Nodes
    svg += f'''
  <!-- L2: Fine Geometric Facial Details & Accessories -->
  <!-- Father Glasses -->
  <g id="father-spectacles">
    <!-- Left Lens -->
    <circle cx="173" cy="40" r="7.5" fill="url(#lensGrad)" stroke="#111111" stroke-width="1.2" />
    <!-- Right Lens -->
    <circle cx="189" cy="40" r="7.5" fill="url(#lensGrad)" stroke="#111111" stroke-width="1.2" />
    <!-- Bridge -->
    <line x1="180.5" y1="40" x2="181.5" y2="40" stroke="#111111" stroke-width="1.2" />
    <!-- Pupils -->
    <circle cx="173" cy="40" r="1.5" fill="#111111" />
    <circle cx="189" cy="40" r="1.5" fill="#111111" />
    <!-- Moustache / Closed Lip -->
    <line x1="178" y1="55" x2="185" y2="55" stroke="#111111" stroke-width="1.5" stroke-linecap="round" />
  </g>

  <!-- Mother Facial Features & Accessories -->
  <g id="mother-facial-details">
    <!-- Pearl Earring -->
    <circle cx="272" cy="118" r="2.2" fill="#ffffff" stroke="#ddd" stroke-width="0.3" />
    <!-- Smiling Closed Eyes (Arcs) -->
    <path d="M 284,80 Q 288,77 292,80" fill="none" stroke="#22110e" stroke-width="1.2" stroke-linecap="round" />
    <path d="M 298,80 Q 302,77 306,80" fill="none" stroke="#22110e" stroke-width="1.2" stroke-linecap="round" />
    <!-- Nose Line -->
    <polyline points="296,82 298,87 295,89" fill="none" stroke="#8c4e40" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" />
    <!-- Warm Smile -->
    <path d="M 292,95 Q 297,99 303,95" fill="none" stroke="#441a14" stroke-width="1.2" stroke-linecap="round" />
    <!-- Necklace Pendant -->
    <circle cx="273" cy="122" r="2.5" fill="#d9b172" stroke="#a47d3d" stroke-width="0.5" />
  </g>

  <!-- Baby Sleeping Features & Highlight -->
  <g id="baby-facial-details">
    <!-- Sleeping Closed Eye -->
    <path d="M 191,146 Q 194,149 197,146" fill="none" stroke="#33140e" stroke-width="1" stroke-linecap="round" />
    <!-- Cute Cheek Specular Highlight Dot -->
    <circle cx="192" cy="148" r="2.5" fill="#ffffff" />
  </g>

  <!-- Handbag Golden Lock -->
  <rect x="353" y="174" width="4.5" height="6.5" rx="1" fill="#d9b172" stroke="#a47d3d" stroke-width="0.5" />
</svg>
'''
    out_svg_path = os.path.join(BASE_DIR, "master_semantic_upright.svg")
    with open(out_svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print("master_semantic_upright.svg written successfully!")

    # Render to PNG
    html_content = f'''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ margin: 0; padding: 0; }}
  body {{ width: {w}px; height: {h}px; overflow: hidden; background: #061217; }}
  svg {{ display: block; width: 100%; height: 100%; }}
</style>
</head>
<body>
{svg}
</body>
</html>'''
    html_path = os.path.join(BASE_DIR, "render_semantic.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    png_path = os.path.join(BASE_DIR, "master_semantic_upright.png")
    cmd = [
        CHROME_PATH,
        "--headless=new",
        f"--screenshot={png_path}",
        f"--window-size={w},{h}",
        "--hide-scrollbars",
        f"file:///{html_path.replace(os.sep, '/')}"
    ]
    subprocess.run(cmd, check=True)
    print(f"Rendered {png_path}")

if __name__ == "__main__":
    main()
