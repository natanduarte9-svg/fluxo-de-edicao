"""Configuração do capítulo: tudo o que muda de um capítulo para outro. render.py, render_v.py e linha.py leem daqui.
Capítulo 5 — Bartolomeu (Natanael). Imagens (geradas pelo usuário no Gemini) em $W/img5/1.jpg … 8.jpg:
1 Natanael lendo debaixo da figueira, Filipe correndo · 2 o encontro com Jesus no caminho · 3 Natanael de joelhos
diante de Jesus (figueira atrás) · 4 o céu aberto com anjos · 5 viagem pela Armênia (Ararat) · 6 corte do rei
armênio ouvindo · 7 Bartolomeu levado pelos soldados, o irmão do rei na sacada · 8 igreja armênia com khachkar.
Voz: CapCut (um áudio só) cortada em 17 cenas por voz_capcut.py (só nos silêncios, com respiro entre frases).
Cena 17 = chamada de inscrição (regra fixa do canal desde 16/12)."""
N = 5; ROMANO = "V"; NOME = "Bartolomeu"; SUB = "sem falsidade"
MARCADOR = "CAPÍTULO 5 · BARTOLOMEU"
IMGDIR = "img5"
# k: (tipo, imagem, transição de entrada, pós)
DEF = {
 1: ("img", "2", "bloom", 1.5),
 2: ("cruz", None, "wipe", 1.4),
 3: ("titulo", None, "bloom", 1.0),
 4: ("capitulo", None, "page", 3.4),
 5: ("img", "1", "wipe", 1.2),
 6: ("img", "1", "wipe", 1.4),
 7: ("img", "2", "wipe", 1.2),
 8: ("img", "2", "wipe", 1.4),
 9: ("img", "3", "wipe", 1.8),
 10: ("img", "4", "wipe", 1.6),
 11: ("img", "5", "wipe", 1.3),
 12: ("img", "6", "wipe", 1.3),
 13: ("img", "7", "wipe", 1.6),
 14: ("img", "8", "wipe", 1.6),
 15: ("frase", None, "mist", 2.6),
 16: ("cruz2", None, "page", 1.8),
 17: ("inscreva", None, "mist", 3.6),
}
K_TITULO, K_CAP = 3, 4
PAL_NOME = "bartolomeu"
CRUZ = {2: "faca", 16: "espada"}    # a faca (Bartolomeu) e a espada (gancho de Mateus)
MARC = (5, 14)
# câmera 16:9: (z0, cx0, cy0) -> (z1, cx1, cy1)
CAM = {1: ((1.35, .24, .38), (1.22, .66, .40)),     # do rosto desconfiado de Natanael até Jesus
       5: ((1.03, .50, .50), (1.28, .30, .45)),     # aproxima de Natanael debaixo da figueira
       6: ((1.28, .32, .45), (1.20, .70, .45)),     # de Natanael até Filipe correndo
       7: ((1.05, .50, .50), (1.25, .45, .50)),
       8: ((1.25, .80, .45), (1.25, .30, .42)),     # de Jesus até Natanael surpreso
       9: ((1.03, .50, .50), (1.30, .42, .50)),     # Natanael de joelhos: "Rabi, tu és o Filho de Deus!"
       10: ((1.30, .55, .65), (1.10, .65, .35)),    # sobe até o céu aberto
       11: ((1.25, .25, .50), (1.05, .60, .45)),    # de Bartolomeu até o Ararat
       12: ((1.22, .35, .50), (1.22, .72, .50)),    # de Bartolomeu até o rei
       13: ((1.35, .70, .28), (1.15, .32, .58)),    # do irmão do rei na sacada até Bartolomeu, calmo
       14: ((1.28, .82, .62), (1.03, .50, .50))}    # da cruz de pedra até a igreja
CAMV = {1: ((1.05, .24, .40), (1.05, .66, .42)),
        5: ((1.00, .40, .50), (1.10, .28, .48)),
        6: ((1.05, .30, .48), (1.05, .70, .48)),
        7: ((1.00, .45, .50), (1.08, .42, .50)),
        8: ((1.05, .80, .45), (1.05, .30, .45)),
        9: ((1.00, .45, .50), (1.12, .40, .52)),
        10: ((1.10, .55, .62), (1.00, .65, .45)),
        11: ((1.08, .22, .50), (1.00, .60, .45)),
        12: ((1.05, .33, .50), (1.05, .75, .50)),
        13: ((1.15, .70, .35), (1.05, .30, .55)),
        14: ((1.10, .82, .55), (1.00, .50, .50))}
# efeitos: k: (tipo, (cena, palavra))   tipos: fogo, raio, luz (dourada cresce), escurece
FX = {9: ("luz", (9, "rabi")), 10: ("luz", (10, "vereis")), 13: ("escurece", (13, "esfolado")), 14: ("luz", (14, "igreja"))}
POEIRA = {1, 5, 6, 9, 10, 11, 14}
NOTAS = {
 2: [("segundo a tradição", ("2", "segundo"))],
 5: [("Mateus 10:3 · João 1:45", None)],
 6: [("João 1:45-46", None)],
 7: [("João 1:46", None)],
 8: [("João 1:47-48", None)],
 9: [("João 1:48-49", None)],
 10: [("João 1:50-51", None)],
 11: [("Eusébio, Hist. Eclesiástica 5.10", None)],
 12: [("tradição armênia", ("12", "segundo"))],
 13: [("tradição armênia", ("13", "segundo"))],
 14: [("Igreja Apostólica Armênia", None)],
 16: [("Capítulo 6 · em breve", None)],
}
FRASE_H = [("O homem que duvidou de Nazaré", 0, 5), ("deu a vida pelo Nazareno.", 6, 10)]
FRASE_V = [("O homem que", 0, 2), ("duvidou de Nazaré", 3, 5), ("deu a vida", 6, 8), ("pelo Nazareno.", 9, 10)]
FRASE_REF = "João 1:46"
# música: a MESMA orquestra do começo ao fim (pedido do usuário no cap. 4), só a intensidade muda.
# desconfiança → encontro → REVELAÇÃO ("Rabi, tu és o Filho de Deus!", cena 9) → céu aberto → viagem → martírio → calma
INT = {1: .55, 2: .70, 3: .75, 4: .50, 5: .40, 6: .50, 7: .45, 8: .60, 9: .95, 10: .80, 11: .70, 12: .62, 13: .85, 14: .62, 15: .28, 16: .40, 17: .15}
MELO = {3, 7, 10, 14, 15}
VIOLINOS = {2, 3, 6, 8, 9, 10, 11, 12, 13, 14}
MELO_VIOLINO = {9, 10, 11, 13, 14}
TREMOLO = {2, 8, 13}
SEM_VIOLA = {15, 17}
PULSO = {1, 2, 3, 5, 6, 8, 9, 11}
TAMBOR = {2, 3, 6, 9, 13}
CALMA = {15, 17}
INDIA = set()
SUBIDA = 9
SELO = (K_CAP, "capítulo")
TROVAO = (13, "esfolado")
CLIMAX = (9, "rabi")
RESPIROS = [(9, "rabi"), (15, "deu")]   # a trilha some logo antes de "Rabi, tu és o Filho de Deus!" e de "deu a vida"
K_INSCREVA = 17
