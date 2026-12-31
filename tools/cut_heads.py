"""Usage: python3 tools/cut_heads.py original_4_panel_image.jpg   (needs opencv-python + numpy)
Cuts the hero / heroine heads out of the first 4-panel comic image with GrabCut."""
import cv2, numpy as np, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
im = cv2.imread(sys.argv[1])
def cut(name, cx, cy, w, h, inset, out=256, extra_fg=None, extra_bg=None):
    x0, y0 = cx - w // 2, cy - h // 2
    crop = im[y0:y0 + h, x0:x0 + w].copy()
    big = cv2.resize(crop, (w * 2, h * 2), interpolation=cv2.INTER_CUBIC)
    mask = np.zeros(big.shape[:2], np.uint8)
    l, t, r, b = [v * 2 for v in inset]
    rect = (l, t, w * 2 - l - r, h * 2 - t - b)
    bgd = np.zeros((1, 65), np.float64); fgd = np.zeros((1, 65), np.float64)
    cv2.grabCut(big, mask, rect, bgd, fgd, 6, cv2.GC_INIT_WITH_RECT)
    if extra_fg or extra_bg:
        for (ex, ey, er) in (extra_fg or []): cv2.circle(mask, (ex * 2, ey * 2), er * 2, cv2.GC_FGD, -1)
        for (ex, ey, er) in (extra_bg or []): cv2.circle(mask, (ex * 2, ey * 2), er * 2, cv2.GC_BGD, -1)
        cv2.grabCut(big, mask, None, bgd, fgd, 4, cv2.GC_INIT_WITH_MASK)
    a = np.where((mask == 1) | (mask == 3), 255, 0).astype(np.uint8)
    # keep largest component, smooth edge
    n, lab, stats, _ = cv2.connectedComponentsWithStats(a)
    if n > 1:
        k = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA]); a = np.where(lab == k, 255, 0).astype(np.uint8)
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    a = cv2.GaussianBlur(a, (5, 5), 0)
    # cel outline: dilate alpha, paint dark line under the cutout
    outline = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    rgba = np.zeros((h * 2, w * 2, 4), np.uint8)
    rgba[..., :3] = 17; rgba[..., 3] = outline
    fa = a.astype(np.float32)[..., None] / 255
    rgba[..., :3] = (big * fa + 17 * (1 - fa)).astype(np.uint8)
    s = out / max(w, h) / 2
    res = cv2.resize(rgba, (int(w * 2 * s), int(h * 2 * s)), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(ROOT, 'assets', 'img', f'{name}_cut.png'), res)
    return res
cut('ibo', 641, 918, 200, 220, (22, 6, 22, 30), extra_bg=[(188, 196, 14), (175, 210, 12), (12, 200, 12)], extra_fg=[(100, 120, 30)])
cut('yil', 648, 318, 300, 300, (20, 8, 20, 50))
