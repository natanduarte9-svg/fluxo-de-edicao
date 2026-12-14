"""Configuração do capítulo: tudo o que muda de um capítulo para outro. render.py, render_v.py e linha.py leem daqui.
Capítulo 4 — Tomé. Imagens (geradas pelo usuário no Gemini) em $W/img4/1.jpg … 8.jpg, na ordem da história:
1 estrada para a Judeia · 2 última ceia · 3 Tomé de braços cruzados (dúvida) · 4 de joelhos diante de Jesus
5 navio chegando à Índia · 6 ensinando na aldeia · 7 orando no monte e o soldado indiano erguendo a lança atrás dele (Tome7b, pedido do usuário) · 8 cruz de pedra ao amanhecer.
Voz: CapCut (um áudio só) cortada em 16 cenas por voz_capcut.py (só nos silêncios, com respiro entre frases)."""
N = 4; ROMANO = "IV"; NOME = "Tomé"; SUB = "ver para crer"
MARCADOR = "CAPÍTULO 4 · TOMÉ"
IMGDIR = "img4"
# k: (tipo, imagem, transição de entrada, pós)
DEF = {
 1: ("img", "3", "bloom", 1.5),
 2: ("cruz", None, "wipe", 1.4),
 3: ("titulo", None, "bloom", 1.0),
 4: ("capitulo", None, "page", 3.4),   # cartão parado ~5 s (dá para ler "ver para crer")
 5: ("img", "1", "wipe", 1.2),
 6: ("img", "1", "wipe", 1.4),
 7: ("img", "2", "wipe", 1.3),
 8: ("img", "3", "wipe", 1.3),
 9: ("img", "4", "wipe", 1.6),
 10: ("img", "4", "wipe", 1.4),
 11: ("img", "5", "wipe", 1.3),
 12: ("img", "6", "wipe", 1.3),
 13: ("img", "7", "wipe", 1.5),
 14: ("img", "8", "wipe", 1.6),
 15: ("frase", None, "mist", 2.6),
 16: ("cruz2", None, "page", 4.2),
}
K_TITULO, K_CAP = 3, 4
PAL_NOME = "tomé"
CRUZ = {2: "lanca", 16: "faca"}     # a lança (Tomé) e a faca (gancho de Bartolomeu)
MARC = (5, 14)
# câmera 16:9: (z0, cx0, cy0) -> (z1, cx1, cy1)
CAM = {1: ((1.05, .50, .50), (1.32, .58, .42)),     # aproxima do Tomé de braços cruzados
       5: ((1.03, .50, .50), (1.22, .33, .55)),     # os discípulos com medo
       6: ((1.25, .50, .55), (1.20, .74, .48)),     # de Tomé até Jesus, à frente na estrada
       7: ((1.22, .62, .45), (1.22, .40, .45)),     # da pergunta de Tomé até Jesus
       8: ((1.25, .33, .50), (1.25, .58, .45)),     # dos discípulos animados até Tomé, cético
       9: ((1.03, .50, .50), (1.24, .55, .50)),     # Jesus mostra a mão, Tomé de joelhos
       10: ((1.30, .62, .55), (1.06, .50, .50)),
       11: ((1.25, .24, .45), (1.05, .58, .50)),    # de Tomé no barco até a terra nova
       12: ((1.03, .50, .50), (1.22, .44, .50)),
       13: ((1.24, .36, .52), (1.20, .58, .40)),    # de Tomé orando até o soldado com a lança erguida
       14: ((1.28, .32, .50), (1.03, .50, .50))}    # da cruz de pedra até o amanhecer
CAMV = {1: ((1.00, .55, .50), (1.10, .58, .45)),
        5: ((1.00, .45, .52), (1.08, .30, .55)),
        6: ((1.05, .50, .52), (1.05, .75, .48)),
        7: ((1.05, .62, .45), (1.05, .40, .45)),
        8: ((1.05, .33, .50), (1.05, .58, .45)),
        9: ((1.00, .50, .50), (1.10, .56, .50)),
        10: ((1.10, .62, .52), (1.00, .52, .50)),
        11: ((1.08, .22, .45), (1.00, .55, .50)),
        12: ((1.00, .45, .50), (1.10, .42, .50)),
        13: ((1.05, .36, .52), (1.05, .62, .40)),
        14: ((1.10, .32, .50), (1.00, .45, .50))}
# efeitos: k: (tipo, (cena, palavra))   tipos: fogo, raio, luz (dourada cresce), escurece
FX = {9: ("luz", (9, "meu")), 13: ("escurece", (13, "atravessado")), 14: ("luz", (14, "igreja"))}
POEIRA = {1, 5, 6, 11, 12, 14}
NOTAS = {
 2: [("segundo a tradição", ("2", "segundo"))],
 5: [("João 11:16", None)],
 6: [("João 11:16", None)],
 7: [("João 14:5-6", None)],
 8: [("João 20:24-25", None)],
 9: [("João 20:26-28", None)],
 10: [("João 20:29", None)],
 11: [("Eusébio, Hist. Eclesiástica 3.1", None)],
 12: [("cristãos de São Tomé · Kerala, Índia", None)],
 13: [("Atos de Tomé · texto antigo, séc. III", ("13", "segundo"))],
 14: [("Basílica de São Tomé · Chennai", None)],
 16: [("Capítulo 5 · em breve", None)],
}
FRASE_H = [("O homem que precisou ver para crer", 0, 6), ("morreu levando a fé", 7, 10), ("a quem nunca tinha visto.", 11, 15)]
FRASE_V = [("O homem que", 0, 2), ("precisou ver para crer", 3, 6), ("morreu levando a fé", 7, 10), ("a quem nunca", 11, 13), ("tinha visto.", 14, 15)]
FRASE_REF = "João 20:29"
# música (musica.py) e mixagem (mix.py): mistério → tensão → íntimo → dúvida → REVELAÇÃO (cena 9) →
# viagem à Índia (cor oriental: flauta, cítara, tambores de mão) → martírio solene → final calmo
INT = {1: .55, 2: .70, 3: .75, 4: .50, 5: .45, 6: .62, 7: .35, 8: .50, 9: .95, 10: .70, 11: .72, 12: .66, 13: .85, 14: .62, 15: .28, 16: .15}
MELO = {3, 7, 10, 14, 15}
VIOLINOS = {2, 3, 6, 9, 10, 11, 12, 13, 14}
MELO_VIOLINO = {9, 10, 12, 13, 14}   # violino cantando a melodia: revelação, Índia, martírio, a igreja
TREMOLO = {2, 8, 13}
SEM_VIOLA = {15, 16}
PULSO = {1, 2, 3, 5, 6, 8, 9, 11}
TAMBOR = {2, 3, 6, 9, 13}
CALMA = {15, 16}
INDIA = set()                        # pedido do usuário (14/12): SEM trocar a trilha na Índia — a mesma orquestra o vídeo todo
SUBIDA = 9                           # rufo + cordas crescendo antes da revelação
SELO = (K_CAP, "capítulo")
TROVAO = (13, "atravessado")
CLIMAX = (9, "meu")
RESPIROS = [(8, "se"), (9, "meu"), (15, "morreu")]   # silêncio na trilha logo antes de "Meu Senhor e meu Deus!"
