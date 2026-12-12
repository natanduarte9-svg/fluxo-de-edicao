"""Narração (Antonio) por cena. Cada cena pode ter partes com pausa dramática entre elas.
Gera voz/f<k>.wav (partes juntas com silêncio) e voz/words.json com o tempo de cada palavra.
Confere se nenhuma fala veio cortada (edge-tts às vezes corta) e refaz a parte que falhou."""
import asyncio, os, json, sys, subprocess, edge_tts, numpy as np, soundfile as sf
VOZ = os.environ.get("VOZ", "pt-BR-AntonioNeural"); RATE = sys.argv[1] if len(sys.argv) > 1 else "+5%"
CENAS = [
 [("Ele andou sobre as águas.", 0),
  ("Negou Jesus três vezes.", 0.5)],
 [("E, segundo a tradição, pediu para morrer de cabeça para baixo.", 0),
  ("Por quê?", 0.7)],
 [("Como terminou a vida de cada apóstolo de Jesus.", 0)],
 [("Capítulo dois.", 0),
  ("Simão Pedro.", 0.5)],
 [("Simão era pescador no mar da Galileia, junto com o irmão, André.", 0),
  ("Jesus olhou para os dois e disse: Vinde após mim, e eu vos farei pescadores de homens.", 0.4)],
 [("Jesus deu a Simão um novo nome: Pedro, que quer dizer pedra.", 0),
  ("Mas aquela pedra ainda ia rachar.", 0.5)],
 [("Foi ele quem andou sobre as águas, ao encontro de Jesus.", 0),
  ("Mas, ao sentir o vento, teve medo e começou a afundar.", 0.4),
  ("E Jesus estendeu a mão.", 0.4)],
 [("Na noite da última ceia, Pedro jurou: Ainda que todos te abandonem, eu nunca te abandonarei.", 0),
  ("Horas depois, perto de uma fogueira, uma criada o reconheceu.", 0.5),
  ("E Pedro negou. Uma, duas, três vezes.", 0.4)],
 [("Então, o galo cantou.", 0),
  ("Jesus se virou e olhou para Pedro.", 0.5),
  ("E ele saiu dali e chorou amargamente.", 0.5)],
 [("Mas a história não terminou na negação.", 0),
  ("Depois de ressuscitar, Jesus encontrou Pedro na praia, junto a uma fogueira, e perguntou três vezes: Simão, tu me amas?", 0.4),
  ("Três negações. Três declarações de amor.", 0.6)],
 [("O pescador medroso virou o pregador do Pentecostes.", 0),
  ("Num só dia, quase três mil pessoas creram.", 0.4)],
 [("Anos depois, em Roma, o imperador Nero perseguiu os cristãos.", 0),
  ("Um texto antigo conta que Pedro tentou fugir da cidade, e encontrou Jesus no caminho.", 0.4),
  ("Senhor, aonde vais?", 0.4),
  ("Vou a Roma, para ser crucificado de novo.", 0.4),
  ("Pedro entendeu. E voltou.", 0.7)],
 [("Segundo os escritores antigos, Pedro foi crucificado.", 0),
  ("Mas pediu para ser pregado de cabeça para baixo, porque não se achava digno de morrer como o seu Senhor.", 0.5)],
 [("O homem que negou Jesus três vezes morreu se recusando a negá-lo.", 0)],
 [("No próximo capítulo: o irmão que levou Pedro até Jesus...", 0),
  ("e que, segundo a tradição, foi crucificado numa cruz em forma de xis.", 0.3)],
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
