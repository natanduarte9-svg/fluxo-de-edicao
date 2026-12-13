"""Linha do tempo do teste "Como terminou a vida de cada apóstolo" (abertura + capítulo 1, Tiago).
Cada cena dura o que dura a sua fala: pré + fala + pós. A cena seguinte entra pintando por cima
(pincelada) durante TR segundos, sobrepondo o fim da anterior."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(AQUI, "voz/words.json")))
TR = 1.1    # duração da transição (pincelada / virada de página)
PRE = 0.65
# k: (tipo, imagem/cartão, transição de entrada, pós)
import cap
DEF = cap.DEF
CENAS = []; t = 0.0
for k in range(1, len(DEF) + 1):
    tipo, img, tr, pos = DEF[k]; ws = WORDS[str(k)]
    ini = t if k == 1 else t - TR
    pre = 1.2 if k == 1 else PRE + (0.25 if tr == "page" else 0)
    voz_em = ini + pre
    fala_fim = voz_em + ws[-1][2]
    fim = fala_fim + pos
    CENAS.append(dict(k=k, tipo=tipo, img=img, tr=tr, ini=ini, fim=fim, voz_em=voz_em,
                      words=[(w, voz_em + a, voz_em + b) for w, a, b in ws]))
    t = fim
DUR = t
def palavra(k, idx): return CENAS[k - 1]["words"][idx]
def acha(k, texto):
    """início da primeira palavra que começa com `texto` na cena k"""
    for w, a, b in CENAS[k - 1]["words"]:
        if w.lower().strip('.,:?!"“”').startswith(texto.lower()): return a
    raise KeyError(texto)
if __name__ == "__main__":
    for c in CENAS: print(c["k"], c["tipo"], c["img"], "%.2f–%.2f (%.1f s)" % (c["ini"], c["fim"], c["fim"] - c["ini"]))
    print("DUR %.1f" % DUR)
