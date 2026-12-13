"""Vídeo LONGO 16:9 do Jogatina Fácil a partir de uma gameplay só (13/12/2026: invasão da gangue Capítulo Final).
Aprendizados aplicados (manifesto GTA, referência 13/12): gancho com a fala mais forte da gangue + título na tela nos 3 s,
narração natural e curta (Will, ElevenLabs) só onde ninguém fala no jogo, legenda da narração no meio (não lá embaixo),
cortes no fim das falas, menus/mapas cortados, efeito sonoro nas viradas, jogo −13 dB sob a voz, transição de 0,3 s.
Uso: python longo.py   (pasta de trabalho W=/home/user/gta-juizo, com grav.mp4, voz/<n>.mp3, voz/falas.json, sticker_jf/)"""
import os, sys, json, subprocess
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/root/lemo-opuscar")
from core.audio import sfx as X

W_ = os.environ.get("W", "/home/user/gta-juizo"); SRC = f"{W_}/grav.mp4"
FPS, W, H, SR, XF = 30, 1920, 1080, 48000, 0.3
MONT = "/home/user/fonts/Montserrat.ttf"
def F(s, v="Black"):
    f = ImageFont.truetype(MONT, s); f.set_variation_by_name(v); return f
ORANGE, GREEN, WHITE, DARK = (245, 150, 40), (90, 220, 120), (255, 255, 255), (5, 12, 24)

# ---------- roteiro de cortes (tempos da gameplay) ----------
# ("seg", a, b, etiqueta|None)  ou  ("card", nome, dur)
EDL = [("seg", 208.4, 211.4, None),
       ("card", "titulo", 3.4),
       ("seg", 3.0, 33.0, ("01", "O SNIPER")), ("seg", 40.0, 60.0, None), ("seg", 72.0, 99.5, None),
       ("seg", 100.0, 108.0, None),
       ("seg", 192.0, 236.5, ("02", "A INVASÃO")), ("seg", 240.5, 248.5, None), ("seg", 253.5, 310.5, None),
       ("seg", 319.5, 368.0, ("03", "A MERCADORIA")),
       ("seg", 368.0, 456.0, ("04", "A FUGA")),
       ("card", "fim", 6.0)]
# narração: (fala, ("src", t_gameplay) ou ("card", nome, atraso))
NARR = [("1", ("card", "titulo", 0.3)), ("2", ("src", 5.8)), ("3", ("src", 44.0)), ("4b", ("src", 192.3)),
        ("5", ("src", 214.3)), ("6", ("src", 342.0)), ("7", ("src", 368.6)), ("8", ("card", "fim", 0.6))]
CHAVE = {"gangue", "jason", "lucia.", "lucia?", "longe,", "caixa", "d'água.", "motoqueiros", "tiro.", "telhado", "atirando.",
         "escuro,", "motoqueiro", "segurança.", "polícia", "sniper", "comenta"}

# ---------- linha do tempo ----------
items = []; t = 0.0
for k, e in enumerate(EDL):
    d = (e[2] - e[1]) if e[0] == "seg" else e[2]
    st = t if k == 0 else t - XF
    items.append(dict(kind=e[0], a=e[1] if e[0] == "seg" else None, name=e[1] if e[0] == "card" else None,
                      lab=e[3] if e[0] == "seg" else None, t0=st, dur=d)); t = st + d
DUR = t; NF = int(round(DUR * FPS))
def out_of_src(ts):
    for it in items:
        if it["kind"] == "seg" and it["a"] <= ts < it["a"] + it["dur"]: return it["t0"] + ts - it["a"]
    raise ValueError(ts)
def card_t(nome): return next(i["t0"] for i in items if i["kind"] == "card" and i["name"] == nome)

# ---------- áudio ----------
def load(p, ss=None, tt=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss), "-t", str(tt)] if ss is not None else []) + ["-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.check_output(cmd), np.float32).reshape(-1, 2).copy()
L = int(DUR * SR) + SR; game = np.zeros((L, 2), np.float32)
for it in items:
    if it["kind"] != "seg": continue
    s = load(SRC, it["a"], it["dur"]); n = len(s); f = int(XF * SR)
    s[:f] *= np.linspace(0, 1, f)[:, None]; s[-f:] *= np.linspace(1, 0, f)[:, None]
    p = int(it["t0"] * SR); game[p:p + n] += s[:L - p]
WORDS = json.load(open(f"{W_}/voz/falas.json")); voz = np.zeros_like(game); mask = np.zeros(L, np.float32); words = []
for fala, (tipo, *arg) in NARR:
    t0 = out_of_src(arg[0]) if tipo == "src" else card_t(arg[0]) + arg[1]
    seg = load(f"{W_}/voz/{fala}.mp3"); g = int(0.15 * SR); seg[-g:] *= (np.linspace(1, 0, g) ** 1.6)[:, None]
    p = int(t0 * SR); voz[p:p + len(seg)] += seg; mask[max(0, p - int(0.15 * SR)):p + len(seg) + int(0.25 * SR)] = 1
    for w in WORDS[fala]: words.append((w[0], t0 + w[1], t0 + w[2], fala))
    print(f"fala {fala}: {t0:7.2f}–{t0 + len(seg) / SR:7.2f}")
k = int(0.25 * SR); sm = np.convolve(np.convolve(mask, np.ones(k) / k, "same"), np.ones(k) / k, "same")
def rms(x): return np.sqrt((x ** 2).mean() + 1e-12)
voz = voz / max(rms(voz[mask > 0.5]), 1e-6) * 0.12
game = game / max(rms(game[: int(DUR * SR)]), 1e-6) * 0.12 * 10 ** (-3 / 20)
out = voz + game * (1 - sm * (1 - 10 ** (-13 / 20)))[:, None]
# trilha de ação original (trilha.py): nível por parte, batida forte no título
lab_t = [it["t0"] for it in items if it["lab"]] + [card_t("fim")]
SECS = [(0, card_t("titulo"), 2), (card_t("titulo") + 1.2, lab_t[1], 2), (lab_t[1], lab_t[2], 3),
        (lab_t[2], lab_t[3], 2), (lab_t[3], lab_t[4], 3)]
mus_p = f"{W_}/trilha_longo.wav"
if not os.path.exists(mus_p):
    subprocess.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "trilha.py"), mus_p,
                           str(DUR), ",".join(f"{a:.3f}:{b:.3f}:{n}" for a, b, n in SECS), f"{card_t('titulo') + 0.05:.3f},{card_t('fim') + 0.1:.3f}"])
mus = load(mus_p)[:L]; mus = np.pad(mus, ((0, L - len(mus)), (0, 0)))
mus = mus / max(rms(mus[: int(DUR * SR)]), 1e-6) * 0.12 * 10 ** (-9 / 20)
out += mus * (1 - sm * (1 - 10 ** (-10 / 20)))[:, None]
def put(sig, t, gain):
    s = np.interp(np.arange(int(len(sig) * SR / X.SR)) * X.SR / SR, np.arange(len(sig)), sig) * gain
    p = int(t * SR); out[p:p + len(s)] += s[:L - p, None] if s.ndim == 1 else s[:L - p]
tt = card_t("titulo"); put(X.norm(X.whoosh(0.45), 1), tt - 0.25, 0.25); put(X.norm(X.thump(1.2, 50), 1), tt + 0.05, 0.6)
tf = card_t("fim"); put(X.norm(X.whoosh(0.45), 1), tf - 0.2, 0.2); put(X.norm(X.thump(1.0, 60), 1), tf + 0.1, 0.4)
for it in items:
    if it["lab"]: put(X.norm(X.whoosh(0.3), 1), it["t0"] + 0.2, 0.12)
out = out[: int(DUR * SR)]; fo = int(0.8 * SR); out[-fo:] *= np.linspace(1, 0, fo)[:, None]
sf.write(f"{W_}/longo_mix.wav", out.astype(np.float32), SR)

# ---------- camadas de texto ----------
def shadow(lay, r=10, a=200):
    al = lay.split()[3].filter(ImageFilter.GaussianBlur(r)).point(lambda v: min(255, v * a // 255))
    sh = Image.new("RGBA", lay.size); sh.putalpha(al); return Image.alpha_composite(sh, lay)
def to_np(im): return np.asarray(im, np.float32) / 255.0
caps = []; i = 0
while i < len(words):
    g = [words[i]]
    while len(g) < 3 and i + len(g) < len(words) and words[i + len(g)][3] == words[i][3]: g.append(words[i + len(g)])
    i += len(g)
    im = Image.new("RGBA", (W, 200)); d = ImageDraw.Draw(im); sp = 22; fo_ = F(76)
    txt = [w[0].upper() for w in g]; wl = [d.textlength(x, font=fo_) for x in txt]; x = (W - sum(wl) - sp * (len(g) - 1)) / 2
    for w, tx, ww in zip(g, txt, wl):
        d.text((x, 50), tx, font=fo_, fill=ORANGE if w[0].lower() in CHAVE else WHITE, stroke_width=6, stroke_fill=DARK); x += ww + sp
    nxt = words[i][1] if i < len(words) else 1e9
    caps.append((g[0][1] - 0.05, min(g[-1][2] + 0.35, nxt - 0.03), to_np(shadow(im, 9, 170))))
labs = []
for it in items:
    if not it["lab"]: continue
    num, txt = it["lab"]; im = Image.new("RGBA", (900, 170)); d = ImageDraw.Draw(im)
    f1, f2 = F(34, "Bold"), F(70); w2 = d.textlength(txt, font=f2)
    d.rounded_rectangle([20, 20, 20 + 96, 20 + 96], 14, fill=ORANGE + (255,)); d.text((68, 68), num, font=F(54), fill=DARK, anchor="mm")
    d.text((136, 16), "PARTE " + num, font=f1, fill=(200, 215, 235)); d.text((134, 50), txt, font=f2, fill=WHITE, stroke_width=5, stroke_fill=DARK)
    d.rectangle([136, 136, 136 + w2 * 0.6, 142], fill=ORANGE)
    labs.append((it["t0"] + 0.25, it["t0"] + 4.5, to_np(shadow(im, 8, 190))))
STK = [to_np(Image.open(f"{W_}/sticker_jf/{f}").convert("RGBA")) for f in sorted(os.listdir(f"{W_}/sticker_jf"))]
STK_T = [(14.0, "tr"), (card_t("fim") + 0.6, "fim")]

def blend(fr, ov, x, y, a=1.0):
    h, w = ov.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    o = ov[y0 - y:y1 - y, x0 - x:x1 - x]; al = o[..., 3:4] * a
    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - al) + o[..., :3] * al

# ---------- cartões ----------
cap = cv2.VideoCapture(SRC)
def frame_at(ts):
    cap.set(cv2.CAP_PROP_POS_MSEC, ts * 1000); ok, f = cap.read()
    return cv2.cvtColor(cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4), cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
def fundo(ts, esc=0.38):
    f = frame_at(ts); f = cv2.GaussianBlur(f, (0, 0), 14) * esc
    yy = np.linspace(-1, 1, H)[:, None]; xx = np.linspace(-1, 1, W)[None, :]
    return f * np.clip(1.15 - 0.45 * (xx ** 2 + yy ** 2), 0.4, 1)[..., None]
def texto_card(linhas):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); y = sum(l[3] for l in linhas); y = (H - y) / 2
    for txt, size, cor, alt in linhas:
        d.text((W / 2, y + alt / 2), txt, font=F(size), fill=cor, anchor="mm", stroke_width=max(3, size // 22), stroke_fill=DARK); y += alt
    return to_np(shadow(im, 14, 220))
CARDS = {"titulo": (fundo(211.3), texto_card([("GTA 6 · GANGUE CAPÍTULO FINAL", 44, ORANGE, 90), ("NINGUÉM ENTRA,", 150, WHITE, 175),
                                               ("NINGUÉM SAI.", 150, ORANGE, 175)])),
         "fim": (fundo(455.0), texto_card([("E VOCÊ?", 140, WHITE, 165), ("SNIPER OU INVASÃO?", 110, ORANGE, 140),
                                            ("COMENTA AÍ!", 70, GREEN, 120)]))}

# ---------- vídeo: lê cada trecho em sequência e escreve no ffmpeg ----------
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-i", f"{W_}/longo_mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", f"{W_}/longo_bruto.mp4"], stdin=subprocess.PIPE)
def gen(it):
    n = int(round(it["dur"] * FPS))
    if it["kind"] == "card":
        bg, tx = CARDS[it["name"]]
        for j in range(n):
            tt_ = j / FPS; s = 1 + 0.06 * max(0, 1 - tt_ / 0.35) ** 2; a = min(1, tt_ / 0.25)
            fr = bg.copy()
            if s != 1:
                M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s); t2 = cv2.warpAffine(tx, M, (W, H))
            else: t2 = tx
            al = t2[..., 3:4] * a; yield fr * (1 - al) + t2[..., :3] * al
        return
    c = cv2.VideoCapture(SRC); c.set(cv2.CAP_PROP_POS_MSEC, it["a"] * 1000)
    for j in range(n):
        ok, f = c.read()
        if not ok: f = last
        last = f
        yield cv2.cvtColor(cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4), cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
nx = int(round(XF * FPS)); fi = 0; tail = []
for idx, it in enumerate(items):
    frames = gen(it); buf = []
    for j, fr in enumerate(frames):
        if j < len(tail):
            a = (j + 1) / (len(tail) + 1); fr = tail[j] * (1 - a) + fr * a
        buf.append(fr)
        if len(buf) > nx or idx == len(items) - 1:
            out_fr = buf.pop(0); tc = fi / FPS
            for a_, b_, ov in labs:
                if a_ <= tc < b_: al = min(1, (tc - a_) / 0.25, (b_ - tc) / 0.3); blend(out_fr, ov, 30 - int(40 * (1 - min(1, (tc - a_) / 0.25))), 120, al)
            em_card = any(c["kind"] == "card" and c["t0"] <= tc < c["t0"] + c["dur"] for c in items)   # nos cartões o texto grande já fala por si
            for a_, b_, ov in caps:
                if a_ <= tc < b_ and not em_card: blend(out_fr, ov, 0, 740, min(1, (tc - a_) / 0.08, (b_ - tc) / 0.08))
            for t_s, onde in STK_T:
                k_ = int((tc - t_s) * FPS)
                if 0 <= k_ < len(STK):
                    st = STK[k_]
                    if onde == "tr": st_ = cv2.resize(st, (int(st.shape[1] * 0.8), int(st.shape[0] * 0.8))); blend(out_fr, st_, W - st_.shape[1] - 30, 170)
                    else: blend(out_fr, st, (W - st.shape[1]) // 2, H - st.shape[0] - 40)
            if fi >= NF: break
            enc.stdin.write((np.clip(out_fr, 0, 1) * 255).astype(np.uint8).tobytes()); fi += 1
            if fi % 900 == 0: print(f"{fi}/{NF}", flush=True)
    if idx < len(items) - 1: tail = buf[:nx]
    else:
        for fr in buf:
            if fi >= NF: break
            enc.stdin.write((np.clip(fr, 0, 1) * 255).astype(np.uint8).tobytes()); fi += 1
enc.stdin.close(); enc.wait()
print("ok", fi, "quadros", round(DUR, 2), "s")
