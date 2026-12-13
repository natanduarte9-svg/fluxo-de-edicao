"""Configuração do capítulo: tudo o que muda de um capítulo para outro. render.py, render_v.py e linha.py leem daqui.
Capítulo 3 — André. Imagens (geradas pelo usuário no Gemini) em $W/img3/1.jpg … 8.jpg, já na ordem da história:
1 Jordão (João Batista aponta Jesus) · 2 André corre até Pedro · 3 André leva Pedro a Jesus · 4 menino dos pães
5 os gregos no Templo · 6 André velho pregando no porto · 7 cruz em X em Patras · 8 cruz vazia ao amanhecer.
Voz: CapCut (gerada pelo usuário, um áudio só) cortada em cenas por voz_capcut.py."""
N = 3; ROMANO = "III"; NOME = "André"; SUB = "o primeiro chamado"
MARCADOR = "CAPÍTULO 3 · ANDRÉ"
IMGDIR = "img3"
# k: (tipo, imagem, transição de entrada, pós)
DEF = {
 1: ("img", "1", "bloom", 1.4),
 2: ("cruz", None, "wipe", 1.4),
 3: ("titulo", None, "bloom", 1.0),
 4: ("capitulo", None, "page", 3.4),   # +2 s: dá tempo de ler "o primeiro chamado"
 5: ("img", "2", "wipe", 1.2),
 6: ("img", "1", "wipe", 1.3),
 7: ("img", "2", "wipe", 1.2),
 8: ("img", "3", "wipe", 1.3),
 9: ("img", "4", "wipe", 1.4),
 10: ("img", "5", "wipe", 1.3),
 11: ("img", "6", "wipe", 1.3),
 12: ("img", "7", "wipe", 1.5),
 13: ("img", "8", "wipe", 1.6),
 14: ("frase", None, "mist", 2.6),
 15: ("cruz2", None, "page", 4.2),
}
K_TITULO, K_CAP = 3, 4
PAL_NOME = "andré"                  # palavra da fala do cartão em que o nome é escrito
CRUZ = {2: "x", 15: "lanca"}        # forma pintada: cruz em X (André) e a lança (gancho de Tomé)
MARC = (5, 13)                      # cenas com o marcador "CAPÍTULO 3 · ANDRÉ"
# câmera 16:9: (z0, cx0, cy0) -> (z1, cx1, cy1)
CAM = {1: ((1.05, .52, .50), (1.28, .60, .48)),     # aproxima de João Batista e André
       5: ((1.28, .66, .58), (1.05, .52, .50)),     # do pescador Pedro no barco até a praia toda
       6: ((1.22, .58, .45), (1.22, .28, .45)),     # do braço de João até Jesus, lá longe
       7: ((1.20, .36, .52), (1.20, .64, .54)),     # André correndo → Pedro
       8: ((1.03, .50, .50), (1.20, .44, .52)),
       9: ((1.03, .50, .50), (1.22, .45, .58)),     # fecha no menino com o cesto
       10: ((1.20, .30, .50), (1.04, .50, .50)),
       11: ((1.22, .25, .45), (1.04, .50, .50)),
       12: ((1.03, .50, .50), (1.25, .80, .35)),    # sobe até André na cruz
       13: ((1.22, .72, .45), (1.03, .55, .50))}
CAMV = {1: ((1.00, .55, .50), (1.10, .60, .48)),
        5: ((1.05, .66, .55), (1.00, .40, .50)),
        6: ((1.05, .60, .45), (1.05, .20, .45)),
        7: ((1.00, .32, .52), (1.00, .66, .54)),
        8: ((1.00, .30, .50), (1.08, .55, .52)),
        9: ((1.00, .50, .55), (1.10, .45, .58)),
        10: ((1.00, .30, .50), (1.00, .62, .50)),
        11: ((1.10, .22, .45), (1.00, .45, .50)),
        12: ((1.00, .60, .50), (1.12, .80, .40)),
        13: ((1.10, .75, .45), (1.00, .65, .50))}
# efeitos: k: (tipo, (cena, palavra))   tipos: fogo (brasas tremem), raio, luz (dourada cresce), escurece
FX = {6: ("luz", (6, "eis")), 9: ("luz", (9, "multiplicou")), 12: ("escurece", (12, "cordas")),
      13: ("luz", (13, "séculos"))}
POEIRA = {5, 6, 9, 11, 13}
NOTAS = {
 2: [("segundo a tradição", ("2", "segundo"))],
 5: [("Mateus 4:18 · João 1:40", None)],
 6: [("João 1:35-39", None)],
 7: [("João 1:41-42", None)],
 8: [("João 1:40-42", None)],
 9: [("João 6:8-9", None)],
 10: [("João 12:20-22", None)],
 11: [("Eusébio, Hist. Eclesiástica 3.1", None)],
 12: [("Atos de André · texto antigo, séc. II", ("12", "segundo"))],
 13: [("cruz em X · tradição medieval", ("13", "séculos"))],
 15: [("Capítulo 4 · em breve", None)],
}
FRASE_H = [("O homem que vivia levando os outros até Jesus", 0, 8), ("terminou a vida fazendo o mesmo.", 9, 14)]
FRASE_V = [("O homem que vivia", 0, 3), ("levando os outros", 4, 6), ("até Jesus", 7, 8), ("terminou a vida", 9, 11), ("fazendo o mesmo.", 12, 14)]
FRASE_REF = "João 1:41-42"
# música (musica.py) e mixagem (mix.py) — trilha mais envolvente (pedido 13/12): pulso nas partes de tensão,
# clímax em Patras, final calmo só com piano
INT = {1: .55, 2: .70, 3: .75, 4: .50, 5: .30, 6: .40, 7: .55, 8: .45, 9: .65, 10: .55, 11: .75, 12: .95, 13: .80, 14: .25, 15: .15}
MELO = {3, 6, 9, 13, 14}             # cenas com a melodia do piano
VIOLINOS = {2, 3, 9, 11, 12, 13}     # cenas com violinos
MELO_VIOLINO = {9, 13}               # violino cantando a melodia
TREMOLO = {2, 12}                    # tensão
SEM_VIOLA = {14, 15}
PULSO = {1, 2, 3, 7, 9, 11, 12}      # pulso rítmico (cordas curtas + tambores)
TAMBOR = {2, 3, 11, 12}              # tambores graves (taiko/gran cassa)
CALMA = {14, 15}                     # final: só piano e cordas suaves
SELO = (K_CAP, "capítulo")           # impactos (no máximo 3): selo, cordas, clímax
TROVAO = (12, "cordas")
CLIMAX = (13, "séculos")
RESPIROS = [(7, "achamos"), (14, "terminou")]   # a trilha some um instante antes
