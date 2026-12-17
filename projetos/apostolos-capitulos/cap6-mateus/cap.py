"""Configuração do capítulo: tudo o que muda de um capítulo para outro. render.py, render_v.py e linha.py leem daqui.
Capítulo 6 — Mateus (Levi). Imagens (geradas pelo usuário no Gemini) em $W/img6/1.jpg … 8.jpg:
1 Mateus na coletoria, à beira do mar, o povo olhando com raiva · 2 Jesus chama Mateus · 3 Mateus deixa as moedas e segue
Jesus · 4 a festa na casa de Mateus, os fariseus no canto · 5 Mateus escrevendo o evangelho · 6 ensinando na Etiópia ·
7 orando no altar, o soldado entrando com a espada · 8 catedral de Salerno.
Voz: CapCut (um áudio só) cortada em 17 cenas por voz_capcut.py. Cena 17 = chamada de inscrição (regra do canal)."""
N = 6; ROMANO = "VI"; NOME = "Mateus"; SUB = "o publicano"
MARCADOR = "CAPÍTULO 6 · MATEUS"
IMGDIR = "img6"
DEF = {
 1: ("img", "1", "bloom", 1.5),
 2: ("cruz", None, "wipe", 1.4),
 3: ("titulo", None, "bloom", 1.0),
 4: ("capitulo", None, "page", 3.4),
 5: ("img", "1", "wipe", 1.3),
 6: ("img", "2", "wipe", 1.6),
 7: ("img", "3", "wipe", 1.4),
 8: ("img", "4", "wipe", 1.2),
 9: ("img", "4", "wipe", 1.8),
 10: ("img", "5", "wipe", 1.3),
 11: ("img", "5", "wipe", 1.5),
 12: ("img", "6", "wipe", 1.3),
 13: ("img", "7", "wipe", 1.6),
 14: ("img", "8", "wipe", 1.6),
 15: ("frase", None, "mist", 2.6),
 16: ("cruz2", None, "page", 1.8),
 17: ("inscreva", None, "mist", 3.6),
}
K_TITULO, K_CAP = 3, 4
PAL_NOME = "mateus"
CRUZ = {2: "espada", 16: "latina"}    # a espada (Mateus) e a cruz (gancho de Filipe)
MARC = (5, 14)
CAM = {1: ((1.30, .66, .50), (1.30, .26, .52)),     # do povo com raiva até Mateus contando moedas
       5: ((1.03, .50, .50), (1.30, .25, .55)),
       6: ((1.25, .66, .45), (1.30, .27, .45)),     # de Jesus até o rosto de Mateus, surpreso
       7: ((1.25, .20, .62), (1.15, .55, .50)),     # das moedas largadas na mesa até Mateus seguindo Jesus
       8: ((1.03, .50, .50), (1.22, .58, .50)),
       9: ((1.30, .17, .50), (1.25, .55, .45)),     # dos fariseus até Jesus
       10: ((1.03, .50, .50), (1.30, .42, .60)),    # aproxima da mão escrevendo
       11: ((1.30, .30, .40), (1.10, .40, .50)),
       12: ((1.25, .66, .45), (1.05, .50, .50)),
       13: ((1.30, .25, .52), (1.30, .72, .52)),    # de Mateus orando até o soldado com a espada
       14: ((1.30, .80, .35), (1.03, .50, .50))}    # da torre até a catedral inteira
CAMV = {1: ((1.05, .66, .50), (1.05, .26, .52)),
        5: ((1.00, .30, .52), (1.10, .25, .55)),
        6: ((1.05, .66, .45), (1.08, .27, .45)),
        7: ((1.05, .20, .60), (1.00, .55, .50)),
        8: ((1.00, .50, .50), (1.08, .55, .50)),
        9: ((1.08, .17, .50), (1.05, .55, .45)),
        10: ((1.00, .40, .50), (1.12, .42, .58)),
        11: ((1.10, .30, .42), (1.00, .40, .50)),
        12: ((1.08, .68, .45), (1.00, .55, .50)),
        13: ((1.10, .25, .52), (1.10, .72, .52)),
        14: ((1.10, .80, .40), (1.00, .55, .50))}
FX = {6: ("luz", (6, "segue")), 9: ("luz", (9, "sãos")), 13: ("escurece", (13, "espada")), 14: ("luz", (14, "catedral"))}
POEIRA = {1, 5, 6, 7, 12, 14}
NOTAS = {
 2: [("segundo a tradição", ("2", "segundo"))],
 5: [("Marcos 2:13-14", None)],
 6: [("Mateus 9:9", None)],
 7: [("Lucas 5:27-28", None)],
 8: [("Lucas 5:29", None)],
 9: [("Mateus 9:11-13", None)],
 10: [("Papias, citado por Eusébio · Hist. Ecl. 3.39", None)],
 11: [("Mateus 10:3", None)],
 12: [("Eusébio, Hist. Eclesiástica 3.24", None)],
 13: [("Legenda Áurea · tradição", ("13", "segundo"))],
 14: [("Catedral de Salerno · Itália", None)],
 16: [("Capítulo 7 · em breve", None)],
}
FRASE_H = [("O homem que contava moedas", 0, 4), ("deixou ao mundo um tesouro muito maior:", 5, 11), ("o evangelho.", 12, 13)]
FRASE_V = [("O homem que", 0, 2), ("contava moedas", 3, 4), ("deixou ao mundo", 5, 7), ("um tesouro muito maior:", 8, 11), ("o evangelho.", 12, 13)]
FRASE_REF = "Mateus 9:9"
# música: a MESMA orquestra de sempre, só a intensidade muda. Clímax: "Os sãos não precisam de médico…" (cena 9)
INT = {1: .55, 2: .70, 3: .75, 4: .50, 5: .45, 6: .70, 7: .60, 8: .55, 9: .95, 10: .60, 11: .62, 12: .70, 13: .85, 14: .62, 15: .28, 16: .40, 17: .15}
MELO = {3, 7, 10, 14, 15}
VIOLINOS = {2, 3, 6, 7, 9, 10, 11, 12, 13, 14}
MELO_VIOLINO = {6, 9, 11, 13, 14}
TREMOLO = {2, 8, 13}
SEM_VIOLA = {15, 17}
PULSO = {1, 2, 3, 5, 6, 8, 9, 12}
TAMBOR = {2, 3, 6, 9, 13}
CALMA = {15, 17}
INDIA = set()
SUBIDA = 9
SELO = (K_CAP, "capítulo")
TROVAO = (13, "espada")
CLIMAX = (9, "sãos")
RESPIROS = [(6, "segue"), (9, "respondeu"), (15, "deixou")]
K_INSCREVA = 17
