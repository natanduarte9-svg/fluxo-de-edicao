"""Corta e ajusta o tempo de cada trecho do vídeo do usuário para caber na fala da cena (60 fps → 30 fps,
câmera lenta sem quadros inventados). Gera $W/q<k>/%05d.jpg e $W/q_meta.json (tempo do 1º quadro de cada cena)."""
import os, json, subprocess
import linha as L
W = os.environ.get("W", "/home/user/tentacao"); SRC = f"{W}/tentacao.mp4"; TR = 0.45; FIM_SRC = 90.45
meta = {}; procs = []
for k, c in enumerate(L.CENAS[:9], 1):
    a, b = c["src"]; f = c["fator"]
    s0 = max(0.0, a - TR / f); s1 = min(FIM_SRC, b + TR / f)
    meta[k] = c["ini"] - (a - s0) * f
    os.makedirs(f"{W}/q{k}", exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.3f}", "-t", f"{s1 - s0:.3f}", "-i", SRC, "-an",
           "-vf", f"setpts=(PTS-STARTPTS)*{f:.5f}," + ("minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" if f > 1.9 else "fps=30"), "-q:v", "2", f"{W}/q{k}/%05d.jpg"]
    procs.append(subprocess.Popen(cmd))
for p in procs: p.wait()
json.dump(meta, open(f"{W}/q_meta.json", "w"))
for k in range(1, 10): print(k, len(os.listdir(f"{W}/q{k}")), "quadros, começa em %.2f" % meta[k])
