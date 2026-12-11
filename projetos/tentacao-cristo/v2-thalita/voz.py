"""Narração (Antonio) por cena. Cada cena pode ter partes com pausa dramática entre elas.
Gera voz/f<k>.wav (partes juntas com silêncio) e voz/words.json com o tempo de cada palavra.
Confere se nenhuma fala veio cortada (edge-tts às vezes corta) e refaz a parte que falhou."""
import asyncio, os, json, sys, subprocess, edge_tts, numpy as np, soundfile as sf
VOZ = os.environ.get("VOZ", "pt-BR-AntonioNeural"); RATE = sys.argv[1] if len(sys.argv) > 1 else "+5%"
CENAS = [
 [("Depois de passar quarenta dias e quarenta noites em jejum, Jesus estava sozinho no deserto.", 0),
  ("Seu corpo sentia fome, mas seu espírito permanecia firme. Era um momento de silêncio, provação e preparação para aquilo que estava por vir.", 0.5)],
 [("Foi então que o tentador se aproximou.", 0),
  ("Ele conhecia a fome de Jesus e sabia que aquele era um momento de fragilidade física. Mas não entendia que estava diante do Filho de Deus.", 0.5)],
 [("O inimigo tentou colocar dúvidas em seu coração. Queria que Jesus usasse seu poder para satisfazer a própria fome.", 0),
  ("Mas Jesus não se deixou vencer pelas necessidades do corpo.", 0.5)],
 [("Depois, o tentador mostrou a Jesus os reinos do mundo e toda a sua glória. Ofereceu poder, riquezas e autoridade.", 0),
  ("Tudo aquilo poderia parecer grandioso aos olhos humanos, mas tinha um preço: abandonar a vontade do Pai.", 0.5)],
 [("Mas Jesus permaneceu firme.", 0),
  ("Ele não precisava de riquezas para conhecer a verdadeira glória. Não precisava de poder terreno para saber quem era. Sua fidelidade a Deus estava acima de qualquer oferta.", 0.5)],
 [("Com autoridade, Jesus rejeitou o tentador.", 0),
  ("A Palavra de Deus era sua resposta. E nenhuma promessa deste mundo poderia fazê-lo abandonar sua missão.", 0.5)],
 [("O inimigo foi derrotado, e Jesus permaneceu fiel.", 0),
  ("Aquela batalha nos deixou uma grande lição:", 0.6)],
 [("nem toda oferta é uma bênção, nem todo caminho fácil vem de Deus.", 0),
  ("E quando permanecemos firmes na Palavra, nenhuma tentação precisa ter a última palavra.", 0.5)],
 [("Porque a verdadeira vitória não está em conquistar o mundo,", 0),
  ("mas em permanecer fiel a Deus.", 0.4)],
 [("Se você gostou desse conteúdo, se inscreva no canal, deixe o like e comente aqui qual outra história você gostaria que eu contasse.", 0)],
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
