# Gemini pela API (gerar.py)
- A chave fica nos **Segredos de rede** do ambiente (host `generativelanguage.googleapis.com`, cabeçalho `x-goog-api-key`, sem prefixo). Salva pelo usuário em 14/12/2026 pelo navegador do celular (claude.ai/code → sessão → menu do ambiente → ⚙️ → Segredos de rede).
- ⚠️ **No nível gratuito, TODOS os modelos de imagem têm cota 0** (testado em 14/12/2026: gemini-3.1-flash-image, 3.1-flash-lite-image, 2.5-flash-image, 3-pro-image, omni-1.2-flash → erro 429 "limit: 0"). Só funcionaria com faturamento ligado (pago) → **não usar**. Nenhum custo nos testes.
- As imagens continuam sendo geradas pelo usuário no **app do Gemini** (grátis) e mandadas pelo Drive.
- O script fica pronto caso um dia a cota grátis de imagem volte (conferir com 1 imagem antes).
