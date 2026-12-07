# Clipe "O QUARTO HOMEM" (FIRE & GRACE, 07/12/2026)
Música do Natan (Suno, plano pago = pode monetizar), 4:59. Imagem 16:9 dele (1672x941, sem título). Daniel 3 (a fornalha).

## Material (fora do repositório, em /home/user/fg16)
- `musica.mp3`, `capa.png` (16:9), `imagem.png` (versão 9:16, para os Shorts)
- `whisper.json`: tempos palavra a palavra (faster-whisper "medium", grátis, local; liberado o Hugging Face no ambiente)
- `palavras_letra.json` (cópia aqui): letra oficial casada com os tempos (`alinhar_letra.py`, 434/434 palavras)
- `batidas.npy` (librosa, 143,6 BPM); `fontes` e `sticker_fg` = links para /home/user/clipe-deserto

## Como refazer
```bash
cd /home/user/fg16
python3 <repo>/projetos/clipe-quarto-homem/alinhar_letra.py .
python3 <repo>/projetos/clipe-no-deserto/legendas_karaoke.py .
/root/lemo-opuscar/.venv/bin/python <repo>/projetos/clipe-quarto-homem/animar.py .
```

## Decisões (receita 17.1 do guia)
- Título animado "O quarto / HOMEM / FIRE & GRACE" no centro aos 1 s; aos 7 s sobe e fica fixo no alto, no centro,
  com uma **sombra suave atrás** (o fogo amarelo apagava o título).
- A arte já é muito clara: brilho do fogo e raios bem fracos (no 1º teste estourou o branco).
- Brasas subindo em vez de poeira; pulso de luz na batida nos refrões (13–44 s, 93–124 s, 192–238 s).
- Sticker do canal 3 vezes (9,8 s, meio, fim) no canto superior direito.
- Câmera lenta com âncora no topo (o título fixo nunca encosta nas cabeças).
