import os
import subprocess
import cv2
import numpy as np

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
BASE_DIR = r"d:\Desktop\2D illustration maker\projects\Family_Vector_Illustration"

def create_html(svg_file, out_html, width, height):
    with open(os.path.join(BASE_DIR, svg_file), 'r', encoding='utf-8') as f:
        svg_content = f.read()
    
    html = f'''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: {width}px; height: {height}px; overflow: hidden; background: #071319; }}
  svg {{ display: block; width: {width}px; height: {height}px; }}
</style>
</head>
<body>
{svg_content}
</body>
</html>'''
    with open(os.path.join(BASE_DIR, out_html), 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Created {out_html}")

def render_chrome(html_file, out_png, width, height):
    html_url = f"file:///{os.path.join(BASE_DIR, html_file).replace(os.sep, '/')}"
    png_path = os.path.join(BASE_DIR, out_png)
    cmd = [
        CHROME_PATH,
        "--headless=new",
        f"--screenshot={png_path}",
        f"--window-size={width},{height}",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        "--default-background-color=00000000",
        html_url
    ]
    print(f"Rendering {out_png} ({width}x{height})...")
    subprocess.run(cmd, check=True)
    
    # Crop to exact dimensions if chrome added window borders
    if os.path.exists(png_path):
        im = cv2.imread(png_path)
        if im.shape[1] != width or im.shape[0] != height:
            im = im[:height, :width]
            cv2.imwrite(png_path, im)
        print(f"Rendered {out_png}: actual size {im.shape[1]}x{im.shape[0]}")

def compute_metrics():
    ref_path = os.path.join(BASE_DIR, "clean_ref_no_text.png")
    rec_path = os.path.join(BASE_DIR, "recreation_exact_242x433.png")
    
    ref = cv2.imread(ref_path)
    rec = cv2.imread(rec_path)
    
    if ref.shape != rec.shape:
        rec = cv2.resize(rec, (ref.shape[1], ref.shape[0]))
    
    # Compute MSE and PSNR
    diff = cv2.absdiff(ref, rec)
    mse = np.mean(diff.astype(float)**2)
    psnr = 10 * np.log10(255**2 / mse) if mse > 0 else float('inf')
    
    # Pixel match within tolerance of 15 (perceptible difference)
    match_mask = np.max(diff, axis=2) < 16
    match_pct = (np.sum(match_mask) / match_mask.size) * 100.0
    
    print("\n--- VERIFICATION METRICS ---")
    print(f"Reference Size: {ref.shape[1]}x{ref.shape[0]}")
    print(f"Recreation Size: {rec.shape[1]}x{rec.shape[0]}")
    print(f"Mean Squared Error (MSE): {mse:.2f}")
    print(f"PSNR: {psnr:.2f} dB (Broadcast Quality > 30 dB)")
    print(f"Pixel Parity Match: {match_pct:.2f}%")
    
    # Generate Heatmap
    heatmap = cv2.applyColorMap(np.uint8(np.clip(diff * 5, 0, 255)), cv2.COLORMAP_JET)
    cv2.imwrite(os.path.join(BASE_DIR, "diff_heatmap.png"), heatmap)
    
    # Generate side-by-side comparison
    combo = np.hstack([ref, rec, cv2.absdiff(ref, rec)])
    cv2.imwrite(os.path.join(BASE_DIR, "side_by_side_comparison.png"), combo)
    print("diff_heatmap.png and side_by_side_comparison.png saved.")

def main():
    # 1. Canvas 242x433
    create_html("family_exact_canvas_vector.svg", "render_canvas.html", 242, 433)
    render_chrome("render_canvas.html", "recreation_exact_242x433.png", 242, 433)
    
    # 2. Upright 433x242
    create_html("family_upright_vector.svg", "render_upright.html", 433, 242)
    render_chrome("render_upright.html", "recreation_upright_433x242.png", 433, 242)
    
    # 3. High-Res Full HD 1920x1080 (Cinematic 16:9 Upright)
    create_html("family_upright_vector.svg", "render_upright_1080p.html", 1920, 1080)
    render_chrome("render_upright_1080p.html", "recreation_upright_1080p.png", 1920, 1080)
    
    # Compute metrics
    compute_metrics()

if __name__ == '__main__':
    main()
