"""Trilha original (piano Salamander + cordas VSCO, CC0/CC BY) e efeitos de som do teste aquarela.
Contínua, acolhedora e grave: si menor → sol → ré → lá, ~66 BPM, crescendo por cena.
Gera $W/audio/trilha.wav e $W/audio/efeitos.wav."""
import sys, os
sys.path.insert(0, "/root/lemo-opuscar")
import numpy as np, soundfile as sf
from core.audio import sampler as S
from core.audio import sfx as X
import linha as L
W = os.environ.get("W", "/home/user/apostolos"); os.makedirs(W + "/audio", exist_ok=True)
S.seed(33)
DUR = L.DUR + 1.5; BEAT = 60 / 66; BAR = 4 * BEAT; t0 = 0.4
CH = {"Bm": ("B1", ["B2", "F#3", "B3", "D4", "F#4"], ["B2", "F#3", "D4"]),
      "G": ("G1", ["G2", "D3", "G3", "B3", "D4"], ["G2", "D3", "B3"]),
      "D": ("D2", ["D3", "A3", "D4", "F#4", "A4"], ["D3", "A3", "F#4"]),
      "A": ("A1", ["A2", "E3", "A3", "C#4", "E4"], ["A2", "E3", "C#4"]),
      "Em": ("E2", ["E3", "B3", "E4", "G4", "B4"], ["E3", "B3", "G4"])}
PROG = ["Bm", "G", "D", "A", "Bm", "G", "Em", "A"]
MEL = {"Bm": ["D5", "C#5", "B4", "F#4"], "G": ["B4", "A4", "G4", "D5"], "D": ["A4", "F#4", "D5", "A4"],
       "A": ["C#5", "E5", "A4", "C#5"], "Em": ["G4", "B4", "E5", "D5"]}
INT = {1: .35, 2: .25, 3: .45, 4: .62, 5: .40, 6: .35, 7: .45, 8: .62, 9: .42, 10: .55, 11: .72, 12: .45, 13: .30}
MELO = {4, 7, 9, 11, 12}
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
    if ts + BAR > L.DUR - 0.3: name = "Bm"
    bass, pn, st = CH[name]
    E(ts, "piano", bass[:-1] + str(int(bass[-1]) + 1), BAR, 0.34 + 0.15 * I, -0.2)
    arp = [pn[0], pn[1], pn[2], pn[3], pn[4], pn[3], pn[2], pn[1]]
    for j, nt in enumerate(arp): E(ts + j * BEAT / 2, "piano", nt, BEAT * 1.6, 0.17 + 0.13 * I, -0.15 + 0.04 * j)
    if k in MELO:
        for j, nt in enumerate(MEL[name]): E(ts + j * BEAT, "piano", nt, BEAT * 1.8, 0.26 + 0.2 * I, 0.1)
    E(ts, "contrabass", bass, BAR + 0.4, 0.22 + 0.35 * I, 0, 0.7, attack=0.8)
    E(ts, "cellos", st[0], BAR + 0.4, 0.24 + 0.4 * I, -0.35, 0.9, attack=0.9)
    if k not in (2, 13): E(ts, "violas", st[1], BAR + 0.4, 0.2 + 0.4 * I, 0.1, 0.8, attack=1.0)
    if k in (4, 8, 10, 11): E(ts, "violins", st[2], BAR + 0.4, 0.18 + 0.45 * I, 0.35, 0.8, attack=1.0)
    if k == 11: E(ts + BEAT, "violins", MEL[name][0], BAR - BEAT + 0.3, 0.3 + 0.25 * I, 0.3, 0.85, attack=0.5)
    if k == 8: E(ts, "violins_trem", st[2], BAR, 0.22, 0.3, 0.55, attack=0.6)
    i += 1
# impactos (no máximo 3): selo do capítulo, relâmpago, a ordem da espada
T_SELO = L.acha(5, "capítulo"); T_RAIO = L.acha(8, "senhor"); T_ESP = L.acha(10, "mandou")
for T, v in ((T_SELO, 0.7), (T_ESP, 0.85)):
    E(T, "timpani", "B1", 2.5, v, 0, 1.0); E(T, "gran_cassa", None, None, 0.5 * v, 0, 0.7)
for j in range(int(1.6 / 0.08)): E(T_ESP - 1.6 + j * 0.08, "timpani", "F#2", 0.12, 0.12 + 0.35 * j / 20, 0, 0.5)
for n_, nt in enumerate(["B5", "F#5", "D5", "B4", "F#4"]): E(L.DUR - 4.0 + n_ * 0.08, "harp", nt, 2.5, 0.35, 0.35, 0.5)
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
for c in L.CENAS[1:]:
    if c["tr"] == "page": X.add(fx, folha(0.5).astype(np.float32), c["ini"], 0.55, 0.3)
    else: X.add(fx, pincel(1.0, 0.5).astype(np.float32), c["ini"] + 0.05, 0.35, -0.3 if c["tr"] == "wipe" else 0)
X.add(fx, pincel(1.4, 0.5).astype(np.float32), 0.1, 0.35, 0)
tr = X.lp(X.rumble(3.5), 220); tr = X.norm(tr, 0.8)
X.add(fx, tr.astype(np.float32), T_RAIO + 0.1, 0.55, 0.2)
X.add(fx, X.norm(X.thump(1.0, 60), 0.7).astype(np.float32), T_SELO, 0.45, 0)
sf.write(W + "/audio/efeitos.wav", fx, X.SR)
print("ok", len(ev), "eventos; selo %.2f raio %.2f espada %.2f" % (T_SELO, T_RAIO, T_ESP))
