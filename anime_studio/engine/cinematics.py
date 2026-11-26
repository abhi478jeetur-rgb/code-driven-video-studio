"""
Cinematics Engine:
Handles 2.5D camera transformations (Smooth Pan, Zoom, Dutch Angle, Tracking)
with easing curves (ease-in-out, exponential) for high-end anime cinematography.
"""

import cv2
import numpy as np

def ease_in_out(t):
    """Cubic smoothstep easing: 3t^2 - 2t^3"""
    t = np.clip(t, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)

def ease_out_expo(t):
    """Exponential deceleration easing for fast snaps/whips"""
    t = np.clip(t, 0.0, 1.0)
    return 1.0 - (2.0 ** (-10.0 * t))

def apply_camera_transform(img, target_w=1280, target_h=720,
                           zoom_start=1.0, zoom_end=1.1,
                           pan_start=(0.5, 0.5), pan_end=(0.5, 0.5),
                           progress=0.0, easing_fn=ease_in_out):
    """
    Interpolates camera bounding box from start to end parameters:
    - zoom: 1.0 is full image (or tightest crop), >1.0 zooms in.
    - pan: (cx, cy) normalized coordinates [0.0, 1.0] representing camera center on the source image.
    """
    p = easing_fn(progress)
    
    # Current zoom & pan center
    current_zoom = zoom_start + (zoom_end - zoom_start) * p
    current_cx = pan_start[0] + (pan_end[0] - pan_start[0]) * p
    current_cy = pan_start[1] + (pan_end[1] - pan_start[1]) * p
    
    src_h, src_w = img.shape[:2]
    
    # Maintain target aspect ratio
    target_aspect = target_w / target_h
    src_aspect = src_w / src_h
    
    # Base bounding box that fits inside image with target aspect ratio
    if src_aspect > target_aspect:
        # Source is wider than target
        base_h = src_h
        base_w = src_h * target_aspect
    else:
        base_w = src_w
        base_h = src_w / target_aspect
        
    # Apply zoom (higher zoom means smaller window cropped from source)
    crop_w = base_w / current_zoom
    crop_h = base_h / current_zoom
    
    # Calculate crop corners around (current_cx * src_w, current_cy * src_h)
    center_x = current_cx * src_w
    center_y = current_cy * src_h
    
    x1 = center_x - crop_w / 2.0
    y1 = center_y - crop_h / 2.0
    x2 = x1 + crop_w
    y2 = y1 + crop_h
    
    # Clamp to image boundaries
    if x1 < 0:
        x2 -= x1
        x1 = 0
    if y1 < 0:
        y2 -= y1
        y1 = 0
    if x2 > src_w:
        x1 -= (x2 - src_w)
        x2 = src_w
    if y2 > src_h:
        y1 -= (y2 - src_h)
        y2 = src_h
        
    x1, y1 = max(0, int(round(x1))), max(0, int(round(y1)))
    x2, y2 = min(src_w, int(round(x2))), min(src_h, int(round(y2)))
    
    # Safety check
    if x2 <= x1 or y2 <= y1:
        return cv2.resize(img, (target_w, target_h), interpolation=cv2.INTER_LINEAR)
        
    cropped = img[y1:y2, x1:x2]
    return cv2.resize(cropped, (target_w, target_h), interpolation=cv2.INTER_CUBIC)
