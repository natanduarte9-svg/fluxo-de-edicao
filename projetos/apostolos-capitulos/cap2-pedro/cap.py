"""Configuração do capítulo: tudo o que muda de um capítulo para outro. render.py, render_v.py e linha.py leem daqui.
Capítulo 2 — Simão Pedro. Imagens (geradas pelo usuário no Gemini) em $W/img2/1.jpg … 8.jpg."""
N = 2; ROMANO = "II"; NOME = "Pedro"; SUB = "Simão, filho de Jonas"
MARCADOR = "CAPÍTULO 2 · PEDRO"
IMGDIR = "img2"
# k: (tipo, imagem, transição de entrada, pós)
DEF = {
 1: ("img", "3", "bloom", 0.6),
 2: ("cruz", None, "wipe", 1.0),
 3: ("titulo", None, "bloom", 1.0),
 4: ("capitulo", None, "page", 1.4),
 5: ("img", "1", "wipe", 0.8),
 6: ("img", "2", "wipe", 0.9),
 7: ("img", "3", "wipe", 0.9),
 8: ("img", "4", "wipe", 0.9),
 9: ("img", "5", "wipe", 1.1),
 10: ("img", "6", "wipe", 1.0),
 11: ("img", "7", "wipe", 0.9),
 12: ("img", "8", "wipe", 1.1),
 13: ("cruz", None, "wipe", 1.1),
 14: ("frase", None, "mist", 1.9),
 15: ("cruz2", None, "page", 4.2),
}
K_TITULO, K_CAP = 3, 4
PAL_NOME = "simão"                  # palavra da fala do cartão em que o nome é escrito
CRUZ = {2: "invertida", 13: "invertida", 15: "x"}   # forma da cruz pintada em cada cena
MARC = (5, 12)                      # cenas com o marcador "CAPÍTULO 2 · PEDRO"
# câmera 16:9: (z0, cx0, cy0) -> (z1, cx1, cy1)   (conferir depois de ver as imagens)
CAM = {1: ((1.25, .52, .55), (1.08, .48, .48)),
       5: ((1.04, .50, .50), (1.16, .62, .45)),
       6: ((1.25, .45, .40), (1.05, .50, .50)),
       7: ((1.03, .50, .50), (1.20, .42, .48)),
       8: ((1.18, .30, .50), (1.18, .65, .48)),
       9: ((1.03, .50, .50), (1.18, .35, .55)),
       10: ((1.04, .50, .50), (1.16, .52, .50)),
       11: ((1.25, .38, .40), (1.02, .50, .50)),
       12: ((1.03, .55, .50), (1.18, .50, .45))}
CAMV = {1: ((1.20, .50, .55), (1.05, .45, .48)),
        5: ((1.00, .25, .50), (1.05, .68, .48)),
        6: ((1.20, .45, .40), (1.00, .50, .50)),
        7: ((1.00, .40, .50), (1.12, .42, .50)),
        8: ((1.05, .30, .50), (1.05, .68, .48)),
        9: ((1.00, .55, .45), (1.12, .33, .55)),
        10: ((1.00, .35, .50), (1.05, .65, .50)),
        11: ((1.10, .38, .45), (1.00, .45, .50)),
        12: ((1.00, .65, .50), (1.10, .45, .45))}
# efeitos: k: (tipo, (cena, palavra))   tipos: fogo (brasas tremem), raio, luz (dourada cresce), escurece
FX = {1: ("raio", (1, "negou")), 7: ("raio", (7, "vento")), 8: ("fogo", None), 10: ("fogo", None),
      12: ("luz", (12, "vou")), 9: ("escurece", (9, "chorou"))}
POEIRA = {5, 6, 10, 11, 12}
NOTAS = {
 2: [("segundo a tradição", ("2", "segundo"))],
 5: [("Mateus 4:18-19", None)],
 6: [("João 1:42 · Mateus 16:18", None)],
 7: [("Mateus 14:28-31", None)],
 8: [("Mateus 26:33-35, 69-74", None)],
 9: [("Lucas 22:60-62", None)],
 10: [("João 21:15-17", None)],
 11: [("Atos 2:14, 41", None)],
 12: [("Atos de Pedro · texto antigo, séc. II", ("12", "um"))],
 13: [("Eusébio, Hist. Eclesiástica 3.1 · João 21:18-19", None)],
 15: [("Capítulo 3 · em breve", None)],
}
FRASE_H = [("O homem que negou Jesus três vezes", 0, 6), ("morreu se recusando a negá-lo.", 7, 11)]
FRASE_V = [("O homem que negou", 0, 3), ("Jesus três vezes", 4, 6), ("morreu se recusando", 7, 9), ("a negá-lo.", 10, 11)]
FRASE_REF = "João 21:19"
# música (musica.py) e mixagem (mix.py)
INT = {1: .45, 2: .30, 3: .60, 4: .40, 5: .35, 6: .40, 7: .60, 8: .50, 9: .35, 10: .65, 11: .70, 12: .50, 13: .55, 14: .45, 15: .30}
MELO = {3, 6, 10, 11, 14}            # cenas com a melodia do piano
VIOLINOS = {3, 7, 11, 12, 13}        # cenas com violinos
MELO_VIOLINO = {10}                  # violino cantando a melodia
TREMOLO = {7}                        # tensão (tempestade)
SEM_VIOLA = {2, 15}
SELO = (K_CAP, "capítulo")           # impactos (no máximo 3): selo, trovão, clímax
TROVAO = (7, "vento")
CLIMAX = (13, "segundo")
RESPIROS = [(9, "jesus"), (12, "senhor")]   # a trilha some um instante antes
