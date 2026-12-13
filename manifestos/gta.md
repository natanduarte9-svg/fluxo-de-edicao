# Manifesto: canal de GTA 6

Construído por engenharia reversa dos Shorts de 21–22/11/2026 (`projetos/gta-shorts-01/`) e dos pedidos do usuário. **Regras marcadas com ★ vieram de correções do usuário: não quebrar.**

## ★★ FORMATO PADRÃO DOS SHORTS (decisão do usuário, 25/11/2026): estilo "PAINEL"
"O vídeo ficou excelente. **Todos os nossos Shorts agora vão ser desse jeito.**" Referência aprovada: `entregas/gta-cortes/teste-painel-will.mp4`.
- ★★★ **MODELO DEFINITIVO (aprovado em 25/11/2026: "Ficou excelente, esse vai ser nosso modelo de vídeo de gameplay de GTA agora, sempre esse modelo"):** `entregas/gta-cortes/teste-painel-suno.mp4` = estilo Painel + **narração criada pelo usuário no SUNO** (plano pago → monetizável).
  **Passo a passo de cada Short:**
  1. Escolher o trecho da gameplay (análise de som + movimento) e confirmar com o usuário.
  2. Escrever o **texto da narração** coloquial de streamer ("Mano…", "cara…", "do nada…"), uma frase por momento da cena, e mandar ao usuário os **3 blocos para o Suno** (Letra, Estilo, Excluir estilos — modelo no guia, seção 15), "GTA seis" por extenso.
  3. O usuário gera no Suno (se vier música: Get Stems → Vocals) e manda pelo Drive.
  4. Transcrever com o ElevenLabs Scribe (tempo exato das palavras) e encaixar cada frase no momento da cena; jogo −13 dB na fala.
  5. Montar no Painel: título "FIG. 01 — …" + 2 linhas, etiquetas de etapa, CAM 01 · JASON · AO VIVO, legenda da narração, sticker.
  6. Revisar, mandar, e programar (vidIQ, 20h, um por dia; conferir a agenda do canal; máx. 3 envios/dia).
- Fundo azul-marinho com grade técnica; widget **"RADAR JOGATINA"** com onda que reage ao som do jogo.
- Título "FIG. 01 — …" + 2 linhas gigantes (branco / laranja) por cima da janela do jogo; **etiquetas de etapa** que mudam com a cena; títulos **baseados no que acontece no nosso vídeo**.
- Janela do jogo 1000×760 com cantoneiras douradas e rótulo **"CAM 01 · JASON · AO VIVO"**; **sem "FEED" embaixo**.
- **Narração do Will Brian** encaixada frase a frase nos momentos da cena; som do jogo −13 dB enquanto ele fala; legenda da narração embaixo (palavras-chave em laranja). Sem narração: só o som do jogo + falas do jogo em legenda grande.
- Sticker "Inscreva-se" embaixo da janela.
- Ferramentas: `ferramentas/painel/` (guia, seção 14). ⚠️ Voz Will (ElevenLabs grátis) não tem licença comercial — avisado ao usuário (guia, seção 15); para vídeos monetizados, sugerir a voz dele.

## Formato (antigo, antes de 25/11/2026)
- **Shorts verticais 9:16, 1080×1920, 30 fps.**
- **Até 30 s** cada. Se o usuário pedir para juntar dois momentos, pode passar disso (já foi feito um de 1:06); o ideal é até 60 s.
- O usuário edita a base no **CapCut**: gameplay 16:9 no centro, com uma cópia **desfocada** ocupando a faixa de cima e a de baixo.

## Escolha dos momentos
- Ação que se entende sem contexto: **carros voando, saltos, perseguições, fugas, tiroteios, confrontos.**
- O gancho tem que estar nos primeiros 2–3 s.
- **Terminar logo depois do clímax** (cerca de 1,5 s depois), para dar tempo de ver o resultado. ★ Ex.: "deixe até o tiro na cabeça do rapaz ajoelhado".
- Para achar o momento exato: pico de som + quadros a cada 0,25 s.

## Texto na tela
- **Legendas do CapCut** (já vêm no vídeo): caixa alta, fonte condensada pesada, branco com a palavra-chave em **amarelo**, contorno preto, na faixa desfocada de baixo, em português. Manter.
- As legendas do próprio jogo também ficam.
- **Título (gancho):** 2 linhas na faixa desfocada de cima: linha 1 branca, linha 2 **amarela** (#FFD21F), Inter Display Black 90 px, contorno preto de 8 px, entrando com um "pulo" nos primeiros 0,25 s. Posição y=410 e y=515 (1080×1920). Frases curtas e curiosas: "OS CARROS VOARAM / DA PONTE!", "ELE NÃO ESPERAVA / POR ISSO...", "ESSE MURO FOI / SALVADOR!". ★ O usuário **não gosta de palavras difíceis** no título (ex.: "acuado"): usar linguagem simples, do dia a dia. Linha 2 com até ~17 letras para não encostar nas bordas.

- ★ **Falas do jogo em legenda GRANDE na faixa de baixo** (pedido do usuário em 24/11/2026), logo abaixo do gameplay: nome do personagem em amarelo, fala em branco, contorno preto, sincronizada com a legenda do jogo. Em todo Short com diálogo. Palavrões com asterisco na legenda (monetização). Ferramentas em `projetos/gta-cortes-pantano/`.

## Sticker "Inscreva-se"
- ★ **O sticker de se inscrever nunca pode ser coberto** por título, efeito ou qualquer outra coisa. O do CapCut aparece na faixa de cima (y≈180–375) no começo e em outros momentos: olhar os quadros antes de pôr texto.
- Se o vídeo não tiver sticker, usar o nosso (`ferramentas/sticker-inscreva.py`): cartão branco, joinha, botão INSCREVA-SE → clique → INSCRITO, sino. ★ **No mínimo 5 s na tela** (hoje 5,6 s). Em vídeos de ~1 min, aparecer 2 vezes (ex.: 0:04 e 0:40).

## Som
- ★ **Narração só quando o usuário pedir** (vídeos didáticos/explicativos). No dia a dia: **vozes e som do próprio jogo**.
- ★ **Voz de narração do GTA: "Will Brian – Conversational & Expressive" do ElevenLabs** (voice_id `6TTixGON25Rq6y6JrW7V`, pt-BR, modelo eleven_v4), confirmada pelo usuário em 25/11/2026. Narração só quando ele pedir. ⚠️ O link de download do ElevenLabs (`elevenlabsusercontent.com`) é bloqueado pela rede daqui: o usuário baixa no celular e anexa, ou liberar o host pelo computador. ⚠️ Plano grátis do ElevenLabs: confirmar uso comercial antes de publicar. (Antes: Antonio/edge-tts.)
- ★ **Só o som do jogo, sem música** (pedido do usuário). **Atualizado em 13/12/2026:** o usuário pediu **trilha de ação** nos vídeos de missão/tiroteio → usar a trilha original em código (`projetos/gta-gangue-capitulo-final/trilha.py`), bem baixa: −9 dB abaixo do jogo e mais −10 dB sob a narração. Sem música famosa (direitos autorais).
- ★ **Corte o caminho, mostre a ação** (13/12/2026): nada de andar/atravessar (trilhos, mato); entrar direto no momento forte (pulo do telhado já atirando). No Short, dar mais tempo às **mortes de sniper** (o usuário gosta).
- Volume padrão do YouTube: **−14 LUFS**, pico −1,5 dB. Fade curto na entrada (0,1 s) e na saída (0,5 s).

## Transições
- Ao juntar trechos: fade de 0,3 s na imagem e no som.

## ★ Referência de qualidade feita pelo usuário (23/11/2026) — "é assim que eu quero"
Vídeo `minhaproducao.mp4` (30 s, 9:16), feito por ele no **YouTube Create + CapCut**. Quadros: `assets/gta-ref-usuario-mapa-carro.jpg`.
**Estrutura (uma tomada contínua, sem cortes secos):**
1. **0–8 s — mapa realista estilo satélite** de Leonida (relevo, mar turquesa, nomes das regiões), câmera **aproximando devagar** com **nuvens passando**; narração-gancho: "Você... para conhecer uma das máquinas mais impressionantes do GTA 6? Hoje vamos falar do Grotti Cheetah... **preste atenção no mapa e acompanhe**".
2. **8–13 s — mergulho** até a região (Port Gellhorn): o mapa vira **vista aérea 3D da cidade**, "é aqui que vamos investigar a localização desse supercarro".
3. **13–14 s — transição atravessando as nuvens** (a câmera desce do céu para a rua).
4. **14–16 s — cidade ao pôr do sol**, câmera descendo até o prédio: "agora olha só essa..."
5. **16–30 s — o carro em cena de cinema** (branco com faixa vermelha, chão molhado, palmeiras, hotel curvo), câmera **avançando/girando devagar** até um close na frente; **faróis acendendo** no final.
6. **Final:** pergunta para comentar ("e você teria esse carro na sua garagem? comenta") + **sticker de inscrição** (canto superior direito) nos últimos ~7 s.
**Texto na tela:** legenda **no topo** (y ≈ 15–25%), caixa alta, fonte condensada pesada, **branca com a palavra-chave em amarelo** e contorno preto, poucas palavras por vez.
**O que isso ensina (padrão a seguir):** cenas **realistas e cinematográficas** (não desenho), **um movimento contínuo de câmera do macro ao detalhe** (mapa → cidade → rua → carro), transições que **viajam pelo espaço** (nuvens), narração que **conduz o olhar** ("preste atenção no mapa"), revelação do carro como clímax e CTA no fim.
**Pontos a melhorar quando fizermos o nosso:** volume estava em **−18,6 LUFS** (usar −14); legenda quebrava palavra no meio ("M / ÁQUINAS", "PRESENÇ / A") e juntava palavras ("PRESTEATENÇÃO"); nome do carro saiu "GROTCHITA" (escrever "Grotti Cheetah"); exportar em **1080×1920** (veio em 720×1280 só porque era teste).
**Como ele fez (processo do usuário):**
1. Pediu a uma IA de texto um **roteiro cena por cena**, com **prompt de cada cena** e **imagens de referência**.
2. Gerou **cada cena** no **YouTube Create** (foto/prompt → vídeo com IA, grátis).
3. **Montou no CapCut**: ordem, transições, narração, legenda, sticker.

★ **Resolução:** sempre **começar em 1080** (gerar as cenas em 1080p quando o gerador permitir). Calcular os créditos antes; se o saldo grátis não der para o vídeo inteiro em 1080, **avisar o usuário** e propor a alternativa (ex.: gerar em 720/768p e ampliar para 1080×1920 na montagem, menos cenas, ou esperar a renovação). Nunca baixar a resolução sem avisar.

★ **O nosso processo padrão para vídeos assim (divisão de trabalho):**
1. **Eu escrevo o roteiro cena por cena** (`ROTEIRO.md`): para cada cena, duração, movimento de câmera, o que acontece, **prompt pronto para o gerador de vídeo** (em inglês, curto) e, quando ajudar, **prompt da imagem de referência** ou o print do jogo a usar como primeiro quadro. Mostro antes e espero o "ok".
2. **As cenas são geradas** pelo gerador grátis da vez (rodízio): **YouTube Create pelo usuário** (ele manda os clipes pelo Drive) ou **vidIQ por mim** (com o custo mostrado antes).
3. **Eu monto tudo aqui**: ordem e transições (inclusive as "viagens" mapa → cidade → rua), narração Antonio quando pedida, legenda karaokê sincronizada, sticker, música/efeitos, **−14 LUFS**, **1080×1920**, revisão quadro a quadro.

**Como reproduzir esse nível aqui:** cena aérea/mapa realista e o carro com movimento → **IA de vídeo** (vidIQ Veo/MiniMax, ou YouTube Create no celular, conforme o rodízio grátis); mergulho mapa→cidade e travessia das nuvens → **three.js** (plano com textura do mapa + partículas de nuvem volumétrica + transição) ou IA de vídeo com quadro inicial/final; montagem, legenda karaokê sincronizada (edge-tts dá o tempo de cada palavra), sticker, −14 LUFS e 1080×1920 → **aqui, em código**.

## Formato "Aula de GTA" (lousa própria) — teste de 22/11/2026
- ★ **Não copiar o vídeo de referência de outra pessoa:** aproveitar só o estilo; usar voz, roteiro, cenário e transições próprios. Ver `projetos/gta-aula/PROJETO.md`.

## Formato "lousa" (didático) — primeiro teste de 22/11/2026 (parecido demais com a referência; usar a "Aula de GTA")
- Referência do usuário: Reel "Emulador de Xbox" (Instagram). Estrutura: **quadro-negro de giz** no gancho → **quadro verde** com título de desenho + **monitor no pedestal** + selos + estrelinhas → **transição de papel** desenhando o próximo monitor → final "SEGUE!/COMENTA!". **Etiqueta amarela** ("• CARRO 1 · LOCAL") acima da **legenda** na faixa de terra, palavra falada em amarelo.
- Didático: o monitor mostra **primeiro o que é** (foto) e **depois onde fica** (mapa com pino e círculo de giz), no ritmo da narração.
- Base em código: `projetos/gta-mapa-exoticos/render_lousa.py`.

## Publicação
- **Canal:** JOGATINA FACIL (`UCUVvM4v7SHp-wxtsFYrEmWA`, @natanduarte7304), **conectado ao vidIQ do Claude com permissão de publicar** (desde 22/11/2026). Upload e agendamento pelo vidIQ (`vidiq_video_upload` + `vidiq_social_post_*`), sempre com o "sim" do usuário.

- **Horário:** o Studio ainda não tem dados ("Não há dados suficientes", 21/11/2026). Canal pequeno: 17 espectadores/mês, 94% novos.
- ★ **Mesma agenda do FIRE & GRACE (pedido do usuário em 22/11/2026):**
  | Dia | Hora | O que |
  |---|---|---|
  | Dia 1 | **19h40** | **Vídeo longo** — sempre o primeiro |
  | Dia 1 | **20h00** | **Short 1** |
  | Dia 2 | **20h00** | **Short 2** |
  | Dia 3 | **20h00** | **Short 3** |
- ★ **Todo Short leva ao vídeo longo do Dia 1:** "Vídeo relacionado" do YouTube apontando para o longo + link do longo na descrição. Agendar o longo primeiro.
- Quando houver só Shorts soltos (sem vídeo longo), postar às **20h**, um por dia.
- ★ **Antes de programar, ver o que o usuário já deixou programado no canal** (`vidiq_user_videos` com private): ele também agenda Shorts pelo Studio. Não colocar mais de um Short nosso no mesmo dia dos dele (pedido em 24/11/2026).

## ★ Checklist de publicação no YouTube (pedido do usuário em 22/11/2026, vale para os dois canais)
1. **Título chamativo** (até 100 caracteres).
2. **Descrição:** convite para **se inscrever**; contar um pouco do que acontece no vídeo; **uma pergunta para as pessoas comentarem**; **hashtags** no fim (as 3 primeiras aparecem acima do título). Nos Shorts, também o link do vídeo longo.
3. **Tags:** campo "Tags" do YouTube, **até 500 caracteres no total** (é esse o limite do YouTube; a descrição é que vai até 5.000).
4. **"Contém promoção paga": NÃO** (desmarcado).
5. ★ **"Conteúdo alterado ou sintético" (uso de IA):** gameplay **sem** narração = **NÃO**; **com narração do Suno (voz de IA) = SIM** (mudou em 25/11/2026 com o modelo novo).
6. Público: **"Não é conteúdo para crianças"**.
7. **Esperar o processamento chegar a 100%** antes de mexer na visibilidade.
8. Visibilidade: **Público**, com **programação** (data e hora da agenda).
9. Só então apertar **"Programar"**.
- Pelo Metricool/vidIQ, isso equivale a: `privacy: public` na data agendada, `madeForKids: false`, `isAiGeneratedContent: false`, sem promoção paga; conferir no Studio depois que o vídeo processar.

### ★ Passo a passo do usuário no YouTube Studio (gravação de 22/11/2026, usando o Short "OS CARROS VOARAM DA PONTE" só como EXEMPLO)
- ★ **Cada vídeo tem o seu próprio título, descrição, tags e hashtags**, criados para aquele vídeo. Nunca reaproveitar os do exemplo.
- ★ **O "vídeo relacionado" dos Shorts é o vídeo longo do mesmo conjunto.** ★ **Por enquanto, no Jogatina Fácil, os Shorts apontam para as LIVES de GTA do usuário** (os vídeos longos do canal são as transmissões ao vivo). Perguntar qual live usar em cada Short.
- ★ **Miniatura:** nenhuma nos Shorts; por enquanto também não há miniatura a fazer no canal (os longos são as lives).
Feito em **studio.youtube.com** (versão de computador, no navegador do celular):
1. **Criar → Enviar vídeos** → escolher o arquivo (pasta Downloads).
2. **Detalhes:**
   - **"Reutilizar detalhes"** de um vídeo anterior do canal (aproveita configurações) e depois troca o que for do vídeo novo.
   - **Título** e **descrição** colados (os do pacote preparado).
   - ★ **Miniatura: não precisa nos Shorts** (deixar a automática).
   - **Playlist:** **GTA6**.
   - **Público:** **"Não é conteúdo para crianças"**.
   - **"Mostrar mais"** → **Promoção paga: "Não, meu vídeo não inclui promoção paga"**.
   - **Uso de IA: "Não"** (Jogatina Fácil).
   - **Tags** coladas (o contador mostrou **406/500**: o YouTube conta um pouco diferente; manter folga abaixo de 500).
   - **Idioma:** Português (Brasil) · Certificação de legendas: Nenhum · Licença padrão do YouTube.
   - ✔ Permitir incorporação · ✔ Publicar no feed de inscrições e notificar.
   - **Remixes:** permitir áudio e vídeo.
   - **Categoria: Jogos.**
   - **Comentários:** ativados, moderação básica, qualquer pessoa pode comentar, ordenar por "Principais" · ✔ Mostrar curtidas.
3. **Elementos do vídeo:** **Vídeo relacionado → "Escolha um vídeo específico"** (no Short, escolher o vídeo longo).
4. **Verificação inicial:** esperar terminar (direitos autorais e diretrizes; levou ~5 min).
5. **Visibilidade:** abrir **"Programar"** → **data** e **hora** (ex.: **23 de nov., 20:00**) → o vídeo fica privado até a hora → apertar **"Programar"**.

## Entrega
- MP4 H.264 + AAC, sem marca d'água, mandado pelo chat.
- Ferramenta: `ferramentas/short-gameplay.sh`.

## Ainda não sabemos (perguntar quando surgir)
- Thumbnail/capa: estilo preferido.
- Título e descrição para o YouTube: tom e hashtags que o usuário usa.
- Vídeos longos: se terão música, narração, intro/outro.

## ★ Referência de canal que monetiza: "Desbugando" (analisado em 28/11/2026, pedido do usuário)
Canal brasileiro de GTA 6, monetizado. Short analisado: "8 coisas que você PRECISA testar no GTA 6!" (YwEdACaFmYE,
21,6 mil views em ~12 h, 5,6% de engajamento). Mais vistos do canal (todos de novembro/2026):
| Short | Views | Duração |
|---|---|---|
| O GTA 6 está REALISTA demais! 🤯🔥 | 709 mil | 2:13 |
| 🤯 10 COISAS MAIS INSANAS QUE VOCÊ VAI ENCONTRAR NO GTA 6! | 334 mil | 2:43 |
| 👀 Seja sincero: quantos desses 10 detalhes você já conhecia? | 108 mil | 2:24 |
| 👀 7 DETALHES ABSURDOS QUE VOCÊ NÃO VIU NO GTA 6! | 13,7 mil | 1:49 |
**O que ele faz (aprender a técnica, não copiar conteúdo):**
- **Shorts LONGOS: 1:47 a 2:43** (o YouTube aceita Shorts até 3 min). Mais tempo assistido = mais receita e mais horas.
- **Formato lista com contagem regressiva** ("8 coisas…", "10 detalhes…"), de #8 até #1; cada item 9–16 s; o #1 é o mais longo.
- **Gancho com promessa guardada para o fim** (0–9 s): "Separei 8, e a número 1 a Rockstar esperou mais de 20 anos pra trazer de volta."
- **Narração contínua**, animada, sem respiro (voz de IA no caso dele), explicando o que aparece.
- **Legenda karaokê** no centro/terço de baixo: branca com contorno, **palavra falada em rosa/degradê**.
- **Interface fixa no topo:** card à esquerda com o nome do item (palavra-chave colorida) + contador à direita ("#7 COISAS").
- **Transição de item:** número GIGANTE no centro (degradê neon) + **som de impacto** (thud/whoosh) — "reseta" a atenção.
- Trilha trap/hip-hop baixa por baixo da voz; **corte a cada 2–4 s**; círculos/setas e zoom no HUD para mostrar detalhes.
- **Fim:** "Qual você vai fazer primeiro? **Comenta o número** e segue para mais GTA 6" (pergunta fácil = muitos comentários).
- **Títulos:** emoji + palavra em CAIXA ALTA ("PRECISA", "REALISTA", "INSANAS") + curiosidade; hashtags no título
  (#GTA6 #gtavi #curiosidadesgta #shorts + nome do canal). Posta 1 por dia, de manhã (~10h–12h de Brasília).
**Como aplicar no Jogatina Fácil:** manter a nossa identidade (Painel azul-marinho/amarelo, narração do Suno, sticker),
mas adotar: lista regressiva, Shorts de 1:30–2:30, número gigante + som de impacto, contador fixo, legenda karaokê da
narração, gancho com promessa do #1, "comenta o número". Monetização (YPP): 1.000 inscritos + 10 mi de views de Shorts
em 90 dias (ou 4.000 h de longos). Gameplay própria + narração e edição = conteúdo original (evita "conteúdo reutilizado").
- ★ **Limite do usuário (28/11/2026): Shorts de no máximo 40 s.** Adaptar a referência: gancho 3 s com promessa,
  **mini-lista de 3 itens** (~10 s cada, número gigante + impacto), karaokê da narração, cortes de 2–4 s,
  "comenta o número" no fim (~4 s). Ação: cutscene/assalto/fuga/tiroteio com o mesmo gancho e o mesmo fim.
- ★ **Sticker novo do canal (01/12/2026):** logo do Jogatina Fácil + SUBSCRIBE (`ferramentas/sticker-jogatina/`), no **canto
  superior direito, desde o início** do Short (embaixo ficava escondido pelos botões do Shorts). Substitui o sticker antigo.
- ★ **Decisão do usuário (06/12/2026): narração do Will (ElevenLabs) nos Shorts de GTA.** Ele sabe que o plano grátis do
  ElevenLabs não tem uso comercial; o objetivo agora é **atrair espectadores** (a narração do Suno não rendeu). Rever quando
  o canal estiver perto de monetizar (aí: plano pago do ElevenLabs ou outra voz com licença).
- ★ **Voz atual dos Shorts de GTA (06/12/2026): NIKOLAS** (ElevenLabs, voice_id `qFUlzR6oDn8rdvk5O5jr`, eleven_multilingual_v2,
  1 take): narrador brasileiro enérgico. O Will ficou "tranquilo demais" para ação. Download do áudio liberado em
  `.claude/settings.json` (curl só para elevenlabsusercontent.com); os tempos das palavras vêm na própria resposta do ElevenLabs.
- ★ Narração ElevenLabs: **gerar cada frase separada e colocar inteira** (nunca recortar uma gravação longa em pedaços — fica com cortes e sem naturalidade). Modelo eleven_v3 com tag `[excited]`. (06/12/2026)

## ★ Referência (13/12/2026): documentário "canal dark de GTA 6 feito com Claude" (Gabriel Dias, Ilha dos Criadores)
Gravação de tela enviada pelo usuário ("precisamos melhorar nosso canal"). Resultado mostrado: 1º Short 370 mil,
1º longo 64 mil, 437 mil views em 48 h, requisitos de monetização em ~3 dias. **O que aprender (sem copiar):**
1. **Tema vem de "outlier" lá fora:** achar o vídeo em inglês que explodiu (ex.: "GTA 6 ending explained", 185 mil
   em 8 h) e que **ninguém fez no Brasil ainda** → fazer a versão explicada em português, **rápido**, enquanto o assunto está quente.
2. **Conteúdo de história/explicação**, não só gameplay: "o final explicado", "ninguém entendeu essa cena".
3. **Longo + Short do mesmo tema, juntos.** Só Short não bate as 4.000 horas; o longo dá as horas, o Short traz gente.
4. **Título de curiosidade com palavras simples** e a **mesma frase na capa**: "Ninguém entendeu o final de GTA 6".
5. **Checklist do editor** (a nota foi de 4 para 9 em 8 versões): tem trilha? tem efeito sonoro? **legenda no meio, não lá embaixo?**
   as cenas cortam **no fim da frase**, não no meio? Não parece "vídeo de IA genérico"?
6. **Primeiras horas lentas são normais:** o YouTube testa com ~500 pessoas; se a retenção for boa, solta para mais.
   Não apagar nem repostar por ter poucas views no 1º dia.
7. O plano pago e o "Editor Viral GTA 6" do vídeo **não são necessários**: já temos pesquisa (vidIQ), roteiro, voz,
   edição, capa e revisão quadro a quadro aqui.
- ★ **Vídeo LONGO a partir de uma gameplay (13/12/2026, `projetos/gta-gangue-capitulo-final/longo.py`):** ler as legendas
  do jogo quadro a quadro (o Whisper erra o som do jogo) para achar onde ninguém fala; narração curta só nesses buracos;
  gancho = a fala mais forte do jogo + cartão de título; cortar menus, mapa e roda de armas; etiqueta "PARTE 0X" em cada
  parte (vira os capítulos da descrição); sem legenda da narração em cima dos cartões; Short sai do mesmo material.
