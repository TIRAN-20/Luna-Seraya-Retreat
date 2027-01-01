"""Luna - Seraya Retreat, Unawatuna: the whole villa, written once. Sizes come from villa/measured.json.

    python villa/villa.py && python villa/bake.py --draft

x east, y up, z south. Origin: inside north-west corner of the ground-floor bedroom. The house is a gable with its veranda to the south
and the pool on its west side. Not visible in any photo, so assumed: the exact step of the east wall where the stairs stand.
"""
from kit import *
from textures import *
import textures as T

villa('Luna – Seraya Retreat', sun=(-.58, .68, .45))

# ---------- sizes ----------
W, D, WT = 3.962, 4.318, .18            # bedroom inside, wall thickness
BX, BZ = 4.42, 3.05                     # the stair bay: how far east and south it reaches
LE, LX, LF, LU = 2.355, 2.811, 2.747, 2.619   # loft: edge, stair corner, floor, underside
S0, VF, GR, PL = D + WT, -.093, -.16, -.20    # veranda back wall, veranda floor, grass, pool side
T0, T1, TE = 5.90, 6.379, 6.73          # front pillars, edge of the veranda
XC, RI, SL = W / 2, 6.20, 1.2225        # roof: ridge line, underside at the ridge, slope
RN, RF, EW, EE = -.40, 7.258, -1.13, 5.09     # roof: north end, south end, west and east eaves
WH = 3.56                               # where the side walls meet the roof
def U(x): return RI - SL * abs(x - XC)  # underside of the roof

# ---------- surfaces ----------
paint('wall', (232, 222, 206)); paint('ceil', (236, 230, 220)); paint('cool', (214, 214, 212)); paint('skirting', (98, 96, 92)); paint('stucco', (236, 234, 225), 'stucco'); paint('boundary', (224, 205, 172), 'stucco'); paint('grey', (150, 152, 150), 'stucco'); paint('plinth', (160, 158, 148), 'cement'); paint('pot', (172, 160, 142), 'cement'); paint('dado', (98, 96, 84))
cement('pillar', (158, 157, 147), cloud=.06, rough=.6, round=.01); cement('loftfloor', (160, 164, 162), cloud=.09, rough=.3, polish=.55); cement('cemfloor', (168, 158, 142), cloud=.05, rough=.5); cement('niche', (212, 194, 168), cloud=.05, rough=.7); cement('bathceil', (166, 166, 160), cloud=.06, rough=.7); cement('granite', (44, 43, 42), cloud=.16, rough=.18, polish=.8)
wood('floor', (70, 56, 45), size=(1.2, 1.2), planks=6, contrast=.8, rough=.34, gap=3, mirror=1); wood('wood', (178, 108, 54)); wood('teak', (162, 92, 48), rough=.4); wood('door', (96, 50, 30), grain='v'); wood('dark', (88, 46, 29), grain='v'); wood('tread', (150, 90, 52), contrast=1.2, rough=.42); wood('riser', (172, 110, 64)); wood('counterwood', (128, 74, 44), contrast=1.2, rough=.3, polish=.3); wood('beam', (136, 68, 36)); wood('post', (168, 100, 50), grain='v', contrast=.7); wood('log', (92, 84, 76), contrast=1.5, rough=.8)
wood('plank', (140, 64, 30), size=(1.68, 1.12), planks=8, contrast=1.1, rough=.4, gap=5); wood('deck', (134, 92, 64), size=(1.8, 1.12), planks=8, contrast=1.2, rough=.6, gap=6); wood('bench', (126, 82, 54), contrast=1.2, rough=.6)
tiles('vtile', (212, 214, 216), tile=(.6, .6), n=(4, 4), grout=(180, 180, 180), joint=2, rough=.35); tiles('showerfloor', (214, 214, 210), tile=(.6, .6), n=(2, 2), joint=2)
tiles('pool', [(18, 66, 74), (15, 58, 68), (23, 74, 80), (14, 54, 64)], tile=(.05, .05), n=(20, 20), grout=(40, 74, 80), uneven=.016, rough=.18); tiles('coping', (190, 190, 180), tile=(.6, .3), n=(3, 4), rough=.75, joint=3); tiles('paving', (196, 190, 178), tile=(.6, .6), n=(4, 4), rough=.8, joint=6)
stone('benchstone', [(186, 164, 128), (168, 148, 118), (150, 140, 124), (198, 178, 142), (176, 146, 104)], block=(.30, .22), n=(7, 8), rubble=.9, grout=(150, 142, 128), px=1024); stone('rock', [(158, 118, 66), (112, 100, 86), (190, 128, 58), (96, 86, 78), (140, 104, 66)], block=(.27, .22), n=(6, 7), rubble=.8, grout=(92, 84, 74), px=1024, depth=7); stone('pebble', [(178, 128, 74), (140, 98, 60), (204, 162, 108), (112, 78, 54), (160, 110, 64)], block=(.055, .042), n=(18, 20), rubble=1, grout=(56, 42, 30), px=1024, joint=7, depth=8); stone('crazy', [(178, 150, 112), (164, 128, 86), (188, 166, 132)], block=(.35, .3), n=(5, 5), rubble=1, depth=3, grout=(150, 132, 108), px=768)
fabric('linen', (222, 210, 196), seam=1); fabric('bedding', (240, 237, 230), 'bedding'); fabric('curtain', (214, 196, 172), 'curtain'); fabric('knit', (206, 178, 142), size=(.3, .3)); fabric('runner', (206, 192, 170)); wicker('rattan', (190, 142, 84)); wicker('basket', (178, 142, 96)); cane('cane', (222, 196, 152)); ground('grass', (78, 96, 42)); ground('soil', (104, 74, 54), 'soil'); ground('gravel', (104, 72, 54), 'gravel')
L_ = dict(set='canvas', rep=4, fabric=1, relief=1.1, sheen=.35, ao=.6, vary=.02, noao=1, flat=1, nocast=1); material('sheer', srgb(222, 204, 180), .95, 0, both=True, opacity=.74, **L_)   # thick linen: a little light and movement come through
material('showerblack', srgb(20, 21, 23), .75)
material('frangi', srgb(92, 134, 62), .5, 0, both=True); material('bark', srgb(118, 106, 90), .9, 0, set='powder', rep=4); material('pinkflower', srgb(206, 70, 104), .6, 0, both=True, flat=1); material('led', srgb(255, 232, 188), .9, 0, noao=1, flat=1, nocast=1, tint=2.2); material('cotton', srgb(226, 216, 200), .95, 0, both=True, set='canvas', rep=4, fabric=1); material('cup', srgb(24, 40, 104), .15); material('lotus', srgb(132, 84, 176), .6, 0, both=True, flat=1); material('heli', srgb(222, 104, 40), .6, 0, both=True, flat=1); material('bottle', srgb(64, 52, 46), .08, 0); material('mosaicblack', srgb(38, 38, 40), .6, 0, set='powder', rep=4)
slats('drain', (48, 50, 52), pitch=.022, size=(.44, .44), depth=5)

@T.recipe
def rooftile(name, color, **look):
    """Ribbed roof tiles: u runs along the eaves, v up the slope."""
    size = (.96, 1.32); W_, H = T.pixels(size, 1024); r = T.rng(name); x = np.arange(W_)[None] / W_ * 6; y = (1 - np.arange(H)[:, None] / H) * 4; i, j = np.floor(x).astype(int), np.floor(y).astype(int) % 4; rib = np.abs(np.sin(x * np.pi)) ** .8; over = np.clip((y % 1) / .10, 0, 1); g = T.noise(r, H, W_, 1.3, 4)
    t = 1 + r.normal(0, .05, (4, 6))[j, i % 6]; c = T.rgb(color) * (t * (.60 + .46 * rib) * (.45 + .55 * over) * (1 + g * .05))[..., None]; T.write(name, size, np.clip(c, 0, 1).astype(np.float32), (rib * 14 + (1 - y % 1) * 9).astype(np.float32), .8 + g * .03, (.5 + .5 * rib * over).astype(np.float32)); return T.done(name, size, .8, dict(relief=1.1, vary=.06, **look))
rooftile('rooftile', (150, 118, 92))

@T.recipe
def patchwork(name, **look):
    """Patterned cement tiles of 16 cm in beige, grey and cream, as behind the shower."""
    import cv2; n, k = 6, 170; N = n * k; r = T.rng(name); cream, beige, grey, sand = [np.array(c, float) for c in ((222, 214, 196), (168, 150, 126), (122, 110, 98), (204, 176, 126))]; A = np.zeros((N, N, 3)); q = (np.arange(k) + .5) / k * 2 - 1; x, y = np.meshgrid(q, q); a, d = np.arctan2(y, x), np.hypot(x, y)
    def pat(m):
        c = np.ones((k, k, 3)); f, b = (beige, cream) if r.random() < .5 else (cream, beige); g = [grey, sand][int(r.integers(2))]; c[:] = b
        if m == 0: s = .62 + .26 * np.cos(8 * a); c[d < s] = f; c[d < .30] = g; c[d < .16] = cream
        elif m == 1: c[np.abs(x) + np.abs(y) < .98] = f; c[np.abs(x) + np.abs(y) < .66] = g; c[d < .34] = cream; c[d < .18] = f
        elif m == 2: e = np.minimum.reduce([np.hypot(x - i, y - j) for i in (-1, 1) for j in (-1, 1)]); c[(e > .58) & (e < .80)] = f; c[e < .36] = g; c[d < .22] = g
        elif m == 3: c[(np.floor((x + 1) * 2.5) + np.floor((y + 1) * 2.5)) % 2 == 0] = f; c[d < .42] = cream; c[d < .30] = g
        elif m == 4: s = np.abs(np.sin(4 * a)); c[d < .88] = f; c[(d < .80) & (s > .55)] = cream; c[d < .26] = g
        else: c[np.maximum(np.abs(x), np.abs(y)) < .84] = f; c[(np.abs(np.abs(x) - np.abs(y)) < .17) & (d < 1.05)] = cream; c[d < .24] = g
        return c
    for j in range(n):
        for i in range(n): t = pat(int(r.integers(6))) * r.uniform(.92, 1.05); t[:2] = t[:, :2] = (140, 130, 118); A[j * k:(j + 1) * k, i * k:(i + 1) * k] = t
    g = T.noise(r, N, N, 1.1, 5); c = cv2.GaussianBlur((A / 255 * (1 + g * .05)[..., None]).astype(np.float32), (0, 0), .8); T.write(name, (.96, .96), c, g * .06, .4 + g * .03); return T.done(name, (.96, .96), .4, dict(vary=.03, **look))
patchwork('patchwork')

@T.recipe
def veined(name, color, dark, light, tile=(1.2, .6), n=(1, 2), veins=1., rough=.3, lean=1, joint=2, **look):
    """Large stone-look tiles with fine slanting veins."""
    size = (tile[0] * n[0], tile[1] * n[1]); W_, H = T.pixels(size, 1400); r = T.rng(name); a = T.noise(r, H, W_, 1.0, 5, 60, ax=.55, ay=1.5); b = T.noise(r, H, W_, 1.3, 2, 20, ax=.7, ay=1.3); f = T.noise(r, H, W_, .5, 60); sh = lambda q: np.stack([np.roll(q[:, x], int(round(lean * x * H / W_)) % H) for x in range(W_)], 1); a, b = sh(a), sh(b)
    t = np.clip(b * .22 + a * .16 * veins, -.9, .9)[..., None]; c = T.rgb(color) * (1 - np.abs(t)) + np.where(t > 0, T.rgb(light), T.rgb(dark)) * np.abs(t); c = c * (1 + f * .03)[..., None]; y, x = np.mgrid[0:H, 0:W_]; d = np.minimum(np.minimum(x % (W_ / n[0]), W_ / n[0] - x % (W_ / n[0])) * size[0] / W_, np.minimum(y % (H / n[1]), H / n[1] - y % (H / n[1])) * size[1] / H) * 1000; g = np.clip(d / joint - .4, 0, 1); c = c * (.55 + .45 * g)[..., None]
    T.write(name, size, np.clip(c, 0, 1).astype(np.float32), (a * .15 + g * 1.2).astype(np.float32), rough + .04 * f); return T.done(name, size, rough, dict(vary=.03, **look))
veined('marble', (152, 164, 176), (104, 116, 130), (196, 204, 212)); veined('bathfloor', (126, 112, 98), (78, 70, 64), (164, 148, 130), tile=(.6, .6), n=(2, 2), veins=1.3, rough=.42, lean=-1)

@T.recipe
def striped(name, **look):
    """The woven rug: cream bands with sand-coloured zigzags between them, across the short side."""
    N = 768; r = T.rng(name); y, x = np.mgrid[0:N, 0:N] / N; p = (x * 2) % 1; c = np.ones((N, N, 3)) * T.rgb((226, 217, 200)); z = np.abs((y * 12) % 1 - .5) * 2; zig = (np.abs(((p - .5) / .5 * 4 + z) % 1 - .5) < .24) & (p > .5) & (p < .93); c[(p > .48) & (p < .95)] = T.rgb((196, 176, 148)); c[zig] = T.rgb((222, 210, 190)); rib = .5 + .5 * np.sin(x * 2 * np.pi * 64); g = T.noise(r, N, N, .5, 40)
    T.write(name, (.56, .56), (c * (.84 + .16 * rib + g * .04)[..., None]).astype(np.float32), (rib * 1.6 + g * .5).astype(np.float32), .93); return T.done(name, (.56, .56), .95, dict(T.FABRIC, relief=.8, lie=1, **look))
striped('rug')
photo('leaf1', 'villa/photos/01-dining-area.jpg', [(a * 1.6, b * 1.6) for a, b in ((176, 280), (307, 293), (305, 455), (174, 449))], (.75, 1.0)); photo('leaf2', 'villa/photos/01-dining-area.jpg', [(a * 1.6, b * 1.6) for a, b in ((421, 322), (508, 333), (507, 462), (420, 460))], (.75, 1.0))

# ---------- drawing helpers for sloping things ----------
def quad(p, m, n, uv=None):
    """Four corners in any order round the edge; n is the side it should be seen from."""
    a = (Vector(p[1]) - Vector(p[0])).cross(Vector(p[2]) - Vector(p[0]))
    if a.dot(Vector(n)) < 0: p = p[::-1]; uv = uv and uv[::-1]
    face(p, m, uv)
def beam(a, b, w, h, m):
    """Straight timber or steel from a to b: w wide, h high, the line runs through its middle."""
    a, b = Vector(a), Vector(b); d = (b - a).normalized(); s = d.cross(Vector((0, 1, 0))); s = (s if s.length > 1e-3 else Vector((1, 0, 0))).normalized() * w / 2; u = s.cross(d).normalized() * h / 2; l = (b - a).length; z = M[m]['size']; P_ = lambda e, i, j: tuple((a if e == 0 else b) + s * i + u * j)
    along = max(range(3), key=lambda k: abs(d[k])); gr = M[m]['look'].get('grainv') or m in ('post', 'dark', 'door')
    for (i0, j0), (i1, j1), n in (((-1, 1), (1, 1), u), ((-1, -1), (1, -1), -u), ((1, -1), (1, 1), s), ((-1, -1), (-1, 1), -s)):
        q = (w if i0 != i1 else h); uv = [(0, 0), (l / z[0], 0), (l / z[0], q / z[1]), (0, q / z[1])]; uv = [(v * z[1] / z[0], t * z[0] / z[1]) for t, v in uv] if gr else uv; quad([P_(0, i0, j0), P_(1, i0, j0), P_(1, i1, j1), P_(0, i1, j1)], m, n, uv)
    quad([P_(0, -1, -1), P_(0, 1, -1), P_(0, 1, 1), P_(0, -1, 1)], m, -d); quad([P_(1, -1, -1), P_(1, 1, -1), P_(1, 1, 1), P_(1, -1, 1)], m, d)
def slope(xa, xb, z0, z1, f, m, up):
    """One sheet of a roof between x = xa and xb. f(x) gives its height."""
    s = M[m]['size']; l = lambda x: (x - xa) * math.hypot(1, (f(xb) - f(xa)) / (xb - xa)); n = Vector((0, 1, 0)) if up else Vector((0, -1, 0)); quad([(xa, f(xa), z0), (xb, f(xb), z0), (xb, f(xb), z1), (xa, f(xa), z1)], m, n, [(z0 / s[0], l(xa) / s[1]), (z0 / s[0], l(xb) / s[1]), (z1 / s[0], l(xb) / s[1]), (z1 / s[0], l(xa) / s[1])])
def gable(xc, ri, xw, yw, xe, ye, z0, z1, zone, under='plank', t=.16, edge='black'):
    """Plain gable roof of a neighbouring building."""
    for xa, ya in ((xw, yw), (xe, ye)):
        f = lambda x, xa=xa, ya=ya: ya + (ri - ya) * (x - xa) / (xc - xa)
        with into(zone, 'lm'): slope(xa, xc, z0, z1, f, under, False); slope(xa, xc, z0, z1, lambda x: f(x) + t, 'rooftile', True)
        with into(zone):
            for z in (z0, z1): beam((xa, ya + t / 2, z), (xc, ri + t / 2, z), .05, .24, edge)
            beam((xa, ya + .04, z0), (xa, ya + .04, z1), .10, .2, edge)
def sheet(p, m, n, k=5):
    """Woven panel between four corners (round the edge), seen from n: cut small so that the light falls on it softly."""
    a, b, c, d = [Vector(q) for q in p]
    if (b - a).cross(c - a).dot(Vector(n)) < 0: a, b, c, d = b, a, d, c
    w, h = (b - a).length, (d - a).length; z = M[m]['size']; e = .03
    f = lambda u, v: tuple((a * (1 - u) + b * u) * (1 - v) + (d * (1 - u) + c * u) * v); grid(f, max(2, int(w / .09)), max(2, int(h / .09)), m, uv=lambda u, v: (u * w / z[0], v * h / z[1]))
def frangipani(x, z, y, h, seed, flowers=0):
    """Frangipani as in the photos: bare grey forks that bend upwards, a few long leaves only at the tips."""
    import random; q = random.Random(seed)
    def leaf(p, a, t, l, w):
        d = Vector((math.cos(a) * math.cos(t), math.sin(t), math.sin(a) * math.cos(t))); sd = Vector((-math.sin(a), 0, math.cos(a))); f = lambda u, v: tuple(p + d * (l * v) + Vector((0, -.22 * l * v * v, 0)) + sd * ((u - .5) * w * math.sin(pi * min(1, v * .96 + .04)) ** .8) + Vector((0, abs(u - .5) * w * .35, 0))); grid(f, 2, 5, 'frangi', uv=lambda u, v: (u, v))
    def go(p, d, l, rad, k):
        m = p + d * l * .55 + Vector((q.uniform(-.04, .04), 0, q.uniform(-.04, .04))); e = p + (d + Vector((0, .28, 0))).normalized() * l; tube([tuple(p), tuple(m), tuple(e)], rad, 'bark', 8, r2=rad * .72)
        if k == 0:
            for i in range(7): leaf(e, i * 2.4 + q.random(), q.uniform(.35, 1.05), q.uniform(.20, .30) * (.7 + h * .12), .085)
            if flowers and q.random() < .5:
                for i in range(9): a = i * 2.4; c = e + Vector((.05 * math.cos(a) * (i % 3) * .6, .07 + .015 * (i % 4), .05 * math.sin(a) * (i % 3) * .6)); quad([tuple(c + Vector((.028 * math.cos(b), .006, .028 * math.sin(b)))) for b in (0, 1.57, 3.14, 4.71)], 'pinkflower', (0, 1, 0))
            return
        a0 = q.uniform(0, 6.28)
        for i in range(3 if k > 1 else 2): a = a0 + i * 6.283 / (3 if k > 1 else 2) + q.uniform(-.3, .3); t = q.uniform(.35, .8); go(e, Vector((math.cos(a) * math.cos(t), math.sin(t), math.sin(a) * math.cos(t))), l * q.uniform(.62, .8), rad * .72, k - 1)
    go(Vector((x, y - .05, z)), Vector((q.uniform(-.25, .25), 1, q.uniform(-.25, .25))).normalized(), h * .36, .016 * h + .012, 3); mark('fx', x - .1, x + .1, z - .1, z + .1)
def spot_black(x, y, z): cyl(x, y - .1, y, z, .042, 'black', 16); cyl(x, y - .102, y - .099, z, .032, 'led', 14)
def updown(x, y, z, ry):
    with at(x, y, z, ry): box(-.05, .05, -.08, .08, .0, .1, 'black'); box(-.035, .035, .079, .082, .02, .08, 'led'); box(-.035, .035, -.082, -.079, .02, .08, 'led')
def lotus(x, y, z, n=5, h=.34, m='lotus'):
    """Glass bottle with flowers."""
    lathe(x, y, z, [(1e-4, 0), (.036, 0), (.036, .11), (.016, .16), (.016, .19), (.013, .19), (1e-4, .1)], 'bottle', 14)
    for i in range(n):
        a = i * 2.4; q = .035 + .05 * (i % 3) / 2; e = h - .05 * (i % 3); c = (x + q * math.cos(a), y + e, z + q * math.sin(a)); tube([(x, y + .1, z), (x + q * .4 * math.cos(a), y + .2, z + q * .4 * math.sin(a)), c], .003, 'bottle', 4)
        for k in range(10): b = k * .628; t = .5 if k % 2 else .95; tip = (c[0] + .048 * math.cos(b) * t, c[1] + .05 - .022 * t, c[2] + .048 * math.sin(b) * t); s = (-.010 * math.sin(b), 0, .010 * math.cos(b)); quad([c, (c[0] + .024 * math.cos(b) + s[0], c[1] + .018, c[2] + .024 * math.sin(b) + s[2]), tip, (c[0] + .024 * math.cos(b) - s[0], c[1] + .018, c[2] + .024 * math.sin(b) - s[2])], m, (0, 1, 0))
def knob_vine(x, y, z, r=.05, h=.09): lathe(x, y, z, [(1e-4, 0), (r * .8, 0), (r, h), (r * .85, h), (1e-4, h * .8)], 'basket', 18); spike(x, y + h * .8, z, 9, .16, .05, 'darkleaf', .9)

def smooth_line(p, k):
    """Soft curve through points in a plane, k pieces between two of them."""
    p = [Vector(q) for q in p]; q = [p[0] * 2 - p[1]] + p + [p[-1] * 2 - p[-2]]; return [tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)) for a, b, c, d in zip(q, q[1:], q[2:], q[3:]) for t in [i / k for i in range(k)]] + [tuple(p[-1])]
def sweep(line, prof, m):
    """Moulding along a line on the north wall. prof: (distance towards the inside of the line, distance from the wall)."""
    N = len(line); L2 = [Vector(q) for q in line]; n = []
    for i in range(N): d = (L2[min(i + 1, N - 1)] - L2[max(i - 1, 0)]).normalized(); n.append(Vector((d.y, -d.x)))
    for (u0, w0), (u1, w1) in zip(prof, prof[1:]):
        f = lambda u, v: (lambda i, q: (*(L2[i] + n[i] * (u0 + (u1 - u0) * q)), w0 + (w1 - w0) * q))(int(round(u * (N - 1))), v)
        k = N // 2; t = Vector((*(L2[k + 1] - L2[k]), 0)).cross(Vector((*(n[k] * (u1 - u0)), w1 - w0))); want = Vector((0, 0, 1)) if abs(w0 - w1) < 1e-6 else Vector((*n[k], 0)) * (-1 if u0 < 0 else 1)
        grid(f if t.dot(want) > 0 else (lambda u, v: f(u, 1 - v)), N - 1, 1, m, smooth=False, uv=lambda u, v: (u * 4, v * .1))

# ---------- ground ----------
SX0, SX1, SZ0, SZ1 = -14, 14, -1.4, 11.4
solid(SX0 - 6, SX1 + 6, -2.4, GR, SZ0 - 4, SZ1 + 4, 'grass')
outside('garden', 'Garden', SX0 - 6, SX1 + 6, SZ0 - 4, SZ1 + 4, y=GR); outside('poolside', 'Pool', -10.2, -.5, -1.2, 11.2, y=PL); outside('dining', 'Restaurant', -13.2, -5.95, 5.3, 11.2, y=PL)
carve(-13.6, -4.70, PL, 9, -.75, 11.2, 'poolside', 'boundary', 'deck'); carve(-4.70, -4.2, PL, 9, -.75, 11.2, 'poolside', 'boundary', 'drain'); carve(-4.25, -.885, PL, 9, -.75, .30, 'poolside', 'boundary', 'drain'); carve(-13.2, -5.95, PL, 2.65, 5.60, 11.2, 'dining', 'wall', 'cemfloor')
# ---------- house: blocks, then rooms ----------
solid(-WT, W + WT, -.5, WH, -WT, S0, 'stucco'); solid(W + WT, BX + WT, -.5, 3.0, -WT, BZ + .15, 'stucco')
L['rooms'].append(dict(id='veranda', name='Veranda', box=[-WT, 4.319, S0, TE], boxes=[[-WT, 4.319, S0, TE]], y=VF, h=2.45, open=1)); L['zones']['veranda'] = dict(name='Veranda', kind='court', y=VF, h=2.45, floor='vtile', wall='stucco')
room('bed1', 'Ground-floor bedroom', 0, W, 0, D, h=2.43, also=[(W, BX, 0, BZ)], main=True)
for a, b, c, d in ((0, W, 0, D), (W, BX, 0, BZ)): carve(a, b, 2.43, WH, c, d, 'bed1', 'wall', 'floor', 'ceil')
solid(0, LX, LU, LF, LE, D, 'ceil'); solid(LX, W, LU, LF, BZ + .03, D, 'ceil'); solid(0, .12, 2.396, LU, LE, D, 'wall'); solid(.12, W, 2.45, LU, D - .12, D, 'wall'); solid(0, .146, 0, LU, D - .12, D, 'wall')   # the loft, its beams and the corner column
L['rooms'].append(dict(id='loft', name='Loft bedroom', box=[0, W, LE, 4.42], boxes=[[0, W, LE, 4.42]], y=LF, h=3.4)); L['zones']['loft'] = dict(name='Loft bedroom', kind='room', y=LF, h=3.4, floor='loftfloor', wall='wall', ceil='plank'); carve(0, W, LF, WH, LE, S0, 'loft', 'wall', 'loftfloor')
# veranda and balcony
solid(-WT, 4.319, -.5, VF, S0, TE, 'vtile'); solid(-WT, 4.319, 2.44, LF, S0, T1, 'loftfloor')
for a, b in ((-WT, .193), (3.944, 4.319)): solid(a, b, -.5, 3.50, T0, T1, 'pillar')
solid(-WT, 4.319, 2.324, 2.716, T0, T1, 'pillar'); solid(-WT, .06, 2.15, 2.716, S0, T0, 'stucco'); solid(3.86, 4.319, 2.15, 2.716, S0, T0, 'stucco'); solid(-WT, 0, 2.716, 3.40, S0, T0, 'stucco'); solid(4.14, 4.319, 2.716, 3.40, S0, T0, 'stucco')
L['rooms'].append(dict(id='balcony', name='Balcony', box=[0, 4.14, 4.42, T1], boxes=[[0, 4.14, 4.42, T1]], y=LF, h=3.4, open=1)); L['zones']['balcony'] = dict(name='Balcony', kind='court', y=LF, h=3.4, floor='loftfloor', wall='stucco')
# bathroom: toilet corner and shower
QX, QZ, QE, QS = 5.55, 1.75, 6.95, 2.59
solid(BX + .1, QE + .15, -.5, 2.62, -.33, QZ + .15, 'grey'); solid(BX + .1, QX + .17, -.5, 2.62, QZ + .15, QS + .16, 'grey')
room('bath', 'Bathroom', BX + WT, QX, -.15, QS, h=2.4, also=[(QX, QE, -.15, QZ)], floor='bathfloor', wall='dado', ceil='bathceil', kind='bath'); carve(5.75, QE, 2.39, 9, -.15, QZ, 'bath', 'bathceil', 'bathceil')
# openings
for a, b in ((3.288, 3.988), (2.030, 2.777)): window('z', -.09, a, b, .354, 2.311, m='dark', t=.075, d=.20)
window('z', W + .09, 3.33, 4.14, 1.05, 2.25, m='dark', t=.05, d=.14); window('z', QX + .085, 1.95, 2.40, 1.87, 2.34, m='dark', t=.05, d=.12)
DX = (.508, 1.18, 1.93, 2.68, 3.354); DH = 2.221; z_ = cutout('x', D + .09, DX[0], DX[4], 0, DH)
with into('bed1', 'lm'):
    frame('x', D + .09, DX[0], DX[4], -.06, DH, .075, .15, 'dark', mull=(DX[1], DX[3]))
    for a, b in ((DX[0], DX[1]), (DX[3], DX[4])): box(a + .07, b - .03, .0, .10, D + .06, D + .12, 'dark'); L['glass'].append(['x', D + .09, a + .07, b - .03, .1, DH - .08, False])
    a, b = DX[2], DX[3] - .037; frame('x', D + .09, a, b, .01, DH - .07, .085, .045, 'dark', rails=()); box(a + .08, b - .08, .09, .19, D + .07, D + .11, 'dark'); L['glass'].append(['x', D + .09, a + .08, b - .08, .19, DH - .15, False]); beam((a + .05, .85, D + .15), (a + .05, 1.35, D + .15), .02, .02, 'gold')
# the left leaf swings out to the veranda when somebody comes near
a = DX[1] + .037; w = DX[2] - a; H = DH - .075
with into('bed1', 'door'):
    o_, Z.mtx = Z.mtx, Matrix(); [box(p, q, r, s, -.022, .022, 'dark') for p, q, r, s in ((0, .085, .01, H), (w - .085, w, .01, H), (.085, w - .085, .01, .19), (.085, w - .085, H - .085, H))]; box(w - .055, w - .035, .85, 1.35, .05, .07, 'gold'); box(w - .055, w - .035, .85, 1.35, -.07, -.05, 'gold'); Z.mtx = o_
L['door'] = dict(p=[a, 0, D + .09], w=w, h=H, closed=0, open=-86, zone='bed1', glass=[.085, w - .085, .19, H - .085])
doorway('z', BX + .09, .05, .74, leaf='door', swing=174, hinge=1, frame_mat='dark')
carve(-4.25, -.885, PL, 9, .29, 9.71, 'poolside', 'boundary', 'coping'); pool('poolside', -3.95, -1.185, .6, 9.40, water=-.34, depth=1.35, edge=.3)
# neighbours that the photos show: boundary walls, the tall grey wall behind, the upper storey over the restaurant, the second cabana
solid(-4.9, 4.2, -.5, 1.95, -.95, -.75, 'boundary'); solid(4.2, 13.5, -.5, 5.2, -1.3, -.60, 'grey'); solid(-13.8, 13.6, -.5, 1.75, 11.2, 11.4, 'boundary'); solid(-14, -13.6, -.5, 2.0, -1, 11.4, 'boundary')
solid(-12.9, -5.5, 2.65, 2.95, 4.20, 11.2, 'ceil'); solid(-12.9, -7.0, 2.95, 5.7, 5.7, 11.2, 'stucco'); solid(-12.9, -5.5, PL, 8.2, 11.2, 13.8, 'grey')
solid(8.2, 11.8, -.5, 3.4, -.5, 3.4, 'stucco'); solid(12.5, 12.75, -.5, 2.6, -.6, 5.0, 'boundary'); solid(12.5, 12.75, -.5, 2.6, 8.5, 11.2, 'boundary')
solid(4.9, 7.4, -.3, .12, 3.35, 3.47, 'plinth'); solid(7.28, 7.4, -.3, .12, 3.47, 4.2, 'plinth')
shell((SX0, SX1, SZ0, SZ1)); skirting('bed1', h=.104, m='skirting')
for a, b in ((BX - .5, 9), ): pass
L['pass'] = ['plank', 'rooftile', 'beam', 'led']; L['links'] = [['bed1', 'loft'], ['bed1', 'balcony']]
BLOCK.extend([[W - .62, W + .2, BZ, S0, 2.9, 3.3], [-.1, .5, LE, T1, 2.9, 3.3], [W - .5, W + .3, S0, T1, 2.9, 3.3], [5.0, 7.3, 3.3, 4.2, -.3, .2]])

# ---------- the roof ----------
for x0, sg in ((EW, 1), (EE, -1)):
    wall = -WT if sg > 0 else W + WT
    for a, b, z in ((RN, 0, 'garden'), (0, LE, 'bed1'), (LE, 4.42, 'loft'), (4.42, RF, 'balcony')):
        inside = z in ('bed1', 'loft')
        with into('loft' if z == 'bed1' else z, 'lm'): slope(wall if z != 'bed1' or sg > 0 else BX + WT, XC, a, b, U, 'plank', False)
    with into('garden', 'lm'): slope(x0, wall, RN, RF, U, 'plank', False); slope(x0, XC, RN, RF, lambda x: U(x) + .18, 'rooftile', True)
    with into('garden'):
        for z in (RN, RF): beam((x0, U(x0) + .08, z), (XC, RI + .08, z), .05, .22, 'black')
        beam((x0 - .05 * sg, U(x0) + .03, RN), (x0 - .05 * sg, U(x0) + .03, RF), .11, .12, 'black'); beam((x0, U(x0) + .12, RN), (x0, U(x0) + .12, RF), .03, .15, 'black')
    # rafters every 60 cm, one long purlin, the wall plate
    for k in range(13):
        z = -.02 + .6 * k + .2; zn = 'loft' if z < 4.42 else 'balcony'; e = (0 if sg > 0 else (BX if z < BZ else W)) if zn != 'balcony' else x0 + sg * .1; n = Vector((SL * sg, 0, 0))
        if z < RF - .1:
            with into(zn): beam((e, U(e) - .075, z), (XC, RI - .075, z), .055, .115, 'beam')
    px_ = .70 if sg > 0 else 2 * XC - .70
    for a, b, zn in ((0, 4.42, 'loft'), (4.42, RF - .04, 'balcony')):
        with into(zn): beam((px_, U(px_) - .22, a), (px_, U(px_) - .22, b), .09, .19, 'beam'); xp = .015 if sg > 0 else W - .015; q0 = max(a, BZ) if sg < 0 else a; beam((xp, 3.37, q0), (xp, 3.37, b), .07 if zn != 'balcony' else .11, .12, 'beam')
for a, b, zn in ((0, 4.42, 'loft'), (4.42, RF - .04, 'balcony')):
    with into(zn): beam((XC, RI - .17, a), (XC, RI - .17, b), .06, .24, 'beam')
with into('garden'): beam((XC, RI + .22, RN), (XC, RI + .22, RF), .26, .06, 'rooftile')
# the wall above the square part: the north gable and the strips under the roof
with into('bed1', 'lm'):
    N_ = [(0, WH), (BX, WH)]; face([(0, WH, 0), (1.98, WH, 0), (1.98, RI, 0), (0, U(0), 0)], 'cool'); face([(1.98, WH, 0), (4.14, WH, 0), (4.14, U(4.14), 0), (1.98, RI, 0)], 'cool')
    quad([(BX, 3.0, 0), (BX, 3.0, BZ), (BX, U(BX), BZ), (BX, U(BX), 0)], 'wall', (-1, 0, 0)); quad([(W, WH, BZ), (W, WH, LE), (W, U(W), LE), (W, U(W), BZ)], 'wall', (-1, 0, 0))
    box(0, W, .0, WH, -.001, .003, 'cool', only='S')
with into('loft', 'lm'): quad([(0, WH, 0), (0, WH, 4.42), (0, U(0), 4.42), (0, U(0), 0)], 'wall', (1, 0, 0)); quad([(W, WH, BZ), (W, WH, 4.42), (W, U(W), 4.42), (W, U(W), BZ)], 'wall', (-1, 0, 0))
with into('garden', 'lm'): face([(4.14, WH, -WT), (1.98, WH, -WT), (1.98, RI, -WT), (4.14, U(4.14), -WT)], 'stucco'); face([(1.98, WH, -WT), (-.18, WH, -WT), (-.18, U(-.18), -WT), (1.98, RI, -WT)], 'stucco'); box(-WT - .012, -WT, -.3, .05, -WT, S0, 'plinth', only='W')

# ---------- glass front of the loft ----------
GZ, GT = 4.42, 4.93; gl = lambda a, b, y0, y1: L['glass'].append(['x', GZ, a, b, y0, y1, False])
with into('loft'):
    for x in (.03, .94, 1.41, 2.55, 3.02, W - .03): beam((x, LF, GZ), (x, min(U(x) - .02, GT), GZ), .065, .06, 'black')
    beam((.95, GT, GZ), (3.01, GT, GZ), .06, .09, 'black'); beam((0, LF + .025, GZ), (1.44, LF + .025, GZ), .07, .05, 'black'); beam((2.52, LF + .025, GZ), (W, LF + .025, GZ), .07, .05, 'black')
    for s in (-1, 1): beam((XC + s * 1.98, U(0) - .03, GZ), (XC, RI - .03, GZ), .05, .06, 'black')
    beam((XC, GT, GZ), (XC, RI - .1, GZ), .05, .05, 'black'); beam((.98, GT + .1 - .16, GZ - .09), (2.98, GT - .06, GZ - .09), .02, .02, 'black')
    for a, b in ((1.05, 1.52), (2.44, 2.92)): curtain('x', GZ - .09, a, b, GT - .07, m='sheer', y0=LF + .02, wave=.04, folds=11)
for a, b, t in ((.07, .9, 3.75), (.98, 1.37, GT - .05), (2.59, 2.98, GT - .05), (3.06, W - .07, 3.75)): gl(a, b, LF + .05, t)

# ---------- ground-floor bedroom ----------
def macrame(x, r, f):
    """Round woven piece with a long fringe, hanging from the bar."""
    y = 2.19 - r - .05; z = .03
    for q in (1, .82, .62, .42, .2): tube([(x + r * q * math.cos(a * pi / 12), y + r * q * math.sin(a * pi / 12), z) for a in range(25)], .006, 'cotton', 5)
    for k in range(20): a = k * pi / 10; tube([(x + r * .2 * math.cos(a), y + r * .2 * math.sin(a), z), (x + r * math.cos(a), y + r * math.sin(a), z)], .0045, 'cotton', 4)
    n = int(r * 150)
    for i in range(n): u = (i + .5) / n * 2 - 1; q = y - r * math.sqrt(1 - u * u) * .97; e = f * (1 - .18 * abs(u) ** 1.5); tube([(x + u * r * .95, q, z), (x + u * r * .97, y - r - e, z + .004)], .0055, 'cotton', 4)
    tube([(x, y + r, z), (x, 2.45, z + .01)], .004, 'cotton', 4)
def walllamp(x):
    """Woven shade on a black wall arm."""
    box(x - .035, x + .035, 2.02, 2.14, .0, .03, 'black'); beam((x, 2.08, .03), (x, 2.08, .17), .02, .02, 'black'); beam((x, 2.08, .16), (x, 1.96, .20), .02, .02, 'black'); pendant(x, .20, 1.96, 1.16, h=.26, r=.135, style='ball'); cyl(x, 1.95, 1.965, .20, .02, 'black', 12)
with into('bed1', 'lm'):
    # the arch behind the bed: warm plaster, a raised rim, a strip of light inside it
    A = [(.06, 0), (.06, 3.30), (.35, 3.33), (.70, 3.27), (1.17, 3.06), (1.63, 2.86), (2.11, 2.57), (2.5, 2.24), (2.83, 1.82), (3.06, 1.30), (3.19, .80), (3.26, .28), (3.28, 0)]
    A = A[:2] + smooth_line(A[1:], 6)[1:]
    for (xa, ya), (xb, yb) in zip(A[1:], A[2:]): face([(xa, 0, .006), (xb, 0, .006), (xb, yb, .006), (xa, ya, .006)], 'niche')
with into('bed1'):
    sweep(A, [(-.05, .0), (-.05, .105), (.05, .105), (.05, .0)], 'cool'); sweep(A[1:], [(.05, .02), (.05, .05), (.075, .05), (.075, .02)], 'led')
    # floating bed with light underneath
    with flat(): box(.575, 2.598, .143, .358, .02, 2.009, 'wood', skip='U')
    box(.66, 2.51, .135, .143, .2, 1.93, 'led', only='D'); box(.575, 2.598, .356, .359, .02, 2.009, 'wood', only='U')
    with at(1.585, 0, 0): bed(0, .07, 0, w=1.80, l=1.86, h=.58, headboard=0, cushions='knit', legs=False)
    for a, b, y0, y1 in ((.19, 2.97, 1.25, 1.31), (.19, .25, .55, 1.25), (2.91, 2.97, .15, 1.25), (.62, .67, .55, 1.25), (2.42, 2.49, .55, 1.25), (.19, 2.97, .52, .58), (.25, .62, .88, .92), (2.49, 2.91, .88, .92)): rbox(a, b, y0, y1, .012, .055, 'wood', .008)
    socket(2.68, .74, .036, 0, 3)
    # bedside shelves: the right one has a round end
    rbox(.03, .56, .56, .60, .02, .36, 'wood', .008); box(.04, .55, .36, .56, .03, .34, 'wood', skip='U')
    rbox(2.57, 3.22, .56, .60, .02, .36, 'wood', .008); box(2.58, 3.20, .32, .56, .03, .34, 'wood', skip='U'); cyl(3.20, .56, .599, .19, .17, 'wood', 28); cyl(3.20, .32, .56, .185, .155, 'wood', 28); top('night', 2.57, 3.37, .60, .02, .36, 'wood'); mark('fx', 2.57, 3.37, 0, .36); mark('fx', .03, .56, 0, .36); lotus(2.98, .60, .2)
    tube([(.55, 2.43, .035), (2.18, 2.47, .035)], .016, 'wood', 8); macrame(.79, .11, .46); macrame(1.38, .19, .44); macrame(1.95, .145, .44); tube([(1.05, 2.45, .03), (1.36, 2.64, .02), (1.70, 2.46, .03)], .004, 'cotton', 4)
    walllamp(.44); walllamp(2.97); aircon(2.12, 3.52, .005, 0)
    # desk, mirror and television along the west wall
    with at(.0, .035, 3.50, 90):
        rbox(-.74, .70, .80, .835, .005, .46, 'wood', .006); rbox(-.74, .70, .60, .628, .005, .45, 'wood', .005); [box(q - .012, q + .012, .62, .80, .01, .445, 'wood') for q in (-.72, -.02, .68)]; box(-.72, .68, .62, .80, .008, .02, 'wood', only='S'); top('desk', -.74, .70, .835, .01, .45, 'wood'); mark('fx', -.74, .70, 0, .46)
    knob_vine(.20, .87, 3.10); socket(.006, .97, 3.0, 90, 2)
    box(.0, .05, 2.28, 2.32, 2.84, 3.24, 'chrome'); tube([(.09, 2.27, 2.80), (.09, 2.27, 3.28)], .014, 'led', 8)
    with at(.58, 0, 3.52, -82):  # the chair with the cane back
        for s in (-1, 1): beam((s * .20, 0, .22), (s * .18, .42, .19), .035, .04, 'wood'); beam((s * .21, 0, -.25), (s * .19, .45, -.19), .035, .045, 'wood'); beam((s * .19, .45, -.19), (s * .19, .84, -.27), .035, .045, 'wood')
        rbox(-.23, .23, .42, .455, -.22, .23, 'wood', .016, 3); beam((-.18, .38, .18), (.18, .38, .18), .02, .05, 'wood'); beam((-.18, .38, -.17), (.18, .38, -.17), .02, .05, 'wood')
        bk = lambda q, w: (q, .70 + w, -.250 - .12 * (w + .12) - .035 * math.cos(q * 6)); sup = lambda a, e: math.copysign(abs(math.cos(a)) ** e, math.cos(a)); sups = lambda a, e: math.copysign(abs(math.sin(a)) ** e, math.sin(a))
        tube([bk(.215 * sup(a, .5), .125 * sups(a, .5)) for a in [2 * pi * i / 40 for i in range(41)]], .024, 'wood', 8)
        for e in (1, -1): grid(lambda u, v: (lambda c: (c[0], c[1], c[2] + .004 * e))(bk((u - .5) * .41 * e, (v - .5) * .23)), 12, 4, 'cane', uv=lambda u, v: (u * .41 / .12, v * .23 / .12))
        mark('seat', -.23, .23, -.25, .23)
    tv(.43, 1.71, 4.13, 172, 32); beam((.10, 1.88, 4.15), (.42, 1.90, 4.13), .03, .05, 'black'); socket(.21, 1.38, D - .004, 180, 3)
    rug(.25, 2.75, 1.80, 3.05)
    # the long linen curtain, open where the door opens
    tube([(.42, 2.36, 4.17), (3.46, 2.36, 4.17)], .010, 'black', 8); curtain('x', 4.17, .47, 1.24, 2.345, m='sheer', wave=.05, folds=8); curtain('x', 4.17, 1.90, 3.42, 2.345, m='sheer', wave=.05, folds=8)
    for i in range(24):
        q = .52 + i * .125
        if not 1.22 < q < 1.92: box(q - .018, q + .018, 2.33, 2.385, 4.157, 4.183, 'sheer')
    [spot_black(x, LU, z) for x, z in ((1.15, 2.78), (1.17, 3.85), (2.55, 2.75), (2.5, 3.83))]
    for z in (1.68,): updown(.0, 3.53, z, 90); L['lamps'].append([.15, 3.64, z, 2.2, .06, 1, .60, .24, 'up'])
    socket(.006, 2.68 - .2, 1.55, 90)
    for z0, z1 in ((3.288, 3.988), (2.030, 2.777)): rbox(.0, .07, 2.315, 2.385, z0 - .03, z1 + .03, 'white', .01); tube([(.05, 2.32, z0 - .01), (.05, 1.15, z0 - .01)], .003, 'white', 4)
mirror('z', .006, 2.80, 3.27, 1.09, 2.25, 1)
with into('bed1', 'lm'):
    for a, b, y0 in ((.67, 2.42, .58), (.25, .62, .92), (2.49, 2.91, .92)): box(a, b, y0, 1.25, .02, .035, 'cane', only='S')
    for a, b in ((.25, .62), (2.49, 2.91)): box(a, b, .58, .88, .02, .035, 'wood', only='S')
# the corner counter with the kettle
with into('bed1', 'lm'): box(3.50, W - .001, .97, 1.045, BZ + .03, D - .001, 'counterwood'); box(3.20, 3.50, .97, 1.045, 3.87, D - .001, 'counterwood'); box(3.53, W - .001, .89, .97, BZ + .06, BZ + .09, 'counterwood'); box(3.23, 3.53, .88, .97, 3.90, 3.93, 'counterwood'); box(3.53, 3.56, .88, .97, BZ + .06, 3.93, 'counterwood')
with into('bed1'):
    rbox(3.21, 3.28, 0, .97, 3.88, 3.95, 'wood', .006); mark('fx', 3.50, W, BZ + .03, D); mark('fx', 3.20, 3.50, 3.87, D); top('counter', 3.50, W, 1.045, BZ + .03, D, 'counterwood'); top('counterb', 3.20, 3.50, 1.045, 3.87, D, 'counterwood')
    with at(3.42, 1.045, 4.10, 180):  # kettle in its basket
        for a in ((-.2, .2, -.13, -.115), (-.2, .2, .115, .13), (-.2, -.185, -.115, .115), (.185, .2, -.115, .115)): box(a[0], a[1], 0, .085, a[2], a[3], 'basket')
        box(-.19, .19, .004, .008, -.12, .12, 'basket', only='U'); lathe(.02, .01, 0, [(1e-4, 0), (.075, 0), (.066, .17), (.05, .185), (1e-4, .19)], 'black', 26); tube([(-.045, .175, 0), (-.11, .17, 0), (-.115, .06, 0), (-.07, .03, 0)], .011, 'black', 8); tube([(.08, .14, 0), (.11, .18, 0)], .014, 'black', 8, r2=.008)
    lotus(3.78, 1.045, 4.16, 5, .36)
    for x, z in ((3.80, 3.80), (3.76, 3.98)): box(x - .09, x + .09, 1.045, 1.06, z - .07, z + .07, 'wood'); lathe(x, 1.06, z, [(1e-4, 0), (.028, 0), (.022, .012), (.040, .035), (.046, .078), (.042, .078), (1e-4, .02)], 'cup', 20); tube([(x - .042, 1.12, z), (x - .066, 1.115, z), (x - .06, 1.09, z), (x - .04, 1.085, z)], .005, 'cup', 6)
    knob_vine(3.78, 1.045, 3.36, .065, .11); tube([(W - .05, 2.31, 3.28), (W - .05, 2.31, 4.18)], .008, 'black', 6); curtain('z', W - .05, 3.30, 4.14, 2.30, m='sheer', y0=1.06, wave=.022, folds=10)

# ---------- stairs: closed flight along the east wall, landing, open flight up to the loft ----------
RZ, GO, N0 = .2025, .2433, .67; X0, X1 = 3.63, BX - .005; ZL = N0 + 7 * GO
with into('bed1', 'lm'):
    for k in range(7):
        z = N0 + k * GO; y = RZ * (k + 1); box(X0 + .035, X1, y - RZ, y - .04, z + .02, z + .035, 'riser', only='N'); box(X0 + .005, X1, y - .04, y, z - .02, z + GO + .03, 'tread', skip='E')
    box(X0 - .01, X1, 1.58, 1.62, ZL - .02, BZ - .005, 'tread', skip='E'); box(X0 - .005, X1, 1.48, 1.58, ZL + .0, BZ - .005, 'black', skip='EU')
    face([(X0 + .03, 0, N0 + .02), (X0 + .03, 0, 1.95), (X0 + .03, 1.17, 1.95), (X0 + .03, .09, N0 + .02)][::-1], 'riser')   # panel under the lower flight
    box(X0 + .03, X1, 1.13, 1.17, 1.93, BZ - .01, 'wood', skip='E'); box(X0 + .05, X1, 0, 1.13, 1.95, BZ - .02, 'wood', skip='EUD')
    for k in range(4): x = X0 - .012 - .205 * k; y = 1.62 + .2254 * (k + 1); box(x - .235, x + .02, y - .045, y, ZL + .03, BZ - .02, 'tread')
with into('bed1'):
    beam((X0 - .005, -.02 + .10, N0 - .05), (X0 - .005, 1.62 - .12, ZL - .02), .035, .17, 'black')
    for z in (ZL + .05, BZ - .03): beam((X0 + .0, 1.50, z), (LX - .01, LF - .10, z), .035, .15, 'black')
    for a, b in ((1.99, 2.49), (2.51, 3.01)): box(X0 + .035, X0 + .049, .10, 1.10, a, b, 'wood'); sheet([(X0 + .03, .18, a + .07), (X0 + .03, .18, b - .07), (X0 + .03, 1.02, b - .07), (X0 + .03, 1.02, a + .07)], 'cane', (-1, 0, 0))
    def rail(p, q, h=.92, gap=.115, ends=True):
        """Black steel: square top bar, thin upright rods."""
        a, b = Vector(p), Vector(q); u = Vector((0, h, 0)); beam(tuple(a + u), tuple(b + u), .04, .05, 'black'); n = max(1, int((b - a).length / gap)); [tube([tuple(a + (b - a) * i / n), tuple(a + (b - a) * i / n + u)], .006, 'black', 4) for i in range(1, n)]; ends and [beam(tuple(c), tuple(c + u), .045, .045, 'black') for c in (a, b)]
    rail((X0 - .005, .20, N0 + .02), (X0 - .005, 1.62, ZL + .03), .93); rail((X0 - .0, 1.62, ZL + .03), (LX + .02, LF, ZL + .03), .90); rail((X0 - .0, 1.62, BZ - .03), (LX + .02, LF, BZ - .03), .90); rail((X0 + .02, 1.62, BZ - .03), (W, 1.62, BZ - .03), .9)
    for s in ([X0 - .01, X1, N0 - .02, ZL],): mark('steps', *s); BLOCK_ = L['plan'].pop(); L['plan'].append(['steps', *BLOCK_[1:]])
with into('loft'):
    rail((LX - .02, LF, LE + .03), (1.43, LF, LE + .03)); rail((1.43, LF, LE + .03), (.03, LF, LE + .03)); rail((LX + .02, LF, BZ + .06), (W - .03, LF, BZ + .06)); beam((0, LF - .01, LE + .03), (LX, LF - .01, LE + .03), .05, .03, 'black')

# ---------- loft bedroom ----------
with into('loft'), at(0, LF, 0):
    with at(0, 0, 3.47, 90): rbox(-.66, .66, .03, .22, .01, 2.03, 'wood', .012); bed(0, 0, 0, w=1.24, l=1.94, h=.47, headboard=0, cushions='knit', runner='runner', legs=False)
    lathe(.27, 0, 2.62, [(1e-4, 0), (.10, 0), (.02, .03), (.018, .46), (1e-4, .46)], 'black', 18); cyl(.27, .46, .49, 2.62, .19, 'counterwood', 30); mark('fx', .08, .46, 2.43, 2.81); socket(.006, .55, 2.72, 90, 2)
with into('loft'):
    for z in (2.88, 3.48): updown(.0, 3.53, z, 90); L['lamps'].append([.15, 3.64, z, 2.2, .06, 1, .60, .24, 'up'])
    lamp(XC, 4.5, 3.05, 6, .2, (1, .78, .52))
    pendant(XC, 3.05, RI - .3, 4.55, h=.34, r=.13, style='ball')

# ---------- veranda ----------
def armchair(x, z, ry):
    """Low teak chair with cane sides and pale cushions."""
    with at(x, VF, z, ry):
        for s in (-1, 1):
            beam((s * .33, 0, .36), (s * .33, .60, .28), .04, .05, 'teak'); beam((s * .33, 0, -.40), (s * .33, .34, -.27), .04, .05, 'teak'); beam((s * .33, .34, -.27), (s * .33, .80, -.44), .04, .05, 'teak'); beam((s * .33, .60, .33), (s * .33, .55, -.34), .065, .03, 'teak'); beam((s * .33, .27, .33), (s * .33, .25, -.30), .035, .06, 'teak')
            for e in (-1, 1): sheet([(s * .33 + e * .008, .29, .29), (s * .33 + e * .008, .28, -.28), (s * .33 + e * .008, .55, -.34), (s * .33 + e * .008, .59, .28)], 'cane', (e, 0, 0))
        for z_, y_ in ((.33, .27), (-.30, .25)): beam((-.32, y_, z_), (.32, y_, z_), .035, .06, 'teak')
        beam((-.32, .79, -.435), (.32, .79, -.435), .03, .05, 'teak'); rbox(-.305, .305, .29, .41, -.30, .36, 'linen', .035, 3)
        with at(0, .62, -.30, 0, -20): rbox(-.30, .30, -.22, .24, -.05, .06, 'linen', .035, 3)
        mark('seat', -.35, .35, -.42, .40)
with into('veranda'):
    armchair(1.02, 5.62, 52); armchair(3.02, 5.62, -52)
    with at(2.04, VF, 5.78):
        cyl(0, .50, .53, 0, .29, 'teak', 40)
        for k in range(3): a = k * 2.094 + .5; c, s = math.cos(a), math.sin(a); tube([(.19 * c - .035 * s, .50, .19 * s + .035 * c), (.22 * c, .0, .22 * s), (.19 * c + .035 * s, .50, .19 * s - .035 * c)], .006, 'black', 6)
        mark('fx', -.26, .26, -.26, .26); top('vtable', -.26, .26, .53, -.26, .26, 'wood'); lathe(0, .53, 0, [(1e-4, 0), (.035, 0), (.035, .09), (.015, .14), (.015, .17), (1e-4, .1)], 'bottle', 14); tube([(0, .6, 0), (.02, .8, 0), (.05, .9, .01)], .004, 'darkleaf', 5); [quad([(.02 + .012 * i, .74 + .035 * i, 0), (.06 + .012 * i, .80 + .035 * i, .03 * (-1) ** i), (.10 + .012 * i, .84 + .04 * i, .01), (.05 + .012 * i, .78 + .035 * i, -.01)], 'heli', (0, 1, 0)) for i in range(4)]; spike(0, .68, 0, 4, .22, .05, 'darkleaf', .7)
    pendant(2.0, 5.38, 2.44, 1.82, h=.28, r=.13, style='ball')
    updown(.0, 1.72, T1 + .001, 0); updown(4.13, 1.72, T1 + .001, 0)
    with flat(): box(.50, 3.36, VF, -.005, S0, S0 + .22, 'vtile', skip='D')
with into('balcony'):
    pendant(1.98, 5.9, RI - .3, 4.84, h=.66, r=.28, style='ball'); z = T1 + .03
    for x in (-.04, .68, 2.03, 3.38, 4.14): box(x, x + .06, 2.73, 3.58, z - .02, z + .025, 'beam')
    box(-.04, 4.20, 3.52, 3.58, z - .02, z + .025, 'beam'); box(-.04, 4.20, 2.73, 2.79, z - .02, z + .025, 'beam'); [sheet([(a, 2.79, z + e * .004), (b, 2.79, z + e * .004), (b, 3.52, z + e * .004), (a, 3.52, z + e * .004)], 'cane', (0, 0, e)) for a, b in ((.02, .68), (.74, 2.03), (2.09, 3.38), (3.44, 4.14)) for e in (1, -1)]
    for x in (.05, 1.4, 2.72, 4.05): beam((x, 2.72, T1 - .03), (x, 3.55, T1 - .03), .04, .04, 'black')
    beam((.02, 3.56, T1 - .03), (4.1, 3.56, T1 - .03), .04, .04, 'black'); beam((.02, 2.78, T1 - .03), (4.1, 2.78, T1 - .03), .04, .04, 'black')
    for x in (.73, 3.23): beam((x, 2.72, T1 - .03), (x, U(.73) - .3, T1 - .03), .07, .07, 'black')
with into('poolside'):
    updown(-WT, 2.0, 3.02, -90)
    with at(-WT - .02, 2.02, .78, -90): rbox(-.38, .38, .02, .54, .06, .34, 'plastic', .02); lathe(0, 0, 0, [(1e-4, 0)] * 2, 'grille', 8); [tube([(.11 + .2 * q * math.cos(a * pi / 10), .28 + .2 * q * math.sin(a * pi / 10), .345) for a in range(21)], .004, 'grille', 4) for q in (1, .75, .5, .25)]; [beam((s, .0, .0), (s, .0, .36), .03, .03, 'white') for s in (-.28, .28)]

# ---------- bathroom ----------
with into('bath', 'lm'):
    box(QE - .012, QE, 0, 2.6, -.15, QZ, 'patchwork', only='W'); box(5.75, QE, 2.4, 2.6, QZ - .012, QZ, 'marble', only='N'); box(QX - .0, QE, 0, 2.4, QZ - .012, QZ, 'marble', only='N'); box(QX - .012, QX, .93, 2.4, QZ, 1.95, 'pebble', only='W'); box(QX - .012, QX, .93, 1.87, 1.95, 2.40, 'pebble', only='W'); box(QX - .012, QX, .93, 2.4, 2.40, QS, 'pebble', only='W'); box(QX - .012, QX, 2.34, 2.4, 1.95, 2.40, 'pebble', only='W'); box(BX + WT, QX, .93, 2.4, QS - .03, QS, 'rock', only='NU'); box(5.89, QE, 0, .006, -.15, QZ, 'showerfloor', only='U'); box(5.55, QE, .0, 2.4, -.15, -.138, 'marble', only='S')
    box(5.37, 5.89, .72, .80, -.149, .97, 'granite', skip='N'); box(5.39, 5.40, .05, .72, -.149, .83, 'dark', only='W'); box(5.385, 5.89, 0, .72, .83, .955, 'marble', skip='UD'); box(5.89 - .01, 5.89, 0, .72, -.149, .83, 'marble', only='E')
with into('bath'):
    for a, b in ((-.12, .33), (.35, .80)): [box(5.372, 5.392, y0, y1, p, q, 'dark') for p, q, y0, y1 in ((a, a + .05, .08, .69), (b - .05, b, .08, .69), (a + .05, b - .05, .08, .15), (a + .05, b - .05, .62, .69))]; sheet([(5.382, .15, a + .05), (5.382, .15, b - .05), (5.382, .62, b - .05), (5.382, .62, a + .05)], 'cane', (-1, 0, 0)); box(5.355, 5.372, .36, .52, b - .035, b - .022, 'steel')
    with at(5.63, .80, .36): tube([(.215, 0, 0), (.215, .20, 0), (.18, .24, 0), (.08, .235, 0)], .015, 'chrome', 10); cyl(.215, .22, .25, 0, .02, 'chrome', 14)
    for q in (.70, .78): 
        with at(5.58, .835, q, 90): tube([(0, 0, -.09), (0, 0, .09)], .035, 'bedding', 12)
    mark('fx', 5.37, 5.89, -.15, .97); top('vanity', 5.37, 5.89, .80, -.149, .97, 'granite'); toilet(4.98, QS - .03, 180)
    lathe(5.36, 0, 2.06, [(1e-4, 0), (.10, 0), (.13, .16), (.125, .27), (.115, .27), (1e-4, .22)], 'basket', 24); spike(5.36, .24, 2.06, 13, .34, .10, 'darkleaf', .95); mark('plant', 5.24, 5.48, 1.94, 2.18)
    tube([(QX - .03, .84, 2.20), (QX - .05, .80, 2.20), (QX - .05, .25, 2.22)], .010, 'black', 8); tube([(QX - .03, .86, 2.20), (QX - .03, .78, 2.20)], .017, 'black', 8)
    with at(QE - .012, 0, .85, -90):  # black shower
        tube([(0, .85, .04), (0, 2.14, .04), (0, 2.16, .08), (0, 2.16, .36)], .012, 'showerblack', 8); rbox(-.12, .12, 2.12, 2.135, .25, .49, 'showerblack', .005); rbox(-.14, .14, .84, .89, .015, .07, 'showerblack', .012); rbox(-.13, -.07, 1.42, 1.66, .07, .09, 'showerblack', .01); tube([(-.10, 1.42, .07), (-.16, .9, .09), (-.05, .7, .08), (0, .85, .06)], .007, 'showerblack', 6); rbox(-.025, .025, 1.44, 1.50, .02, .07, 'showerblack', .005)
    for i, x in enumerate((6.66, 6.42, 6.18, 5.96, 5.78)): r = .056 + .010 * (i % 3); tube([(x + .02 * math.sin(i * 3 + k), 2.34 + .015 * math.sin(k * 1.7 + i), -.14 + k * (QZ + .12) / 6) for k in range(7)], r, 'log', 12)
    spot_black(5.0, 2.4, 2.05); beam((5.89, .80, 1.0), (5.89, 2.3, 1.0), .012, .02, 'black')
with into('bath', 'lm'), at(5.63, .80, .36): [box(*q, 'ceramic', skip='D') for q in ((-.17, .17, 0, .03, -.235, .235), (-.185, -.17, 0, .135, -.25, .25), (.17, .185, 0, .135, -.25, .25), (-.17, .17, 0, .135, -.25, -.235), (-.17, .17, 0, .135, .235, .25))]
glass_screen('z', 5.89, -.15, 1.0, 2.3, .80); lamp(5.0, 2.28, 1.9, 14); lamp(5.3, 2.3, .6, 10)
[lamp(x, .13, z, w, .25, (1, .70, .34)) for x, z, w in ((.72, .5, 3), (.72, 1.5, 3), (1.2, 1.86, 3.2), (2.0, 1.86, 3.2), (2.46, 1.5, 3.2), (2.46, .5, 3.2))]; [lamp(x, y, .16, 2.6, .2, (1, .72, .38)) for x, y in ((.5, 3.15), (1.3, 2.85), (2.1, 2.4), (2.8, 1.75))]; [lamp(x, 1.14, .22, 1.6, .12, (1, .74, .42)) for x in (.44, 2.97)]; [lamp(x, 2.5, z, 3, .08) for x, z in ((1.15, 2.78), (1.17, 3.85), (2.55, 2.75), (2.5, 3.83))]

# ---------- pool side ----------
with into('poolside', 'lm'):
    bx, r, zf, zb = -2.5, 1.25, -.05, -.74; top_ = [(bx + r * math.cos(a), 1.16 + 1.10 * math.sin(a)) for a in [pi * k / 16 for k in range(17)]]; inn = [(bx + (r - .13) * math.cos(a), 1.16 + .97 * math.sin(a)) for a in [pi * k / 16 for k in range(17)]]
    for p, q, s, t in zip(top_, top_[1:], inn, inn[1:]): quad([(*p, zf), (*q, zf), (*t, zf), (*s, zf)], 'pillar', (0, 0, 1)); quad([(*p, zf), (*q, zf), (*q, zb), (*p, zb)], 'pillar', (p[0] - bx, p[1] - 1.1, 0)); quad([(*s, zf), (*t, zf), (*t, zb + .02), (*s, zb + .02)], 'pillar', (bx - s[0], .9 - s[1], 0))
    for s in (-1, 1): box(bx + s * r, bx + s * (r - .13), PL, 1.17, zb, zf, 'pillar', skip='DUN')
    box(bx - r + .1, bx + r - .1, .32, .42, zb + .02, zf - .02, 'pillar', skip='N'); box(bx - r + .1, bx + r - .1, PL, .32, zb + .2, zb + .22, 'pillar', only='S'); mark('fx', bx - r, bx + r, zb, zf)
    for p, q in zip(inn, inn[1:]): quad([(p[0], .42, zb + .04), (q[0], .42, zb + .04), (*q, zb + .04), (*p, zb + .04)], 'benchstone', (0, 0, 1))
with into('poolside'):
    for p, q in zip(inn[3:-3], inn[4:-3]): beam((p[0], p[1] - .02, zb + .10), (q[0], q[1] - .02, zb + .10), .02, .015, 'led')
    for s in (-1, 1):
        with at(bx + s * .92, .60, zb + .22, -s * 12, -18, s * 10): pillow(.38, .36, .13, 'linen')
def sunbed(x, z, ry):
    """Heavy slatted lounger with the back part raised."""
    with at(x, PL, z, ry):
        for s in (-1, 1): box(s * .33 - .025, s * .33 + .025, .22, .32, .05, 2.05, 'bench'); [box(s * .33 - .035, s * .33 + .035, 0, .23, q, q + .07, 'bench') for q in (.25, 1.85)]
        for k in range(12): box(-.35, .35, .32, .345, .72 + k * .112, .80 + k * .112, 'bench')
        with at(0, .33, .70, 0, 24):
            for k in range(6): box(-.33, .33, 0, .025, -.10 - k * .112, -.02 - k * .112, 'bench')
            [box(s * .29 - .02, s * .29 + .02, -.04, 0, -.68, 0, 'bench') for s in (-1, 1)]
        mark('seat', -.35, .35, 0, 2.05)
with into('poolside'):
    sunbed(-8.45, 2.75, 78); sunbed(-8.55, 4.10, 78)
    # black spiral stair at the far end of the deck
    cx, cz = -10.9, 3.2; cyl(cx, PL, 3.9, cz, .05, 'black', 14)
    for k in range(13): a = 1.2 + k * .42; y = PL + .23 * (k + 1); c, s = math.cos(a), math.sin(a); quad([(cx, y, cz), (cx + .8 * math.cos(a - .2), y, cz + .8 * math.sin(a - .2)), (cx + .8 * math.cos(a + .24), y, cz + .8 * math.sin(a + .24)), (cx + .02, y, cz + .02)], 'tread', (0, 1, 0)); quad([(cx, y - .035, cz), (cx + .8 * math.cos(a - .2), y - .035, cz + .8 * math.sin(a - .2)), (cx + .8 * math.cos(a + .24), y - .035, cz + .8 * math.sin(a + .24)), (cx + .02, y - .035, cz + .02)], 'tread', (0, -1, 0)); tube([(cx + .78 * c, y, cz + .78 * s), (cx + .78 * c, y + .9, cz + .78 * s)], .009, 'black', 5)
    tube([(cx + .78 * math.cos(1.2 + k * .21), PL + 1.13 + .115 * k, cz + .78 * math.sin(1.2 + k * .21)) for k in range(25)], .018, 'black', 7); mark('fx', cx - .8, cx + .8, cz - .8, cz + .8)
# the wall that folds round the deck
FW = [(-4.9, -.85), (-6.4, 1.35), (-7.5, .55), (-9.6, 1.9), (-13.6, 1.9)]
with into('poolside', 'lm'):
    for (xa, za), (xb, zb_) in zip(FW, FW[1:]): n = (zb_ - za, 0, xa - xb); n = n if n[2] > 0 or abs(n[0]) < 1e-6 else tuple(-q for q in n); quad([(xa, PL, za), (xb, PL, zb_), (xb, 1.45, zb_), (xa, 1.45, za)], 'boundary', n, [(0, 0), (1.5, 0), (1.5, 1.65), (0, 1.65)]); d = Vector((xb - xa, 0, zb_ - za)).normalized(); o = Vector((d.z, 0, -d.x)) * .18 * (1 if d.x < 0 else -1); quad([(xa, 1.45, za), (xb, 1.45, zb_), (xb + o.x, 1.45, zb_ - abs(o.z)), (xa + o.x, 1.45, za - abs(o.z))], 'boundary', (0, 1, 0))
    face([(-6.3, PL + .004, 1.45), (-4.72, PL + .004, 1.85), (-4.72, PL + .004, -.7), (-5.0, PL + .004, -.7)], 'crazy'); face([(x, GR + .006, z) for x, z in ((-4.2, 11.1), (2.4, 11.1), (2.0, 10.1), (1.1, 8.9), (.5, 8.1), (-.1, 8.0), (-.5, 8.7), (-.86, 9.74), (-4.2, 9.74))], 'gravel')
for (xa, za), (xb, zb_) in zip(FW, FW[1:]):
    for k in range(8): x, z = xa + (xb - xa) * (k + .5) / 8, za + (zb_ - za) * (k + .5) / 8; BLOCK.append([x - abs(xb - xa) / 16 - .02, x + abs(xb - xa) / 16 + .02, z - 1.6, z + .08, PL - .3, PL + .3])

# ---------- restaurant (shared) ----------
def teak(x, z, ry, fill='cane'):
    """Chandigarh-style armchair, back and seat in cane or slats."""
    with at(x, PL, z, ry):
        for s in (-1, 1): beam((s * .27, 0, .22), (s * .27, .62, .02), .035, .05, 'bench'); beam((s * .27, 0, -.30), (s * .27, .62, .02), .035, .05, 'bench'); beam((s * .27, .62, .28), (s * .27, .62, -.24), .05, .03, 'bench'); beam((s * .24, .36, -.16), (s * .24, .82, -.34), .035, .04, 'bench')
        sheet([(-.24, .42, .24), (.24, .42, .24), (.24, .37, -.18), (-.24, .37, -.18)], fill, (0, 1, 0)); beam((-.25, .40, .24), (.25, .40, .24), .04, .04, 'bench')
        for e in (-1, 1): sheet([(-.23, .50, -.22 + .006 * e), (.23, .50, -.22 + .006 * e), (.23, .80, -.335 + .006 * e), (-.23, .80, -.335 + .006 * e)], fill, (0, 0, e))
        beam((-.25, .81, -.335), (.25, .81, -.335), .03, .04, 'bench'); beam((-.25, .50, -.215), (.25, .50, -.215), .03, .035, 'bench'); mark('seat', -.28, .28, -.34, .26)
with into('dining', 'lm'):
    box(-12.75, -12.65, PL, 2.40, 7.95, 11.19, 'post', skip='D'); box(-12.6, -12.03, PL, .95, 9.95, 11.15, 'teak', skip='D'); box(-12.62, -11.95, .95, 1.0, 9.9, 11.18, 'teak'); box(-12.65, -12.63, PL + .05, 1.95, 8.35, 9.15, 'dark', only='E')
    for k in range(5): box(-12.66, -12.40, .1 + .42 * k, .13 + .42 * k, 9.3, 9.85, 'post', skip='W')
    box(-12.9, -9.72, PL, 1.0, 5.45, 5.60, 'niche', skip='D'); box(-12.9, -9.72, 1.0, 1.05, 5.35, 5.78, 'counterwood'); box(-13.0, -12.9, PL, 1.7, 5.45, 11.2, 'wall', skip='D')
with into('dining'):
    for x, z in ((-6.35, 5.75), (-9.6, 5.75), (-12.6, 7.85), (-6.35, 9.6)): box(x - .13, x + .13, PL, 2.65, z - .13, z + .13, 'post', skip='DU'); mark('fx', x - .13, x + .13, z - .13, z + .13); [beam((x + a * .1, 1.95, z + b * .1), (x + a * .62, 2.42, z + b * .62), .10, .11, 'post') for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if z + b * .6 > 5.7 or b == 0]
    for a, b in (((-12.9, 5.75), (-5.6, 5.75)), ((-12.9, 8.05), (-5.6, 8.05)), ((-9.6, 4.3), (-9.6, 11.2)), ((-6.35, 4.3), (-6.35, 11.2)), ((-12.9, 11.05), (-5.6, 11.05))): beam((a[0], 2.53, a[1]), (b[0], 2.53, b[1]), .2, .22, 'post')
    sheet([(-12.02, PL + .06, 9.95), (-12.02, PL + .06, 11.1), (-12.02, .9, 11.1), (-12.02, .9, 9.95)], 'cane', (1, 0, 0)); [box(-12.03, -12.0, PL, .95, z - .03, z + .03, 'teak') for z in (9.95, 10.53, 11.1)]; mark('fx', -12.62, -11.95, 9.3, 11.15)
    with at(0, PL, 0): table(-7.43, 7.55, 0, .78, .78, .75, m='teak'); table(-10.15, 7.95, 35, .95, .95, .75, m='teak'); table(-9.7, 10.25, 12, 1.0, .85, .75, m='teak')
    for x, z, r_, f in ((-8.2, 7.5, 90, 'cane'), (-7.43, 8.35, 180, 'cane'), (-7.43, 6.72, 0, 'cane'), (-10.7, 7.55, 55, 'bench'), (-9.55, 8.4, -125, 'bench'), (-10.6, 8.6, 145, 'bench'), (-9.65, 7.3, -35, 'bench'), (-10.6, 10.1, 100, 'cane'), (-8.8, 10.4, -80, 'cane')): teak(x, z, r_, f)
    with at(0, 0, 11.19): picture(-10.2, 1.95, -.005, 180, .80, 1.05, 'leaf1'); picture(-11.55, 1.95, -.005, 180, .80, 1.05, 'leaf2')
    fan(-9.0, 7.6, 2.65, drop=.34); beam((-10.8, 2.5, 10.2), (-8.6, 2.5, 10.2), .03, .03, 'black'); [cyl(x, 2.34, 2.47, 10.2, .035, 'black', 14) for x in (-10.5, -9.9, -9.3, -8.8)]
    for x, z in ((-7.3, 7.4), (-8.4, 8.5), (-10.4, 7.2), (-10.8, 9.6), (-8.2, 6.4)): tube([(x, 2.1, z), (x, 2.65, z)], .004, 'black', 5); cyl(x, 2.06, 2.12, z, .02, 'black', 12); lathe(x, 1.95, z, [(1e-4, 0), (.032, .012), (.042, .05), (.03, .085), (.015, .11)], 'led', 16)
# the storey above it: rail, doors, roof
with into('poolside'):
    rail((-5.56, 2.95, 4.26), (-5.56, 2.95, 11.1), .95, .12); rail((-12.8, 2.95, 4.26), (-5.56, 2.95, 4.26), .95, .12)
    for z in (6.5, 8.6): box(-6.995, -6.95, 2.96, 5.1, z, z + 1.5, 'dark', only='E'); [box(-6.949, -6.94, 3.1, 5.0, z + a, z + a + .6, 'curtain', only='E') for a in (.1, .8)]
with into('poolside', 'lm'):
    f = lambda x: 5.15 + 1.0 * (-5.9 - x); slope(-5.9, -9.6, 4.9, 11.3, f, 'plank', False); slope(-5.9, -9.6, 4.9, 11.3, lambda x: f(x) + .16, 'rooftile', True); slope(-13.0, -9.6, 4.9, 11.3, lambda x: 8.85 - 1.0 * (-9.6 - x), 'rooftile', True); face([(-7.0, 5.7, 5.7), (-9.6, 8.8, 5.7), (-12.9, 5.7, 5.7)], 'stucco')
with into('poolside'): beam((-5.9, 5.22, 4.9), (-5.9, 5.22, 11.3), .08, .2, 'black'); beam((-5.9, 5.24, 4.9), (-9.6, 8.94, 4.9), .05, .24, 'black')
# ---------- second cabana and the gate, seen from the garden ----------
gable(10.0, 6.5, 7.35, 2.3, 12.65, 2.3, -.5, 4.35, 'garden')
with into('garden', 'lm'): face([(8.2, 3.4, 3.4), (11.8, 3.4, 3.4), (10.0, 6.3, 3.4)], 'stucco'); quad([(12.49, .0, 5.0), (12.49, .0, 8.5), (12.49, 1.75, 8.5), (12.49, 1.75, 5.0)], 'post', (-1, 0, 0)); box(12.3, 12.6, GR, 0, 4.9, 8.6, 'plinth')
with into('garden'):
    for a, b, y0, y1 in ((8.5, 9.3, .1, 2.2), (10.2, 11.1, 0, 2.3), (9.55, 10.45, 2.9, 4.8)): box(a, b, y0, y1, 3.4, 3.44, 'dark', only='SEW'); box(a + .08, b - .08, y0 + .1, y1 - .08, 3.441, 3.45, 'curtain', only='S')
    box(9.35, 10.65, 2.78, 2.86, 3.4, 4.1, 'black'); [rail(p, q, .9, .11) for p, q in (((9.37, 2.86, 4.08), (10.63, 2.86, 4.08)), ((9.37, 2.86, 3.45), (9.37, 2.86, 4.08)), ((10.63, 2.86, 3.45), (10.63, 2.86, 4.08)))]; pendant(10.0, 3.95, 6.1, 4.9, h=.5, r=.2, style='ball')
    for z in (5.0, 5.85, 6.72, 7.6, 8.45): beam((12.45, GR, z), (12.45, 2.35, z), .06, .08, 'black')
    for y in (1.75, .95, .05): beam((12.45, y, 5.0), (12.45, y, 8.5), .05, .05, 'black')
    for a, b in ((11.9, 12.7), (13.4, 12.7)): quad([(a, 2.45, 4.6), (b, 2.95, 4.6), (b, 2.95, 8.9), (a, 2.45, 8.9)], 'rooftile', (0, 1, 0)); quad([(a, 2.42, 4.6), (b, 2.92, 4.6), (b, 2.92, 8.9), (a, 2.42, 8.9)], 'plank', (0, -1, 0))

# ---------- plants ----------
bed_of('broad', 'poolside', -.80, -.30, .9, 5.9, GR, per_m2=3.6, h=1.3); bed_of('broad', 'veranda', 4.5, 5.2, 4.6, 6.3, GR, per_m2=5, h=.9); bed_of('ginger', 'garden', 4.95, 7.3, 3.5, 4.15, .05, per_m2=6, h=1.5); bed_of('broad', 'garden', 5.0, 6.6, 4.5, 5.1, GR, per_m2=3, h=.6)
bed_of('heliconia', 'poolside', -4.55, -3.85, -.68, -.1, PL, per_m2=12, h=2.3); bed_of('heliconia', 'poolside', -1.18, -.55, -.68, -.15, PL, per_m2=12, h=2.1); bed_of('broad', 'poolside', -5.1, -4.72, -.3, .5, PL, per_m2=7, h=.6)
bed_of('broad', 'poolside', -9.5, -7.9, 1.55, 2.0, PL, per_m2=4, h=.7); bed_of('fern', 'poolside', -5.7, -4.95, 2.85, 3.5, PL, per_m2=7, h=.55)
bed_of('heliconia', 'garden', -2.2, 11.6, 10.5, 11.1, GR, per_m2=4.5, h=2.4); bed_of('ginger', 'garden', .5, 11.6, 10.0, 10.5, GR, per_m2=4, h=1.5); bed_of('broad', 'garden', 8.0, 11.9, 4.2, 4.8, GR, per_m2=4, h=1.0); bed_of('ginger', 'garden', 12.0, 12.4, 8.7, 10.4, GR, per_m2=5, h=1.4)
lawn('garden', -.87, 1.0, TE + .05, 7.9, GR); lawn('garden', 1.0, 6.4, TE + .05, 9.0, GR); lawn('garden', 2.2, 6.4, 9.0, 9.95, GR); lawn('garden', -.87, -.2, S0, TE, GR)
palm('garden', 1.6, 10.6, GR, 5.2, 2.3); palm('garden', 6.8, 10.7, GR, 4.4, 2.1); tree('garden', 4.4, 11.9, GR, 5.0, 1.7); tree('garden', 10.2, 11.9, GR, 5.2, 1.8); tree('garden', -2.0, 12.3, GR, 4.6, 1.5)
bed_of('ginger', 'garden', 5.9, 6.5, 4.5, 5.1, GR, per_m2=6, h=1.2); tree('garden', -13.4, 6.9, PL, 4.6, 1.5)
with into('poolside'): frangipani(-5.28, 3.25, PL, 2.9, 4)
with into('garden'): frangipani(-.25, 7.35, GR, 1.9, 11, 1)
with into('dining'): tube([(-12.75, PL, 6.5), (-12.7, .6, 6.4), (-12.85, 1.5, 6.7), (-12.7, 2.6, 6.5)], .13, 'bark', 12, r2=.09); tube([(-12.85, 1.4, 6.7), (-13.1, 2.1, 7.2), (-13.2, 2.7, 7.4)], .07, 'bark', 9); mark('fx', -12.95, -12.5, 6.3, 6.8)
for x, z, h, r_ in ((-12, -3.2, 7, 2.6), (-8.4, -3.0, 6.2, 2.4), (-5.0, -3.4, 7.0, 2.6), (-1.6, -3.1, 6.0, 2.2), (1.8, -3.5, 7.2, 2.5)): tree('garden', x, z, GR, h, r_)
palm('garden', -6.6, -4.6, GR, 8.2, 2.4, seen='far'); palm('garden', 15.2, 3.0, GR, 7.0, 2.3, seen='far'); around('trees', gap=6, y=GR)
leafshade((1.2, VF, 6.1), (1, 0, .3)); leafshade((-.18, 1.3, 2.4), (0, -.4, 1))

# ---------- stops in the room bar ----------
L['start'] = 'bedside'  # the tour opens on the bed under the arch
spot('bed1', 'Ground-floor bedroom', 3.30, .62, 129, -5); spot('bedside', 'Bed and desk', 3.05, 3.42, 49, -3)
spot('loft', 'Loft bedroom', 2.62, 2.68, 120, -13, y=LF, fov=74); spot('balcony', 'Balcony', 2.0, 5.25, 168, -12, y=LF)
spot('bath', 'Bathroom', 4.66, .36, 232, -11, fov=78); spot('veranda', 'Veranda', 2.05, 9.3, 2, 6, y=GR)
spot('pool', 'Pool', -4.95, 10.35, 311, -3, y=PL); spot('deck', 'Pool deck', -5.6, 7.4, 348, -7, y=PL); spot('garden', 'Garden', 7.6, 9.2, 58, 5, y=GR); spot('dining', 'Restaurant', -6.45, 7.0, 104, -4, y=PL)
finish()
