"""Gera uma imagem pela API do Gemini (chave guardada nos "Segredos de rede" do ambiente; o proxy põe a chave).
Uso: python gerar.py <saida.png> <arquivo_do_prompt.txt> [referencia1.jpg referencia2.jpg ...]
Variável MODELO opcional (padrão gemini-3.1-flash-image). Formato 16:9 (ASPECTO=9:16 para vertical).
Nunca roda duas vezes sozinho: se der erro, mostra o erro e para."""
import sys, os, json, base64, mimetypes, urllib.request, urllib.error
out, ptxt, refs = sys.argv[1], open(sys.argv[2]).read().strip(), sys.argv[3:]
MOD = os.environ.get("MODELO", "gemini-3.1-flash-image")
parts = [{"inline_data": {"mime_type": mimetypes.guess_type(r)[0] or "image/jpeg",
                          "data": base64.b64encode(open(r, "rb").read()).decode()}} for r in refs]
parts.append({"text": ptxt})
body = {"contents": [{"parts": parts}],
        "generationConfig": {"responseModalities": ["IMAGE"],
                             "imageConfig": {"aspectRatio": os.environ.get("ASPECTO", "16:9")}}}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MOD}:generateContent",
                             data=json.dumps(body).encode(), method="POST",
                             headers={"Content-Type": "application/json", "x-goog-api-key": "proxy"})
try:
    r = json.load(urllib.request.urlopen(req, timeout=300))
except urllib.error.HTTPError as e:
    print("ERRO", e.code, e.read().decode()[:1500]); sys.exit(1)
for c in r.get("candidates", []):
    for p in c.get("content", {}).get("parts", []):
        d = p.get("inline_data") or p.get("inlineData")
        if d:
            open(out, "wb").write(base64.b64decode(d["data"])); print("ok", out, r.get("usageMetadata", {})); sys.exit(0)
print("SEM IMAGEM", json.dumps(r)[:1500]); sys.exit(2)
