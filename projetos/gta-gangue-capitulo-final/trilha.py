"""Trilha de ação original (sem direitos autorais), feita com o sampler do lemo-opuscar.
Uso: python trilha.py saida.wav DURACAO "t0:t1:nivel,t0:t1:nivel,..." [stingers t,t,...]
nivel 0 = silêncio, 1 = leve (pulso + baixo), 2 = médio (+ caixa, chimbal, cordas), 3 = cheio (+ metais, tons).
Ré menor, 128 bpm."""
import sys, random
sys.path.insert(0, '/root/lemo-opuscar')
import numpy as np, soundfile as sf
from core.audio import sampler as S
from core.audio.sfx import SR

out, DUR, secs = sys.argv[1], float(sys.argv[2]), sys.argv[3]
stingers = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 and sys.argv[4] else []
SEC = [tuple(float(v) for v in s.split(':')) for s in secs.split(',')]
S.seed(7); random.seed(7)
BPM = 128; B = 60 / BPM; Q = B / 4; BAR = 4 * B

def nivel(t):
    for a, b, n in SEC:
        if a <= t < b: return int(n)
    return 0

# progressão por compasso: (baixo, acorde de metais)
PROG = [('D2', ['D3', 'A3', 'D4', 'F4']), ('D2', ['D3', 'A3', 'D4', 'F4']),
        ('Bb1', ['Bb2', 'F3', 'Bb3', 'D4']), ('C2', ['C3', 'G3', 'C4', 'E4']),
        ('D2', ['D3', 'A3', 'D4', 'F4']), ('D2', ['D3', 'A3', 'D4', 'F4']),
        ('G1', ['G2', 'D3', 'G3', 'Bb3']), ('A1', ['A2', 'E3', 'A3', 'C#4'])]
# ostinato de cordas em semicolcheias (graus relativos à fundamental do compasso, em semitons)
OST = [0, 0, 12, 0, 0, 10, 0, 12, 0, 0, 12, 0, 7, 0, 10, 12]

ev = []
nbar = int(DUR / BAR) + 1
prev = 0
for k in range(nbar):
    t0 = k * BAR
    root, ch = PROG[k % len(PROG)]
    r = S.midi(root) + 12  # ostinato uma oitava acima do baixo
    for i in range(16):
        t = t0 + i * Q
        if t >= DUR: break
        n = nivel(t)
        if n == 0: continue
        acc = 1.0 if i % 4 == 0 else .8
        # cordas spiccato (a partir do nível 1)
        ev.append((t, 'cellos_spic', r + OST[i], Q * .9, .55 * acc + .1 * n, -.25, .9))
        if n >= 2 and i % 2 == 0:
            ev.append((t, 'violins_spic', r + 24 + OST[(i + 4) % 16], Q * .9, .45 * acc, .3, .45))
        # chimbal em colcheias
        if n >= 2 and i % 2 == 0:
            ev.append((t, 'hihat', 'closed' if i % 8 else 'open', None, .35 if i % 4 else .5, .35, .5))
        # bumbo: 1, &2, 3 e síncope
        if i in (0, 6, 8, 11) or (n == 1 and i in (0, 8)):
            if not (n == 1 and i in (6, 11)):
                ev.append((t, 'bass_drum', None, None, .85 if i in (0, 8) else .65, 0, 1.0))
        # caixa no 2 e 4
        if n >= 2 and i in (4, 12):
            ev.append((t, 'snare2', 'on', None, .75, .05, .8))
        # tons em virada no último tempo do compasso par
        if n >= 3 and k % 2 == 1 and i in (12, 13, 14, 15):
            ev.append((t, 'toms', 'high' if i < 14 else 'low', None, .7, -.2 + .1 * i % 1, .7))
    n0 = nivel(t0)
    if n0 >= 1:
        ev.append((t0, 'contrabass', S.midi(root), BAR * .95, .7, 0, .9))
    if n0 >= 3:
        for j, p in enumerate(ch):
            ev.append((t0, 'horn_stac', p, .3, .75, -.3 + .2 * j, .55))
            ev.append((t0 + 3 * Q * 2, 'horn_stac', p, .2, .6, -.3 + .2 * j, .4))
        ev.append((t0, 'trombone_stac', ch[0], .3, .8, 0, .6))
    if n0 >= 2 and k % 4 == 0:
        ev.append((t0, 'timpani', 'D2', 1.5, .8, 0, .7))
    # prato quando a seção sobe de nível
    if n0 > prev and n0 >= 2:
        ev.append((t0, 'crash', None, None, .7, .2, .6))
    prev = n0

for t in stingers:  # batida forte isolada (cards, impacto)
    ev += [(t, 'gran_cassa', None, None, .95, 0, 1.0), (t, 'crash', None, None, .8, 0, .7),
           (t, 'timpani', 'D2', 2.5, .9, 0, .8), (t, 'trombone_stac', 'D2', .5, .9, 0, .7),
           (t, 'horn_stac', 'D3', .5, .9, 0, .6)]

mix = S.render(ev, dur=DUR + 3)
mix = S.room(mix, size=.35, mix=.14)[:int(DUR * SR)]
# fade de 1,5 s no fim
f = int(1.5 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]
mix = mix / (np.abs(mix).max() + 1e-9) * .89
sf.write(out, mix.astype(np.float32), SR)
print('ok', out, len(mix) / SR)
