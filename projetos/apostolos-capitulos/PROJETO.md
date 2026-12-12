# Como terminou a vida de cada apóstolo — formato "histórias em capítulos" (FIRE & GRACE)

Pedido do usuário (12/12/2026): fazer histórias no jeito do vídeo de referência (lista de personagens
em capítulos, gancho com laço aberto), **adaptado com estilo nosso**. Ele escolheu **livro ilustrado em
aquarela** e a **voz do Antonio**. Técnicas aprendidas: `GUIA-PRODUCAO.md`, seção 20.

## teste-aquarela/ — abertura + capítulo 1 (Tiago), 16:9, ~2:03
- **Ilustrações:** 8 imagens em aquarela de livro (vidIQ, GPT Image 2.6, 12 créditos cada = 96). A 1ª
  (barco) serviu de referência para as outras 7 → **mesmos personagens e mesmo traço em todas**.
  Prompt base: "Watercolor storybook illustration on warm textured cotton paper, loose translucent brush
  strokes, soft pigment blooms, fine sepia ink linework, muted warm palette, edges fading softly into
  blank paper, classic illustrated Bible book look … No text".
- **voz.py** (Antonio, +0%), **limpar_voz.py**, **linha.py** (cena = pré 0,65 + fala + pós; transição 1,1 s
  sobreposta), **render.py**, **musica.py** (trilha original + efeitos), **mix.py** (trilha ≈48% da voz).
- **Render (estilo do lemo-opuscar "watercolor"):** papel de algodão por baixo de tudo; cada ilustração
  **entra pintando** (borda de pincel com ruído e tinta empoçada na borda); câmera lenta diferente por
  cena (aproximar, subir do fogo ao ancião, travelling, abrir a partir de Jesus, do rei até Tiago);
  relâmpago, brasas tremendo, luz dourada crescendo no perdão, poeira de luz; **pintura feita em código**
  (cruz invertida no monte) que volta no fim como gancho do capítulo 2; cartão de título escrito à mão;
  cartão do capítulo com **selo vermelho carimbado** + 12 pontinhos (1 de 12); referências bíblicas em
  letra de mão (Caveat) com sublinhado vermelho; legenda em serifa itálica (Lora) sobre o papel, a
  palavra falada escurece; marcador "CAPÍTULO 1 · TIAGO"; sticker do canal no fim.
- **Som:** piano + cordas (sampler do lemo-opuscar), crescendo por cena; 3 impactos (selo, relâmpago, a
  ordem da espada); 2 respiros (antes de "e saiu vivo" e de "A paz seja contigo"); pincel em cada
  transição, folha virando, trovão.
- Arquivos pesados em `/home/user/apostolos` (img, q, audio, fontes Caveat/Cormorant baixadas do
  google/fonts, Lora/Plex de /mnt/skills).

## Roteiro (texto da voz em `teste-aquarela/voz.py`)
1. Gancho: "Doze homens deixaram tudo… Um foi crucificado de cabeça para baixo. Outro, segundo a
   tradição, foi esfolado vivo. Mas um deles foi jogado num caldeirão de óleo fervente… e saiu vivo.
   Quem foi ele? Eu te conto no final." (João — revelar no último capítulo.)
2. Título → Capítulo 1: Tiago, filho de Zebedeu (Mt 4:21-22; Lc 9:54-55; Mc 3:17; Mt 20:20-23;
   At 12:1-2; Eusébio, Hist. Ecl. 2.9: o acusador se converte e morre com ele).
3. Frase: "O filho do trovão terminou a vida perdoando." → gancho: capítulo 2 (Pedro).
- ★ Precisão: o que não está na Bíblia é dito como "segundo a tradição" ou com a fonte (Eusébio).

## Próximos capítulos (ideia)
Pedro · André · Tomé · Bartolomeu · Mateus · Filipe · Tiago, filho de Alfeu · Judas Tadeu · Simão, o
Zelote · Matias · Judas Iscariotes (contraste) · João (a revelação do caldeirão, no final).
