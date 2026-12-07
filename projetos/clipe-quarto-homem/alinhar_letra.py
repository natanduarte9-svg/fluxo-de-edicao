"""Casa a letra oficial (letra.txt) com os tempos da transcrição Whisper (whisper.json) -> palavras_letra.json
[palavra_da_letra, inicio, fim, fim_de_verso]. Palavras sem par recebem tempo interpolado entre as vizinhas.
Uso: python alinhar_letra.py <pasta>"""
import json, sys, re, unicodedata, difflib
P = sys.argv[1]
norm = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
L = []
for ln in open(f"{P}/letra.txt").read().splitlines():
    ln = ln.strip()
    if not ln or ln.startswith("["): continue
    ws = ln.split()
    for i, w in enumerate(ws): L.append([w, None, None, i == len(ws) - 1])
Wh = json.load(open(f"{P}/whisper.json"))
a, b = [norm(x[0]) for x in L], [norm(x[0]) for x in Wh]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
        for k in range(i2 - i1): L[i1 + k][1], L[i1 + k][2] = Wh[j1 + k][1], Wh[j1 + k][2]
    elif tag == "replace" and j2 > j1:     # bloco de tamanhos diferentes: espalha no intervalo
        t0, t1 = Wh[j1][1], Wh[j2 - 1][2]; n = i2 - i1
        for k in range(n): L[i1 + k][1], L[i1 + k][2] = t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n
sem = [i for i, x in enumerate(L) if x[1] is None]
for i in sem:                             # interpola pelas vizinhas
    p = max([j for j in range(i) if L[j][1] is not None], default=None)
    q = min([j for j in range(i + 1, len(L)) if L[j][1] is not None], default=None)
    t0 = L[p][2] if p is not None else 0; t1 = L[q][1] if q is not None else t0 + 0.6
    L[i][1], L[i][2] = t0 + 0.02, max(t0 + 0.2, min(t1 - 0.02, t0 + 0.6))
json.dump(L, open(f"{P}/palavras_letra.json", "w"), ensure_ascii=False)
print(len(L), "palavras;", len(sem), "sem par:", " ".join(L[i][0] for i in sem)[:400])
