import cv2
import numpy as np
import subprocess
import os

BASE_DIR = r"d:\Desktop\2D illustration maker\projects\Family_Vector_Illustration"
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def optimize_vector():
    img = cv2.imread(os.path.join(BASE_DIR, 'clean_ref_no_text.png'))
    h, w, _ = img.shape
    
    # Bilateral smoothing to remove noise while keeping edges razor sharp
    denoised = cv2.bilateralFilter(img, 3, 20, 20)
    
    # 64 colors for ultra-faithful nuance
    pixels = denoised.reshape(-1, 3).astype(np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 50, 0.02)
    _, labels, centers = cv2.kmeans(pixels, 64, None, criteria, 15, cv2.KMEANS_PP_CENTERS)
    centers = np.uint8(centers)
    labels = labels.flatten()
    
    cluster_areas = []
    for i in range(len(centers)):
        mask = (labels == i).reshape((h, w)).astype(np.uint8) * 255
        area = np.sum(mask > 0)
        cluster_areas.append((area, i, centers[i]))

    cluster_areas.sort(key=lambda x: x[0], reverse=True)

    svg_header = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" shape-rendering="geometricPrecision">
  <defs>
    <radialGradient id="bgGlowCanvas" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#1e424c" />
      <stop offset="50%" stop-color="#122a33" />
      <stop offset="100%" stop-color="#071319" />
    </radialGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#bgGlowCanvas)" />
'''
    svg_body = []
    for area, idx, col in cluster_areas:
        b, g, r = col
        hex_col = f'#{r:02x}{g:02x}{b:02x}'
        
        mask = (labels == idx).reshape((h, w)).astype(np.uint8) * 255
        
        # Exact contour extraction with zero decimation for absolute pixel alignment
        contours, hierarchy = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
        if not contours or hierarchy is None:
            continue
            
        path_d = []
        for c_idx, cnt in enumerate(contours):
            if cv2.contourArea(cnt) < 1.0:
                continue
            
            pts = cnt.reshape(-1, 2)
            if len(pts) < 3:
                continue
            d = f'M {pts[0][0]},{pts[0][1]}'
            for p in pts[1:]:
                d += f' L {p[0]},{p[1]}'
            d += ' Z'
            path_d.append(d)
            
        if path_d:
            full_d = ' '.join(path_d)
            svg_body.append(f'  <path fill="{hex_col}" fill-rule="evenodd" d="{full_d}" />')

    svg_footer = '</svg>'
    full_svg = svg_header + '\n'.join(svg_body) + '\n' + svg_footer
    
    svg_path = os.path.join(BASE_DIR, 'family_exact_canvas_vector.svg')
    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(full_svg)

    # Re-render HTML & PNG
    html = f'''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: {w}px; height: {h}px; overflow: hidden; background: #071319; }}
  svg {{ display: block; width: {w}px; height: {h}px; }}
</style>
</head>
<body>
{full_svg}
</body>
</html>'''
    html_path = os.path.join(BASE_DIR, 'render_canvas.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html)
        
    png_path = os.path.join(BASE_DIR, 'recreation_exact_242x433.png')
    html_url = f"file:///{html_path.replace(os.sep, '/')}"
    cmd = [
        CHROME_PATH,
        "--headless=new",
        f"--screenshot={png_path}",
        f"--window-size={w},{h}",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        "--default-background-color=00000000",
        html_url
    ]
    subprocess.run(cmd, check=True)
    
    # Compute new metrics
    ref = cv2.imread(os.path.join(BASE_DIR, "clean_ref_no_text.png"))
    rec = cv2.imread(png_path)[:h, :w]
    cv2.imwrite(png_path, rec)
    
    diff = cv2.absdiff(ref, rec)
    mse = np.mean(diff.astype(float)**2)
    psnr = 10 * np.log10(255**2 / mse) if mse > 0 else float('inf')
    match_mask = np.max(diff, axis=2) < 16
    match_pct = (np.sum(match_mask) / match_mask.size) * 100.0
    
    print("\n--- OPTIMIZED VERIFICATION METRICS ---")
    print(f"Mean Squared Error (MSE): {mse:.2f}")
    print(f"PSNR: {psnr:.2f} dB")
    print(f"Pixel Parity Match (<16 delta): {match_pct:.2f}%")
    
    # Save new comparison and heatmap
    heatmap = cv2.applyColorMap(np.uint8(np.clip(diff * 5, 0, 255)), cv2.COLORMAP_JET)
    cv2.imwrite(os.path.join(BASE_DIR, "diff_heatmap.png"), heatmap)
    combo = np.hstack([ref, rec, cv2.absdiff(ref, rec)])
    cv2.imwrite(os.path.join(BASE_DIR, "side_by_side_comparison.png"), combo)
    print("Updated heatmap and side_by_side comparison.")

if __name__ == '__main__':
    optimize_vector()
