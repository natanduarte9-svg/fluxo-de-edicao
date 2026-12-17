"""Faz "De Nazaré pode sair alguma coisa boa?" soar como pergunta: sobe o tom no fim (PSOLA do Praat, mesma voz e mesma duração)."""
import parselmouth, numpy as np, soundfile as sf
from parselmouth.praat import call
x, sr = sf.read('voz_capcut.wav', dtype='float64')
A, B = 38.90, 41.75
seg = parselmouth.Sound(x[int(A*sr):int(B*sr)], sampling_frequency=sr, start_time=A)
man = call(seg, "To Manipulation", 0.01, 60, 300)
pt = call(man, "Extract pitch tier")
call(pt, "Remove points between", 40.42, B)
# entonação de pergunta (sim/não) do português: "alguma coisa" sobe um pouco, "BOa" sobe bem e fica no alto
for t, f in ((40.45, 108), (40.60, 116), (40.72, 122), (40.85, 128), (40.98, 150), (41.10, 178), (41.22, 192), (41.34, 188), (41.45, 180)):
    call(pt, "Add point", t, f)
call([pt, man], "Replace pitch tier")
novo = call(man, "Get resynthesis (overlap-add)").values[0]
n = min(len(novo), int(B*sr) - int(A*sr))
y = x.copy(); seg_new = novo[:n]
fade = int(0.02 * sr); w = np.ones(n); w[:fade] = np.linspace(0, 1, fade); w[-fade:] = np.linspace(1, 0, fade)
i0 = int(A*sr); y[i0:i0+n] = y[i0:i0+n] * (1 - w) + seg_new * w
sf.write('voz_capcut_q.wav', y.astype(np.float32), sr)
p = parselmouth.Sound(y[int(40.3*sr):int(41.6*sr)], sampling_frequency=sr, start_time=40.3).to_pitch(time_step=0.02, pitch_floor=60, pitch_ceiling=300)
print(' '.join(f"{t:.2f}:{(0 if np.isnan(p.get_value_at_time(t)) else p.get_value_at_time(t)):.0f}" for t in np.arange(40.35, 41.55, 0.06)))
