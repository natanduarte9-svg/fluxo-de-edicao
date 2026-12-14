"""Capítulo 4 (Tomé). Voz do CapCut (um áudio só, gerado pelo usuário) → uma faixa por cena, no ritmo do documentário.
v2 (13/12, pedido do usuário: "ficou picotado, tem que ter espaçamento de uma frase a outra"):
- o áudio é dividido SÓ nos silêncios reais (envelope < −45 dB por mais de 0,1 s) — nunca no meio de palavra;
  o lugar em que o CapCut emendou frases sem pausa foi medido à mão (28,22/28,46); 119,16 não é cortado (v3);
- entre uma frase e outra entra um respiro (PAUSA) — a pausa original curtinha do CapCut é trocada por ela;
- cada pedaço ganha fade curto (20 ms) e 60 ms de "cauda" para o fim da palavra não ser cortado.
Mapa dos pedaços (início, fim) conferido com transcrição de cada pedaço (faster-whisper).
Gera voz/f<k>.wav, voz/f<k>_limpa.wav e voz/words.json (tempo de cada palavra do roteiro, para a legenda).
Uso: python voz_capcut.py /home/user/tome/voz_capcut.wav /home/user/tome/words_capcut.json"""
import sys, json, re, difflib, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt
SRC, WJ = sys.argv[1], sys.argv[2]
# roteiro por cena: (texto da frase, pausa ANTES dela em s). A legenda e o render leem os textos daqui.
CENAS = [
 [("Ele ficou conhecido pelo pior momento da vida dele.", 0), ("Duvidou.", 0.75)],
 [("Mas, segundo a tradição, ele foi mais longe do que quase todos os outros apóstolos...", 0), ("até a Índia.", 0.55)],
 [("Como terminou a vida de cada apóstolo de Jesus.", 0)],
 [("Capítulo quatro.", 0), ("Tomé.", 0.55)],
 [("Tomé era um dos doze.", 0), ("O nome dele quer dizer gêmeo.", 0.5),
  ("Quando Jesus decidiu voltar para a Judeia, onde queriam matá-lo, os discípulos tiveram medo.", 0.6)],
 [("Foi Tomé quem disse:", 0), ("Vamos também nós, para morrermos com ele.", 0.55)],
 [("Na última ceia, foi ele quem perguntou: Senhor, como vamos saber o caminho?", 0), ("E Jesus respondeu: Eu sou o caminho, a verdade e a vida.", 0.6)],
 [("Depois da ressurreição, Jesus apareceu aos discípulos.", 0), ("Mas Tomé não estava lá.", 0.45), ("Se eu não vir as marcas dos cravos... não vou crer.", 0.65)],
 [("Oito dias depois, Jesus apareceu de novo.", 0), ("Põe aqui o teu dedo... e não sejas incrédulo, mas crente.", 0.6), ("Meu Senhor e meu Deus!", 0.8)],
 [("O homem que duvidou fez uma das maiores declarações de fé de toda a Bíblia.", 0), ("Bem-aventurados os que não viram e creram.", 0.7)],
 [("Segundo os escritores antigos, Tomé levou o evangelho para o Oriente: à Pérsia... e à Índia.", 0)],
 [("Até hoje, cristãos do sul da Índia dizem que a fé deles começou com Tomé.", 0)],
 [("Segundo a tradição, perto da cidade que hoje se chama Chennai, ele foi atravessado por uma lança, enquanto orava.", 0)],
 [("Onde estaria o seu túmulo, existe hoje uma igreja com o nome dele.", 0)],
 [("O homem que precisou ver para crer... morreu levando a fé a quem nunca tinha visto.", 0)],
 [("No próximo capítulo:", 0), ("o discípulo em quem Jesus disse não haver falsidade...", 0.4), ("e que, segundo a tradição, morreu esfolado, na Armênia.", 0.5)],
]
# pedaços de áudio de cada frase (início, fim) no arquivo do CapCut, cortados SÓ em silêncio medido (< −45 dB).
# Frase 1: "Ele" (0,03–0,30) é um pedaço à parte → fica mais lento e mais forte (REFORCO) com um respiro curto depois
# (pedido do usuário: "não ficou muito claro falando a palavra ele").
PED = [
 [[(0.03, 0.30), (0.33, 3.35)], [(3.69, 4.30)]],
 [[(4.81, 10.48)], [(11.04, 11.94)]],
 [[(12.37, 15.19)]],
 [[(15.75, 16.72)], [(17.28, 17.63)]],
 [[(18.41, 20.19)], [(20.66, 22.95)], [(23.58, 29.82)]],
 [[(30.47, 31.92)], [(32.54, 35.65)]],
 [[(36.45, 41.38)], [(41.62, 46.43)]],
 [[(46.82, 50.12)], [(50.38, 51.98)], [(52.44, 56.21)]],
 [[(56.78, 59.68)], [(59.77, 64.28)], [(64.88, 66.80)]],
 [[(67.59, 72.32)], [(72.80, 75.74)]],
 [[(76.18, 82.61)]],
 [[(83.06, 88.64)]],
 [[(89.11, 96.97)]],
 [[(97.46, 101.43)]],
 [[(102.40, 108.14)]],
 [[(108.56, 109.63)], [(109.93, 113.93)], [(114.29, 118.36)]],
]
REFORCO = {(0, 0, 0): (3.0, 0.85)}   # (cena, frase, pedaço): (+dB, velocidade) — o "Ele" do começo
MIN_VIRG = 0.16   # pausa mínima dentro da frase (vírgula), em s
CAUDA = 0.06      # folga no fim de cada pedaço para não comer o fim da palavra
x, SR = sf.read(SRC, dtype="float32")
if x.ndim > 1: x = x.mean(1)
DUR_SRC = len(x) / SR
def norm(w): return re.sub(r"[^a-z0-9áéíóúâêôãõàç]", "", w.lower()).replace("4", "quatro").replace("x", "xis") if w else w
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
