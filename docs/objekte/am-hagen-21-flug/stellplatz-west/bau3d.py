"""Stellplatz West: Flaechen im oertlichen Masssystem (m). x = entlang Fassade nach Ost, y = nach Nord (in den Hang), z = hoch.
Ursprung: Suedende der Treppenwand am Boden."""
import numpy as np, sys
sys.path.insert(0,'/tmp/claude-0/-home-user/d720d9fd-a201-52ef-9723-92ee4c74ee0c/scratchpad/t30/code')
from rast import quad, box
XW, XE, YS, YN, YV = -2.75, -0.10, -0.8, 4.2, -4.4   # Stellplatz 2,65 x 5,0 m, davor Zufahrtsflaeche bis zum Weg
PFL = (203, 201, 195); GRAS = (104, 126, 62); WEISS = (236, 234, 228)
rng = np.random.default_rng(7)
def P(x, y, z): return np.array([x, y, z], float)
def Hb(y): return float(np.clip(0.15 + 0.17 * (y - YV), 0.15, 1.6))      # Hoehe der Boeschungskrone
def Hw(y): return float(np.clip(0.6 + 0.26 * y, 0.6, 1.7))              # Hoehe der Treppenwand (geschaetzt)
def szene():
    """Stellplatz West wie der Stellplatz am Aufzug, gespiegelt: Pflaster, weisse Stuetzmauer hinten und aussen (L, waagerechte Krone),
    daneben die Aussentreppe laut Plan 4001 (19 Stufen zwischen Stellplatz und Wand Stellplatz 1)."""
    T, C, K = [], [], []
    def add(tr, col, kind=1, var=0.0):
        for t in tr:
            f = 1 + (rng.uniform(-var, var) if var else 0)
            T.append(t); C.append(np.array(col) * f); K.append(kind)
    ys = np.arange(YV, YN + 1e-6, 0.5)
    for a, b in zip(ys[:-1], ys[1:]):
        add(quad(P(XW, a, .02), P(XE, a, .02), P(XE, b, .02), P(XW, b, .02)), PFL, 1, 0.01)
    add([(P(XE, 0, .02), P(XE, YV, .02), P(1.25, YV + 0.15, .02)), (P(XE, 0, .02), P(1.25, YV + 0.15, .02), P(1.05, -3.6, .02)), (P(XE, 0, .02), P(1.05, -3.6, .02), P(0.05, 0, .02))], PFL)
    # Stuetzmauer: hinten (Nord) und aussen (West), Krone waagerecht auf HM, Dicke 0,25
    HM, D = 1.55, 0.25
    add(box(XW - D, XE, YN, YN + D, 0, HM), WEISS)
    # Aussenwand faellt nach vorn ab (wie am Stellplatz beim Aufzug): hinten HM, vorn 0,35
    def Ha(y): return float(np.clip(0.35 + (HM - 0.35) * (y - YS) / 2.6, 0.35, HM))
    ysw = np.arange(YS, YN + 1e-6, 0.25)
    for a_, b_ in zip(ysw[:-1], ysw[1:]):
        h0, h1 = Ha(a_), Ha(b_)
        A0, A1, B0, B1 = P(XW - D, a_, 0), P(XW, a_, 0), P(XW - D, b_, 0), P(XW, b_, 0)
        add(quad(P(XW - D, a_, h0), P(XW, a_, h0), P(XW, b_, h1), P(XW - D, b_, h1)), WEISS)          # Krone
        add(quad(A1, B1, P(XW, b_, h1), P(XW, a_, h0)), WEISS)                                          # Innenseite
        add(quad(B0, A0, P(XW - D, a_, h0), P(XW - D, b_, h1)), WEISS)                                  # Aussenseite
        add(box(XW - 14, XW - D - .02, a_, b_, -2, max(min(h0, h1) - .08, 0.05)), (0, 0, 0), 0)         # Hang dahinter
    add(quad(P(XW - D, YS, 0), P(XW, YS, 0), P(XW, YS, Ha(YS)), P(XW - D, YS, Ha(YS))), WEISS)        # Stirn
    # Westseite der Treppenwand (freigelegt)
    ys = np.arange(0, YN + 1e-6, 0.6)
    for a, b in zip(ys[:-1], ys[1:]):
        add(quad(P(XE, a, 0), P(XE, b, 0), P(XE, b, Hw(b)), P(XE, a, Hw(a))), WEISS)
    # Aussentreppe: 19 Stufen, 15,3 cm x 28 cm, 1,25 m breit, zwischen Treppenwand (x 0..0,3) und Wand Stellplatz 1
    STU = (196, 194, 188)
    for k in range(19):
        y0 = 0.15 + 0.28 * k
        add(box(0.42, 1.72, y0, y0 + 0.28 + (0.6 if k == 18 else 0), 0, 0.153 * (k + 1)), STU, 1, 0.012)
    # Verdecker (nicht gezeichnet): Treppenwand, Gebaeudefluegel mit Terrassen
    # Treppenwand folgt den Stufen (0,9 m ueber der Stufe), Hang westlich/noerdlich des Stellplatzes und hinter der Treppe
    for k in range(19):
        y0 = 0.15 + 0.28 * k
        add(box(XE + .02, 0.40, y0, y0 + 0.28, 0, 0.153 * (k + 1) + 0.9), (0, 0, 0), 0)
    add(box(XE + .02, 0.40, 0, 0.15, 0, 1.0), (0, 0, 0), 0)
    add(box(XW - 14, XW - D - .02, YN, 30, -2, HM - .05), (0, 0, 0), 0)
    add(box(XW - 14, XE, YN + D + .02, 30, -2, HM - .05), (0, 0, 0), 0)
    add(box(XE, 2.0, 5.8, 30, -2, 2.95), (0, 0, 0), 0)
    add(box(2.0, 9.0, -0.6, 14, 0, 15), (0, 0, 0), 0)
    add(box(1.85, 2.2, -0.75, -0.45, 0, 2.8), (0, 0, 0), 0)
    add(box(0.9, 9.0, -1.6, 0, 2.7, 9.0), (0, 0, 0), 0)
    return T, C, K
def auto(x0, y0):
    """dunkles Auto, Nase nach Nord (wie die Autos unter der Terrasse). Koerper aus Querschnitten, Scheiben, Raeder, Leuchten."""
    T, C, K = [], [], []
    lack = (40, 42, 48); dach = (52, 55, 62); glas = (26, 30, 36); glasH = (78, 90, 104); reifen = (20, 20, 20); felge = (120, 122, 126)
    # (y, halbe Breite Schweller, z unten, z Guertel, halbe Breite Guertel, z Dach, halbe Breite Dach)
    S = [(0.00, .70, .42, .62, .74, .66, .70), (0.10, .86, .30, .84, .90, .90, .86), (0.55, .90, .24, .98, .92, 1.02, .88), (1.05, .91, .22, 1.02, .93, 1.44, .70),
         (1.60, .91, .22, 1.03, .93, 1.50, .72), (2.60, .91, .22, 1.02, .93, 1.47, .71), (3.25, .91, .22, .99, .92, 1.03, .86), (3.90, .90, .24, .88, .90, .90, .86), (4.40, .84, .30, .76, .86, .78, .82), (4.56, .66, .42, .60, .70, .62, .66)]
    def ring(s):
        y, bs, zu, zg, bg, zd, bd = s
        return [P(x0 - bs, y0 + y, zu), P(x0 - bg, y0 + y, zg), P(x0 - bd, y0 + y, zd), P(x0 + bd, y0 + y, zd), P(x0 + bg, y0 + y, zg), P(x0 + bs, y0 + y, zu)]
    R = [ring(s) for s in S]
    for i in range(len(R) - 1):
        a, b = R[i], R[i + 1]
        kab = S[i][5] > 1.2 or S[i + 1][5] > 1.2
        for j in range(5):
            if j in (0, 4): col = lack
            elif j == 2: col = glasH if (kab and (S[i][5] < 1.2 or S[i + 1][5] < 1.2)) else (dach if kab else lack)   # Heck-/Frontscheibe spiegelt Himmel, Dach, Hauben
            else: col = glas if (kab and S[i][5] > 1.2 and S[i + 1][5] > 1.2) else (glas if kab else lack)
            for t in quad(a[j], a[j + 1], b[j + 1], b[j]): T.append(t); C.append(col); K.append(1)
    for r_ in (R[0], R[-1]):
        for j in range(1, 5): T.append((r_[0], r_[j], r_[j + 1])); C.append(lack); K.append(1)
    for yy in (0.78, 3.62):
        for sx in (-1, 1):
            for t in box(x0 + sx * .93 - .12, x0 + sx * .93 + .10, y0 + yy - .34, y0 + yy + .34, 0.02, .68): T.append(t); C.append(reifen); K.append(1)
            xx = x0 + sx * (.93 + .105)
            for t in quad(P(xx, y0 + yy - .2, .14), P(xx, y0 + yy + .2, .14), P(xx, y0 + yy + .2, .54), P(xx, y0 + yy - .2, .54)): T.append(t); C.append(felge); K.append(1)
    for sx in (-1, 1):
        for t in quad(P(x0 + sx * .40, y0 - .012, .70), P(x0 + sx * .84, y0 + .06, .70), P(x0 + sx * .84, y0 + .06, .84), P(x0 + sx * .40, y0 - .012, .84)): T.append(t); C.append((150, 26, 24)); K.append(1)
    for t in quad(P(x0 - .26, y0 - .014, .50), P(x0 + .26, y0 - .014, .50), P(x0 + .26, y0 - .014, .62), P(x0 - .26, y0 - .014, .62)): T.append(t); C.append((215, 215, 210)); K.append(1)
    return T, C, K
def schatten(x0, y0):
    """weicher Schatten unter dem Auto: dunkle Flaeche knapp ueber dem Pflaster (wird mit Deckkraft gemischt)"""
    return quad(P(x0 - 1.02, y0 - .12, .03), P(x0 + 1.02, y0 - .12, .03), P(x0 + 1.02, y0 + 4.67, .03), P(x0 - 1.02, y0 + 4.67, .03))
