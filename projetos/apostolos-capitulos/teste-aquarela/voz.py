"""Narração (Antonio) por cena. Cada cena pode ter partes com pausa dramática entre elas.
Gera voz/f<k>.wav (partes juntas com silêncio) e voz/words.json com o tempo de cada palavra.
Confere se nenhuma fala veio cortada (edge-tts às vezes corta) e refaz a parte que falhou."""
import asyncio, os, json, sys, subprocess, edge_tts, numpy as np, soundfile as sf
VOZ = os.environ.get("VOZ", "pt-BR-AntonioNeural"); RATE = sys.argv[1] if len(sys.argv) > 1 else "+5%"
CENAS = [
 [("Doze homens deixaram tudo para seguir Jesus.", 0),
  ("E quase todos pagaram com a própria vida.", 0.6)],
 [("Um foi crucificado de cabeça para baixo.", 0),
  ("Outro, segundo a tradição, foi esfolado vivo.", 0.5)],
 [("Mas um deles foi jogado num caldeirão de óleo fervente...", 0),
  ("e saiu vivo.", 0.7),
  ("Quem foi ele? Eu te conto no final.", 0.8)],
 [("Hoje, você vai descobrir como terminou a vida de cada apóstolo de Jesus.", 0)],
 [("Capítulo um.", 0),
  ("Tiago, filho de Zebedeu.", 0.5)],
 [("Tiago era pescador no mar da Galileia, junto com o irmão, João, e o pai, Zebedeu.", 0)],
 [("Um dia, Jesus passou pela praia e chamou os dois.", 0),
  ("E eles deixaram o barco, as redes e o próprio pai... e o seguiram.", 0.4)],
 [("Tiago tinha um temperamento forte.", 0),
  ("Quando uma aldeia de samaritanos não quis receber Jesus, ele e João perguntaram:", 0.4),
  ("Senhor, queres que mandemos descer fogo do céu?", 0.3),
  ("Jesus os repreendeu. Não é à toa que Ele chamou os dois de filhos do trovão.", 0.6)],
 [("Certa vez, a mãe deles pediu a Jesus os lugares de honra no seu Reino.", 0),
  ("E Jesus perguntou: Podeis beber o cálice que eu vou beber?", 0.4),
  ("Tiago respondeu que sim.", 0.5),
  ("E cumpriu.", 0.7)],
 [("Por volta do ano quarenta e quatro, o rei Herodes Agripa começou a perseguir a igreja em Jerusalém.", 0),
  ("E mandou matar Tiago à espada.", 0.5),
  ("Ele foi o primeiro dos doze a morrer pela fé.", 0.6)],
 [("Mas a história não termina aí.", 0),
  ("O historiador Eusébio conta que o homem que acusou Tiago ficou tão tocado com o seu testemunho, que se converteu ali mesmo.", 0.5),
  ("No caminho, pediu perdão.", 0.4),
  ("Tiago olhou para ele e disse: A paz seja contigo.", 0.5),
  ("E os dois foram mortos juntos.", 0.6)],
 [("O filho do trovão terminou a vida perdoando.", 0)],
 [("No próximo capítulo: o pescador que negou Jesus três vezes...", 0),
  ("e que, segundo a tradição, pediu para morrer de cabeça para baixo.", 0.3)],
]
SR = 24000
async def tts(txt, path):
    for tentativa in range(4):
        c = edge_tts.Communicate(txt, VOZ, rate=RATE, proxy=os.environ["HTTPS_PROXY"], boundary="WordBoundary")
        words = []; audio = bytearray()
        async for ch in c.stream():
            if ch["type"] == "audio": audio += ch["data"]
            elif ch["type"] == "WordBoundary": words.append((ch["text"], ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7))
        open(path, "wb").write(audio)
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))
        if len(words) == len(txt.split()) and dur >= words[-1][2]: return words
        print("fala cortada, refazendo:", txt[:40])
    raise RuntimeError("edge-tts falhou 4 vezes")
def load(p):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32)
ONLY = [int(x) for x in sys.argv[2:]]
async def main():
    out = json.load(open("voz/words.json")) if ONLY else {}
    for k, partes in enumerate(CENAS, 1):
        if ONLY and k not in ONLY: continue
        buf = np.zeros(0, np.float32); ws = []
        for j, (txt, pausa) in enumerate(partes):
            w = await tts(txt, f"voz/p{k}_{j}.mp3"); a = load(f"voz/p{k}_{j}.mp3")
            if j > 0:   # corta a sobra de silêncio do fim da parte anterior e põe a pausa pedida
                end = int((ws[-1][2] + 0.05) * SR); buf = buf[:end]; buf = np.concatenate([buf, np.zeros(int(pausa * SR), np.float32)])
            off = len(buf) / SR - (w[0][1] - 0.02 if j > 0 else 0)
            if j > 0: a = a[int((w[0][1] - 0.02) * SR):]
            ws += [(x, off + s, off + e) for x, s, e in w]
            buf = np.concatenate([buf, a])
        sf.write(f"voz/f{k}.wav", buf, SR); out[str(k)] = ws
    json.dump(out, open("voz/words.json", "w"), ensure_ascii=False, indent=0)
    tot = 0
    for k in sorted(out): d = out[k][-1][2] - out[k][0][1]; tot += d; print(k, "fala %.2f s" % d)
    print("total de fala %.1f s" % tot)
asyncio.run(main())
