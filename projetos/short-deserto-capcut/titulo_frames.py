"""Gera a abertura (título animado do clipe) em PNGs com transparência + clarões em vídeo preto, para sobrepor no Short.
Uso: python titulo_frames.py <pasta_saida> [W H fps dur]"""
import sys, os, numpy as np, cv2
sys.path.insert(0, "/home/user/fluxo-de-edicao/ferramentas")
from titulo_animado import Titulo
OUT = sys.argv[1]; W, H, FPS, DUR = (int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (2160, 3840, 30, 6.0)
os.makedirs(OUT, exist_ok=True)
FIX = os.environ.get("FIXAR")   # ex.: "0.5,0.065,0.5" = x, y, escala: em vez de sair, o título sobe e fica fixo no alto (pedido de 07/12/2026)
fx = dict(zip(("x", "y", "escala"), map(float, FIX.split(",")))) if FIX else None
if fx: fx.update(t=3.4, dur=1.2)
T = Titulo(W, H, cursiva=os.environ.get("CURSIVA", "No deserto,"), forte=os.environ.get("FORTE", "ELE VENCEU"), linha="FIRE & GRACE", t0=0.25, t_saida=4.5, cy=0.60, tam=0.52, fixar=fx)
T.dc = 0.07; T.tf = T.t0 + len(T.c) * T.dc + 0.2; T.df = 0.06; T.tl = T.tf + len(T.f) * T.df + 0.25
T.claroes = [(T.tc + 0.2, 0.7, 0.0), (T.tf + 0.15, 0.8, 1.7)] + ([] if fx else [(4.6, 0.9, 3.1)])
vw = cv2.VideoWriter(f"{OUT}/luz.mp4", cv2.VideoWriter_fourcc(*"mp4v"), FPS, (W, H))
blank = np.zeros((H, W, 4), np.uint8)
for i in range(int(DUR * FPS)):
    t = i / FPS
    lay = T.camada(t); lay = blank if lay is None else lay
    cv2.imwrite(f"{OUT}/t{i:03d}.png", cv2.cvtColor(lay, cv2.COLOR_RGBA2BGRA))
    lz = T.clarao(t); vw.write(np.zeros((H, W, 3), np.uint8) if lz is None else lz)
vw.release(); print("ok", OUT)
