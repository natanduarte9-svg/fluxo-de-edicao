# Manifesto: FIRE & GRACE (gospel, @FireGraceGospelmusic)

**Rascunho**: ainda há pouca informação. Complete com o usuário (perguntas abaixo) ou por engenharia reversa de vídeos já publicados.

## O que já sabemos
- Canal de música gospel. As músicas são feitas no **Suno**; os vídeos usam **imagens** (estáticas) e o áudio da música.
- Há skills próprias: `fire-grace-musica-completa`, `fire-grace-video-editor`, `fire-grace-estrategia-semanal`.
- Estética do primeiro projeto (`projetos/elias-altar-fogo/`): **épico bíblico de cinema**, pôr do sol dourado, fogo divino, nuvens dramáticas, luz volumétrica; personagem bíblico com o rosto e as roupas preservados.
- Formato pedido até agora: **vertical 9:16**, 8–10 s para um clipe com movimento real.
- Movimento real (personagem, fogo, tecido) = **IA de vídeo** (vidIQ); acabamento em código.
- Sem texto, logos ou pessoas extras **dentro** da cena gerada por IA.

## Formatos e fluxo de publicação (respondido em 22/11/2026)
1. **Primeiro o vídeo longo:** a **música inteira**, **16:9** (1920×1080), postado no YouTube primeiro.
2. **Depois, 3 Shorts tirados desse vídeo longo:** **no máximo 35 s** cada, **9:16** (1080×1920).
3. **Coletâneas** também fazem parte do plano (várias músicas num vídeo longo).

### Em todos (longo e Shorts)
- ★ **Sem narração**: o áudio é **a música que o usuário gera (já com voz/canto)**. Narração só quando ele pedir (ex.: documentários bíblicos), com a voz que ele indicar: **Antonio** (`pt-BR-AntonioNeural`, masculina) ou **Thalita** (`pt-BR-ThalitaMultilingualNeural`, feminina).
- **Legendas estilo karaokê** (a palavra cantada acende no tempo da música).
- **Som: só o MP3 da música** que o usuário envia.

### Só no vídeo longo (16:9)
- **Sem encerramento** e sem o cartão final.

### Só nos Shorts (sempre 9:16)
- **Encerramento animado** (ver "Encerramento oficial"), sem o som dele.
- ★ **Sticker do canal (27/11/2026):** o próprio usuário fez no CapCut um sticker com o **logo do leão FIRE & GRACE** + joinha + SUBSCRIBE + sino + "Fire&Grace" (8,2 s, fundo verde): `ferramentas/sticker-fire-grace/`. Recortar com `python ferramentas/sticker-fire-grace/recortar_verde.py ferramentas/sticker-fire-grace/sticker-fire-grace-verde.mp4 <pasta>` e **depois** `python ferramentas/sticker-fire-grace/corrigir_nome.py <pasta> <pasta_final>` (o modelo do CapCut corta o nome para "IRE & GRAC"; o usuário pediu o nome inteiro "FIRE & GRACE"). Usado no clipe "No deserto, Ele venceu" (escala 0,55, canto superior esquerdo). Antes dele:
- **Sticker "Inscreva-se + deixe o like + ative o sininho"**, **no mesmo estilo do GTA** (`ferramentas/sticker-inscreva.py`: joinha, botão de inscrição e sino), **com até 10 s na tela** (usar `python ferramentas/sticker-inscreva.py <pasta> 10`).

### Respostas de 22/11/2026
- **Logo do canal: não usar.**
- **Sticker:** o mesmo do GTA, até 10 s (ver acima).
- **Imagens e ritmo:**
  - Vídeo feito a partir de **uma imagem estática de referência** → **não trocar a imagem**; o movimento vem dela.
  - **Criação de vídeo com movimento** → o usuário manda um prompt e **eu elaboro cena por cena** (storyboard com plano, câmera, duração e ação de cada cena) **antes de gerar**, para sair perfeito. Mostrar o roteiro de cenas e esperar a aprovação.
- **Abertura: não existe. Encerramento: existe** (copiar do vídeo de referência).
- **Efeitos, estilo da legenda karaokê e encerramento:** tirar do **vídeo de referência editado no CapCut** que o usuário vai mandar (link pendente). Estudar quadro a quadro e anotar aqui: fonte, cores, posição e animação da legenda; efeitos; encerramento.

## Engenharia reversa do vídeo de referência (22/11/2026)
Short "Deus Ainda Responde com Fogo", editado no CapCut: 2160×3840 (9:16, 4K), 60 fps, 54,5 s, −13,7 LUFS. Folha de quadros: `assets/fire-grace-referencia-folha.jpg`.

### Imagem e movimento
- **Uma única cena o vídeo todo** (Elias ajoelhado diante do altar, fogo descendo do céu), **com movimento real** (fogo vivo, nuvens, Elias muda os braços de posição): é um clipe de IA, não foto parada.
- **Aproximação lenta da câmera** (zoom de ~10% em ~48 s), quase imperceptível.
- **Título fixo no topo, "assado" na arte:** "DEUS AINDA / RESPONDE COM / **FOGO**". Serifada pesada, branco-prateado com contorno escuro, "RESPONDE COM" dourado e "FOGO" enorme, dourado com textura de fogo e brilho. O título é o nome da música.

### Legenda karaokê (`assets/fire-grace-legenda.jpg`)
- **Fonte:** condensada e pesada, caixa alta (tipo **Anton**/Bebas). **Branca** com contorno/sombra **preta** grossa.
- **A palavra cantada fica amarela (#FFFF00), maior e mais grossa.** A próxima palavra aparece pequena em amarelo, como uma "prévia", e cresce quando é cantada.
- **A frase se monta palavra por palavra**, em até 2 linhas, e some quando a frase termina.
- **Posição:** terço de baixo, sobre o chão/rochas (≈ 60–75% da altura), centralizada. Não cobre o rosto nem o fogo.

### Sticker
- Sticker do CapCut "SUBSCRIBED" (joinha + botão + sino com cursor), **logo abaixo do título**, de **~9 s a ~19 s (10 s)**.

### Encerramento (`assets/fire-grace-encerramento.jpg`)
- Em ~49 s a cena **escurece até o preto** (~0,7 s).
- **Cartão final de ~4,5 s, fundo preto:**
  - **Logo do canal no centro** (leão com "FIRE & GRACE"), em círculo com **borda vermelha brilhante**. Recorte em `assets/fire-grace-logo-recorte.png` (baixa qualidade; pedir o arquivo original ao usuário).
  - **"FIRE & GRACE"** em amarelo, fonte geométrica pesada (tipo Montserrat ExtraBold).
  - Três botões: **❤ LIKE** (pílula escura com círculo vermelho), **▶ YouTube** (vermelho, no meio), **🔔 INSCREVA-SE** (pílula escura com círculo vermelho).
  - Texto branco: **"ESCUTE ESSE HINO COMPLETO CLICANDO NO TÍTULO DESSE VÍDEO"** (nos Shorts, que levam ao vídeo longo).
  - Entra com um leve zoom/fade.

### Som
- Só a música (o hino), sem efeitos sonoros. Volume ≈ −14 LUFS.

## Referência 2: "Paulo e Silas na prisão" (YouTube Create) — **o padrão de vídeo com movimento**
Short 9:16, 2160×3840, 60 fps, 46,2 s, −13,8 LUFS. Folha de quadros a cada 0,5 s: `assets/fire-grace-ref2-folha.jpg`. **Este é o modelo de "como eu quero" para vídeos com movimento criados do zero.**

### Estrutura: história bíblica contada em cenas (Atos 16, meia-noite na prisão)
| Tempo | Cena | Plano e câmera |
|---|---|---|
| 0–5 s | Paulo ajoelhado, braços erguidos, orando na cela; tocha acesa, luz azul da janela gradeada | Plano médio-aberto, câmera parada/leve aproximação |
| 5–10 s | Rosto de Paulo cantando, com lágrimas; companheiros atrás | **Close**, aproximação lenta |
| 10,5–20 s | Paulo e os presos à luz azul da lua; ele canta e ergue as mãos; termina em close emocionado | Plano médio → close |
| 20–24 s | **Terremoto:** a parede racha, pedras voam, o companheiro segura Paulo | Plano médio com tremor |
| 24,5–28 s | **Portas de ferro e correntes caem**, a porta se abre e entra luz azul | Detalhe da porta, sem pessoas |
| 28,5–30 s | Os dois olham para cima, espantados | Plano médio |
| 30–39,5 s | Os dois de pé, portas abertas, **a luz do céu inunda a cela**, ficando dourada e branca; mãos erguidas em adoração | **Plano aberto simétrico**, clímax |
| 40 s | **Clarão branco com partículas** (transição) | — |
| 40,5–46 s | Cartão final animado | — |

- **8 cenas em ~40 s** (uma a cada 4–6 s). Mesmo personagem do começo ao fim (cabelo, barba, túnica vermelha e bege).
- **A história acompanha a letra:** "à meia-noite eu vou te adorar" (oração) → "correntes tentem me…" (presos) → "o impossível começa a acontecer" (terremoto) → "nenhuma corrente vai me prender" (portas caem) → "as cadeias vão cair, as portas vão se abrir" (luz) → "eu nasci pra te adorar" (final).
- **Luz conta a história:** azul-frio e escuro na prisão → dourado-quente e branco no milagre.
- **Transições:** dissolve suave (~0,5 s) entre as cenas; **clarão branco com partículas** antes do encerramento.

### Legenda karaokê (`assets/fire-grace-ref2-legenda.jpg`)
- Fonte **geométrica arredondada e pesada** (tipo Montserrat Black/Poppins ExtraBold), caixa alta, **branca** com **brilho/sombra escura**.
- **Palavra cantada em amarelo (#FFFF00) com brilho amarelo**; poucas palavras por vez (2–4), em 1–2 linhas.
- Posição: **centro, a ~75% da altura**. A legenda **continua no cartão final** (sobre o preto).
- ⚠️ **Erro a não repetir:** a fonte do CapCut não tinha acentos maiúsculos e saiu "NãO", "PRISãO", "IMPOSSíVEL", "Fé". **Usar fonte com acentos completos** (Montserrat/Poppins/Anton têm) e conferir "NÃO", "PRISÃO", "FÉ", "À".

### Sticker
- Sticker do CapCut no **canto superior direito**, de **~6 s a ~10,5 s**, menor que no vídeo 1.

### Encerramento animado (`assets/fire-grace-ref2-encerramento*.jpg`)
1. 40,5 s: o **logo surge com um clarão de fogo** e o botão do YouTube aparece.
2. 42–43,5 s: as pílulas **LIKE** e **SUBSCRIBE** deslizam para fora do botão.
3. 44 s: **"FIRE & GRACE"** em amarelo com brilho.
4. 44,5 s: o texto se escreve com brilho amarelo e fica **"assista o vídeo completo clicando no título ."** (branco com brilho amarelo, minúsculas).
- Botões em inglês aqui (LIKE/SUBSCRIBE); no vídeo 1, em português (INSCREVA-SE). ★ **Decidido pelo usuário: sempre em português** — "CURTIR"/"LIKE" com coração e "INSCREVA-SE" com sino (como no vídeo 1).

### Som
- Só a música. A música segue tocando no cartão final.

## Encerramento oficial (pronto para usar)
- ★ **Só nos Shorts (9:16). Os vídeos longos NÃO levam encerramento** (pedido do usuário).
- ★ **Sem o som do encerramento:** a **música (o MP3 enviado) continua tocando** por cima do cartão até o fim do vídeo.
- Arquivo: **`assets/encerramento-pt-9x16.mp4`** (1080×1920, 6 s, **sem áudio**). ★ **Manter a frase "assista o vídeo completo clicando no título"** no final (aparece aos 3,9 s); aprovado pelo usuário em 22/11/2026.
- Feito a partir do encerramento enviado pelo usuário (1920×1080, 6 s): logo do leão surge com clarão, botão do YouTube, pílulas **CURTIR** e **INSCREVA-SE** (traduzidas quadro a quadro de LIKE/SUBSCRIBE com `ferramentas/traduzir-encerramento.py`, fonte Montserrat ExtraBold) e "FIRE & GRACE" em amarelo. A versão 16:9 ficou guardada em `ferramentas/extras/` só por segurança (não usar nos longos).
- Logo em PNG transparente: `assets/fire-grace-logo.png` (410×410).
- **Uso nos Shorts:** escurecer a cena até o preto (~0,7 s), colar o cartão, deixar a música seguindo; a legenda karaokê pode continuar por cima, como na referência 2. Contar os 6 s do cartão dentro do limite de 35 s do Short.

## Publicação (conectado em 22/11/2026)
- **Canal no YouTube:** FIRE & GRACE (`UCu2-et8aU5qh8zUYBAxkDDg`), conta Google natanmusicagospel@gmail.com.
- **Agendamento pelo Metricool** (marca `8216784`, dona: natanduarte9@gmail.com, fuso America/Sao_Paulo). O vidIQ do Claude não aceita um 2º canal no plano grátis.
- ★ **Agenda fixa de cada música (definida pelo usuário em 22/11/2026):**
  | Dia | Hora | O que |
  |---|---|---|
  | Dia 1 | **19h40** | **Vídeo longo** (16:9) — sempre o primeiro |
  | Dia 1 | **20h00** | **Short 1** |
  | Dia 2 | **20h00** | **Short 2** |
  | Dia 3 | **20h00** | **Short 3** |
- ★ **Todo Short leva ao vídeo longo do Dia 1:** usar o recurso **"Vídeo relacionado"** do Short no YouTube Studio (aparece como link embaixo do Short) apontando para o longo, além do cartão final "assista o vídeo completo clicando no título" e um link para o longo na descrição. O vídeo relacionado só pode ser escolhido **depois** que o longo estiver publicado (ou agendado), então agendar o longo primeiro.
- ⚠️ Os "melhores horários" do Metricool (16h/10h) **não são do canal**: o canal acabou de ser conectado e ele ainda não tem dados; é média geral. **Não usar.**
- **Fonte certa:** YouTube Studio → Análises → Público → "Quando seus espectadores estão no YouTube". **Em 21/11/2026 ainda dizia "Não há dados suficientes"**. Olhar de novo daqui a algumas semanas.
- **Público (Studio, últimos 28 dias, em 21/11/2026):** 1,8 mil espectadores por mês; +77 inscritos; **97,7% novos espectadores**; **85% no celular** (8,7% TV); **86% Brasil**; idade: **35–44 (28%)**, **25–34 (25,6%)**, 45–54 (15,9%), 13–17 (15%), 55–64 (11,5%); **60% mulheres**. Vídeos mais vistos: "À MEIA-NOITE EU VOU TE..." (1,4 mil) e "ELE MORREU POR AMOR" (1,1 mil).
- **Leitura:** adultos de 25 a 54 anos, no celular → o horário do usuário (**19h40 / depois das 20h**, à noite depois do trabalho, e **8h10** no começo do dia) faz sentido. Manter.
- **Para agendar:** o vídeo pronto precisa de um link público (ex.: Google Drive compartilhado); o Metricool importa. Sempre mostrar a agenda e esperar o "sim" do usuário.

## ★ Checklist de publicação no YouTube (pedido do usuário em 22/11/2026, vale para os dois canais)
1. **Título chamativo** (até 100 caracteres).
2. **Descrição:** convite para **se inscrever**; contar um pouco do que acontece no vídeo; **uma pergunta para as pessoas comentarem**; **hashtags** no fim (as 3 primeiras aparecem acima do título). Nos Shorts, também o link do vídeo longo.
3. **Tags:** campo "Tags" do YouTube, **até 500 caracteres no total** (é esse o limite do YouTube; a descrição é que vai até 5.000).
4. **"Contém promoção paga": NÃO** (desmarcado).
5. ★ **"Conteúdo alterado ou sintético" (uso de IA): SIM** — no FIRE & GRACE as cenas são criadas com IA (decidido pelo usuário em 22/11/2026). Vale para o longo e para os Shorts.
6. Público: **"Não é conteúdo para crianças"**.
7. **Esperar o processamento chegar a 100%** antes de mexer na visibilidade.
8. Visibilidade: **Público**, com **programação** (data e hora da agenda).
9. Só então apertar **"Programar"**.
- Pelo Metricool/vidIQ, isso equivale a: `privacy: public` na data agendada, `madeForKids: false`, `isAiGeneratedContent: true`, sem promoção paga; conferir no Studio depois que o vídeo processar.

- ★ **Miniatura:** **só no vídeo longo**, usando a **imagem de referência que o usuário enviar** (não criar outra). **Shorts: sem miniatura.**
- O passo a passo no YouTube Studio é o mesmo do GTA (ver `manifestos/gta.md`), trocando: **Uso de IA: "Sim"**, **categoria: Música**, playlist do canal gospel.

## Pendente
- [x] Vídeo de referência estudado (seção acima).
- [x] Encerramento original recebido e traduzido; logo extraído em boa qualidade.
- [ ] Montar o cartão de encerramento e a legenda karaokê como ferramentas reutilizáveis (no primeiro vídeo real).
- [ ] Confirmar no primeiro vídeo longo se ele também leva o sticker (até agora: só nos Shorts).

## ★ Prompts para o YouTube Create (regra do usuário, 23/11/2026)
- O usuário **anexa a imagem de referência** e cola o prompt: o prompt manda **animar aquela imagem exata, sem mudar** rostos, roupas e cenário.
- **Sempre pedir vídeo sem som** ("Silent video: no sound, no music, no voices, no sound effects"). O áudio é feito aqui; se vier som, eu removo.
- ★ **Limite do YouTube Create: 900 caracteres por prompt.** Manter entre 400 e 650.
- Frases curtas e diretas, uma ideia por linha (Movement / Camera / Do not add / Silent), em inglês. Descrever as pessoas pela aparência, não pelo nome bíblico.
- ★ **A ação principal vem primeiro** ("Main movement: ..."), dita com todas as letras (quem se move, para onde, até onde). Só descrever detalhes (capa, chamas, faíscas) não faz o gerador mover a cena (ex.: cena 6 do Elias, que não voou).
- Modelo completo em `projetos/elias-documentario/ROTEIRO.md`.

## ★ Mini documentários bíblicos (formato novo, 23/11/2026)
- Short 9:16 narrado (voz escolhida pelo usuário: Antonio ou Thalita), cenas do YouTube Create, trilha orquestral, títulos com referência bíblica. Modelo: `projetos/elias-documentario/`.
- ★ **Playlist "MINI DOCUMENTÁRIO"** (criada pelo usuário em 23/11, pública) no FIRE & GRACE: todo mini documentário entra nela. **Não há ferramenta para isso** (Metricool não cria/adiciona playlist; vidIQ grátis só tem o Jogatina) → **lembrar o usuário em toda postagem**: app do YouTube, conta FIRE & GRACE → abrir o Short → ⋮ → Salvar → marcar "Mini Documentários" (no 1º: "+ Nova playlist", pública).
- Publicação: link público do arquivo via `vidiq_video_upload` (localFile, grátis) → Metricool `createScheduledPost` (youtube, type short, isAiGeneratedContent true, madeForKids false). Horário: Short avulso 20h.

- ⚠️ Depois de publicar pelo Metricool, **conferir a Visibilidade no Studio** (em 23/11 ficou "Programado 00:00" em vez de público às 20h). Vídeo relacionado do Short do Elias: "DEUS AINDA RESPONDE COM FOGO" (boa prática: apontar para um vídeo do mesmo tema).
- ★ **Todo mini documentário termina com o convite narrado** (pedido em 24/11/2026): "Se você gostou desse conteúdo, se inscreva no canal, deixe o like e comente aqui qual outra história você gostaria que eu contasse." + pergunta "QUAL HISTÓRIA VOCÊ QUER VER AQUI?" + botões (INSCREVA-SE / DEIXE SEU LIKE / COMENTE) no tempo das palavras + sticker "Inscreva-se" no "se inscreva". Vem depois do cartão com a referência bíblica.
- ★ **Direitos das músicas:** o usuário tem **plano pago do Suno** (25/11/2026) → músicas feitas durante a assinatura têm direito comercial (monetizáveis). Músicas feitas antes de assinar continuam sem licença.

## ★ Videoclipe de música do Suno (modelo aprovado em 27/11/2026)
Imagem estática **sem título** + câmera de cinema + título animado que aparece no meio, **sobe e fica fixo** no céu
+ karaokê com a letra oficial + sticker do canal (leão) 3 vezes. Receita completa: `GUIA-PRODUCAO.md` seção 17.1.


## ★ Diagnóstico com o YouTube Studio (28/11/2026, últimos 28 dias: 31/10–27/11)
Total: 39,9 h assistidas, **85 inscritos**, 14.715 impressões, CTR 2,7%.
- **Quem traz inscrito são os Shorts de 33–47 s:** A meia-noite (0:47) 18 · Ele morreu por amor (0:45) 13 · Deus ainda responde (0:35) 12
  e (0:36) 9 · Elias (1:27) 8 · A meia-noite (0:38) 7 · Basta uma palavra (0:33) 6 · **Ele venceu no deserto (0:34) 5 em 1 dia**.
- **Vídeos longos quase não trazem inscritos** (0–2 cada). "Basta uma palavra" (4:45) teve 7.220 impressões e só 1 inscrito.
- **Paulo e Silas (1:38): 1 inscrito** → Short longo demais.
- O gráfico mostra a queda **entre 9 e 20/11** (antes dos vídeos novos); os picos de 21–23/11 vieram dos vídeos novos.
- CTR das miniaturas dos longos ~2–3% (bom é 4–6%) → miniatura com rosto grande + 2–3 palavras.
**Regras:** Shorts de 30–47 s (mini documentário também); nunca repetir a mesma música em outro Short; avaliar depois de 7 dias.

## ★ Mini documentários: ficam no FIRE & GRACE (decisão de 28/11/2026)
O usuário perguntou se devia abrir um canal só para mini documentários. Decisão: **não por enquanto**.
- Elias teve o maior tempo assistido do mês (9,2 h, 23%), 725 views e 8 inscritos → o público gostou.
- Paulo e Silas foi mal pela duração (1:38), não pelo tema.
- Mesmo público (conteúdo cristão); nos Shorts cada vídeo é testado sozinho; canal novo começa do zero e divide o caminho
  até os 1.000 inscritos (e o vidIQ grátis só aceita 1 canal).
**Regras:** mini documentário com 30–47 s; playlist "MINI DOCUMENTÁRIO"; **1 mini documentário a cada 3–4 louvores**.
**Reavaliar no fim de dezembro/2026** (4 semanas): separar só se, já curtos, trouxerem bem menos inscritos que os louvores,
ou se o usuário quiser documentários longos (5–15 min) com frequência.

## ★ Short 2 de "No deserto" fraco (29/11/2026) — o que mudar
"Quantas vezes você foi provado…" (76ZtgnuO1rY): 115 views em 11 h (o Short 1, refrão final: 398 em 16 h).
Causas: começou num trecho calmo + título animado de ~3 s (perde o 1º segundo); título não diz que é louvor; 3 Shorts
seguidos da mesma música. **Short 3 (Metricool 446293085) virou RASCUNHO a pedido do usuário** — não sai.
**Regras novas:** Short abre no **refrão/frase mais forte já no 1º segundo**, título parado na tela desde o início;
título = **"NOME DA MÚSICA 🎶"** (+ complemento curto); mesma música no máximo 1 Short por semana, alternando com outras;
fixar comentário e responder na 1ª hora; testar 7h por uma semana × 20h.

## ★★ TESTE QUE DEU CERTO (01/12/2026) — Short "NO DESERTO ELE VENCEU" (CapCut do usuário + nosso acabamento)
Vídeo do usuário no CapCut (cenas de IA **com movimento real**: Jesus andando no deserto, closes, tentador, braços abertos;
cantor no palco) com a legenda amarela dele → nós: **cortado em 30 s**, **título animado na abertura (0–5 s)**, sticker do
canal 2× (5,3 s e 20,5 s, topo esquerdo), **encerramento oficial** com a música por baixo (36 s, 4K). Publicado à mão.
**Resultado em 1 dia: 403 views e 10 inscritos; em 36 h: 644 views, +25 inscritos (todos do feed dos Shorts), retenção média 0:18 de 0:36 (52,1%), "34% mais visualizações que os outros e mais Gostei" (YouTube)** (o melhor dia de inscritos de um Short no canal; "A meia-noite" levou
4 semanas para 18). Duração média 0:15 de 0:36 (~42%).
Comparação: "Ele venceu no deserto" (imagem parada animada) 5 inscritos; "Quantas vezes…" (trecho calmo) 2.
**Lição:** movimento real (IA de vídeo) + rosto de perto + legenda grande palavra a palavra + título animado vencem a
imagem parada. **Este vira o modelo dos Shorts de música.** Projeto: `projetos/short-deserto-capcut/` (`montar.sh`,
`titulo_frames.py`). Próximo ajuste a testar: encerramento mais curto (3 s) para subir a retenção.

## ★★ SEO do usuário que funcionou (Short fURb_on1770, 01/12/2026) — USAR COMO MODELO
416 views, 53 curtidas, **13% de engajamento** (os meus ~5%). O que ele fez (copiar sempre):
- **Título:** só o nome da música, limpo: `NO DESERTO ELE VENCEU` (sem frase extra; emoji opcional).
- **Hashtags (10, no INÍCIO da descrição, amplas/emocionais):**
  `#fé #DeusNoControle #ConfieEmDeus #EsperançaEmDeus #JesusCristo #MensagemGospel #LouvorEAdoração #PalavraDeDeus #VidaComDeus #Evangelho`
- **Descrição:** identidade do canal ("Fire & Grace é um canal de worship jovem… modern gospel worship, canções cristãs
  inspiradas no Espírito Santo, louvores para oração, adoração profunda…") + CTA emocional: inscreva-se / like /
  "comente o que Deus falou com você através desse louvor" + bênção final.
- **Tags amplas em PT + EN** (não variações do nome da música): gospel, louvor, adoração, música gospel, worship,
  christian worship, presença de Deus, God presence, Jesus, Jesus Christ, faith, fé, esperança, esperança em Deus,
  louvor e adoração, música cristã, christian music, gospel worship, oração, prayer, paz, peace, confiar em Deus,
  trust in God, Jesus love, amor de Jesus, worship music, God is with you, Deus está comigo, espiritualidade, salvação, salvation.
**Por quê:** ninguém pesquisa o nome de uma música nova; pesquisam fé/confiar em Deus/louvor → temas amplos + inglês.
Miniatura de Short (vertical 1080×1920): close do rosto + "No deserto, / ELE VENCEU" grande + selo LOUVOR (CTR de Short
quase não conta: o feed não usa miniatura; ajuda na página do canal e na busca).
- ★ **Encerramento COM música (pedido em 03/12/2026):** a música continua na tela de encerramento, **um pouco mais baixa**
  (−4,4 dB, descida suave de 0,6 s) e some no fim. ⚠️ O áudio do vídeo do CapCut termina junto com o corte → usar a
  **música original** do Suno alinhada sozinha (`projetos/short-deserto-capcut/alinhar.py`; ex.: começa em 82,528 s):
  `MUSICA=<musica.mp3> ./montar.sh <video> <saida>`.
- ★ **Título da música sempre fixo no canto superior depois da animação, no longo E nos Shorts** (pedido de 07/12/2026), sem cobrir imagem nem legenda.

- ★ **Mini documentários (11/12/2026):** abrir com o **título animado** do canal (cursiva + palavra forte, some em ~4 s) e usar o **sticker novo do canal** (leão + SUBSCRIBE, `sticker_fg`) no **começo, meio e convite final** — não mais o sticker antigo "Inscreva-se".

## ★★ Mini documentário a partir do vídeo pronto do usuário (A Tentação de Jesus, 11/12/2026 — aprovado)
- Receita completa: `GUIA-PRODUCAO.md` seção 19. Modelo: `projetos/tentacao-cristo/v2-thalita/`.
- Narração: texto do usuário palavra por palavra, voz que ele escolher (aprovada: **Thalita**), uma parte por cena, cada parte
  no trecho que mostra o que ela diz; cena dura a fala.
- Abertura com título animado que some; mini títulos + referência dourada por cena; **sticker novo 3× (começo, meio, convite)**.
- **Trilha alta: ~55% da voz na fala**, descendo e subindo devagar — o usuário quer a música presente para dar emoção.

## Formato "histórias em capítulos" — estilo livro ilustrado em aquarela (12/12/2026)
Projeto modelo: `projetos/apostolos-capitulos/teste-aquarela/` (render.py 16:9 e render_v.py 9:16).
- ★ **SEM som nas trocas de tela** (pedido do usuário, 12/12): nada de pincel, folha virando ou batida
  junto da transição. Efeitos só quando fazem parte da cena (ex.: trovão no relâmpago).
- ★ **Trilha alta para envolver** (13/12, pedido do usuário: "ainda mais"): ~80% da voz na fala (−2 dB), +4 dB nos intervalos. A voz segue clara (conferido com transcrição automática).
- ★ **Sempre entregar as duas versões: 16:9 e 9:16.** Na 9:16 a página fica em pé: referência no topo,
  ilustração numa prancha com bordas pintadas (câmera passeia por ela), legenda em até 2 linhas logo
  abaixo (y≈1400, fora dos botões do Shorts), cartões refeitos na vertical.
- ★★ **Fluxo aprovado no cap. 3 (André, 13–14/12: "Ficou muito bom"):**
  1. eu entrego o **roteiro em frases** (bloco de copiar e colar) e **8 prompts do Gemini** (um bloco por imagem,
     anexando a referência de estilo e uma imagem do capítulo anterior para os personagens saírem iguais);
  2. o usuário gera a **voz no CapCut** (um áudio só, mesma voz masculina grave) e as **8 imagens no Gemini** e manda pelo Drive;
  3. eu recorto a voz **só nos silêncios reais**, com **0,4–0,7 s de respiro entre frases**; se o CapCut emendou
     duas frases sem pausa, **deixo emendado** (cortar ali "picota");
  4. cartão com texto para ler (capítulo, nome, subtítulo) fica **no mínimo ~4–5 s parado**;
  5. trilha com partes intensas (pulso de cordas, tambores) e final calmo;
  6. entrego 16:9 + 9:16 (+ versões leves), as 2 miniaturas (imagem ampliada 4x por IA) e os textos em blocos.
- ⚠️ **Depois de todo render, conferir a duração do vídeo entregue** contra a linha do tempo: um erro no render
  pode passar em silêncio e o script entregar o vídeo antigo (aconteceu em 13/12).

## ★ Chamada final em todo capítulo (pedido do Natan, 16/12/2026)
Todo capítulo dos apóstolos (do 5 em diante) termina, **depois do gancho do próximo capítulo**, com esta fala, sempre num bloco separado do CapCut:
> Se você gostou deste conteúdo, inscreva-se no canal e deixe o seu like.
> E conte aqui nos comentários: qual é a próxima história que você gostaria de ver?

Na tela: botão "Inscreva-se" + like animado; a música fecha suave por baixo.

## Entrega de textos (regra do Natan, 18/12/2026)
Tudo que for para ele usar vai **no chat, em quadros de copia e cola**, um quadro por item: blocos do CapCut, cada prompt do Gemini, título, descrição, tags, hashtags, comentário fixado. O arquivo .md pode ir junto, mas nunca no lugar do quadro.
