"""Versão VERTICAL 9:16 (1080x1920) do teste aquarela: página de livro em pé.
Topo: marcador do capítulo + referência em letra de mão. Meio: a ilustração numa "prancha" com bordas
pintadas (a câmera passeia por ela). Embaixo: legenda em 2 linhas sobre o papel. Cartões refeitos em pé.
Reaproveita a linha do tempo, os textos e a pintura da cruz do render.py (16:9).
Uso: python render_v.py [ini fim]   (quadros em $W/qv/%05d.jpg)"""
import os, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw
import render as R
import linha as L
eio = R.eio; ss = R.ss
WV, HV = 1080, 1920; FPS = 30
OUT = R.WK + "/qv"; os.makedirs(OUT, exist_ok=True)
PX, PY, PW, PH = 36, 250, 1008, 1120          # a prancha da ilustração
INK, SEPIA, VERM, PAPEL_C = R.INK, R.SEPIA, R.VERM, R.PAPEL_C

def fbm(h, w, seed): return R.fbm(h, w, 5, seed)
YV, XV = np.mgrid[0:HV, 0:WV].astype(np.float32)
def papel_v():
    p = cv2.resize(R.PAPEL, (HV, WV)).transpose(1, 0, 2).copy()   # o mesmo papel, girado
    return p
PAPEL = papel_v(); TEX = (PAPEL.mean(2) / PAPEL.mean())[..., None] ** 0.8
NZ = [fbm(HV, WV, s) for s in (21, 22, 23)]
F = {"wipe": XV / WV * 0.78 + NZ[0] * 0.22,
     "bloom": np.hypot((XV - WV / 2) / HV, (YV - HV / 2) / HV) * 1.6 + NZ[1] * 0.30,
     "mist": (1 - YV / HV) * 0.72 + NZ[2] * 0.28}
FR = {k: (float(v.min()) - 0.03, float(v.max()) + 0.03) for k, v in F.items()}
def mascara(kind, p):
    f = F[kind]; lo, hi = FR[kind]; q = lo + (hi - lo) * p
    return np.clip((q - f) / 0.03, 0, 1), np.exp(-((f - q) / 0.014) ** 2) * (f < q + 0.01)
# bordas pintadas da prancha
YP, XP = np.mgrid[0:PH, 0:PW].astype(np.float32)
_nz = fbm(PH, PW, 31)
_d = np.minimum.reduce([XP, PW - XP, YP, PH - YP]) / 45
AP = np.clip(_d + (_nz - 0.5) * 1.3, 0, 1)[..., None].astype(np.float32)

def camv(im, z, cx, cy):
    ih, iw = im.shape[:2]; s = z * PH / ih
    fw = PW / (s * iw); fh = PH / (s * ih)
    cx = min(max(cx, fw / 2), 1 - fw / 2); cy = min(max(cy, fh / 2), 1 - fh / 2)
    M = np.float32([[s, 0, PW / 2 - s * cx * iw], [0, s, PH / 2 - s * cy * ih]])
    return cv2.warpAffine(im, M, (PW, PH), flags=cv2.INTER_AREA if s < 0.7 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
CAMV = {1: ((1.00, .50, .50), (1.10, .50, .42)),
        3: ((1.30, .56, .74), (1.06, .56, .42)),
        6: ((1.05, .26, .52), (1.05, .72, .48)),
        7: ((1.25, .22, .36), (1.00, .40, .50)),
        8: ((1.00, .34, .50), (1.10, .62, .40)),
        9: ((1.00, .45, .50), (1.15, .47, .52)),
        10: ((1.08, .80, .42), (1.08, .28, .46)),
        11: ((1.00, .45, .50), (1.12, .42, .44))}

# ---------- texto (limites pelo tamanho do quadro) ----------
def _blend(fr, a, x, y, cor):
    H, W = fr.shape[:2]; h, w = a.shape; x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    aa = a[y0 - y:y1 - y, x0 - x:x1 - x][..., None]; reg = fr[y0:y1, x0:x1]; reg *= (1 - aa); reg += aa * cor
def poe(fr, a, x, y, cor, alfa=1.0, revel=1.0, halo=0.0, centro=False):
    h, w = a.shape
    if centro: x = int(x - w / 2)
    x, y = int(x), int(y)
    if revel < 1:
        xs = np.arange(w, dtype=np.float32); a = a * np.clip((revel * (w + 40) - xs) / 40, 0, 1)[None, :]
    if halo > 0:
        pad = 30; hb = np.zeros((h + 2 * pad, w + 2 * pad), np.float32); hb[pad:pad + h, pad:pad + w] = a
        hb = cv2.GaussianBlur(cv2.dilate(hb, np.ones((9, 9), np.uint8)), (0, 0), 12); hb = np.clip(hb * 1.6, 0, 1) * halo * alfa
        _blend(fr, hb, x - pad, y - pad, PAPEL_C)
    _blend(fr, a * alfa, x, y, cor)
T = R.texto
def mancha(fr, cx, cy, rx, ry, cor, p, seed=0, forca=0.35):
    d = np.hypot((XV - cx) / rx, (YV - cy) / ry) + (NZ[seed % 3] - 0.5) * 0.55
    R.pinta(fr, (np.clip((p * 1.1 - d) / 0.08, 0, 1) * forca).astype(np.float32), cor)
def pontos(fr, cx, y, feitos, piscando=None, t=0.0, prog=1.0, gap=62):
    for i in range(12):
        if i / 12 > prog: continue
        x = cx + (i - 5.5) * gap
        cv2.circle(fr, (int(x), int(y)), 13, tuple(float(v) for v in SEPIA * 0.9 + 0.1), 2, cv2.LINE_AA)
        if i < feitos or (piscando == i and math.sin(t * 5) > -0.2):
            cv2.circle(fr, (int(x), int(y)), 9, tuple(float(v) for v in VERM), -1, cv2.LINE_AA)

# ---------- cenas ----------
def prancha(fr, pl):
    reg = fr[PY:PY + PH, PX:PX + PW]; reg *= (1 - AP); reg += pl * AP
def poeira(pl, t, k, forca=1.0):
    r = np.random.default_rng(100 + k); n = 30
    x0 = r.random(n) * PW; y0 = r.random(n) * PH; vx = (r.random(n) - 0.3) * 12; vy = -(r.random(n) * 9 + 4)
    sz = r.random(n) * 2.5 + 1.2; ph = r.random(n) * 6.28
    lay = np.zeros((PH // 2, PW // 2), np.float32)
    for i in range(n):
        x = (x0[i] + vx[i] * t) % PW; y = (y0[i] + vy[i] * t) % PH
        cv2.circle(lay, (int(x / 2), int(y / 2)), int(sz[i]), float(0.5 + 0.5 * math.sin(t * 1.3 + ph[i])), -1, cv2.LINE_AA)
    pl += cv2.resize(cv2.GaussianBlur(lay, (0, 0), 1.2), (PW, PH))[..., None] * np.array([1.0, 0.88, 0.62], np.float32) * 0.22 * forca
def cena_img(t, c, k):
    s = t - c["ini"]; D = c["fim"] - c["ini"]; u = eio(s / D)
    (z0, x0, y0), (z1, x1, y1) = CAMV[k]
    pl = camv(R.img(c["img"]), z0 + (z1 - z0) * u, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)
    if k == 3:
        fl = 0.05 * math.sin(t * 9.1) + 0.035 * math.sin(t * 15.7 + 1) + 0.02 * math.sin(t * 23.3)
        pl *= (1 + fl * ss(0.45, 1.0, YP / PH)[..., None] * np.array([1.0, 0.7, 0.3], np.float32))
    if k == 8:
        tf = L.acha(8, "senhor")
        f = sum(math.exp(-((t - (tf + d)) / 0.05) ** 2) * g for d, g in ((0, 1.0), (0.22, 0.6), (0.5, 0.35)))
        if f > 0.01: pl = pl + f * 0.30 * np.array([0.85, 0.9, 1.0], np.float32)
    if k == 11:
        tp = L.acha(11, "paz"); g = 0.10 + 0.22 * eio((t - tp + 2.0) / 3.0)
        luz = np.exp(-(((XP - PW * 0.45) / 500) ** 2 + ((YP + 80) / 560) ** 2))
        pl = pl + luz[..., None] * g * np.array([1.0, 0.82, 0.5], np.float32)
    if k == 10:
        te = L.acha(10, "mandou"); d = 0.12 * eio((t - te) / 1.5)
        vin = ((XP - PW / 2) / (PW / 2)) ** 2 + ((YP - PH / 2) / (PH / 2)) ** 2
        pl *= (1 - d * np.clip(vin, 0, 1.4))[..., None]
    if k in (1, 7, 9, 11, 3): poeira(pl, t, k, 1.0 if k != 3 else 1.6)
    fr = PAPEL.copy(); prancha(fr, pl); return fr
def cena_cruz(t, c, k):
    f16 = R.cena_cruz(t, c, k)                  # pintura 16:9 (papel + céu + monte + cruz)
    cw = int(1080 * PW / PH); x0 = 960 - cw // 2
    pl = cv2.resize(f16[:, x0:x0 + cw], (PW, PH), interpolation=cv2.INTER_AREA)
    fr = PAPEL.copy(); prancha(fr, pl / R.TEX.mean()); return fr
def cena_titulo(t, c, k):
    s = t - c["ini"]; fr = PAPEL.copy()
    mancha(fr, 540, 900, 520, 400, np.array([0.86, 0.64, 0.38], np.float32), eio((s - 0.2) / 1.4), 1, 0.42)
    w1 = L.acha(4, "como")
    poe(fr, T("uma história em capítulos", "Caveat.ttf", 64, 500), 540, 600, SEPIA, revel=eio((s - 0.9) / 1.0), centro=True)
    poe(fr, T("COMO TERMINOU", "Cormorant.ttf", 100, 700, 3), 540, 700, INK, revel=eio((t - w1 + 0.2) / 0.9), centro=True)
    poe(fr, T("A VIDA DE CADA", "Cormorant.ttf", 100, 700, 3), 540, 840, INK, revel=eio((t - w1 - 0.5) / 0.9), centro=True)
    poe(fr, T("APÓSTOLO", "Cormorant.ttf", 150, 700, 6), 540, 975, VERM, revel=eio((t - w1 - 1.2) / 0.9), centro=True)
    pontos(fr, 540, 1290, 0, prog=eio((t - w1 - 2.0) / 0.8))
    poe(fr, T("FIRE & GRACE", "IBMPlexMono-Regular.ttf", 30, None, 10), 540, 1640, SEPIA, alfa=0.8 * eio((s - 1.5) / 0.8), centro=True)
    return fr * TEX
def cena_capitulo(t, c, k):
    fr = PAPEL.copy(); ts = L.acha(5, "capítulo"); tn = L.acha(5, "tiago")
    ps = eio((t - ts + 0.1) / 0.35)
    if ps > 0:
        e = 1 + 0.18 * (1 - ps); mancha(fr, 540, 640, 110 * e, 110 * e, VERM, 1.0, 2, 0.85 * ps)
        poe(fr, T("I", "Cormorant.ttf", 170, 700), 540, 515, PAPEL_C, alfa=ps, centro=True)
    poe(fr, T("CAPÍTULO 1", "IBMPlexMono-Regular.ttf", 38, None, 12), 540, 800, SEPIA, alfa=eio((t - ts) / 0.6), centro=True)
    poe(fr, T("Tiago", "CormorantItalic.ttf", 220, 600), 540, 850, INK, revel=eio((t - tn + 0.1) / 0.9), centro=True)
    poe(fr, T("filho de Zebedeu", "Caveat.ttf", 80, 500), 540, 1120, SEPIA, revel=eio((t - tn - 0.6) / 0.9), centro=True)
    pontos(fr, 540, 1330, 1 if t > tn else 0, piscando=0, t=t)
    return fr * TEX
def cena_frase(t, c, k):
    s = t - c["ini"]; fr = PAPEL.copy(); w = c["words"]
    linhas = [("O filho do trovão", 0, 3), ("terminou a vida", 4, 6), ("perdoando.", 7, 7)]
    for j, (txt, a, b) in enumerate(linhas):
        poe(fr, T(txt, "Caveat.ttf", 120, 600), 540, 700 + j * 150, INK, revel=eio((t - w[a][1] + 0.1) / (w[b][2] - w[a][1] + 0.2)), centro=True)
    pu = eio((t - w[-1][2]) / 0.6)
    if pu > 0:
        a = np.zeros((HV, WV), np.float32); cv2.line(a, (370, 1170), (370 + int(340 * pu), 1164), 1.0, 14, cv2.LINE_AA)
        R.pinta(fr, (R._bordas(a, 2, NZ[1], 0.4) * 0.8).astype(np.float32), VERM)
    poe(fr, T("Mateus 20:23", "Caveat.ttf", 60, 500), 540, 1290, SEPIA, alfa=0.85 * eio((s - 1.0) / 0.8), centro=True)
    return fr * TEX
NOTAS_V = {1: [("Os Doze · Mateus 10:2-4", None)], 2: [("segundo a tradição", ("2", "outro"))], 3: [("Quem foi ele?", ("3", "quem"))],
           6: [("Mateus 4:21", None)], 7: [("Mateus 4:21-22", None)],
           8: [("Lucas 9:54-55", None), ("“filhos do trovão” · Marcos 3:17", ("8", "não"))],
           9: [("Mateus 20:20-23", None)], 10: [("Atos 12:1-2 · por volta do ano 44", None)],
           11: [("Eusébio, História Eclesiástica 2.9", None)], 13: [("Capítulo 2 · em breve", None)]}
def notas(fr, t, c, k):
    for j, (txt, quando) in enumerate(NOTAS_V.get(k, [])):
        t0 = c["ini"] + L.TR + 0.3 if quando is None else L.acha(int(quando[0]), quando[1]) - 0.1
        p = eio((t - t0) / 1.1)
        if p <= 0: continue
        a = T(txt, "Caveat.ttf", 62 if j == 0 else 48, 550); h, w = a.shape
        y = 105 if j == 0 else 182; x = 540 - w / 2
        poe(fr, a, x, y, SEPIA, revel=p)
        u = eio((t - t0 - 1.1) / 0.4)
        if j == 0 and u > 0: cv2.line(fr, (int(x + 14), y + 96), (int(x + 14 + (w - 30) * u), y + 94), tuple(float(v) for v in VERM), 4, cv2.LINE_AA)
def cena(t, c):
    k = c["k"]; tipo = c["tipo"]
    if tipo == "img": fr = cena_img(t, c, k) * TEX
    elif tipo in ("cruz", "cruz2"): fr = cena_cruz(t, c, k)
    elif tipo == "titulo": fr = cena_titulo(t, c, k)
    elif tipo == "capitulo": fr = cena_capitulo(t, c, k)
    else: fr = cena_frase(t, c, k)
    notas(fr, t, c, k)
    if tipo == "cruz2": pontos(fr, 540, 232, 1, piscando=1, t=t, gap=52)
    return fr

# ---------- legenda em até 2 linhas ----------
FL = R.fonte("Lora-Italic.ttf", 58)
def linhas_de(ws):
    out = [[]]
    for w in ws:
        teste = " ".join(x[0] for x in out[-1] + [w])
        if out[-1] and FL.getbbox(teste)[2] > 900: out.append([w])
        else: out[-1].append(w)
    return out
_lc = {}
def legenda(fr, t):
    for i, (b, a, e) in enumerate(R.BLOCOS):
        if a <= t < e:
            n = sum(1 for w in b if w[1] <= t); key = (i, n)
            if key not in _lc:
                ls = linhas_de(b); hh = 84 * len(ls) + 20
                im1 = Image.new("L", (1040, hh), 0); im2 = Image.new("L", (1040, hh), 0)
                d1 = ImageDraw.Draw(im1); d2 = ImageDraw.Draw(im2); cnt = 0
                for j, ln in enumerate(ls):
                    full = " ".join(x[0] for x in ln); x = (1040 - FL.getbbox(full)[2]) / 2
                    d1.text((x, 8 + 84 * j), full, font=FL, fill=255)
                    dit = [x_[0] for x_ in ln if (cnt := cnt + 1) <= n]
                    if dit: d2.text((x, 8 + 84 * j), " ".join(dit), font=FL, fill=255)
                _lc[key] = (np.asarray(im1, np.float32) / 255, np.asarray(im2, np.float32) / 255)
            a1, a2 = _lc[key]; al = eio((t - a) / 0.2) * eio((e - t) / 0.2)
            poe(fr, np.maximum(a1 * 0.5, a2), 540, 1395, INK, alfa=al, halo=0.6, centro=True)
            return
STK = None
def sticker(fr, t):
    global STK
    c = L.CENAS[-1]; i = int((t - c["voz_em"] - 0.4) * FPS)
    if STK is None: d = "/home/user/clipe-deserto/sticker_fg"; STK = [d + "/" + x for x in sorted(os.listdir(d))]
    if 0 <= i < len(STK):
        im = cv2.imread(STK[i], cv2.IMREAD_UNCHANGED); im = cv2.resize(im, (700, int(700 * im.shape[0] / im.shape[1])))
        a = im[..., 3].astype(np.float32)[..., None] / 255; rgb = im[..., 2::-1].astype(np.float32) / 255
        h, w = a.shape[:2]; x, y = (WV - w) // 2, 1570
        reg = fr[y:y + h, x:x + w]; reg *= (1 - a); reg += a * rgb
def quadro(t):
    ativos = [c for c in L.CENAS if c["ini"] <= t < c["fim"]] or [L.CENAS[-1]]
    fr = cena(t, ativos[0])
    if ativos[0]["k"] == 1 and t < 1.6:
        a, b = mascara("bloom", eio(t / 1.6)); fr = PAPEL * TEX * (1 - a[..., None]) + fr * (1 - 0.22 * b)[..., None] * a[..., None]
    if len(ativos) > 1:
        c = ativos[1]; p = (t - c["ini"]) / L.TR; nova = cena(t, c)
        if c["tr"] == "page":
            off = int(WV * (1 - eio(p)))
            if off > 0:
                fr *= (1 - 0.38 * np.exp(-np.maximum(off - XV[0], 0) / 70) * (XV[0] < off))[None, :, None]
                fr[:, off:] = nova[:, :WV - off]
            else: fr = nova
        else:
            a, b = mascara(c["tr"], eio(p)); nova *= (1 - 0.22 * b)[..., None]
            fr = fr * (1 - a[..., None]) + nova * a[..., None]
    if L.CENAS[5]["ini"] + L.TR < t < L.CENAS[10]["fim"] - 0.4:
        al = eio((t - L.CENAS[5]["ini"] - L.TR) / 0.8) * eio((L.CENAS[10]["fim"] - 0.4 - t) / 0.6)
        poe(fr, T("CAPÍTULO 1 · TIAGO", "IBMPlexMono-Regular.ttf", 28, None, 6), 540, 42, INK, alfa=0.85 * al, centro=True)
    legenda(fr, t); sticker(fr, t)
    fr *= eio((L.DUR - t) / 1.6)
    return np.clip(fr, 0, 1)
if __name__ == "__main__":
    n = int(math.ceil(L.DUR * FPS))
    a = int(sys.argv[1]) if len(sys.argv) > 1 else 0; b = int(sys.argv[2]) if len(sys.argv) > 2 else n
    for i in range(a, min(b, n)):
        cv2.imwrite(f"{OUT}/{i:05d}.jpg", (quadro(i / FPS)[..., ::-1] * 255 + 0.5).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 94])
    print("ok", a, b)
