"""Voz do CapCut (um áudio só, gerado pelo usuário) → uma faixa por cena, no ritmo do documentário.
v2 (13/12, pedido do usuário: "ficou picotado, tem que ter espaçamento de uma frase a outra"):
- o áudio é dividido SÓ nos silêncios reais (envelope < −45 dB por mais de 0,1 s) — nunca no meio de palavra;
  o lugar em que o CapCut emendou frases sem pausa foi medido à mão (28,22/28,46); 119,16 não é cortado (v3);
- entre uma frase e outra entra um respiro (PAUSA) — a pausa original curtinha do CapCut é trocada por ela;
- cada pedaço ganha fade curto (20 ms) e 60 ms de "cauda" para o fim da palavra não ser cortado.
Mapa dos pedaços (início, fim) conferido com transcrição de cada pedaço (faster-whisper).
Gera voz/f<k>.wav, voz/f<k>_limpa.wav e voz/words.json (tempo de cada palavra do roteiro, para a legenda).
Uso: python voz_capcut.py /home/user/andre/voz_capcut.wav /home/user/andre/words_capcut.json"""
import sys, json, re, difflib, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt
SRC, WJ = sys.argv[1], sys.argv[2]
# roteiro por cena: (texto da frase, pausa ANTES dela em s). A legenda e o render leem os textos daqui.
CENAS = [
 [("Ele foi o primeiro a seguir Jesus.", 0), ("Mas quase ninguém lembra o nome dele.", 0.6)],
 [("E, segundo a tradição, pregou por dois dias...", 0), ("amarrado numa cruz.", 0.6)],
 [("Como terminou a vida de cada apóstolo de Jesus.", 0)],
 [("Capítulo três.", 0), ("André.", 0.55)],
 [("André era pescador na Galileia, como o irmão, Simão Pedro.", 0), ("Antes de conhecer Jesus, ele seguia João Batista.", 0.6)],
 [("Um dia, João viu Jesus passar e disse:", 0), ("Eis o Cordeiro de Deus.", 0.4), ("André foi atrás dele...", 0.65), ("e passou aquele dia com Jesus.", 0.45)],
 [("A primeira coisa que ele fez depois foi procurar o irmão.", 0), ("Achamos o Messias!", 0.6), ("E levou Pedro até Jesus.", 0.55)],
 [("Por isso, a tradição o chama de o primeiro chamado.", 0), ("Mas ele passou a vida à sombra do irmão.", 0.65)],
 [("Diante de cinco mil pessoas com fome, os discípulos não sabiam o que fazer.", 0), ("Foi André quem apareceu com um menino.", 0.6),
  ("Está aqui um rapaz que tem cinco pães e dois peixinhos.", 0.55), ("E Jesus multiplicou o pouco que ele trouxe.", 0.65)],
 [("Quando alguns gregos quiseram ver Jesus, foi também André quem os levou até ele.", 0), ("André vivia levando alguém até Jesus.", 0.65)],
 [("Depois da ressurreição, segundo os escritores antigos,", 0), ("André levou o evangelho para longe:", 0.4), ("às terras do Mar Negro e à Grécia.", 0.35)],
 [("Segundo a tradição, na cidade de Patras, na Grécia,", 0), ("o governador mandou prendê-lo numa cruz.", 0.4), ("Não com pregos...", 0.6),
  ("mas com cordas, para que o sofrimento durasse mais.", 0.5)],
 [("E, por dois dias, lá de cima, ele continuou pregando a quem passava.", 0), ("Séculos depois, essa cruz passou a ser pintada em forma de xis:", 0.7),
  ("a cruz de Santo André.", 0.4), ("Até hoje, ela está na bandeira da Escócia.", 0.6)],
 [("O homem que vivia levando os outros até Jesus...", 0), ("terminou a vida fazendo o mesmo, do alto de uma cruz.", 0.5)],
 [("No próximo capítulo:", 0), ("o discípulo que duvidou... e que, segundo a tradição, morreu atravessado por uma lança, na Índia.", 0.45)],
]
# pedaços de áudio de cada frase: lista de (início, fim) no arquivo do CapCut, na mesma ordem das frases acima.
# Dentro de uma frase, os pedaços são juntados com a pausa natural (no mínimo MIN_VIRG, nas vírgulas).
PED = [
 [[(0.0, 2.34)], [(2.48, 4.88)]],
 [[(5.43, 8.29)], [(8.70, 10.19)]],
 [[(10.65, 13.57)]],
 [[(13.82, 14.86)], [(15.08, 15.56)]],
 [[(15.90, 17.99), (18.12, 19.85)], [(20.30, 23.77)]],
 [[(24.02, 26.39)], [(26.84, 28.22)], [(28.46, 30.00)], [(30.36, 32.37)]],
 [[(32.74, 34.62), (34.75, 36.16)], [(36.37, 38.20)], [(38.63, 40.60)]],
 [[(40.86, 44.73)], [(45.16, 47.83)]],
 [[(48.14, 52.88)], [(53.34, 55.73)], [(56.31, 59.25), (59.45, 60.84)], [(61.13, 63.98)]],
 [[(64.28, 68.92)], [(69.11, 71.93)]],
 [[(72.22, 75.86)], [(76.19, 78.65)], [(79.12, 80.66), (81.17, 82.00)]],
 [[(82.33, 85.59)], [(85.92, 88.67)], [(88.98, 90.21)], [(90.63, 91.74), (92.19, 94.08)]],
 [[(94.33, 98.89)], [(99.03, 103.56)], [(103.68, 105.48)], [(106.19, 107.12), (107.27, 109.07)]],
 [[(109.38, 112.56)], [(112.67, 116.23)]],
 [[(116.50, 117.88)], [(117.99, 124.22)]],   # v3: sem corte em 119,16 (ali não há silêncio → picotava)
]
MIN_VIRG = 0.28   # pausa mínima dentro da frase (vírgula), em s
CAUDA = 0.06      # folga no fim de cada pedaço para não comer o fim da palavra
x, SR = sf.read(SRC, dtype="float32")
if x.ndim > 1: x = x.mean(1)
DUR_SRC = len(x) / SR
def norm(w): return re.sub(r"[^a-z0-9áéíóúâêôãõàç]", "", w.lower()).replace("3", "três").replace("x", "xis") if w else w
# tempos das palavras (para a legenda): alinhamento do roteiro com a transcrição
script = [w for ps in CENAS for t, _ in ps for w in t.split()]
heard = json.load(open(WJ))
A = [norm(w) for w in script]; B = [norm(w[0]) for w in heard]
tim = [None] * len(script)
for a, b, n in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
    for i in range(n): tim[a + i] = (heard[b + i][1], heard[b + i][2])
def peca(a, b, ini=True):
    a0 = max(0.0, a - 0.02); b0 = min(DUR_SRC, b + CAUDA); s = x[int(a0 * SR):int(b0 * SR)].copy()
    fi, fo = int(0.02 * SR), int(0.03 * SR); s[:fi] *= np.linspace(0, 1, fi); s[-fo:] *= np.linspace(1, 0, fo)
    return s, a0
out = {}; n = 0
for k, (ps, peds) in enumerate(zip(CENAS, PED)):
    assert len(ps) == len(peds), k
    buf = np.zeros(0, np.float32); ws = []
    for (txt, pausa), pp in zip(ps, peds):
        if len(buf): buf = np.concatenate([buf, np.zeros(int(pausa * SR), np.float32)])
        mapa = []   # (início no original, fim no original, início no novo)
        for j, (a, b) in enumerate(pp):
            if j > 0:
                gap = max(MIN_VIRG, a - pp[j - 1][1]) - CAUDA
                buf = np.concatenate([buf, np.zeros(int(max(0.0, gap) * SR), np.float32)])
            s, a0 = peca(a, b); mapa.append((a0, a0 + len(s) / SR, len(buf) / SR)); buf = np.concatenate([buf, s])
        f0, f1 = mapa[0][0], mapa[-1][1]
        def novo(t):
            for a0, a1, nn in mapa:
                if t <= a1: return nn + max(0.0, t - a0)
            return mapa[-1][2] + (mapa[-1][1] - mapa[-1][0])
        palavras = txt.split(); m = len(palavras); tt = tim[n:n + m]
        ok = [t_ for t_ in tt if t_ and f0 - 0.3 <= t_[0] <= f1 + 0.3]
        if len(ok) >= max(1, m // 2):   # usa os tempos ouvidos que caem dentro da frase; o resto é interpolado
            for i, w in enumerate(palavras):
                t_ = tt[i] if tt[i] and f0 - 0.3 <= tt[i][0] <= f1 + 0.3 else None
                if t_ is None:
                    s_ = f0 + (f1 - f0) * i / m; t_ = (s_, s_ + (f1 - f0) / m * 0.8)
                a_ = min(max(t_[0], f0), f1); b_ = min(max(t_[1], a_ + 0.05), f1 + 0.05)
                ws.append((w, round(novo(a_), 3), round(novo(b_), 3)))
        else:                           # distribui pelo tamanho das palavras
            L = sum(len(w) + 1 for w in palavras); acc = 0
            for w in palavras:
                s_ = f0 + (f1 - f0) * acc / L; acc += len(w) + 1; e_ = f0 + (f1 - f0) * acc / L
                ws.append((w, round(novo(s_), 3), round(novo(e_), 3)))
        n += m
    for i in range(1, len(ws)):        # legenda sempre em ordem
        if ws[i][1] < ws[i - 1][1]: ws[i] = (ws[i][0], ws[i - 1][1], max(ws[i][2], ws[i - 1][1] + 0.05))
    buf = np.concatenate([buf, np.zeros(int(0.15 * SR), np.float32)])
    sf.write(f"voz/f{k + 1}.wav", buf, SR); out[str(k + 1)] = ws
    # limpeza leve: tira ronco grave, suaviza "s", corta agudo de compressão
    y = sosfiltfilt(butter(2, 85, "high", fs=SR, output="sos"), buf)
    band = sosfilt(butter(4, [5000, 9000], "band", fs=SR, output="sos"), y)
    env = np.sqrt(np.convolve(band ** 2, np.ones(240) / 240, mode="same")) + 1e-9
    y = y - band * (1 - np.minimum(1.0, (0.035 / env) ** 0.6))
    y = sosfiltfilt(butter(6, 11000, "low", fs=SR, output="sos"), y)
    sf.write(f"voz/f{k + 1}_limpa.wav", y.astype(np.float32), SR)
    print(k + 1, "%.2f s" % (len(buf) / SR))
json.dump(out, open("voz/words.json", "w"), ensure_ascii=False, indent=0)
print("fala total %.1f s" % sum(v[-1][2] - v[0][1] for v in out.values()))
