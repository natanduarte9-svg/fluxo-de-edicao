"""Narração (Antonio) por cena. Cada cena pode ter partes com pausa dramática entre elas.
Gera voz/f<k>.wav (partes juntas com silêncio) e voz/words.json com o tempo de cada palavra.
Confere se nenhuma fala veio cortada (edge-tts às vezes corta) e refaz a parte que falhou."""
import asyncio, os, json, sys, subprocess, edge_tts, numpy as np, soundfile as sf
VOZ = os.environ.get("VOZ", "pt-BR-AntonioNeural"); RATE = sys.argv[1] if len(sys.argv) > 1 else "+5%"
CENAS = [
 [("Ele jurou que nunca negaria Jesus.", 0),
  ("Na mesma noite, negou três vezes.", 0.5),
  ("Mas o fim da história dele... ninguém esperava.", 0.7)],
 [("Capítulo dois.", 0),
  ("Simão Pedro.", 0.5)],
 [("Simão era pescador na Galileia, como o irmão, André.", 0),
  ("Jesus olhou para os dois e disse: Vinde após mim, e eu vos farei pescadores de homens.", 0.4),
  ("E deu a Simão um novo nome: Pedro. Que quer dizer: pedra.", 0.5)],
 [("Pedro era impulsivo. Foi o único que teve coragem de sair do barco e andar sobre as águas.", 0),
  ("Mas, ao sentir o vento, teve medo... e começou a afundar.", 0.4),
  ("E Jesus estendeu a mão e o segurou.", 0.4)],
 [("Na última ceia, Pedro prometeu: Ainda que todos te abandonem, eu nunca te abandonarei.", 0),
  ("E Jesus respondeu: Antes que o galo cante, três vezes me negarás.", 0.5)],
 [("Naquela noite, no pátio do sumo sacerdote, perguntaram três vezes se ele conhecia Jesus.", 0),
  ("E três vezes, ele negou.", 0.4),
  ("Então, o galo cantou.", 0.6),
  ("E Pedro saiu dali... e chorou amargamente.", 0.5)],
 [("Mas a história não terminou ali. Depois de ressuscitar, Jesus encontrou Pedro na praia.", 0),
  ("E perguntou três vezes: Tu me amas?", 0.4),
  ("Três negações. Três vezes, o perdão.", 0.6),
  ("E Jesus o avisou: quando fores velho, estenderás as mãos, e outro te levará para onde não queres.", 0.5)],
 [("O pescador que fugiu de medo se tornou a pedra da igreja.", 0),
  ("No dia de Pentecostes, ele pregou em Jerusalém... e quase três mil pessoas se converteram.", 0.4)],
 [("Anos depois, em Roma, o imperador Nero começou uma perseguição terrível contra os cristãos.", 0),
  ("E Pedro, já idoso, foi preso.", 0.5)],
 [("Segundo a tradição, registrada pelo historiador Eusébio, Pedro foi crucificado.", 0),
  ("Mas pediu para ser pregado de cabeça para baixo.", 0.5),
  ("Ele não se achava digno de morrer do mesmo jeito que o seu Senhor.", 0.6)],
 [("O homem que negou Jesus três vezes...", 0),
  ("morreu sem negá-lo nem uma vez.", 0.5)],
 [("No próximo capítulo: o irmão de Pedro. O primeiro a seguir Jesus...", 0),
  ("e que, segundo a tradição, morreu numa cruz em forma de X.", 0.3)],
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
