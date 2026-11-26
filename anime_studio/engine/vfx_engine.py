"""
Anime VFX Engine:
1. Dynamic Anime Rain with depth layers and motion blur
2. Dynamic Lightning and Atmospheric Mist
3. Violet / Neon Purple Mana Glow and Electrical Arcs (Shadow's Mana)
4. Radial and Linear Action Speed Lines (Sakuga style)
5. Anime Impact Frames (High contrast inverted black & white / violet flash frames)
6. Dynamic Camera Shake & 2.5D Pan/Zoom Engine
"""

import cv2
import numpy as np

class AnimeVFX:
    def __init__(self, width=1280, height=720):
        self.width = width
        self.height = height
        
        # Pre-generate rain drop particles
        np.random.seed(42)
        self.num_drops = 350
        self.drops_x = np.random.uniform(0, width + 400, self.num_drops)
        self.drops_y = np.random.uniform(-height, height, self.num_drops)
        self.drops_len = np.random.uniform(25, 60, self.num_drops)
        self.drops_speed = np.random.uniform(35, 60, self.num_drops)
        self.drops_alpha = np.random.uniform(0.15, 0.45, self.num_drops)
        self.drops_thickness = np.random.choice([1, 2], self.num_drops, p=[0.7, 0.3])

    def render_rain(self, frame, frame_idx, intensity=1.0):
        """Draw slanted torrential anime rain streaks"""
        h, w = frame.shape[:2]
        rain_layer = np.zeros((h, w), dtype=np.uint8)
        
        # Angle of rain: slant to the left (~15 degrees)
        dx = -12
        for i in range(self.num_drops):
            # Advance drops based on speed
            curr_y = (self.drops_y[i] + frame_idx * self.drops_speed[i]) % (h + 100)
            curr_x = (self.drops_x[i] + frame_idx * (self.drops_speed[i] * (dx / 40.0))) % (w + 200) - 100
            
            x1 = int(curr_x)
            y1 = int(curr_y)
            x2 = int(curr_x + dx * (self.drops_len[i] / 40.0))
            y2 = int(curr_y + self.drops_len[i])
            
            cv2.line(rain_layer, (x1, y1), (x2, y2), int(255 * self.drops_alpha[i] * intensity), int(self.drops_thickness[i]))
        
        # Blur rain slightly for cinematic depth
        rain_layer = cv2.GaussianBlur(rain_layer, (3, 3), 0)
        # Additive blend rain onto frame
        rain_bgr = cv2.merge([rain_layer, rain_layer, rain_layer])
        return cv2.add(frame, rain_bgr)

    def apply_lightning_flash(self, frame, flash_strength=0.0):
        """Lightning flash that brightens and cools down the scene"""
        if flash_strength <= 0.001:
            return frame
        # Blue-tinted bright overlay
        flash = np.full_like(frame, (255, 240, 220), dtype=np.uint8)
        return cv2.addWeighted(frame, 1.0, flash, min(0.85, flash_strength), 0)

    def apply_purple_mana_glow(self, frame, pulse=0.0, center=None):
        """Pulsating neon purple mana aura for Shadow"""
        if pulse <= 0.01:
            return frame
        h, w = frame.shape[:2]
        if center is None:
            cx, cy = w // 2, h // 2
        else:
            cx, cy = center
            
        Y, X = np.ogrid[:h, :w]
        dist = np.sqrt((X - cx)**2 + (Y - cy)**2)
        max_r = max(w, h) * 0.7
        mask = np.clip(1.0 - (dist / max_r), 0, 1) ** 2
        
        # Purple color in BGR: B=220, G=30, R=180
        purple_overlay = np.zeros_like(frame, dtype=np.float32)
        purple_overlay[:, :, 0] = 220 * pulse * mask
        purple_overlay[:, :, 1] = 30 * pulse * mask
        purple_overlay[:, :, 2] = 180 * pulse * mask
        
        res = frame.astype(np.float32) + purple_overlay
        return np.clip(res, 0, 255).astype(np.uint8)

    def render_radial_speed_lines(self, frame, center=None, intensity=1.0, num_lines=70):
        """Anime Sakuga radial speed lines for dashes/lunges"""
        h, w = frame.shape[:2]
        if center is None:
            cx, cy = w // 2, h // 2
        else:
            cx, cy = center
            
        line_layer = np.zeros((h, w), dtype=np.uint8)
        max_dist = np.sqrt(w**2 + h**2)
        
        angles = np.linspace(0, 2 * np.pi, num_lines, endpoint=False)
        # Random jitter in angles
        angles += np.random.uniform(-0.02, 0.02, num_lines)
        
        for theta in angles:
            # Lines start at distance r_start from center and extend to edge
            r_start = np.random.uniform(0.25 * w, 0.45 * w)
            r_end = max_dist
            
            x1 = int(cx + r_start * np.cos(theta))
            y1 = int(cy + r_start * np.sin(theta))
            x2 = int(cx + r_end * np.cos(theta))
            y2 = int(cy + r_end * np.sin(theta))
            
            thickness = np.random.choice([1, 2, 3], p=[0.5, 0.35, 0.15])
            val = int(np.random.uniform(160, 255) * intensity)
            cv2.line(line_layer, (x1, y1), (x2, y2), val, thickness)
            
        # Additive blend lines
        lines_bgr = cv2.merge([line_layer, line_layer, line_layer])
        return cv2.add(frame, lines_bgr)

    def render_impact_frame(self, frame, mode="invert_purple"):
        """Signature anime battle impact frame (Koma-okuri sakuga)"""
        # Convert to high-contrast grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray, 110, 255, cv2.THRESH_BINARY)
        
        if mode == "invert_bw":
            # Pure inverted black & white impact
            inv = 255 - thresh
            return cv2.merge([inv, inv, inv])
        elif mode == "invert_purple":
            # Purple high-energy neon impact
            inv = 255 - thresh
            h, w = frame.shape[:2]
            res = np.zeros((h, w, 3), dtype=np.uint8)
            # BGR: Intense violet highlight
            res[:, :, 0] = np.where(inv > 128, 255, 40)
            res[:, :, 1] = np.where(inv > 128, 50, 0)
            res[:, :, 2] = np.where(inv > 128, 230, 20)
            return res
        return frame

    def apply_camera_shake(self, frame, intensity=0):
        """Randomized screen shake on impacts"""
        if intensity <= 0:
            return frame
        dx = int(np.random.uniform(-intensity, intensity))
        dy = int(np.random.uniform(-intensity, intensity))
        h, w = frame.shape[:2]
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        return cv2.warpAffine(frame, M, (w, h), borderMode=cv2.BORDER_REFLECT)
