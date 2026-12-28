"""Kleiner Dreiecks-Rasterizer mit Tiefenpuffer (numpy). Kamera: x_cam = R @ X + t, u = f*x/z + cx."""
import numpy as np


def quad(a, b, c, d):
    return [(a, b, c), (a, c, d)]


def box(x0, x1, y0, y1, z0, z1):
    P = lambda x, y, z: np.array([x, y, z], float)
    t = []
    t += quad(P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1))  # oben
    t += quad(P(x0, y0, z0), P(x1, y0, z0), P(x1, y0, z1), P(x0, y0, z1))  # Sued
    t += quad(P(x1, y1, z0), P(x0, y1, z0), P(x0, y1, z1), P(x1, y1, z1))  # Nord
    t += quad(P(x0, y1, z0), P(x0, y0, z0), P(x0, y0, z1), P(x0, y1, z1))  # West
    t += quad(P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1))  # Ost
    return t


def render(tris, cols, kind, f, cx, cy, R, t, W, H, ss=3, sun=None, amb=0.62):
    """tris: (N,3,3) Weltpunkte. cols: (N,3) 0..255. kind: (N,) 1 = zeichnen, 0 = nur verdecken.
    Liefert rgb (H,W,3) float, alpha (H,W) float 0..1 (Anteil gezeichneter Teilpixel)."""
    tris = np.asarray(tris, float)
    cam = tris @ R.T + t  # (N,3,3)
    z = cam[..., 2]
    ok = (z > 1e-6).all(1)
    u = (f * cam[..., 0] / np.maximum(z, 1e-6) + cx) * ss
    v = (f * cam[..., 1] / np.maximum(z, 1e-6) + cy) * ss
    WW, HH = W * ss, H * ss
    zb = np.full((HH, WW), np.inf)
    idb = np.full((HH, WW), -1, int)
    for i in range(len(tris)):
        if not ok[i]:
            continue
        x0, x1 = int(np.floor(u[i].min())), int(np.ceil(u[i].max()))
        y0, y1 = int(np.floor(v[i].min())), int(np.ceil(v[i].max()))
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, WW - 1), min(y1, HH - 1)
        if x1 < x0 or y1 < y0:
            continue
        xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        ax, ay, bx, by, cx_, cy_ = u[i, 0], v[i, 0], u[i, 1], v[i, 1], u[i, 2], v[i, 2]
        den = (by - cy_) * (ax - cx_) + (cx_ - bx) * (ay - cy_)
        if abs(den) < 1e-9:
            continue
        w0 = ((by - cy_) * (xs - cx_) + (cx_ - bx) * (ys - cy_)) / den
        w1 = ((cy_ - ay) * (xs - cx_) + (ax - cx_) * (ys - cy_)) / den
        w2 = 1 - w0 - w1
        ins = (w0 >= 0) & (w1 >= 0) & (w2 >= 0)
        iz = w0 / z[i, 0] + w1 / z[i, 1] + w2 / z[i, 2]
        zz = 1 / np.maximum(iz, 1e-12)
        sub = zb[y0:y1 + 1, x0:x1 + 1]
        sid = idb[y0:y1 + 1, x0:x1 + 1]
        m = ins & (zz < sub)
        sub[m] = zz[m]
        sid[m] = i
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    if sun is None:
        lam = np.ones(len(tris))
    else:
        s = np.asarray(sun, float); s /= np.linalg.norm(s)
        lam = amb + (1 - amb) * np.abs(n @ s) * ((n @ s) > 0) + 0.0
        # Rueckseiten (falsche Windung) wie Vorderseiten behandeln
        lam = np.maximum(lam, amb + (1 - amb) * np.clip(-(n @ s), 0, 1) * 0)
    shade = np.asarray(cols, float) * lam[:, None]
    kind = np.asarray(kind)
    draw = (idb >= 0) & (kind[np.clip(idb, 0, None)] == 1)
    rgb = np.zeros((HH, WW, 3))
    rgb[draw] = shade[idb[draw]]
    a = draw.astype(float)
    rgb = rgb.reshape(H, ss, W, ss, 3).sum((1, 3))
    a2 = a.reshape(H, ss, W, ss).sum((1, 3))
    rgb = rgb / np.maximum(a2[..., None], 1e-9)
    return rgb, a2 / (ss * ss)
