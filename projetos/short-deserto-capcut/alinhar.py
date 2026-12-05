"""Acha onde o áudio do vídeo do CapCut começa dentro da música original (para a música continuar no encerramento,
porque o áudio do CapCut termina junto com o corte). Uso: python alinhar.py <video> <musica.mp3>  -> imprime o offset em s."""
import sys, subprocess, numpy as np
from scipy.signal import fftconvolve
def pcm(p, sr, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + ["-i", p] + (["-t", str(t)] if t else []) + ["-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.check_output(cmd), np.float32)
V, M = sys.argv[1], sys.argv[2]
def env(x): n = len(x) // 40; e = np.sqrt((x[:n * 40].reshape(n, 40) ** 2).mean(1)); return (e - e.mean()) / (e.std() + 1e-9)
a, b = pcm(V, 4000, t=30), pcm(M, 4000)
k = int(np.argmax(fftconvolve(env(b), env(a)[::-1], "valid"))); off = k * 40 / 4000      # grosso (10 ms)
a2 = pcm(V, 16000, ss=5, t=10); b2 = pcm(M, 16000, ss=max(0, off + 5 - 0.2), t=10.4)     # fino (amostra)
c = fftconvolve(b2, a2[::-1], "valid"); k2 = int(np.argmax(np.abs(c)))
print(round(max(0, off + 5 - 0.2) + k2 / 16000 - 5, 3))
