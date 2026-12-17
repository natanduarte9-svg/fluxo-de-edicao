"""Trilha original (piano Salamander + orquestra VSCO/VCSL, CC0/CC BY) — capítulo 5 (Bartolomeu). Mesma orquestra do cap. 4; clímax em "Rabi, tu és o Filho de Deus!".
Pedido do usuário (14/12): trilha envolvente, que chame a atenção. Ré menor, 74 BPM: mistério → pulso de cordas e
tambores na tensão → íntimo na ceia → subida (rufo + cordas) até a REVELAÇÃO ("Meu Senhor e meu Deus!") →
viagem à Índia com cor oriental (flauta, cítara/dan tranh, tambores de mão, sinos, pedal de ré-lá) → martírio
solene → final calmo só com piano e cordas suaves (cap.CALMA).
Gera $W/audio/trilha.wav e $W/audio/efeitos.wav."""
import sys, os
sys.path.insert(0, "/root/lemo-opuscar")
import numpy as np, soundfile as sf
from core.audio import sampler as S
from core.audio import sfx as X
import linha as L
import cap
W = os.environ.get("W", "/home/user/apostolos"); os.makedirs(W + "/audio", exist_ok=True)
S.seed(44)
DUR = L.DUR + 1.5; BEAT = 60 / 74; BAR = 4 * BEAT; t0 = 0.4
CH = {"Dm": ("D2", ["D3", "A3", "D4", "F4", "A4"], ["D3", "A3", "F4"]),
      "Bb": ("Bb1", ["Bb2", "F3", "Bb3", "D4", "F4"], ["Bb2", "F3", "D4"]),
      "F": ("F1", ["F2", "C3", "F3", "A3", "C4"], ["F2", "C3", "A3"]),
      "C": ("C2", ["C3", "G3", "C4", "E4", "G4"], ["C3", "G3", "E4"]),
      "Gm": ("G1", ["G2", "D3", "G3", "Bb3", "D4"], ["G2", "D3", "Bb3"]),
      "A": ("A1", ["A2", "E3", "A3", "C#4", "E4"], ["A2", "E3", "C#4"])}
PROG = ["Dm", "Bb", "F", "C", "Dm", "Bb", "Gm", "A"]
MEL = {"Dm": ["F5", "E5", "D5", "A4"], "Bb": ["D5", "C5", "Bb4", "F5"], "F": ["C5", "A4", "F5", "C5"],
       "C": ["E5", "G5", "C5", "E5"], "Gm": ["Bb4", "D5", "G5", "F5"], "A": ["C#5", "E5", "A4", "C#5"]}
# Índia: escala de ré "frígio dominante" (ré, mi bemol, fá sustenido, sol, lá, si bemol, dó)
RAGA = ["D5", "Eb5", "F#5", "G5", "A5", "G5", "F#5", "Eb5", "D5", "C5", "D5", "F#5", "A5", "Bb5", "A5", "G5"]
INT = cap.INT
MELO = cap.MELO
def cena_de(t):
    for c in reversed(L.CENAS):
        if t >= c["ini"] + 0.5: return c["k"]
    return 1
ev = []
def E(t, inst, p, d, v, pan=0.0, g=1.0, **kw):
    if t < 0: return
    ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **kw))
i = 0
while True:
    ts = t0 + i * BAR
    if ts > L.DUR - 0.5: break
    k = cena_de(ts); I = INT[k]; name = PROG[i % len(PROG)]
    if ts + BAR > L.DUR - 0.3: name = "Dm"
    if k in cap.INDIA:   # cor oriental: pedal de ré-lá, cítara em arpejo, flauta na escala, tambores de mão
        E(ts, "cellos", "D3", BAR + 0.5, 0.30, -0.3, 0.8, attack=0.6); E(ts, "contrabass", "D2", BAR + 0.5, 0.35, 0, 0.7, attack=0.5)
        E(ts, "violas", "A3", BAR + 0.5, 0.25, 0.2, 0.6, attack=0.8)
        for j, nt in enumerate(["D4", "A4", "D5", "F#5", "A5", "F#5", "D5", "A4"]):
            E(ts + j * BEAT / 2, "dan_tranh", nt, BEAT * 1.4, 0.32 + 0.1 * (j % 4 == 0), 0.35, 0.7)
        ph = RAGA[(i % 2) * 8:(i % 2) * 8 + 8]
        for j, nt in enumerate(ph):   # flauta: frases de colcheias e notas longas
            d_ = BEAT / 2 if j % 4 != 3 else BEAT * 1.4
            E(ts + j * BEAT / 2, "flute", nt, d_, 0.42 + 0.15 * INT[k], -0.1, 0.75)
        for b, (v_, vv) in enumerate([("large", 1.0), ("small_muted", 0.55), ("small", 0.7), ("small_muted", 0.5),
                                      ("large", 0.85), ("small", 0.6), ("small", 0.75), ("small_muted", 0.5)]):
            E(ts + b * BEAT / 2, "frame_drum", v_, None, 0.5 * vv + 0.2, -0.15, 0.9)
        for b in range(16): E(ts + b * BEAT / 4, "shaker", "down" if b % 2 else "up", None, 0.25 + 0.15 * (b % 4 == 0), 0.3, 0.5)
        for b, v_ in ((0, "tumba"), (1.5, "conga"), (2.5, "quinto"), (3, "conga"), (3.5, "quinto")):
            E(ts + b * BEAT, "conga", v_, None, 0.55, 0.25, 0.65)
        if i % 2 == 0: E(ts, "nepal_bells", None, None, 0.35, -0.3, 0.45)
        i += 1; continue
    bass, pn, st = CH[name]
    E(ts, "piano", bass[:-1] + str(int(bass[-1]) + 1), BAR, 0.34 + 0.15 * I, -0.2)
    arp = [pn[0], pn[1], pn[2], pn[3], pn[4], pn[3], pn[2], pn[1]]
    for j, nt in enumerate(arp): E(ts + j * BEAT / 2, "piano", nt, BEAT * 1.6, 0.17 + 0.13 * I, -0.15 + 0.04 * j)
    if k in MELO:
        for j, nt in enumerate(MEL[name]): E(ts + j * BEAT, "piano", nt, BEAT * 1.8, 0.26 + 0.2 * I, 0.1)
    calma = k in cap.CALMA
    if k in cap.PULSO:   # pulso: cordas curtas em colcheias (fundamental e oitava) — dá movimento
        oct_ = bass[:-1] + str(int(bass[-1]) + 1)
        for j in range(8):
            E(ts + j * BEAT / 2, "cellos_spic", oct_ if j % 4 != 3 else bass, BEAT / 2, (0.30 + 0.35 * I) * (1.0 if j % 2 == 0 else 0.75), -0.3, 0.75)
        if I >= 0.6:
            for j in range(8): E(ts + j * BEAT / 2, "violins_spic", st[2], BEAT / 2, (0.18 + 0.3 * I) * (1.0 if j % 2 == 0 else 0.7), 0.35, 0.45)
    if k in cap.TAMBOR:  # tambores graves: 1, "e" do 2, 3 e virada no 4
        for b, v in ((0, 1.0), (1.5, 0.65), (2, 0.9)): E(ts + b * BEAT, "gran_cassa", None, None, (0.45 + 0.45 * I) * v, 0, 0.8)
        E(ts + 3 * BEAT, "toms", "low", None, 0.5 + 0.3 * I, -0.2, 0.6); E(ts + 3.5 * BEAT, "toms", "high", None, 0.45 + 0.3 * I, 0.2, 0.55)
        E(ts, "timpani", bass[:-1] + str(int(bass[-1]) + 1), 1.5, 0.35 + 0.4 * I, 0, 0.6)
    if calma:            # final calmo: sem graves pesados, só um pedal macio
        E(ts, "cellos", st[0], BAR + 0.6, 0.18, -0.3, 0.6, attack=1.4); i += 1; continue
    E(ts, "contrabass", bass, BAR + 0.4, 0.22 + 0.35 * I, 0, 0.7, attack=0.8)
    E(ts, "cellos", st[0], BAR + 0.4, 0.24 + 0.4 * I, -0.35, 0.9, attack=0.9)
    if k not in cap.SEM_VIOLA: E(ts, "violas", st[1], BAR + 0.4, 0.2 + 0.4 * I, 0.1, 0.8, attack=1.0)
    if k in cap.VIOLINOS: E(ts, "violins", st[2], BAR + 0.4, 0.18 + 0.45 * I, 0.35, 0.8, attack=1.0)
    if k in cap.MELO_VIOLINO: E(ts + BEAT, "violins", MEL[name][0], BAR - BEAT + 0.3, 0.3 + 0.25 * I, 0.3, 0.85, attack=0.5)
    if k in cap.TREMOLO: E(ts, "violins_trem", st[2], BAR, 0.22, 0.3, 0.55, attack=0.6)
    i += 1
# impactos (no máximo 3): selo do capítulo, relâmpago, a ordem da espada
T_SELO = L.acha(*cap.SELO); T_RAIO = L.acha(*cap.TROVAO); T_ESP = L.acha(*cap.CLIMAX)
for T, v in ((T_SELO, 0.7), (T_ESP, 0.85)):
    E(T, "timpani", "D2", 2.5, v, 0, 1.0); E(T, "gran_cassa", None, None, 0.5 * v, 0, 0.7)
for j in range(int(1.6 / 0.08)): E(T_ESP - 1.6 + j * 0.08, "timpani", "A2", 0.12, 0.12 + 0.35 * j / 20, 0, 0.5)
# subida antes da revelação: rufo de timpano + cordas em trêmulo crescendo, batida forte na entrada da cena
T12 = L.CENAS[cap.SUBIDA - 1]["ini"] + 0.6
for j in range(int(3.0 / 0.07)): E(T12 - 3.0 + j * 0.07, "timpani", "A1", 0.1, 0.08 + 0.45 * j / 43, 0, 0.55)
E(T12 - 3.0, "violins_trem", "A4", 3.0, 0.35, 0.3, 0.5, attack=2.6)
E(T12, "gran_cassa", None, None, 0.9, 0, 1.0); E(T12, "crash", None, None, 0.55, 0.2, 0.45)
# no clímax ("Meu Senhor e meu Deus!"): pratos e metais sustentados; calmaria com sino na frase final
E(T_ESP, "crash", None, None, 0.6, 0.2, 0.5); E(T_ESP, "horn", "D4", 3.5, 0.55, -0.2, 0.7, attack=0.3)
E(T_ESP, "horn", "A4", 3.5, 0.5, 0.2, 0.6, attack=0.3); E(T_ESP, "trombone", "D3", 3.5, 0.5, 0, 0.6, attack=0.3)
T14 = L.CENAS[14]["ini"] + 0.8; E(T14, "tubular_bells", "D5", 4.0, 0.3, -0.2, 0.35)
for n_, nt in enumerate(["D6", "A5", "F5", "D5", "A4"]): E(L.DUR - 4.0 + n_ * 0.08, "harp", nt, 2.5, 0.35, 0.35, 0.5)
mix = S.render(ev, dur=DUR); mix = S.room(mix, size=0.7, mix=0.3)
nf = int(1.5 * X.SR); mix[:nf] *= np.linspace(0, 1, nf)[:, None]
sf.write(W + "/audio/trilha.wav", mix.astype(np.float32), X.SR)

# efeitos: pincel em cada transição, folha virando, trovão
fx = np.zeros((int(DUR * X.SR), 2), np.float32)
def pincel(d=1.0, v=0.5):
    n = X.noise(d); tt = X.t_(d)
    lo = 900 + 1800 * tt / d
    y = X.bp(n, 1200, 4200) * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * tt)) * np.sin(np.pi * tt / d) ** 1.5
    return X.norm(y, v)
def folha(v=0.6):
    y = X.bp(X.noise(0.45), 600, 5000) * X.env_exp(0.45, 0.12) + 0.4 * np.pad(X.whoosh(0.4), (0, 2400))[:len(X.t_(0.45))]
    return X.norm(y, v)
# (pedido do usuário, 12/12: SEM som nas trocas de tela — nada de pincel, folha ou batida de selo)
tr = X.lp(X.rumble(3.5), 220); tr = X.norm(tr, 0.8)
X.add(fx, tr.astype(np.float32), T_RAIO + 0.1, 0.55, 0.2)
# cartão final: "pulo" do botão de inscrição e do like (um toque leve cada, nada de barulho)
def pop(v=0.35):
    d = 0.09; y = X.bp(X.noise(d), 1800, 6000) * X.env_exp(d, 0.012) + 0.6 * np.sin(2 * np.pi * 880 * X.t_(d)) * X.env_exp(d, 0.03)
    return X.norm(y, v)
if getattr(cap, "K_INSCREVA", None):
    for w_ in ("inscreva", "like"): X.add(fx, pop().astype(np.float32), L.acha(cap.K_INSCREVA, w_) - 0.1, 0.5, 0.0)
sf.write(W + "/audio/efeitos.wav", fx, X.SR)
print("ok", len(ev), "eventos; selo %.2f raio %.2f espada %.2f" % (T_SELO, T_RAIO, T_ESP))
