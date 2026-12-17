"""Capítulo 6 (Mateus). Voz do CapCut (um áudio só, gerado pelo usuário) → uma faixa por cena, no ritmo do documentário.
v2 (13/12, pedido do usuário: "ficou picotado, tem que ter espaçamento de uma frase a outra"):
- o áudio é dividido SÓ nos silêncios reais (envelope < −45 dB por mais de 0,1 s) — nunca no meio de palavra;
  o lugar em que o CapCut emendou frases sem pausa foi medido à mão (28,22/28,46); 119,16 não é cortado (v3);
- entre uma frase e outra entra um respiro (PAUSA) — a pausa original curtinha do CapCut é trocada por ela;
- cada pedaço ganha fade curto (20 ms) e 60 ms de "cauda" para o fim da palavra não ser cortado.
Mapa dos pedaços (início, fim) conferido com transcrição de cada pedaço (faster-whisper).
Gera voz/f<k>.wav, voz/f<k>_limpa.wav e voz/words.json (tempo de cada palavra do roteiro, para a legenda).
Uso: python voz_capcut.py /home/user/mat/voz_capcut.wav /home/user/mat/words_capcut.json"""
import sys, json, re, difflib, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt
SRC, WJ = sys.argv[1], sys.argv[2]
# roteiro por cena: (texto da frase, pausa ANTES dela em s). A legenda e o render leem os textos daqui.
CENAS = [
 [("Ele era o homem mais odiado da cidade.", 0), ("Cobrava impostos do próprio povo... para Roma.", 0.55)],
 [("Mas, segundo a tradição, ele terminou a vida na Etiópia... pela espada.", 0)],
 [("Como terminou a vida de cada apóstolo de Jesus.", 0)],
 [("Capítulo seis.", 0), ("Mateus.", 0.55)],
 [("Mateus, também chamado Levi, trabalhava na coletoria de impostos, à beira do mar da Galileia.", 0), ("Para os judeus, um cobrador de impostos era um traidor... e um pecador.", 0.55)],
 [("Um dia, Jesus passou, olhou para ele e disse só duas palavras:", 0), ("Segue-me.", 0.7)],
 [("E ele, levantando-se, deixou tudo... e o seguiu.", 0)],
 [("Naquela noite, Mateus fez uma grande festa em sua casa, cheia de cobradores de impostos e pecadores.", 0)],
 [("Os fariseus perguntaram... por que o vosso Mestre come com publicanos e pecadores?", 0), ("E Jesus respondeu: Os sãos não precisam de médico, mas sim os doentes.", 0.75),
  ("Eu não vim chamar justos, mas pecadores.", 0.5)],
 [("O homem que antes registrava o dinheiro... passou a registrar as palavras de Jesus.", 0), ("Segundo os escritores antigos, foi ele quem escreveu o primeiro evangelho.", 0.6)],
 [("E, na sua própria lista dos doze, ele não esconde o passado:", 0), ("Mateus, o publicano.", 0.55)],
 [("Depois da ressurreição, segundo a tradição, ele pregou aos judeus... e depois foi para terras distantes, até a Etiópia.", 0)],
 [("As tradições não concordam sobre a sua morte.", 0), ("Mas, segundo a mais conhecida, ele foi morto à espada... junto ao altar, enquanto orava.", 0.5)],
 [("Segundo a tradição, os seus restos estão hoje na catedral de Salerno, na Itália.", 0)],
 [("O homem que contava moedas... deixou ao mundo um tesouro muito maior: o evangelho.", 0)],
 [("No próximo capítulo:", 0), ("o discípulo que pediu a Jesus... Senhor, mostra-nos o Pai.", 0.4), ("E que, segundo a tradição, morreu crucificado... na Ásia Menor.", 0.5)],
 [("Se você gostou deste conteúdo, inscreva-se no canal e deixe o seu like.", 0), ("E conte aqui nos comentários: qual é a próxima história que você gostaria de ver?", 0.55)],
]
# pedaços (início, fim) no áudio do CapCut, cortados SÓ em silêncio medido (< −45 dB).
PED = [
 [[(0.02, 2.92)], [(3.38, 6.44)]],
 [[(6.89, 12.21)]],
 [[(12.59, 15.71)]],
 [[(16.73, 17.72)], [(18.11, 18.71)]],
 [[(18.90, 25.68)], [(26.12, 31.32)]],
 [[(31.89, 36.33)], [(36.53, 37.36)]],
 [[(37.73, 41.16)]],
 [[(41.63, 48.43)]],
 [[(48.83, 54.19)], [(54.95, 60.73)], [(61.03, 64.02)]],
 [[(64.33, 69.93)], [(70.50, 75.53)]],
 [[(75.95, 80.04)], [(80.53, 82.53)]],
 [[(83.67, 92.14)]],
 [[(92.60, 95.88)], [(96.23, 103.78)]],
 [[(104.24, 109.63)]],
 [[(110.50, 116.35)]],
 [[(116.66, 117.84)], [(118.15, 122.77)], [(123.13, 127.94)]],
 [[(128.76, 134.04)], [(134.48, 139.35)]],
]
REFORCO = {}   # (cena, frase, pedaço): (+dB, velocidade) — o "Ele" do começo
MIN_VIRG = 0.16   # pausa mínima dentro da frase (vírgula), em s
CAUDA = 0.06      # folga no fim de cada pedaço para não comer o fim da palavra
x, SR = sf.read(SRC, dtype="float32")
if x.ndim > 1: x = x.mean(1)
DUR_SRC = len(x) / SR
def norm(w): return re.sub(r"[^a-z0-9áéíóúâêôãõàç]", "", w.lower()).replace("6", "seis").replace("x", "xis") if w else w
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
def reforca(s, db, vel):
    """deixa uma palavra mais clara: mais lenta (sem mudar o tom, atempo do ffmpeg) e mais forte"""
    import subprocess, tempfile
    with tempfile.TemporaryDirectory() as d:
        sf.write(d + "/a.wav", s, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", d + "/a.wav", "-af", f"atempo={vel}", d + "/b.wav"], check=True)
        y, _ = sf.read(d + "/b.wav", dtype="float32")
    y = y * 10 ** (db / 20); fo = int(0.03 * SR); y[-fo:] *= np.linspace(1, 0, fo)
    return np.clip(y, -0.99, 0.99).astype(np.float32)
out = {}; n = 0
for k, (ps, peds) in enumerate(zip(CENAS, PED)):
    assert len(ps) == len(peds), k
    buf = np.zeros(0, np.float32); ws = []
    for fi_, ((txt, pausa), pp) in enumerate(zip(ps, peds)):
        if len(buf): buf = np.concatenate([buf, np.zeros(int(pausa * SR), np.float32)])
        mapa = []   # (início no original, fim no original, início no novo)
        for j, (a, b) in enumerate(pp):
            if j > 0:
                gap = max(MIN_VIRG, a - pp[j - 1][1]) - CAUDA
                buf = np.concatenate([buf, np.zeros(int(max(0.0, gap) * SR), np.float32)])
            s, a0 = peca(a, b)
            if (k, fi_, j) in REFORCO: s = reforca(s, *REFORCO[(k, fi_, j)])
            mapa.append((a0, a0 + len(s) / SR, len(buf) / SR)); buf = np.concatenate([buf, s])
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
