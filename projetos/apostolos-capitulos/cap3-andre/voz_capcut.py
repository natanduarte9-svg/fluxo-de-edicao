"""Voz do CapCut (um áudio só, gerado pelo usuário) → uma faixa por cena, no ritmo do documentário.
1) alinha as palavras do roteiro com a transcrição (faster-whisper, words_capcut.json);
2) corta cada frase no silêncio mais próximo (nunca no meio da palavra);
3) junta as frases de cada cena com a pausa dramática pedida; 4) limpa a voz (graves, "s", respiração).
Gera voz/f<k>.wav, voz/f<k>_limpa.wav e voz/words.json (tempo de cada palavra do roteiro).
Uso: python voz_capcut.py /home/user/andre/voz_capcut.wav /home/user/andre/words_capcut.json"""
import sys, json, re, difflib, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt
SRC, WJ = sys.argv[1], sys.argv[2]
CENAS = [
 [("Ele foi o primeiro a seguir Jesus.", 0), ("Mas quase ninguém lembra o nome dele.", 0.55)],
 [("E, segundo a tradição, pregou por dois dias...", 0), ("amarrado numa cruz.", 0.45)],
 [("Como terminou a vida de cada apóstolo de Jesus.", 0)],
 [("Capítulo três.", 0), ("André.", 0.5)],
 [("André era pescador na Galileia, como o irmão, Simão Pedro.", 0), ("Antes de conhecer Jesus, ele seguia João Batista.", 0.4)],
 [("Um dia, João viu Jesus passar e disse: Eis o Cordeiro de Deus.", 0), ("André foi atrás dele...", 0.5), ("e passou aquele dia com Jesus.", 0.3)],
 [("A primeira coisa que ele fez depois foi procurar o irmão.", 0), ("Achamos o Messias!", 0.45), ("E levou Pedro até Jesus.", 0.5)],
 [("Por isso, a tradição o chama de o primeiro chamado.", 0), ("Mas ele passou a vida à sombra do irmão.", 0.5)],
 [("Diante de cinco mil pessoas com fome, os discípulos não sabiam o que fazer.", 0), ("Foi André quem apareceu com um menino.", 0.4),
  ("Está aqui um rapaz que tem cinco pães e dois peixinhos.", 0.4), ("E Jesus multiplicou o pouco que ele trouxe.", 0.5)],
 [("Quando alguns gregos quiseram ver Jesus, foi também André quem os levou até ele.", 0), ("André vivia levando alguém até Jesus.", 0.5)],
 [("Depois da ressurreição, segundo os escritores antigos,", 0), ("André levou o evangelho para longe: às terras do Mar Negro e à Grécia.", 0.25)],
 [("Segundo a tradição, na cidade de Patras, na Grécia, o governador mandou prendê-lo numa cruz.", 0), ("Não com pregos...", 0.4),
  ("mas com cordas, para que o sofrimento durasse mais.", 0.35)],
 [("E, por dois dias, lá de cima, ele continuou pregando a quem passava.", 0), ("Séculos depois, essa cruz passou a ser pintada em forma de xis:", 0.6),
  ("a cruz de Santo André.", 0.25), ("Até hoje, ela está na bandeira da Escócia.", 0.45)],
 [("O homem que vivia levando os outros até Jesus...", 0), ("terminou a vida fazendo o mesmo, do alto de uma cruz.", 0.4)],
 [("No próximo capítulo: o discípulo que duvidou...", 0), ("e que, segundo a tradição, morreu atravessado por uma lança, na Índia.", 0.35)],
]
x, SR = sf.read(SRC, dtype="float32")
if x.ndim > 1: x = x.mean(1)
def norm(w): return re.sub(r"[^a-z0-9áéíóúâêôãõàç]", "", w.lower()).replace("3", "três").replace("x", "xis") if w else w
# 1) palavras do roteiro ↔ palavras ouvidas
script = [(k, j, w) for k, partes in enumerate(CENAS) for j, (t, _) in enumerate(partes) for w in t.split()]
heard = json.load(open(WJ))
A = [norm(w) for _, _, w in script]; B = [norm(w[0]) for w in heard]
tim = [None] * len(script)
for a, b, n in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
    for i in range(n): tim[a + i] = (heard[b + i][1], heard[b + i][2])
idx = [i for i, t in enumerate(tim) if t]
for i in range(len(tim)):            # palavra não reconhecida: tempo interpolado entre as vizinhas
    if tim[i] is None:
        p = max([j for j in idx if j < i], default=None); q = min([j for j in idx if j > i], default=None)
        s = tim[p][1] if p is not None else 0.0; e = tim[q][0] if q is not None else len(x) / SR
        gp = (q - p) if (p is not None and q is not None) else 2
        off = (i - p) if p is not None else 1
        a0 = s + (e - s) * (off - 0.5) / gp; tim[i] = (a0, a0 + (e - s) / gp * 0.8)
# ajustes medidos à mão (13/12): na cena 4 o whisper juntou "três" e "André"; o envelope mostra
# "Capítulo" 13,80–14,32 · "três" 14,34–14,86 · silêncio · "André" 15,10–15,58 · silêncio · "André era…" 15,90
FIX = {(3, 0): [(13.80, 14.32), (14.34, 14.86)], (3, 1): [(15.10, 15.58)], (4, 0): {0: (15.90, 16.30)}}
n0 = 0
for k, ps in enumerate(CENAS):
    for j, (t, _) in enumerate(ps):
        m = len(t.split()); f = FIX.get((k, j))
        if isinstance(f, list):
            for i in range(m): tim[n0 + i] = f[i]
        elif isinstance(f, dict):
            for i, v in f.items(): tim[n0 + i] = v
        n0 += m
print("palavras reconhecidas: %d de %d" % (len(idx), len(script)))
# 2) envelope para achar silêncio
hop = int(0.005 * SR); fr = np.sqrt(np.convolve(x ** 2, np.ones(4 * hop) / (4 * hop), "same"))[::hop] + 1e-9
fdb = 20 * np.log10(fr / fr.max()); QUIET = -38
def corte_ini(t):      # volta até o silêncio (máx. 0,30 s)
    i = int(t * SR / hop)
    for j in range(i, max(0, i - int(0.30 * SR / hop)), -1):
        if fdb[j] < QUIET: return j * hop / SR
    return int(np.argmin(fdb[max(0, i - 60):i + 1]) + max(0, i - 60)) * hop / SR
def corte_fim(t, lim):  # avança até o silêncio (máx. 0,40 s e antes da próxima frase)
    i = int(t * SR / hop); lim_i = int(lim * SR / hop)
    for j in range(i, min(lim_i, i + int(0.40 * SR / hop))):
        if fdb[j] < QUIET: return j * hop / SR
    a, b = i, max(i + 1, min(lim_i, i + 80)); return int(np.argmin(fdb[a:b]) + a) * hop / SR
partes = []; n = 0
for k, ps in enumerate(CENAS):
    for j, (t, pausa) in enumerate(ps):
        m = len(t.split()); partes.append(dict(k=k, j=j, pausa=pausa, ws=[(script[n + i][2], *tim[n + i]) for i in range(m)])); n += m
for i, p in enumerate(partes):
    nxt = partes[i + 1]["ws"][0][1] if i + 1 < len(partes) else len(x) / SR
    p["a"] = corte_ini(p["ws"][0][1]); p["b"] = min(corte_fim(p["ws"][-1][2], nxt), nxt - 0.01)
for i in range(1, len(partes)):       # nunca sobrepor
    if partes[i]["a"] < partes[i - 1]["b"]: partes[i]["a"] = partes[i - 1]["b"] = (partes[i]["a"] + partes[i - 1]["b"]) / 2
# 3) cenas
def fade(s, fi=0.012, fo=0.04):
    s = s.copy(); a, b = int(fi * SR), int(fo * SR); s[:a] *= np.linspace(0, 1, a); s[-b:] *= np.linspace(1, 0, b) ** 1.5; return s
out = {}
for k in range(len(CENAS)):
    buf = np.zeros(0, np.float32); ws = []
    for p in [p for p in partes if p["k"] == k]:
        if p["j"] > 0: buf = np.concatenate([buf, np.zeros(int(p["pausa"] * SR), np.float32)])
        off = len(buf) / SR - p["a"]; seg = fade(x[int(p["a"] * SR):int(p["b"] * SR)])
        ws += [(w, round(off + s, 3), round(off + e, 3)) for w, s, e in p["ws"]]; buf = np.concatenate([buf, seg])
    buf = np.concatenate([buf, np.zeros(int(0.15 * SR), np.float32)])
    sf.write(f"voz/f{k + 1}.wav", buf, SR); out[str(k + 1)] = ws
    # 4) limpeza leve: tira ronco grave, suaviza "s", corta agudo de compressão
    y = sosfiltfilt(butter(2, 85, "high", fs=SR, output="sos"), buf)
    band = sosfilt(butter(4, [5000, 9000], "band", fs=SR, output="sos"), y)
    env = np.sqrt(np.convolve(band ** 2, np.ones(240) / 240, mode="same")) + 1e-9
    y = y - band * (1 - np.minimum(1.0, (0.035 / env) ** 0.6))
    y = sosfiltfilt(butter(6, 11000, "low", fs=SR, output="sos"), y)
    sf.write(f"voz/f{k + 1}_limpa.wav", y.astype(np.float32), SR)
    print(k + 1, "%.2f s" % (len(buf) / SR), " | ".join("%.2f–%.2f" % (p["a"], p["b"]) for p in partes if p["k"] == k))
json.dump(out, open("voz/words.json", "w"), ensure_ascii=False, indent=0)
print("fala total %.1f s" % sum(v[-1][2] - v[0][1] for v in out.values()))
