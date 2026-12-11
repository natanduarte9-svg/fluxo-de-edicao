"""Narração (Antonio) por cena. Cada cena pode ter partes com pausa dramática entre elas.
Gera voz/f<k>.wav (partes juntas com silêncio) e voz/words.json com o tempo de cada palavra.
Confere se nenhuma fala veio cortada (edge-tts às vezes corta) e refaz a parte que falhou."""
import asyncio, os, json, sys, subprocess, edge_tts, numpy as np, soundfile as sf
VOZ = os.environ.get("VOZ", "pt-BR-AntonioNeural"); RATE = sys.argv[1] if len(sys.argv) > 1 else "+5%"
CENAS = [
 [("Depois do batismo, Jesus foi levado pelo Espírito ao deserto, para ser tentado. Jejuou quarenta dias e quarenta noites… e, depois, teve fome.", 0)],
 [("Então o tentador se aproximou e disse:", 0),
  ("Se és o Filho de Deus, manda que estas pedras se transformem em pães.", 0.5)],
 [("Mas Jesus respondeu:", 0),
  ("Está escrito: Nem só de pão viverá o homem, mas de toda palavra que sai da boca de Deus.", 0.45)],
 [("Então o diabo o levou à cidade santa, o colocou no ponto mais alto do templo e disse:", 0),
  ("Se és o Filho de Deus, atira-te daqui abaixo. Pois está escrito: Aos seus anjos dará ordens a teu respeito.", 0.45)],
 [("Jesus respondeu:", 0),
  ("Também está escrito: Não tentarás o Senhor, teu Deus.", 0.45)],
 [("De novo, o diabo o levou a um monte muito alto e lhe mostrou todos os reinos do mundo e a glória deles.", 0),
  ("Tudo isto te darei, se, prostrado, me adorares.", 0.55)],
 [("Então Jesus lhe disse:", 0),
  ("Vai-te, Satanás!", 0.45),
  ("Porque está escrito: Ao Senhor, teu Deus, adorarás, e só a Ele servirás.", 0.7)],
 [("Então o diabo o deixou.", 0),
  ("E eis que vieram anjos, e o serviam.", 0.9)],
 [("Jesus foi tentado em tudo, como nós, mas sem pecado.", 0),
  ("Ele venceu no deserto. E, por Ele, você também pode vencer.", 0.8)],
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
