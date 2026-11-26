import cv2
import numpy as np

def main():
    # Load clean_ref_no_text (242x433)
    img = cv2.imread('d:/Desktop/2D illustration maker/projects/Family_Vector_Illustration/clean_ref_no_text.png')
    h, w, _ = img.shape
    print(f'Processing canvas image: {w}x{h}')

    # Denoise with bilateral filter to eliminate compression artifacts
    denoised = cv2.bilateralFilter(img, 5, 30, 30)

    # 42 colors via k-means
    pixels = denoised.reshape(-1, 3).astype(np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 40, 0.05)
    _, labels, centers = cv2.kmeans(pixels, 42, None, criteria, 15, cv2.KMEANS_PP_CENTERS)
    centers = np.uint8(centers)
    labels = labels.flatten()

    # Sort clusters by area descending
    cluster_areas = []
    for i in range(len(centers)):
        mask = (labels == i).reshape((h, w)).astype(np.uint8) * 255
        area = np.sum(mask > 0)
        cluster_areas.append((area, i, centers[i]))

    cluster_areas.sort(key=lambda x: x[0], reverse=True)

    # Build SVG matching exact uploaded canvas dimensions
    svg_header = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" shape-rendering="geometricPrecision">
  <defs>
    <!-- Background Radial Glow in canvas coordinates -->
    <radialGradient id="bgGlowCanvas" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#1e424c" />
      <stop offset="50%" stop-color="#122a33" />
      <stop offset="100%" stop-color="#071319" />
    </radialGradient>
  </defs>
  <!-- Background Rect -->
  <rect width="{w}" height="{h}" fill="url(#bgGlowCanvas)" />
'''

    svg_body = []
    for area, idx, col in cluster_areas:
        b, g, r = col
        hex_col = f'#{r:02x}{g:02x}{b:02x}'
        
        mask = (labels == idx).reshape((h, w)).astype(np.uint8) * 255
        
        # Close tiny 1px holes
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
        mask_clean = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
        contours, hierarchy = cv2.findContours(mask_clean, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_TC89_L1)
        if not contours or hierarchy is None:
            continue
            
        path_d = []
        for c_idx, cnt in enumerate(contours):
            if cv2.contourArea(cnt) < 2:
                continue
            epsilon = 0.35
            approx = cv2.approxPolyDP(cnt, epsilon, True)
            if len(approx) < 3:
                continue
            
            pts = approx.reshape(-1, 2)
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
    
    with open('d:/Desktop/2D illustration maker/projects/Family_Vector_Illustration/family_exact_canvas_vector.svg', 'w') as f:
        f.write(full_svg)

    print('family_exact_canvas_vector.svg generated. Paths count:', len(svg_body))

if __name__ == '__main__':
    main()
