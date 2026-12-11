"""Linha do tempo: A tentação de Jesus (9 cenas + convite, Mateus 4:1–11).
Cada cena dura o tempo da sua fala; o trecho do vídeo do usuário é esticado/encolhido para caber exatamente nela."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
_W = json.load(open(f"{D}/voz/words.json"))
# titulo, ref (do usuário), trecho do vídeo original [a, b] em segundos
CENAS = [
    dict(titulo="40 DIAS NO DESERTO", ref="MATEUS 4:1-2", src=(0.0, 10.0), pre=0.5),
    dict(titulo="1ª TENTAÇÃO: A FOME", ref="MATEUS 4:3", src=(10.0, 20.0), pre=0.45),
    dict(titulo="A RESPOSTA: A PALAVRA", ref="MATEUS 4:4 · DEUTERONÔMIO 8:3", src=(20.0, 30.0), pre=0.45),
    dict(titulo="2ª TENTAÇÃO: TESTAR A DEUS", ref="MATEUS 4:5-6 · SALMO 91:11-12", src=(30.0, 44.5), pre=0.45),
    dict(titulo="“NÃO TENTARÁS O SENHOR”", ref="MATEUS 4:7 · DEUTERONÔMIO 6:16", src=(44.5, 50.0), pre=0.45),
    dict(titulo="3ª TENTAÇÃO: O PODER", ref="MATEUS 4:8-9", src=(50.0, 60.0), pre=0.45),
    dict(titulo="“SÓ A DEUS ADORARÁS”", ref="MATEUS 4:10 · DEUTERONÔMIO 6:13", src=(60.0, 70.0), pre=1.1),
    dict(titulo="OS ANJOS O SERVIRAM", ref="MATEUS 4:11", src=(70.0, 80.5), pre=0.45),
    dict(titulo="ELE VENCEU.|VOCÊ TAMBÉM PODE", ref="HEBREUS 4:15", src=(80.5, 90.4), pre=0.45),
    dict(titulo=None, ref=None, src=None, pre=0.5, pos=1.6),     # convite final (sobre o último quadro)
]
CARTAO = 3.4   # cartão final "MATEUS 4:1-11" depois da última fala da cena 9
t = 0.0
for i, c in enumerate(CENAS, 1):
    w = _W[str(i)]; fala = w[-1][2] - w[0][1]
    if "pos" not in c:
        if i == 9: c["pos"] = 1.0 + CARTAO
        else:
            src_len = c["src"][1] - c["src"][0]
            c["pos"] = min(4.0, max(0.9, src_len - c["pre"] - fala))
    c["ini"] = t; c["voz_em"] = t + c["pre"] - w[0][1]
    c["fala_ini"] = t + c["pre"]; c["fala_fim"] = c["voz_em"] + w[-1][2]
    c["fim"] = c["fala_fim"] + c["pos"]
    c["words"] = [(x, c["voz_em"] + a, c["voz_em"] + b) for x, a, b in w]
    if c["src"]:
        a, b = c["src"]; dur = c["fim"] - c["ini"]
        if (b - a) / dur > 1.25: b = a + dur * 1.25     # não acelerar mais que 25%: corta o fim do trecho
        c["src"] = (a, b); c["fator"] = dur / (b - a)   # >1 = câmera lenta
    t = c["fim"]
DUR = t
def quando(cena, palavra, n=1):
    k = 0
    for x, a, b in CENAS[cena - 1]["words"]:
        if x.strip(".,!?:…").lower() == palavra.lower():
            k += 1
            if k == n: return a
    raise KeyError(palavra)
T_VAITE = quando(7, "Vai-te")
T_FINAL = CENAS[8]["fala_fim"]
T_GOSTOU = quando(10, "gostou")
T_COMENTE = quando(10, "comente"); T_LIKE = quando(10, "like"); T_INSCREVA = quando(10, "inscreva")
if __name__ == "__main__":
    for i, c in enumerate(CENAS, 1):
        print(i, "ini %.2f fim %.2f (%.1f s)" % (c["ini"], c["fim"], c["fim"] - c["ini"]), "src", c["src"], "fator %.2f" % c.get("fator", 0))
    print("DUR %.2f  vai-te %.2f  final %.2f" % (DUR, T_VAITE, T_FINAL))
