"""Clipe "O QUARTO HOMEM" (adaptado do clipe "No deserto"): dá vida à imagem estática (16:9, 1920x1080, 30 fps) e grava o vídeo final.
Uso: python animar.py <pasta> [inicio_s fim_s]   (trecho opcional = prévia rápida)
Camadas: câmera de cinema lenta (push-in nos versos, abre nos refrões, nunca corta o título),
sol que "respira", raios de luz animados, poeira dourada em 2 profundidades (com bokeh),
pulso de luz na batida só nos refrões, vinheta, grão de filme, fade de entrada/saída.
Por cima (ffmpeg): karaokê (karaoke.ass) e o sticker do canal (Inscreva-se/Like) 3 vezes.
Áudio: a música do Suno, -14 LUFS em dois passes."""
import sys, os, json, subprocess, math
import numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "ferramentas"))
from titulo_animado import Titulo, sobrepor

P = sys.argv[1]; FPS = 30; OW, OH = 1920, 1080
DUR = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{P}/musica.mp3"]))
T0, T1 = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (0.0, DUR)
OUT = f"{P}/clipe.mp4" if len(sys.argv) <= 3 else f"{P}/previa_{int(T0)}.mp4"
REFROES = [(13.3, 43.6), (92.7, 124.0), (191.9, 238.0)]
STICKERS = [9.8, DUR / 2 - 4, DUR - 12.0]          # começo (depois do título), meio, fim
# título animado na introdução (antes da voz, que entra em 13,3 s)
TIT = Titulo(OW, OH, cursiva="O quarto", forte="HOMEM", linha="FIRE & GRACE", t0=1.0, cy=0.62,
             fixar=dict(t=7.0, dur=1.4, escala=0.45, y=0.085, x=0.14))   # canto superior esquerdo (pedido do usuário)   # aparece no meio, sobe e fica fixo no alto
# sticker do canal (feito pelo usuário no CapCut, fundo verde recortado: sticker_fg/, 8,2 s);
# sem ele, usa o sticker genérico (ferramentas/sticker-inscreva.py, 10 s)
ST_DIR, ST_ESC, ST_XY = (("sticker_fg", 0.47, (1418, 18)) if os.path.isdir(f"{P}/sticker_fg") else ("sticker", 0.66, (36, 150)))
BEATS = np.load(f"{P}/batidas.npy")

# ---------- base: imagem em resolução maior para a câmera andar sem perder nitidez ----------
src = cv2.imread(f"{P}/capa_sem_titulo.png" if os.path.exists(f"{P}/capa_sem_titulo.png") else f"{P}/capa.png")   # imagem sem o título pintado
BW, BH = 2112, 1188
base = cv2.resize(src, (BW, BH), interpolation=cv2.INTER_LANCZOS4)
sx, sy = BW / src.shape[1], BH / src.shape[0]
SUN = (950 * sx, 230 * sy)                            # brilho do fogo atrás de Jesus
yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32)
dx, dy = xx - SUN[0], yy - SUN[1]; r = np.sqrt(dx * dx + dy * dy)
warm = np.array([55, 140, 255], np.float32)           # BGR dourado
glow = np.exp(-(r / 420) ** 2)[..., None] * warm * 0.9 + np.exp(-(r / 1100) ** 2)[..., None] * warm * 0.25
GLOW = np.clip(glow, 0, 255).astype(np.uint8)
ang = np.arctan2(dy, dx)
ceu = np.clip((520 * sy - yy) / (260 * sy), 0, 1)     # raios só na parte de cima (chamas)
def raios(fase):
    rng = np.random.RandomState(int(fase * 10))
    s = np.zeros_like(ang)
    for f, a in [(9, .5), (17, .3), (31, .2)]: s += a * (0.5 + 0.5 * np.cos(ang * f + rng.rand() * 6.28))
    s = s ** 3 * np.exp(-(r / 1500)) * ceu
    return np.clip(s[..., None] * warm * 0.55, 0, 255).astype(np.uint8)
RA, RB = raios(1.0), raios(2.0)
del xx, yy, dx, dy, r, ang, glow

# vinheta e grão (pré-calculados)
vy, vx = np.mgrid[0:OH, 0:OW].astype(np.float32)
v = ((vx - OW / 2) / (OW * 0.62)) ** 2 + ((vy - OH * 0.48) / (OH * 0.68)) ** 2
VIG = np.clip(1.0 - 0.42 * np.clip(v, 0, 1.6) ** 1.4, 0, 1)
rng = np.random.RandomState(7)
GRAO = [cv2.GaussianBlur(rng.randint(0, 255, (OH, OW), np.uint8), (0, 0), 0.6) for _ in range(6)]
GRAO = [cv2.merge([g, g, g]) for g in GRAO]
SOMBRA = 1 - 0.55 * np.exp(-((vx - OW * 0.14) / (OW * 0.16)) ** 2 - ((vy - OH * 0.085) / (OH * 0.11)) ** 2)   # escurece atrás do título fixo

# ---------- câmera: (tempo, zoom, âncora x, âncora y) com transição suave ----------
# âncora y = 0: o zoom cresce para baixo, os personagens não sobem para o título fixo no alto
K = [(0, 1.00, .50, .00), (13.3, 1.03, .50, .00), (43.6, 1.06, .50, .00), (48.7, 1.08, .25, .00),
     (75.6, 1.10, .40, .00), (92.7, 1.02, .50, .00), (124, 1.05, .55, .00), (133.9, 1.08, .78, .00),
     (162.2, 1.10, .58, .00), (191.9, 1.02, .50, .00), (238, 1.05, .52, .00), (248.5, 1.08, .55, .00), (DUR, 1.12, .56, .00)]
def ease(x): x = min(1, max(0, x)); return x * x * x * (x * (6 * x - 15) + 10)
def cam(t):
    for i in range(len(K) - 1):
        a, b = K[i], K[i + 1]
        if a[0] <= t <= b[0]:
            u = ease((t - a[0]) / (b[0] - a[0]))
            return [a[j] + (b[j] - a[j]) * u for j in (1, 2, 3)]
    return list(K[-1][1:])
def env(t, ini, fim, at=1.5, rl=2.5):
    if t < ini or t > fim + rl: return 0.0
    return ease((t - ini) / at) if t < fim else 1 - ease((t - fim) / rl)
def refrao(t): return max(env(t, a, b) for a, b in REFROES)

# ---------- poeira dourada (determinística) ----------
pr = np.random.RandomState(11); N = 260
PX, PY = pr.rand(N) * OW, pr.rand(N) * OH
PZ = pr.rand(N) ** 1.6                                 # 0 = longe, 1 = perto
PV = np.stack([4 + 8 * PZ, -40 - 70 * PZ], 1)         # brasas subindo (px/s)
PPH = pr.rand(N) * 6.28; PF = 0.3 + pr.rand(N) * 0.8
def poeira(t, z, ox):
    small = np.zeros((OH // 2, OW // 2, 3), np.uint8); big = np.zeros((OH // 4, OW // 4, 3), np.uint8)
    x = (PX + PV[:, 0] * t + 14 * np.sin(PPH + t * PF) - ox * (0.3 + PZ)) % (OW + 80) - 40
    y = (PY + PV[:, 1] * t + 10 * np.cos(PPH * 1.3 + t * PF * .7)) % (OH + 80) - 40
    tw = 0.55 + 0.45 * np.sin(PPH * 3 + t * (1.5 + PF * 2))
    for i in range(N):
        b = tw[i] * (0.35 + 0.65 * (1 - abs(PZ[i] - 0.45))) * (1 + 0.6 * refrao(t))
        col = (int(40 * b), int(140 * b), int(255 * b))
        if PZ[i] > 0.82:                                    # perto: bokeh grande e desfocado
            cv2.circle(big, (int(x[i] / 4), int(y[i] / 4)), int(2 + 4 * PZ[i] * z), (int(col[0] * .5), int(col[1] * .5), int(col[2] * .5)), -1, cv2.LINE_AA)
        else:
            cv2.circle(small, (int(x[i] / 2), int(y[i] / 2)), 1 if PZ[i] < .5 else 2, col, -1, cv2.LINE_AA)
    small = cv2.GaussianBlur(small, (0, 0), 0.9); big = cv2.GaussianBlur(big, (0, 0), 2.2)
    return cv2.add(cv2.resize(small, (OW, OH), interpolation=cv2.INTER_LINEAR), cv2.resize(big, (OW, OH), interpolation=cv2.INTER_LINEAR))

def quadro(t):
    z, ax, ay = cam(t)
    rf = refrao(t)
    kg = 0.08 + 0.06 * math.sin(2 * math.pi * t / 6.4) + 0.10 * rf   # a arte já é muito clara
    img = cv2.addWeighted(base, 1.0, GLOW, kg, 0)
    w = 0.5 + 0.5 * math.sin(2 * math.pi * t / 11.0)
    img = cv2.addWeighted(img, 1.0, RA, (0.08 + 0.12 * rf) * w, 0)
    img = cv2.addWeighted(img, 1.0, RB, (0.08 + 0.12 * rf) * (1 - w), 0)
    cw, ch = BW / z, BH / z
    x0 = ax * (BW - cw) + 2.0 * math.sin(t * 0.37) + 1.2 * math.sin(t * 0.91)     # "câmera na mão" sutil
    y0 = ay * (BH - ch) + 1.5 * math.sin(t * 0.29 + 1) + 0.8 * math.sin(t * 1.13)
    y0 = max(0.0, y0); x0 = min(max(0.0, x0), BW - cw)
    s = OW / cw
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    fr = cv2.warpAffine(img, M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    fr = cv2.add(fr, poeira(t, z, x0 * s))
    # pulso na batida (só refrão) + fades
    pul = 0.0
    if rf > 0:
        k = np.searchsorted(BEATS, t) - 1
        if k >= 0: pul = 0.045 * rf * math.exp(-(t - BEATS[k]) / 0.22) * (1.0 if k % 2 == 0 else 0.5)
    fade = min(1.0, ease(t / 1.6), ease((DUR - t) / 2.5))
    g = VIG * ((1 + pul) * fade) * (1 - (1 - SOMBRA) * ease((t - 6.4) / 1.6))   # sombra atrás do título fixo
    fr = (fr.astype(np.float32) * g[..., None])
    fr = np.clip(fr, 0, 255).astype(np.uint8)
    lz = TIT.clarao(t)
    if lz is not None: fr = cv2.add(fr, lz)
    tl = TIT.camada(t)
    if tl is not None: fr = sobrepor(fr, tl)
    fr = cv2.addWeighted(fr, 1.0, GRAO[int(t * FPS) % 6], 0.05, -0.05 * 127)
    return fr

if __name__ == "__main__":
    if os.environ.get("QUADRO"):
        for t in map(float, os.environ["QUADRO"].split(",")): cv2.imwrite(f"{P}/q_{t:.0f}.jpg", quadro(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        sys.exit()
    D = T1 - T0
    # loudnorm em dois passes (medido na música inteira)
    meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{P}/musica.mp3", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(meas[meas.rfind("{"):meas.rfind("}") + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000,"
          f"afade=t=out:st={DUR - T0 - 2.5:.2f}:d=2.5")
    inp = ["-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
           "-ss", str(T0), "-t", str(D), "-i", f"{P}/musica.mp3"]
    fc = f"[0:v]setpts=PTS+{T0}/TB,ass={P}/karaoke.ass:fontsdir={P}/fontes,setpts=PTS-{T0}/TB[v0]"
    cur = "v0"
    for j, ts in enumerate(STICKERS):
        inp += ["-framerate", "30", "-i", f"{P}/{ST_DIR}/s%03d.png"]
        fc += (f";[{j + 2}:v]scale=iw*{ST_ESC}:-1,setpts=PTS+{ts - T0}/TB[s{j}]"
               f";[{cur}][s{j}]overlay={ST_XY[0]}:{ST_XY[1]}:eof_action=pass[o{j}]"); cur = f"o{j}"
    fc += f";[{cur}]format=yuv420p[v]"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", fc, "-map", "[v]", "-map", "1:a", "-af", af,
                           "-c:v", "libx264", "-preset", os.environ.get("PRESET", "medium"), "-crf", os.environ.get("CRF", "17"), "-tune", "film", "-r", str(FPS),
                           "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(D), OUT], stdin=subprocess.PIPE)
    n = int(round(D * FPS))
    for i in range(n):
        ff.stdin.write(quadro(T0 + i / FPS).tobytes())
        if i % 600 == 0: print(f"{i}/{n}", flush=True)
    ff.stdin.close(); ff.wait()
    print("ok", OUT)
