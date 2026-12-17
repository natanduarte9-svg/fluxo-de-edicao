"""Render do teste "Como terminou a vida de cada apóstolo" — estilo LIVRO ILUSTRADO EM AQUARELA (16:9).
Papel de algodão por baixo de tudo; ilustrações (IA, vidIQ) entram pintando com borda de pincel;
câmera lenta diferente em cada cena; cartões de título/capítulo escritos à mão; legenda em serifa
itálica sobre o papel (palavra falada escurece). Cada quadro depende só do tempo t.
Uso: python render.py [ini fim]   (quadros em $W/q/%05d.jpg)"""
import os, sys, json, math, ast
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import linha as L
import cap

W_, H_ = 1920, 1080; FPS = 30
WK = os.environ.get("W", "/home/user/apostolos")
FONT = WK + "/fontes/"
OUT = WK + "/q"; os.makedirs(OUT, exist_ok=True)
INK = np.array([0.17, 0.11, 0.07], np.float32)          # tinta sépia quase preta
SEPIA = np.array([0.29, 0.17, 0.09], np.float32)
VERM = np.array([0.72, 0.25, 0.17], np.float32)         # o único acento: vermelhão
PAPEL_C = np.array([0.937, 0.894, 0.800], np.float32)

def ss(a, b, x):
    x = np.clip((x - a) / (b - a + 1e-9), 0, 1); return x * x * (3 - 2 * x)
def eio(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

# ---------- papel e ruídos (fixos, semente fixa) ----------
rng = np.random.default_rng(7)
def fbm(h, w, oct=5, seed=1):
    r = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(oct):
        sh = (max(2, h >> (6 - o)), max(2, w >> (6 - o)))
        n = cv2.resize(r.random(sh).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
        acc += amp * n; tot += amp; amp *= 0.5
    acc /= tot; acc = (acc - acc.min()) / (acc.max() - acc.min()); return acc
def papel():
    n = fbm(H_, W_, 6, 3)
    p = PAPEL_C[None, None, :] * (1 + (n[..., None] - 0.5) * 0.07)
    fib = np.zeros((H_, W_), np.float32); r = np.random.default_rng(5)
    for _ in range(3500):
        x, y = r.integers(0, W_), r.integers(0, H_); a = r.random() * math.pi; l = r.integers(6, 22)
        cv2.ellipse(fib, (int(x), int(y)), (int(l), 1), math.degrees(a), 0, 120, float(r.random() * 0.6 + 0.4), 1)
    p *= (1 - cv2.GaussianBlur(fib, (0, 0), 0.6)[..., None] * 0.035)
    p *= (1 + (r.random((H_, W_)).astype(np.float32)[..., None] - 0.5) * 0.025)
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    v = 1 - 0.10 * (((xx - W_ / 2) / (W_ / 2)) ** 2 + ((yy - H_ / 2) / (H_ / 2)) ** 2)
    return np.clip(p * v[..., None], 0, 1).astype(np.float32)
PAPEL = papel()
TEX = (PAPEL.mean(2) / PAPEL.mean())[..., None] ** 0.8          # textura do papel sobre as pinturas
YY, XX = np.mgrid[0:H_, 0:W_].astype(np.float32)
NZ = [fbm(H_, W_, 5, s) for s in (11, 12, 13)]
F = {"wipe": XX / W_ * 0.78 + NZ[0] * 0.22,
     "bloom": np.hypot((XX - W_ / 2) / W_, (YY - H_ / 2) / W_) * 1.15 + NZ[1] * 0.30,
     "mist": (1 - YY / H_) * 0.72 + NZ[2] * 0.28}
FR = {k: (float(v.min()) - 0.03, float(v.max()) + 0.03) for k, v in F.items()}
def mascara(kind, p):
    """alfa da cena nova numa transição de pincel; devolve (alfa, borda escura)"""
    f = F[kind]; lo, hi = FR[kind]; q = lo + (hi - lo) * p
    a = np.clip((q - f) / 0.03, 0, 1)
    borda = np.exp(-((f - q) / 0.014) ** 2) * (f < q + 0.01)
    return a, borda

# ---------- imagens ----------
IMG = {}
def img(nome):
    if nome not in IMG:
        im = cv2.imread(f"{WK}/{cap.IMGDIR}/{nome}.jpg")[..., ::-1].astype(np.float32) / 255
        IMG[nome] = im
    return IMG[nome]
def camera(im, z, cx, cy):
    ih, iw = im.shape[:2]; s = z * W_ / iw
    cx = min(max(cx, 0.5 / z), 1 - 0.5 / z); cy = min(max(cy, 0.5 / z), 1 - 0.5 / z)
    M = np.float32([[s, 0, W_ / 2 - s * cx * iw], [0, s, H_ / 2 - s * cy * ih]])
    return cv2.warpAffine(im, M, (W_, H_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
# câmera por cena: (z0, cx0, cy0) -> (z1, cx1, cy1)
CAM = cap.CAM

# ---------- texto ----------
_fc = {}
def fonte(nome, tam, peso=None):
    key = (nome, tam, peso)
    if key not in _fc:
        f = ImageFont.truetype(FONT + nome, tam)
        if peso is not None:
            try: f.set_variation_by_axes([peso])
            except Exception: pass
        _fc[key] = f
    return _fc[key]
_tc = {}
def texto(s, nome, tam, peso=None, track=0):
    """camada alfa (h,w) do texto"""
    key = (s, nome, tam, peso, track)
    if key in _tc: return _tc[key]
    f = fonte(nome, tam, peso)
    if track:
        ws = [f.getbbox(ch)[2] for ch in s]; w = int(sum(ws) + track * len(s)) + 20
    else: w = int(f.getbbox(s)[2]) + 20
    h = int(tam * 1.5)
    im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im)
    if track:
        x = 10
        for ch, cw in zip(s, ws): d.text((x, int(tam * 0.15)), ch, font=f, fill=255); x += cw + track
    else: d.text((10, int(tam * 0.15)), s, font=f, fill=255)
    a = np.asarray(im, np.float32) / 255; _tc[key] = a; return a
def poe(fr, a, x, y, cor, alfa=1.0, revel=1.0, halo=0.0, centro=False):
    """pinta a camada de texto `a` em (x,y); revel = escrita da esquerda p/ direita; halo de papel por baixo"""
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
def _blend(fr, a, x, y, cor):
    h, w = a.shape; x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, W_), min(y + h, H_)
    if x1 <= x0 or y1 <= y0: return
    aa = a[y0 - y:y1 - y, x0 - x:x1 - x][..., None]
    reg = fr[y0:y1, x0:x1]; reg *= (1 - aa); reg += aa * cor

# ---------- pintura em código: a cruz invertida no monte ----------
def _bordas(m, sig=2.5, nz=None, k=0.28):
    b = cv2.GaussianBlur(m, (0, 0), sig)
    if nz is not None: b = b + (nz - 0.5) * k
    return np.clip((b - 0.5) * 6 + 0.5, 0, 1)
def prep_cruz(forma="invertida"):
    n = NZ[0]; n2 = NZ[1]
    ceu = np.zeros((H_, W_, 3), np.float32)
    g = YY / H_
    top = np.array([0.62, 0.30, 0.20]); mid = np.array([0.88, 0.56, 0.34]); hor = np.array([0.96, 0.84, 0.62])
    for c in range(3):
        ceu[..., c] = np.where(g < 0.45, top[c] + (mid[c] - top[c]) * (g / 0.45), mid[c] + (hor[c] - mid[c]) * np.clip((g - 0.45) / 0.35, 0, 1))
    ceu *= (1 + (n2[..., None] - 0.5) * 0.25)
    sol = np.exp(-(((XX - 960) / 230) ** 2 + ((YY - 470) / 230) ** 2))
    ceu = ceu * (1 - sol[..., None] * 0.6) + np.array([0.99, 0.90, 0.62]) * sol[..., None] * 0.6
    borda = np.minimum.reduce([XX, W_ - XX, YY, H_ - YY]) / 140
    a_ceu = np.clip(borda + (n - 0.5) * 1.2, 0, 1) * 0.82
    yh = 830 - 150 * np.exp(-((XX[0] - 960) / 380) ** 2) + (cv2.resize(n2[:1, :], (W_, 1))[0] - 0.5) * 40
    monte = _bordas((YY > yh[None, :]).astype(np.float32), 3, n, 0.5) * np.clip(borda * 1.5, 0, 1)
    viga = ((abs(XX - 960) < 19) & (YY > 360) & (YY < yh[960] + 25)).astype(np.float32)
    trave = ((abs(YY - 612) < 15) & (abs(XX - 960) < 92)).astype(np.float32)
    viga = _bordas(viga, 2.0, n2, 0.35); trave = _bordas(trave, 2.0, n2, 0.35)
    pv = (YY - 360) / (yh[960] + 25 - 360); pt = (XX - 868) / 184
    if forma == "latina":  # cruz comum, em pé (gancho de Filipe): trave no alto
        trave = _bordas(((abs(YY - 480) < 15) & (abs(XX - 960) < 105)).astype(np.float32), 2.0, n2, 0.35)
        pt = ((XX - 855) / 210).astype(np.float32)
    if forma == "x":   # cruz em X (André): duas traves inclinadas, pintadas uma depois da outra
        cx, cy, hl, hw = 960, 545, 250, 17
        def trave_inc(ang):
            ux, uy = math.sin(ang), -math.cos(ang)            # eixo (de baixo para cima)
            dx, dy = XX - cx, YY - cy; al = dx * ux + dy * uy; pe = -dx * uy + dy * ux
            m = ((abs(al) < hl) & (abs(pe) < hw)).astype(np.float32)
            return _bordas(m, 2.0, n2, 0.35), ((hl - al) / (2 * hl)).astype(np.float32)   # pinta de cima para baixo
        viga, pv = trave_inc(math.radians(38)); trave, pt = trave_inc(math.radians(-38))
    if forma == "lanca":   # lança (gancho de Tomé): haste longa inclinada fincada no monte, depois a ponta de ferro
        ang = math.radians(16); ux, uy = math.sin(ang), -math.cos(ang)
        bx, by = 905, yh[905] + 30; L_ = 560; tx, ty = bx + ux * L_, by + uy * L_
        dx, dy = XX - bx, YY - by; al = dx * ux + dy * uy; pe = -dx * uy + dy * ux
        viga = _bordas(((al > 0) & (al < L_) & (abs(pe) < 7.5)).astype(np.float32), 1.6, n2, 0.3)
        pv = (1 - al / L_).astype(np.float32)                       # pinta de cima para baixo
        dx2, dy2 = XX - tx, YY - ty; a2 = dx2 * ux + dy2 * uy; p2_ = -dx2 * uy + dy2 * ux
        ponta = ((a2 > -10) & (a2 < 95) & (abs(p2_) < 26 * (1 - np.clip(a2, 0, 95) / 95))).astype(np.float32)
        trave = _bordas(ponta, 1.6, n2, 0.3); pt = (1 - np.clip((a2 + 10) / 105, 0, 1)).astype(np.float32)
    if forma == "faca":    # faca (gancho de Bartolomeu) deitada sobre o monte, levemente inclinada: cabo à esquerda, lâmina com ponta
        ang = math.radians(32); ux, uy = math.cos(ang), math.sin(ang)       # eixo (cabo → ponta), descendo para o monte
        tx_ = 1010; ty_ = yh[1010] + 55                                       # a ponta fica enterrada no monte
        ox, oy = tx_ - ux * 536, ty_ - uy * 536
        dx, dy = XX - ox, YY - oy; al = dx * ux + dy * uy; pe = -dx * uy + dy * ux   # pe < 0 = em cima
        cabo = (al > 0) & (al < 190) & (abs(pe) < 19 - 4 * np.abs((al - 95) / 95) ** 2)
        guarda = (al >= 190) & (al < 206) & (abs(pe) < 30)
        viga = _bordas((cabo | guarda).astype(np.float32), 1.6, n2, 0.3); pv = (al / 206).astype(np.float32)
        u = np.clip((al - 206) / 330, 0, 1)                                     # 0 na guarda, 1 na ponta
        topo = -17 + 15 * u ** 2.2                                              # dorso reto que cai na ponta
        fio = 24 - 26 * u ** 1.6                                                # fio curvo subindo até a ponta
        lam = (al >= 206) & (al < 536) & (pe > topo) & (pe < fio)
        trave = _bordas(lam.astype(np.float32), 1.4, n2, 0.3); pt = u.astype(np.float32)
    if forma == "espada":  # espada (gancho de Mateus) fincada no monte, inclinada: pomo e cabo em cima, lâmina reta descendo
        ang = math.radians(20); ux, uy = math.sin(ang), math.cos(ang)       # eixo (cabo → ponta), para baixo e à direita
        tx_ = 1000; ty_ = yh[1000] + 50; L_ = 600
        ox, oy = tx_ - ux * L_, ty_ - uy * L_
        dx, dy = XX - ox, YY - oy; al = dx * ux + dy * uy; pe = -dx * uy + dy * ux
        pomo = np.hypot(dx + ux * 4, dy + uy * 4) < 19
        cabo = (al > 0) & (al < 118) & (abs(pe) < 11)
        guarda = (al >= 118) & (al < 136) & (abs(pe) < 74 - 10 * (np.abs(pe) > 60))
        viga = _bordas((pomo | cabo | guarda).astype(np.float32), 1.6, n2, 0.3); pv = (np.clip(al, -20, 136) + 20) / 156
        u = np.clip((al - 136) / (L_ - 136), 0, 1)
        meia = 20 * np.where(u < 0.86, 1 - 0.15 * u, (1 - u) / 0.14 * 0.87)
        lam = (al >= 136) & (al < L_) & (abs(pe) < meia)
        trave = _bordas(lam.astype(np.float32), 1.4, n2, 0.3); pt = u.astype(np.float32)
        pv = pv.astype(np.float32)
    return dict(ceu=ceu.astype(np.float32), a_ceu=a_ceu.astype(np.float32), monte=monte.astype(np.float32),
                viga=viga.astype(np.float32), trave=trave.astype(np.float32), pv=pv.astype(np.float32), pt=pt.astype(np.float32),
                yh=yh)
CR = {}
def pinta(fr, a, cor):
    """aquarela: multiplica (pigmento transparente) e escurece a borda onde a tinta empoça"""
    ed = np.clip(a - cv2.erode(a, np.ones((5, 5), np.uint8)), 0, 1) * 0.5
    a3 = np.clip(a + ed, 0, 1)[..., None]
    fr *= (1 - a3 + a3 * cor)
def cena_cruz(t, c, k):
    forma = cap.CRUZ.get(k, "invertida")
    if forma not in CR: CR[forma] = prep_cruz(forma)
    CRf = CR[forma]
    s = t - c["ini"]
    fr = PAPEL.copy()
    pinta(fr, CRf["a_ceu"], CRf["ceu"])
    pm = eio((s - 0.5) / 1.0)
    pinta(fr, CRf["monte"] * np.clip((pm * 1.2 - XX / W_) / 0.15 + 0.5, 0, 1) * 0.9, np.array([0.30, 0.20, 0.14], np.float32))
    p1 = (s - 1.3) / 1.0; p2 = (s - 2.35) / (0.6 if forma != "x" else 1.0)
    sep = np.array([0.20, 0.13, 0.09], np.float32)
    if p1 > 0: pinta(fr, CRf["viga"] * np.clip((min(p1, 1.0) * 1.05 - CRf["pv"]) / 0.06, 0, 1), sep)
    if p2 > 0: pinta(fr, CRf["trave"] * np.clip((min(p2, 1.0) * 1.05 - CRf["pt"]) / (0.08 if forma != "x" else 0.06), 0, 1), sep)
    fr *= TEX
    z = 1.0 + 0.05 * eio(s / max(c["fim"] - c["ini"], 1))
    if z > 1.001: fr = camera(fr, z, 0.5, 0.47)
    return fr

# ---------- cartões ----------
def pontos(fr, cx, y, feitos, piscando=None, t=0.0, prog=1.0):
    for i in range(12):
        x = cx + (i - 5.5) * 46
        if i / 12 > prog: continue
        cv2.circle(fr, (int(x), int(y)), 11, tuple(float(v) for v in SEPIA * 0.9 + 0.1), 2, cv2.LINE_AA)
        if i < feitos or (piscando == i and (math.sin(t * 5) > -0.2)):
            cv2.circle(fr, (int(x), int(y)), 8, tuple(float(v) for v in VERM), -1, cv2.LINE_AA)
def mancha(fr, cx, cy, rx, ry, cor, p, seed=0, forca=0.35):
    n = NZ[seed % 3]
    d = np.hypot((XX - cx) / rx, (YY - cy) / ry) + (n - 0.5) * 0.55
    a = np.clip((p * 1.1 - d) / 0.08, 0, 1) * forca
    pinta(fr, a.astype(np.float32), cor)
def cena_titulo(t, c, k):
    s = t - c["ini"]; fr = PAPEL.copy()
    mancha(fr, 960, 500, 820, 230, np.array([0.86, 0.64, 0.38], np.float32), eio((s - 0.2) / 1.4), 1, 0.42)
    poe(fr, texto("uma história em capítulos", "Caveat.ttf", 58, 500), 960, 268, SEPIA, revel=eio((s - 0.9) / 1.0), centro=True)
    w1 = L.acha(cap.K_TITULO, "como"); w2 = L.acha(cap.K_TITULO, "cada")
    poe(fr, texto("COMO TERMINOU A VIDA", "Cormorant.ttf", 112, 700, 6), 960, 372, INK, revel=eio((t - w1 + 0.2) / 1.1), centro=True)
    poe(fr, texto("DE CADA APÓSTOLO", "Cormorant.ttf", 150, 700, 8), 960, 490, VERM, revel=eio((t - w1 - 1.0) / 1.0), centro=True)
    pontos(fr, 960, 760, 0, prog=eio((t - w1 - 2.0) / 0.8))
    poe(fr, texto("FIRE & GRACE", "IBMPlexMono-Regular.ttf", 26, None, 10), 960, 960, SEPIA, alfa=0.8 * eio((s - 1.5) / 0.8), centro=True)
    return fr * TEX
def cena_capitulo(t, c, k):
    s = t - c["ini"]; fr = PAPEL.copy()
    ts = L.acha(cap.K_CAP, "capítulo"); tn = L.acha(cap.K_CAP, cap.PAL_NOME)
    ps = eio((t - ts + 0.1) / 0.35)
    if ps > 0:   # selo vermelho carimbado
        esc = 1 + 0.18 * (1 - ps)
        mancha(fr, 960, 300, 96 * esc, 96 * esc, VERM, 1.0, 2, 0.85 * ps)
        poe(fr, texto(cap.ROMANO, "Cormorant.ttf", 150 if len(cap.ROMANO) < 3 else 120, 700), 960, 192, PAPEL_C, alfa=ps, centro=True)
    poe(fr, texto(f"CAPÍTULO {cap.N}", "IBMPlexMono-Regular.ttf", 34, None, 12), 960, 432, SEPIA, alfa=eio((t - ts) / 0.6), centro=True)
    poe(fr, texto(cap.NOME, "CormorantItalic.ttf", 190, 600), 960, 470, INK, revel=eio((t - tn + 0.1) / 0.9), centro=True)
    poe(fr, texto(cap.SUB, "Caveat.ttf", 70, 500), 960, 705, SEPIA, revel=eio((t - tn - 0.6) / 0.9), centro=True)
    pontos(fr, 960, 900, cap.N if t > tn else cap.N - 1, piscando=cap.N - 1, t=t)
    return fr * TEX
def cena_frase(t, c, k):
    s = t - c["ini"]; fr = PAPEL.copy()
    w = c["words"]
    n_l = len(cap.FRASE_H); y0 = 430 - 70 * n_l
    for j, (txt, ia, ib) in enumerate(cap.FRASE_H):
        poe(fr, texto(txt, "Caveat.ttf", 104, 600), 960, y0 + 140 * j, INK, revel=eio((t - w[ia][1] + 0.1) / (w[ib][2] - w[ia][1] + 0.2)), centro=True)
    pu = eio((t - w[-1][2]) / 0.6)
    if pu > 0:   # pincelada vermelha embaixo da última linha
        a = np.zeros((H_, W_), np.float32); lw = texto(cap.FRASE_H[-1][0], "Caveat.ttf", 104, 600).shape[1] * 0.5
        yl = y0 + 140 * (n_l - 1) + 150; cv2.line(a, (int(960 - lw / 2), yl + 3), (int(960 - lw / 2 + lw * pu), yl - 3), 1.0, 13, cv2.LINE_AA)
        a = _bordas(a, 2, NZ[1], 0.4) * 0.8; pinta(fr, a, VERM)
    poe(fr, texto(cap.FRASE_REF, "Caveat.ttf", 54, 500), 960, 780, SEPIA, alfa=0.85 * eio((s - 1.0) / 0.8), centro=True)
    return fr * TEX

# ---------- cenas com ilustração ----------
def poeira(fr, t, k, forca=1.0):
    r = np.random.default_rng(100 + k); n = 45
    x0 = r.random(n) * W_; y0 = r.random(n) * H_; vx = (r.random(n) - 0.3) * 14; vy = -(r.random(n) * 10 + 4)
    sz = r.random(n) * 2.5 + 1.2; ph = r.random(n) * 6.28
    lay = np.zeros((H_ // 2, W_ // 2), np.float32)
    for i in range(n):
        x = (x0[i] + vx[i] * t) % W_; y = (y0[i] + vy[i] * t) % H_
        a = 0.5 + 0.5 * math.sin(t * 1.3 + ph[i])
        cv2.circle(lay, (int(x / 2), int(y / 2)), int(sz[i]), float(a), -1, cv2.LINE_AA)
    lay = cv2.resize(cv2.GaussianBlur(lay, (0, 0), 1.2), (W_, H_))
    fr += lay[..., None] * np.array([1.0, 0.88, 0.62], np.float32) * 0.22 * forca
NOTAS = {k: [(t_, q_, "e" if cap.DEF[k][0] == "cruz2" else ("d" if j == 0 else "d2")) for j, (t_, q_) in enumerate(v)] for k, v in cap.NOTAS.items()}
def notas(fr, t, c, k):
    for txt, quando, lado in NOTAS.get(k, []):
        t0 = c["ini"] + L.TR + 0.3 if quando is None else L.acha(int(quando[0]), quando[1]) - 0.1
        p = eio((t - t0) / 1.1)
        if p <= 0: continue
        a = texto(txt, "Caveat.ttf", 54, 550); h, w = a.shape
        x = {"d": W_ - w - 70, "d2": W_ - w - 70, "e": 70}[lado]; y = {"d": 52, "d2": 122, "e": 52}[lado]
        poe(fr, a, x, y, SEPIA, revel=p, halo=0.85)
        if p > 0.95 and lado != "d2":
            u = eio((t - t0 - 1.1) / 0.4)
            if u > 0: cv2.line(fr, (x + 12, y + 84), (x + 12 + int((w - 30) * u), y + 82), tuple(float(v) for v in VERM), 3, cv2.LINE_AA)
def cena_img(t, c, k):
    s = t - c["ini"]; D = c["fim"] - c["ini"]; u = eio(s / D)
    (z0, x0, y0), (z1, x1, y1) = CAM[k]
    fr = camera(img(c["img"]), z0 + (z1 - z0) * u, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)
    fx = cap.FX.get(k)
    if fx:
        tipo_fx, q = fx; tq = L.acha(*q) if q else 0
        if tipo_fx == "fogo":   # brasas: a luz do fogo tremula
            fl = 0.05 * math.sin(t * 9.1) + 0.035 * math.sin(t * 15.7 + 1) + 0.02 * math.sin(t * 23.3)
            fr *= (1 + fl * ss(0.35, 1.0, YY / H_)[..., None] * np.array([1.0, 0.7, 0.3], np.float32))
        elif tipo_fx == "raio":
            f = sum(math.exp(-((t - (tq + d)) / 0.05) ** 2) * g for d, g in ((0, 1.0), (0.22, 0.6), (0.5, 0.35)))
            if f > 0.01: fr = fr + f * 0.30 * np.array([0.85, 0.9, 1.0], np.float32)
        elif tipo_fx == "luz":
            g = 0.10 + 0.22 * eio((t - tq + 2.0) / 3.0)
            luz = np.exp(-(((XX - 960) / 700) ** 2 + ((YY + 80) / 520) ** 2))
            fr = fr + luz[..., None] * g * np.array([1.0, 0.82, 0.5], np.float32)
        elif tipo_fx == "escurece":
            d = 0.12 * eio((t - tq) / 1.5)
            vin = ((XX - W_ / 2) / (W_ / 2)) ** 2 + ((YY - H_ / 2) / (H_ / 2)) ** 2
            fr *= (1 - d * np.clip(vin, 0, 1.4))[..., None]
    fr *= TEX
    if k in cap.POEIRA: poeira(fr, t, k, 1.0)
    return fr
# ---------- cartão final: chamada de inscrição (regra do canal desde 16/12) ----------
def _pilula(w, h):
    m = np.zeros((h, w), np.float32); r_ = h // 2
    cv2.rectangle(m, (r_, 0), (w - r_, h - 1), 1.0, -1)
    cv2.circle(m, (r_, r_), r_, 1.0, -1, cv2.LINE_AA); cv2.circle(m, (w - r_ - 1, r_), r_, 1.0, -1, cv2.LINE_AA)
    return m
def _polegar(sz):
    m = np.zeros((200, 200), np.float32)
    cv2.rectangle(m, (26, 92), (58, 178), 1.0, -1)                       # manga
    cv2.rectangle(m, (84, 88), (152, 178), 1.0, -1); cv2.rectangle(m, (68, 104), (168, 162), 1.0, -1)
    for cx_, cy_ in ((84, 104), (152, 104), (84, 162), (152, 162)): cv2.circle(m, (cx_, cy_), 16, 1.0, -1, cv2.LINE_AA)
    cv2.rectangle(m, (82, 40), (120, 100), 1.0, -1); cv2.circle(m, (101, 40), 19, 1.0, -1, cv2.LINE_AA)   # polegar
    for y_ in (112, 134, 156): cv2.line(m, (126, y_), (170, y_), 0.0, 5, cv2.LINE_AA)
    cv2.line(m, (62, 92), (62, 178), 0.0, 5)
    return cv2.resize(m, (sz, sz), interpolation=cv2.INTER_AREA)
def _balao(w, h):
    m = np.zeros((h + 60, w), np.float32)
    cv2.ellipse(m, (w // 2, h // 2), (w // 2 - 8, h // 2 - 8), 0, 0, 360, 1.0, 5, cv2.LINE_AA)
    p = np.array([[int(w * 0.30), h - 22], [int(w * 0.24), h + 50], [int(w * 0.42), h - 14]], np.int32)
    cv2.fillPoly(m, [p], 1.0, cv2.LINE_AA)
    inner = np.zeros_like(m); cv2.ellipse(inner, (w // 2, h // 2), (w // 2 - 13, h // 2 - 13), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    return np.clip(m - inner, 0, 1)
def _escala(a, s):
    if abs(s - 1) < 0.01: return a
    return cv2.resize(a, (max(1, int(a.shape[1] * s)), max(1, int(a.shape[0] * s))), interpolation=cv2.INTER_LINEAR)
def _pop(p):   # entra crescendo, passa um pouco do tamanho e volta (efeito "pulo")
    p = min(max(p, 0.0), 1.0); return eio(p) * (1 + 0.20 * math.sin(math.pi * p))
def desenha_inscreva(fr, t, c, cx, ys, poe_, blend_, T_):
    y_tit, y_bot, y_like, y_bal = ys; s = t - c["ini"]; k = c["k"]
    ti = L.acha(k, "inscreva"); tcan = L.acha(k, "canal"); tl = L.acha(k, "like"); tc = L.acha(k, "comentários")
    poe_(fr, T_("Gostou da história?", "Caveat.ttf", 100, 600), cx, y_tit, INK, revel=eio((s - 0.5) / 1.1), centro=True)
    sc = _pop((t - ti + 0.15) / 0.45)
    if sc > 0.02:
        feito = t > tcan + 0.5
        pb = _escala(_pilula(660, 140), sc); h, w = pb.shape
        blend_(fr, pb, int(cx - w / 2), int(y_bot - h / 2), SEPIA * 0.85 if feito else VERM)
        lb = _escala(T_("INSCRITO" if feito else "INSCREVA-SE", "IBMPlexMono-Regular.ttf", 56, None, 7), sc); h2, w2 = lb.shape
        blend_(fr, lb, int(cx - w2 / 2), int(y_bot - h2 / 2 + 4 * sc), PAPEL_C)
    sl = _pop((t - tl + 0.15) / 0.45)
    if sl > 0.02 or t > tl:
        txt = T_("deixe o seu like", "Caveat.ttf", 84, 600); ic = 150
        x0 = cx - (ic + 30 + txt.shape[1]) / 2
        cir = np.zeros((ic, ic), np.float32); cv2.circle(cir, (ic // 2, ic // 2), ic // 2 - 3, 1.0, -1, cv2.LINE_AA)
        cir = _escala(cir, max(sl, 0.02)); h, w = cir.shape
        blend_(fr, cir, int(x0 + ic / 2 - w / 2), int(y_like - h / 2), VERM)
        th = _escala(_polegar(100), max(sl, 0.02)); h, w = th.shape
        blend_(fr, th, int(x0 + ic / 2 - w / 2), int(y_like - h / 2 - 4), PAPEL_C)
        poe_(fr, txt, x0 + ic + 30, y_like - txt.shape[0] / 2 - 6, INK, revel=eio((t - tl) / 0.7))
    pc = eio((t - tc + 0.2) / 0.6)
    if pc > 0:
        bal = _balao(900, 170); h, w = bal.shape
        blend_(fr, bal * pc, int(cx - w / 2), int(y_bal - 85), SEPIA)
        tq = T_("Qual a próxima história?", "Caveat.ttf", 78, 600)
        poe_(fr, tq, cx, y_bal - tq.shape[0] / 2 - 6, INK, revel=eio((t - tc - 0.1) / 1.0), centro=True)
def cena_inscreva(t, c, k):
    fr = PAPEL.copy()
    mancha(fr, 960, 520, 760, 420, np.array([0.93, 0.80, 0.62], np.float32), eio((t - c["ini"] - 0.2) / 1.4), 1, 0.30)
    desenha_inscreva(fr, t, c, 960, (215, 470, 680, 880), poe, _blend, texto)
    return fr * TEX
def cena(t, c):
    k = c["k"]; tipo = c["tipo"]
    if tipo == "img": fr = cena_img(t, c, k)
    elif tipo in ("cruz", "cruz2"): fr = cena_cruz(t, c, k)
    elif tipo == "titulo": fr = cena_titulo(t, c, k)
    elif tipo == "capitulo": fr = cena_capitulo(t, c, k)
    elif tipo == "inscreva": fr = cena_inscreva(t, c, k)
    else: fr = cena_frase(t, c, k)
    notas(fr, t, c, k)
    if tipo == "cruz2": pontos(fr, 330, 150, cap.N, piscando=cap.N, t=t)
    return fr

# ---------- legenda (serifa itálica sobre o papel; a palavra falada escurece) ----------
SRC = open(os.path.join(L.AQUI, "voz_capcut.py")).read()   # cap. 3: roteiro está no voz_capcut.py
_i = SRC.index("CENAS = [") + 8; VCENAS = ast.literal_eval(SRC[_i:SRC.index("\n]\n", _i) + 2].strip())
SEM_LEG = {c["k"] for c in L.CENAS if c["tipo"] in ("titulo", "capitulo", "frase", "inscreva")}
BLOCOS = []
for c in L.CENAS:
    toks = [x for txt, _ in VCENAS[c["k"] - 1] for x in [txt.split()]]
    i = 0
    for part in toks:
        ws = c["words"][i:i + len(part)]; i += len(part)
        if c["k"] in SEM_LEG: continue
        cur = []
        for tok, w in zip(part, ws):
            cur.append((tok, w[1], w[2]))
            n = sum(len(x[0]) + 1 for x in cur)
            if (n > 40 and len(cur) >= 4) or tok.endswith((".", "?", ":")) and n > 22:
                BLOCOS.append(cur); cur = []
        if cur: BLOCOS.append(cur)
for i, b in enumerate(BLOCOS):
    nxt = BLOCOS[i + 1][0][1] if i + 1 < len(BLOCOS) else 1e9
    b_fim = min(b[-1][2] + 0.7, nxt - 0.05)
    BLOCOS[i] = (b, b[0][1] - 0.12, b_fim)
_lc = {}
def legenda(fr, t):
    for i, (b, a, e) in enumerate(BLOCOS):
        if a <= t < e:
            n = sum(1 for w in b if w[1] <= t)
            key = (i, n)
            if key not in _lc:
                f = fonte("Lora-Italic.ttf", 50); full = " ".join(w[0] for w in b)
                wt = int(f.getbbox(full)[2]) + 40; h = 80
                im1 = Image.new("L", (wt, h), 0); im2 = Image.new("L", (wt, h), 0)
                d1 = ImageDraw.Draw(im1); d2 = ImageDraw.Draw(im2)
                d1.text((20, 8), full, font=f, fill=255)
                ditos = " ".join(w[0] for w in b[:n])
                if n: d2.text((20, 8), ditos, font=f, fill=255)
                _lc[key] = (np.asarray(im1, np.float32) / 255, np.asarray(im2, np.float32) / 255)
            a1, a2 = _lc[key]
            al = eio((t - a) / 0.2) * eio((e - t) / 0.2)
            poe(fr, np.maximum(a1 * 0.55, a2), W_ / 2, 975, INK, alfa=al, halo=0.9, centro=True)
            return

STK = None
def sticker(fr, t):
    global STK
    c = L.CENAS[-1]; t0 = c["voz_em"] + 0.4
    i = int((t - t0) * FPS)
    if STK is None:
        d = "/home/user/clipe-deserto/sticker_fg"; STK = sorted(os.listdir(d)); STK = [d + "/" + x for x in STK]
    if 0 <= i < len(STK):
        im = cv2.imread(STK[i], cv2.IMREAD_UNCHANGED); im = cv2.resize(im, (560, int(560 * im.shape[0] / im.shape[1])))
        a = im[..., 3].astype(np.float32) / 255; rgb = im[..., 2::-1].astype(np.float32) / 255
        h, w = a.shape; x, y = W_ - w - 50, 40
        reg = fr[y:y + h, x:x + w]; reg *= (1 - a[..., None]); reg += a[..., None] * rgb

def quadro(t):
    ativos = [c for c in L.CENAS if c["ini"] <= t < c["fim"]]
    if not ativos: ativos = [L.CENAS[-1]]
    fr = cena(t, ativos[0])
    if ativos[0]["k"] == 1 and t < 1.6:   # a primeira pintura nasce do papel em branco
        a, b = mascara("bloom", eio(t / 1.6)); fr = PAPEL * TEX * (1 - a[..., None]) + fr * (1 - 0.22 * b)[..., None] * a[..., None]
    if len(ativos) > 1:
        c = ativos[1]; p = (t - c["ini"]) / L.TR; nova = cena(t, c)
        if c["tr"] == "page":
            pe = eio(p); off = int(W_ * (1 - pe))
            if off > 0:
                sombra = 1 - 0.38 * np.exp(-np.maximum(off - XX[0], 0) / 90) * (XX[0] < off)
                fr *= sombra[None, :, None]
                fr[:, off:] = nova[:, :W_ - off]
            else: fr = nova
        else:
            a, b = mascara(c["tr"], eio(p))
            nova *= (1 - 0.22 * b)[..., None]
            fr = fr * (1 - a[..., None]) + nova * a[..., None]
    m0, m1 = L.CENAS[cap.MARC[0] - 1]["ini"], L.CENAS[cap.MARC[1] - 1]["fim"]
    if m0 + L.TR < t < m1 - 0.4:   # marcador do capítulo
        al = eio((t - m0 - L.TR) / 0.8) * eio((m1 - 0.4 - t) / 0.6)
        poe(fr, texto(cap.MARCADOR, "IBMPlexMono-Regular.ttf", 24, None, 6), 60, 46, INK, alfa=0.85 * al, halo=0.8)
    legenda(fr, t)
    sticker(fr, t)
    fim = L.DUR; fr *= eio((fim - t) / 1.6)          # escurece no final
    return np.clip(fr, 0, 1)

if __name__ == "__main__":
    n = int(math.ceil(L.DUR * FPS))
    a = int(sys.argv[1]) if len(sys.argv) > 1 else 0; b = int(sys.argv[2]) if len(sys.argv) > 2 else n
    for i in range(a, min(b, n)):
        fr = quadro(i / FPS)
        cv2.imwrite(f"{OUT}/{i:05d}.jpg", (fr[..., ::-1] * 255 + 0.5).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 94])
    print("ok", a, b)
