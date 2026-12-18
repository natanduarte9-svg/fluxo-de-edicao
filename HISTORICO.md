# Histórico de sessões

Diário do que foi feito, decidido e aprendido, para nada se perder entre uma sessão e outra.

---

## 21/11/2026: montagem do kit de produção

### O que foi feito
1. **Repositórios estudados e instalados** (lista do vídeo "10 GitHub Repos to 10x Your AI Motion Graphics", de Matt Penny):
   - Plugins ativos: **lemo-opuscar**, **pixelfx**. Skill ativa: **video-shotcraft**.
   - Bibliotecas no kit `~/motion-kit`: **librosa**, **three.js**, **react-three-rapier**, **react-postprocessing**.
   - Para consulta: **three.js** (repositório completo), **ClaudeAnimationBase**, **awesome-opus5-5-videos**, **opus-video-prompts**.
   - **Blender MCP: não instalado** (decisão do usuário: pesado e sensível).
2. **[`GUIA-PRODUCAO.md`](GUIA-PRODUCAO.md):** tudo o que foi aprendido, em português.
3. **Palavra-mestra `/produzir-video`** ([`skills/produzir-video/SKILL.md`](skills/produzir-video/SKILL.md)): conduz o vídeo do pedido à entrega.
4. **[`scripts/setup-ambiente.sh`](scripts/setup-ambiente.sh):** reinstala tudo numa sessão nova (testado em 21/11).
5. **Projeto do Elias** ([`projetos/elias-altar-fogo/`](projetos/elias-altar-fogo/PROJETO.md)): imagem, prompt corrigido e plano.
6. **Lembrete agendado:** 27/11/2026, 19h (Brasília), para gerar o vídeo do Elias quando os créditos do vidIQ renovarem.

### Decisões
- **Movimento real = IA de vídeo; acabamento = código.** Os repositórios em código não fazem vídeo realista.
- **Gerar vídeo sem gastar dinheiro por enquanto:** só com créditos de planos grátis.
- **Modelo do Elias:** MiniMax H3, 10 s (75 créditos). Alternativa: Veo 3.1 Lite, 8 s.
- **Não atualizar o three.js do lemo-opuscar** (0.170) para não quebrar; o 0.187 fica só para consulta.

### O que esbarrou e como foi resolvido
| Problema | Solução |
|---|---|
| O lemo-opuscar exige **ffmpeg 7+** e o Ubuntu tem 6.1 | Os sites de build estática são bloqueados pela rede. Funcionou: binário do pacote `imageio-ffmpeg` (PyPI), versão 9.0.2. O `ffprobe` 6.1 do sistema basta |
| **ElevenLabs** não gera vídeo | Só no plano pago; o plano grátis recusa |
| **vidIQ** cobra créditos | Saldo grátis: 150 créditos por mês (renova dia 27). Assistir um vídeo do YouTube inteiro: 25; transcrição: 5; dados do vídeo: 5 |
| **youtube.com** bloqueado pela rede | Ler vídeos do YouTube pelo vidIQ (transcrição ou dados) |
| Envio da imagem ao vidIQ pelo terminal bloqueado (`mcp.vidiq.com`) | Reanexar a imagem no chat no dia da geração |
| **YouTube Create** | Não há conexão com ele. O app do YouTube (Shorts) tem "foto para vídeo" grátis; dá para testar pelo celular |
| Envio ao GitHub falhou (403) | Voltou a funcionar depois de reconectar o GitHub |
| ClaudeAnimationBase sem placa de vídeo | `--soft-gl` e Chromium do Playwright; ≈7 s por quadro |
| **Google Drive** bloqueado pela rede | Liberar o Drive exige aprovar pelo **computador** (no celular não aparece a opção). Sem computador: anexar o arquivo no chat, ou usar ferramentas que baixam o link pelos servidores delas (OpusClip, Descript) |
| Aprovações de ambiente (rede, script) | **Só aparecem para aprovar no computador** (navegador em claude.ai/code). No celular a janela diz "revise no computador". Feito com notebook emprestado em 21/11 |
| Google Drive liberado | Link compartilhado baixa direto: `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t` |
| Arquivo grande (gameplay de 2 h, 1,64 GB) | Não cabe como anexo. Melhor: cortar os melhores trechos no **CapCut** (20 s a 2 min, 1080p 30 fps) e anexar um por vez |

### Pesquisa: ferramentas de foto para vídeo com movimento real (nov/2026)
- **Melhor qualidade (pagas):** Google Veo 3.1 (o mais realista), Kling 3.0 (melhor para pessoas; custo-benefício; 4K), Runway Gen-4.5 (uso profissional, controle de câmera).
- **Com plano grátis:** Hailuo (créditos diários), Dreamina/CapCut, PixVerse, Luma Dream Machine (rascunhos rápidos), Pika 2.5 (até 15 s).
- **Atenção:** o Sora (OpenAI) está sendo descontinuado. Planos grátis costumam ter marca d'água, resolução menor e restrição de uso comercial.

### Ferramentas próprias criadas
- `ferramentas/short-gameplay.sh`: corta um trecho, põe título em 2 linhas abaixo do sticker do canal, 1080×1920, −14 LUFS.
- `ferramentas/sticker-inscreva.py`: sticker animado "Inscreva-se" em PT-BR (5,6 s, transparente; o usuário quer **no mínimo 5 s na tela**). Aplicar com `overlay=160:110` no momento desejado.

### 22/11/2026: estudo do Fable 5.2
- Vídeo pedido: "Claude Fable 5.2 Just Changed Motion Graphics Forever" (Matt Penny). **YouTube liberado no ambiente, mas o YouTube bloqueia servidores na nuvem** ("confirme que não é robô"): só deu para ler o título. Para estudar um vídeo do YouTube: o usuário copia a transcrição ("Mostrar transcrição") e cola no chat, ou vidIQ (5 créditos).
- Estudado pelos guias do `sandbase-lab/awesome-fable-5-2` e pesquisa na web. Resultado na seção 7 do `GUIA-PRODUCAO.md`. **Conclusão: Fable é mais caro que o Opus; a reserva barata é o Sonnet 5.5.**
- Depois, o usuário colou a **transcrição** do vídeo. Lições na seção 7 do guia: Fable ~5x mais lento e ~3–4x mais caro; a maior economia é não refazer, usando um **manifesto de vídeo**; Fable planeja e Opus executa. Criados `manifestos/gta.md` (completo, a partir dos Shorts) e `manifestos/fire-grace.md` (rascunho com perguntas).

### 22/11/2026: Claude + CapCut
- Transcrição colada pelo usuário (vídeo do Matt Penny sobre editar no CapCut com o Claude). Lições na seção 8 do guia. **A "CapCut Bridge" precisa de CapCut no computador; o usuário só tem celular**, então seguimos editando na nuvem e entregando pronto (com versão sem legenda + .srt quando ajudar).

### 22/11/2026: publicação automática
- **GTA (JOGATINA FACIL):** já estava no vidIQ do Claude, com permissão de publicar.
- **FIRE & GRACE:** o vidIQ recusou (plano grátis = 1 canal; o canal já estava em outra conta vidIQ, a natanmusicagospel). **Conectado no Metricool** (marca 8216784) pelo notebook. Os horários do Metricool (16h/10h) eram média geral, não do canal (erro corrigido). Manter o padrão do usuário (longo 19h40, Shorts após 20h) até chegarem os prints do YouTube Studio.
- Liberado `mcp.vidiq.com` no ambiente (envio de arquivos ao vidIQ).
- **YouTube Create não tem conexão** (app de celular). Alternativa: Veo/MiniMax pelo vidIQ, ou o usuário gera no app e manda pelo Drive.

### 22/11/2026: teste do Short "mapa dos supercarros"
- Feito só para testar o aprendizado (não publicar). Ver `projetos/gta-mapa-exoticos/`. Sites de jogos são bloqueados pela rede; **miniaturas do YouTube (i.ytimg.com) e GitHub funcionam** para pegar imagens de referência.

### 22/11/2026: retorno do usuário sobre os testes do mapa
- "Ficou bom, mas pode melhorar. Nos próximos testes, usar os **melhores recursos**, algo **mais profissional**", citando o **three.js** (3D).
- ★ **Regra para os próximos testes:** não ficar só em 2D com PIL. Usar o que temos de melhor:
  1. **three.js** (cena 3D de verdade: mapa em relevo/inclinado, câmera voando, pinos 3D, carro em cartão 3D com reflexo) + **react-postprocessing**/`core/three/post.js` do lemo-opuscar (brilho, profundidade de campo, granulado).
  2. Um **estilo do lemo-opuscar** que combine (ex.: *3D Map Explainer*, *Satellite Briefing*, *Glass Product Render*), seguindo o `DIRECTOR.md` (roteiro antes, plano marcante, 4+ movimentos de câmera).
  3. **librosa** para cortes e impactos na batida da trilha.
  4. **Voz melhor** (ElevenLabs, com custo mostrado antes) quando for para valer.
  5. **Imagens reais do jogo** (prints do usuário) quando for para publicar.
- Sem placa de vídeo aqui, o 3D renderiza mais devagar (minutos por vídeo curto), mas funciona.

### 23/11/2026: voz substituta do ElevenLabs
- Pedido do usuário: substituto melhor que o Kokoro ("voz nada natural") para quando o ElevenLabs acabar. Pesquisado: XTTS v2 e Qwen3-TTS (bons, mas precisam baixar modelos do Hugging Face, bloqueado aqui, e são lentos sem placa de vídeo); **escolhido: vozes neurais da Microsoft (edge-tts)**, grátis e naturais. Liberado `speech.platform.bing.com` (aprovado pelo notebook). Ver seção 10 do guia.
- Orientado o usuário a sair das contas no notebook emprestado (Claude, Metricool, vidIQ, GitHub, Google) e conferir pelo celular.
- **Concluído (23/11):** saiu das contas no notebook e apagou os dados de 24 h. Pelo celular, desconectou as sessões do Windows nas duas contas Google (natanduarte9 e natanmusicagospel). GitHub sem sessão do Windows. vidIQ e Metricool seguem ligados aos canais (não dependem do notebook). Caminho no celular: Configurações → Google → Gerenciar sua Conta → Segurança e login → Seus dispositivos.

### 23/11/2026: documentário "A vida do profeta Elias" (Short FIRE & GRACE), versão 1
- Pedido: prompt mestre do usuário + 6 imagens. Decisões dele: **texto da narração inteiro, sem acelerar (~96 s)** e canal **FIRE & GRACE**. Projeto em `projetos/elias-documentario/` (roteiro, prompts da versão 2, scripts).
- Feito em código, sem gastar créditos: câmera diferente por cena, fogo que cintila e "respira" (cenas 3 e 6), água correndo e névoa (2), poeira na luz (1, 4, 5), brasas, brilho, granulado, vinheta, 2 impactos ("fogo" e "redemoinho"), títulos em Cinzel + referência em dourado, legenda palavra por palavra (tempo exato do edge-tts), sticker na palavra "inscrever", convite final com botões.
- ★ **Trilha com instrumentos reais gravados** (lemo-opuscar `sampler.py`: piano Salamander CC BY 3.0 — crédito obrigatório na descrição —, orquestra VSCO 2 CE/VCSL CC0). Os pacotes baixam do GitHub Releases (funciona). Ducking: trilha a 15% da voz na fala.
- Entrega: −14 LUFS, sem quadros pretos. Mestre 420 MB (granulado pesa) em `/home/user/elias-doc/`; cópia leve de 56 MB enviada no chat.
- Problemas: upscaler por IA (Real-ESRGAN) precisa de PyTorch, e `download.pytorch.org` é bloqueado → ampliação Lanczos (também preserva os rostos). OpenCV instalado no venv do lemo (entrou no script de instalação). Fontes Cinzel/Montserrat guardadas em `ferramentas/fontes/`.
- ★ **Regra nova do usuário:** créditos/tokens grátis podem ser usados para ter qualidade (avisando o que gastou); **dinheiro de verdade nunca** (CLAUDE.md e skill atualizados).
- Saldos: vidIQ 22 créditos avulsos (150 renovam 27/11); ElevenLabs 8.044 caracteres (o plano grátis não permite uso comercial da voz, pelo que sei → manter Antonio).
- **Versão 2 (pendente):** movimento real nas 6 cenas: o usuário gera no YouTube Create com os prompts do `ROTEIRO.md` e manda pelo Drive, ou eu gero as cenas 3 e 6 no vidIQ em 27/11.

### 23/11/2026: documentário de Elias, versão 2 (movimento real)
- O usuário gerou as 6 cenas no **YouTube Create** com os prompts curtos (≤900 caracteres, "Main movement" primeiro, sem som) e mandou com um novo prompt mestre. Resultado aprovado na conferência: rosto de Elias igual nas 6, a carruagem voa de verdade.
- ★ **Técnica nova: câmera lenta com quadros intermediários** (`ffmpeg minterpolate=mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1`) para clipes de 10 s cobrirem a narração (até 1,7×) sem "travar". Sem artefatos visíveis. ~25 min para 6 clipes (4 núcleos).
- Prompt mestre pediu 60–70 s; com o texto inteiro deu **86,7 s** (voz +8%). Música refeita para o novo tempo (o `musica.py` agora calcula os acordes pela duração das cenas).
- Entregue: cópia leve no chat; mestre (278 MB), `.srt` e pacote de publicação em `/home/user/projeto_elias/exportacao/`. Detalhes: `projetos/elias-documentario/v2/RELATORIO.md`.
- Correção pedida pelo usuário: "seca" saiu com "e" aberto (séca). Voz refeita só na cena 2 com "sêca" no texto da voz (legenda inalterada), mesmo tempo de cena; só os quadros da cena 2 renderizados de novo.
- **Versão com voz feminina (Thalita)**, a pedido do usuário (preferiu a Thalita à Francisca). As duas versões ficam guardadas: `/home/user/projeto_elias/exportacao/documentario_historia_de_elias.mp4` (Antonio) e `/home/user/projeto_elias_thalita/exportacao/documentario_historia_de_elias_thalita.mp4` (Thalita, ritmo +3%, cada cena termina no mesmo instante da versão Antonio → reaproveitou as câmeras lentas). Scripts em `projetos/elias-documentario/v2-thalita/`.
- ★ **Publicado (agendado) com a voz da Thalita:** Metricool post 439175771, YouTube Short, **23/11/2026 20h00** (Brasília), público, IA = sim, não infantil, categoria Educação, título "A HISTÓRIA DE ELIAS: o profeta que viu o fogo cair do céu 🔥". Arquivo enviado pelo `vidiq_video_upload` (localFile, grátis; o Metricool copiou para o servidor dele). Conferido às 20h15: **PUBLICADO** sem erro → https://www.youtube.com/shorts/AzTanu9SXWw Usuário vai criar a playlist pública **"Mini Documentários"** pelo app (não há ferramenta para isso). (Metricool precisa de link público do arquivo; mostrar tudo e esperar o "sim").

### 25/11/2026: estilo "Painel de controle" (referência do usuário)
- O usuário mandou a gravação de um story (criador de cortes de GTA) para aprender o estilo. Analisado quadro a quadro (guia, seção 14) e feito um **teste** com o trecho da explosão no pântano: `entregas/gta-cortes/teste-estilo-painel.mp4` (26 s, só som do jogo).
- O usuário citou "a voz do Will" para o GTA — **não havia registro** disso (o combinado era vozes do jogo; narração Antonio/Thalita). Provável: voz "Will" do ElevenLabs. **Perguntar e confirmar** antes de usar.
- Voz do GTA confirmada: **Will Brian (ElevenLabs)**. Narração do teste gerada (269 caracteres; sobram ~7.775). O download do ElevenLabs é bloqueado aqui → o usuário baixou e mandou pelo Drive. Teste com narração: `entregas/gta-cortes/teste-painel-will.mp4` (27 s).
- ★★ O usuário aprovou o teste com narração: **todos os Shorts de GTA agora no estilo Painel** (manifesto do GTA atualizado).
- Pergunta do usuário sobre vozes grátis para monetizar: pesquisado (guia, seção 15). Resposta: só a voz dele e o Kokoro são 100% liberados; Microsoft pelo edge-tts não é liberado oficialmente (risco baixo); ElevenLabs grátis não.
- Kokoro melhorado testado (Alex e Santa, com tratamento): **o usuário achou ruim**. Decisão: **ele vai gravar a própria voz** para os vídeos monetizados. Gravação recebida pelo Drive (29 s, boa qualidade) → tratamento de rádio + encaixe na cena: `entregas/gta-cortes/teste-painel-natan.mp4` (28 s). **O usuário não gostou da própria voz.** Não insistir nessa opção.
- **Voz do Suno**: depois de 4 ajustes no prompt (séria → forçada → natural de streamer → "parecida com o Will"), o usuário mandou a narração. Montada com tempo exato das palavras (Scribe): `entregas/gta-cortes/teste-painel-suno.mp4`. Liberada para monetizar (Suno pago). ★★★ **Aprovado como MODELO DEFINITIVO dos vídeos de gameplay de GTA** (manifesto atualizado). O usuário vai postar esse teste **hoje (25/11) às 18h manualmente**; o Short 4 antigo de sexta (mesma cena) foi cancelado.
- Shorts 4, 5 e 6 de GTA programados (25/11 6h).

### 24/11/2026: resumo do dia (o que aprendemos)
- **GTA:** achar os melhores momentos de uma gameplay longa (som + movimento), falas do jogo em legenda grande, títulos com palavras simples, limite de 3 envios/dia do vidIQ, conferir a agenda do canal antes de programar.
- **FIRE & GRACE:** 2º mini documentário (Paulo e Silas) com pausas dramáticas, voz limpa (sem chiado), convite final narrado, trilha emocional contínua e, por fim, a **música do usuário (Suno)** como trilha; aprovado ("ficou excelente") e agendado.
- **Atendimento:** sempre em português; só mandar vídeo depois que a exportação terminar; conferir a visibilidade no Studio depois de publicar pelo Metricool.
- O lembrete do Elias no altar (27/11) foi cancelado pelo usuário.

### 24/11/2026: 2º mini documentário — Paulo e Silas na prisão (FIRE & GRACE)
- Prompt mestre + 6 clipes do YouTube Create. Montado pela receita da seção 12 (voz Antonio, câmera lenta, trilha real, legenda, referências, cartão final ATOS 16:25–34). 88,8 s. Projeto: `projetos/paulo-silas-prisao/`.
- ★ Novo: **pausas dramáticas dentro da fala** (`voz.py` com partes por cena) e checagem automática de fala cortada.
- ⚠️ Respondi em inglês de novo durante o trabalho; o usuário pediu português. Regra reforçada no CLAUDE.md.
- Pedidos do usuário: **voz da Thalita** (versão Antonio guardada), **tirar o chiado** (vinha da voz do edge-tts, não do som dos clipes; resolvido com `ferramentas/limpar_voz.py` e sem ambiente de ruído) e **convite no final** narrado ("se inscreva, deixe o like e comente qual outra história…") com pergunta e botões. Final: 97,7 s, −14,4 LUFS, `/home/user/projeto_paulo_thalita/exportacao/PAULO_E_SILAS_NA_PRISAO_DOCUMENTARIO_THALITA.mp4`.
- Trilha refeita a pedido: contínua, emocional e acolhedora (Bm–G–D–A, piano + cordas, crescendo), ~18% da voz na fala. Guia seção 13.
- Trilha mais alta a pedido (24% da voz + corte de médios na fala). Depois o usuário mandou a música dele do Suno, **"Prayer at Midnight"** (2:53): virou a trilha (início até 81 s + clímax final 155,75–173,2 s).
- ★ **Aprovado ("ficou excelente") e agendado:** Metricool post 440845916, YouTube Short, **24/11/2026 20h00**, título "PAULO E SILAS NA PRISÃO: o louvor que abriu as portas 🔥", público, IA = sim, Educação. Conferido às 20h15: **PUBLICADO** pelo Metricool → https://www.youtube.com/shorts/OYrADG-GB_I (usuário confere a visibilidade no Studio e põe na playlist).

### 24/11/2026: retorno do usuário sobre o mini documentário
- ★ O usuário disse que o Short do Elias (mini documentário) **"deu super certo, foi muito bom"** e que vão **produzir mais vídeos como aquele logo**. Formato aprovado: seguir a receita da seção 12 do guia. Ideia: usar os comentários ("qual história você quer ver?") para escolher a próxima.

### 24/11/2026: 5 Shorts do Jogatina Fácil a partir da gameplay de 2h25
- Pedido: exatamente 5 Shorts de 20–28 s (máx. 30). Baixada a gameplay inteira do Drive (1,6 GB) — **o Drive liberado no ambiente resolve arquivos grandes, sem precisar cortar no CapCut**.
- ★ Técnica nova: **achar os melhores momentos por análise de som + movimento** (`projetos/gta-cortes-pantano/analisar.py`), depois folhas de contato para escolher. Mostrada ao usuário uma imagem com 5 escolhidos + 2 reservas; aprovou os 5.
- Entregues 5 Shorts (25–26 s, −14 LUFS, 1080×1920, som do jogo, sticker 5,6 s). Detalhes em `projetos/gta-cortes-pantano/PROJETO.md`.
- Correções do usuário: **falas do jogo em legenda grande na faixa de baixo** (lidas quadro a quadro da legenda do jogo, palavrões com asterisco) e **Short 5 trocado** pela briga no aerobarco (0:48:00–0:48:26, cabeça na hélice). Regra nova no manifesto do GTA.
- Short 6 a pedido: "ELES CHEGARAM NA HORA ERRADA!" (0:04:30–0:05:04 + explosão do avião, 37,7 s).
- Publicação aprovada: 6 Shorts, um por dia às 20h (24 a 29/11), vídeo relacionado = live "Primeiras horas de gta6 parte 4". Shorts 1–3 programados e conferidos (20h certinho); 4–6 esperam o limite diário do vidIQ (**feito em 25/11: 4, 5 e 6 programados; o usuário conferiu no Studio: "a programação deu certo"**). Short 1 (Tiroteio) movido para 30/11 20h a pedido (não lotar o dia 24). vidIQ: 7 créditos (150 renovam 27/11).

### Contas e saldos (21/11/2026)
- **OpusClip:** plano de teste, **90 minutos** de processamento (~1 min de saldo por minuto de vídeo). Aceita link do Google Drive e pode limitar o trecho (`rangeStart`/`rangeEnd`). No teste, os cortes podem sair com marca d'água.
- **vidIQ:** 2 créditos (150 renovam em 27/11).
- **ElevenLabs:** plano grátis, sem geração de vídeo.

### Pendências
- [x] ~~27/11, 19h: gerar o vídeo do Elias no altar~~ — **cancelado pelo usuário em 24/11**: o mini documentário de Elias (publicado) ocupou o lugar. Lembrete apagado.
- [x] Short do Elias: o usuário pôs na playlist "MINI DOCUMENTÁRIO" e o relacionado "DEUS AINDA RESPONDE COM FOGO". ⚠️ Estava "Programado 24/11 00:00" (erro de fuso do Metricool) → orientado a mudar para Público.
- [x] **Documentário de Elias, versão 2 (entregue 23/11):** clipes do YouTube Create do usuário (ou vidIQ em 27/11, cenas 3 e 6) → trocar as fotos e reexportar. Depois: título, descrição (com crédito do piano) e agendamento.
- [x] **Shorts de GTA, parte 1:** 3 Shorts entregues (ver `projetos/gta-shorts-01/`). Mandar as próximas partes quando houver.
- [ ] Completar o `manifestos/fire-grace.md` com o usuário (8 perguntas no fim do arquivo).
- [ ] Montar uma **biblioteca de efeitos sonoros com dicionário** (CC0, ex.: Freesound pelo `sfx-source.py` do video-shotcraft) para GTA e FIRE & GRACE.
- [x] Prints do Studio recebidos (21/11): **os dois canais ainda sem dados de horário**. Mantido o padrão do usuário. Rever em dezembro.
- [ ] Testar o react-three-rapier, o react-postprocessing e o video-shotcraft num projeto real.
- [x] Ambiente da nuvem **fluxo-de-edicao** criado com o script de instalação e o Google Drive liberado (aprovado pelo notebook em 21/11). Confirmar na próxima sessão nova que o script rodou sozinho.
- [x] Levar tudo para o `main` (PR #1, mesclado em 21/11).
- [x] Clipe "NO DESERTO, ELE VENCEU": agendado 27–29/11 (ver registro de 27/11).
- [ ] Conferir a publicação do clipe e dos Shorts (miniatura, vídeo relacionado, visibilidade).
- [ ] **Fim de dezembro/2026:** reavaliar mini documentários × louvores (inscritos por Short) — decidir se vale um canal próprio.

## 27/11/2026: clipe "NO DESERTO, ELE VENCEU" (FIRE & GRACE)
- Música do Natan no Suno (plano pago, monetizável), 4min42. Imagem estática 16:9 dele com o título na arte. Projeto: `projetos/clipe-no-deserto/`.
- **Tempo de cada palavra:** transcrição ElevenLabs Scribe (2.585 créditos grátis; sobram ~4.800). A letra oficial que ele colou bateu 369/369 palavras com a transcrição → texto da letra + tempos da transcrição (`palavras_letra.json`).
- **Movimento:** câmera de cinema lenta (aproxima nos versos, abre nos refrões, nunca corta o título), sol que respira, raios no céu, poeira dourada com bokeh, pulso de luz na batida só no refrão, vinheta e grão.
- **Karaokê** em ASS (`\kf`), Cinzel peso 800 ("Cinzel Deserto"): a palavra enche de dourado só enquanto é cantada; um verso por linha, dois versos por vez, como na letra.
- **Sticker** Inscreva-se/Like 3x de 10 s (começo, meio, fim), no céu à esquerda. -14 LUFS.
- Vídeo de 410 MB passou do limite de envio (400 MB) → cópia CRF 20 para mandar.
- Próximo: o usuário aprova → 3 Shorts 9:16 de até 35 s (refrão, verso 2, ponte) e publicação pelo manifesto (título com **VENCEU**, a tag do Suno diz "VENDEU").
- **27/11 (tarde):** o usuário mandou o **sticker do canal** (CapCut, fundo verde, logo do leão) → recortado e com o nome
  "FIRE & GRACE" reescrito inteiro (`ferramentas/sticker-fire-grace/`). Mandou um modelo do CapCut ("Back to HOME") para
  aprender **só a animação do título** → `ferramentas/titulo_animado.py`. Mandou a **imagem sem título** → título agora
  aparece no meio, sobe e fica fixo no céu. Prévia aprovada: **"Ficou muito bom, excelente trabalho"**. Clipe completo:
  aguardando o usuário liberar a geração.
- 3 vídeos de referência (Reels) analisados → técnicas guardadas como **opção** (guia seção 16), não viram padrão.
- ★ **27/11, 19h16 — "NO DESERTO, ELE VENCEU" agendado no Metricool (aprovado: "Pode sim"):**
  | Quando | Post Metricool | Vídeo |
  |---|---|---|
  | 27/11 19h40 | 444926552 | Clipe 16:9 4:42 (qualidade máxima, 552 MB), categoria Música, IA = sim |
  | 27/11 20h00 | 444927337 | Short 1 refrão final (33 s) |
  | 28/11 20h00 | 444927491 | Short 2 subida até o refrão (33 s) |
  | 29/11 20h00 | 444927681 | Short 3 ponte (34,5 s) |
  Arquivos pelo `vidiq_video_upload` (localFile, grátis). Tags 500 caracteres + 15 hashtags em cada. Shorts com o
  encerramento oficial (logo agora com o nome inteiro). **Pendente com o usuário:** miniatura do longo (`capa.png`) no Studio,
  "Vídeo relacionado" dos Shorts = o longo, comentário fixado, conferir a Visibilidade depois das 20h.
- ✅ **Publicados 27/11:** clipe longo https://www.youtube.com/watch?v=_LwvZMhdWgc (19h40) e Short 1 https://www.youtube.com/shorts/q3eh6noTDOM (20h; ficou alguns minutos em "publicando" no Metricool — normal, é o envio ao YouTube). Usuário conferiu.


## 28/11/2026: 5 Shorts de GTA com as técnicas do canal Desbugando
- Analisado o canal **Desbugando** (monetizado; 709 mil views no melhor Short) → manifesto GTA. Limite do usuário: **até 40 s**.
- Gameplay de 2h52 analisada (som + movimento + detecção de cutscene). 5 Shorts: 2 mini-listas ("3 coisas…", com número gigante
  e som de impacto) + 3 de ação (assalto com cutscene, fuga, tiroteio). Projeto: `projetos/gta-assalto-listas/`.
- Narração do Suno: o modo **Discurso** sempre vem com música → voltamos ao modo Música a cappella (funcionou).
- Gastos grátis: vidIQ 21 créditos (sobram ~131), ElevenLabs 1.127 créditos (sobram ~3.700).
- Pendente: aprovação do usuário → títulos, descrição, tags e agendamento (vidIQ, 20h, um por dia, máx. 3 envios/dia).
- ★ **28/11: 5 Shorts de GTA aprovados e agendados** (01–05/12, 20h). Shorts 1–3 enviados; 4 e 5 vão em 29/11 de manhã (limite
  de 3 envios/dia do vidIQ). Pendente com o usuário: marcar "conteúdo alterado/sintético = Sim" no Studio em cada um.
- ✅ **29/11:** Shorts 4 e 5 de GTA enviados (04/12 gbwVE_PeHZo, 05/12 B6U848Naa7g). Os 5 agendados de 01 a 05/12, 20h.

## 01–02/12/2026: Short teste do usuário (CapCut + nosso acabamento) deu certo
- 30 s do vídeo dele + título animado + sticker 2× + encerramento → **403 views e 10 inscritos em 1 dia** (recorde do canal). Vira o modelo dos Shorts de música (manifesto FIRE & GRACE).
- **02/12:** analisado o Short do usuário (fURb_on1770): título limpo + 10 hashtags amplas + tags PT/EN + descrição do canal = 13% de engajamento. Virou o modelo de SEO do FIRE & GRACE (manifesto + guia seção 18). Miniatura vertical do Short feita.
- **03/12:** Short teste (fURb_on1770) em 36 h: **644 views, +25 inscritos**, retenção 52,1% (0:18/0:36); YouTube: "34% mais visualizações que os outros". Inscritos vieram 100% do feed dos Shorts.


### 06/12/2026 — Vice City: narração refeita
- Usuário: narração "não natural, com cortes no meio da fala". Causa: uma gravação única era recortada em 4 pedaços pelos tempos das palavras (o ElevenLabs marca o fim da palavra = início da próxima, então o corte caía dentro da fala).
- Solução: **cada frase gerada como arquivo próprio** (ElevenLabs **eleven_v3**, Nikolas, tag `[excited]`), colocada inteira no vídeo (`"falas"` no spec; `montar.py` lê `narr2/<n>_<k>.mp3`). Queda suave de 150 ms no fim (o v3 às vezes termina o arquivo colado na vogal).
- Gasto: 1.154 créditos grátis do ElevenLabs (20 frases). Sobram 493 até 19/12.
- Pendente: aprovação do usuário → reenviar ao vidIQ e trocar a mídia dos 5 rascunhos (07–11/12, 20h).
- Aprovado pelo usuário. Vídeos novos enviados ao vidIQ e trocados nos rascunhos. Agendados (privados até a hora): Short 1 07/12 20h (RTI-cNi3xfY), Short 2 08/12 20h (j7BF3_T2AGQ), Short 3 09/12 20h (KUcI9B8U1-c). Shorts 4 e 5 (10 e 11/12) ficam para 07/12 de manhã (limite de 3 envios/dia do vidIQ) — lembrete automático marcado.

### 07/12/2026 — FIRE & GRACE: "O Quarto Homem" (longo + Short + miniaturas)
- Longo 16:9 (4:59): receita 17.1 (`projetos/clipe-quarto-homem/`). Título "O quarto / HOMEM" animado que sobe e fica fixo no alto com sombra atrás (o fogo amarelo apagava o título); brilho bem baixo (a arte já é clara); brasas subindo; karaokê com a letra oficial; sticker 3×. -14 LUFS. Cópia CRF 20 (256 MB) para enviar.
- Tempos das palavras **grátis**: faster-whisper "medium" local + `alinhar_letra.py` (letra oficial casada com a transcrição, 434/434). Para isso o usuário aprovou liberar o Hugging Face no ambiente (huggingface.co, us.aws.cdn.hf.co, cas-server.xethub.hf.co e outros). Não gasta mais o ElevenLabs Scribe.
- Short (39 s): vídeo CapCut do usuário + `short-deserto-capcut/montar.sh` (agora com `CUT=` e `CURSIVA=`/`FORTE=` no título); música original continua no encerramento, mais baixa.
- Miniaturas (`miniaturas.py`): cursiva branca + HOMEM amarelo + selo LOUVOR, longo e Short.
- Pendente: aprovação do usuário e publicação (longo antes, Short com "Vídeo relacionado" = longo).
- Ajuste pedido: **título fixo no canto superior** depois da animação, no longo e no Short. Longo: canto superior esquerdo (x 0,14, y 0,085) com sombra atrás. Short: `FIXAR=x,y,escala` no `titulo_frames.py` + `TIT_FIM=repeat` no `montar.sh` (fica até o encerramento); sticker desceu para baixo do título (`SX=563 SY=420`).
- ✅ **Aprovado ("Ficou muito bom") e agendado no Metricool** com o modelo de SEO do usuário (10 hashtags no início, tags amplas PT/EN, título limpo "O QUARTO HOMEM 🔥", IA = Sim, Música, não é para crianças): **longo 07/12 19h40** (post 457114524) e **Short 07/12 20h** (post 457114622). Vídeos enviados ao armazenamento do vidIQ (grátis) para ter link público.
- Miniaturas **não** foram pelo Metricool (ele só aceita link público de imagem): o usuário troca no Studio depois que publicar. Pendente com o usuário: miniatura, "Vídeo relacionado" do Short = longo, comentário fixado.
- ✅ **07/12 (manhã):** Vice City Shorts 4 e 5 enviados pelo vidIQ (privados até a hora): Short 4 10/12 20h (x409IogY21M), Short 5 11/12 20h (uG_c7rhJGTU). Os 5 Shorts de Vice City estão agendados de 07 a 11/12, 20h. Sobra 1 envio do vidIQ hoje (renova à meia-noite do Pacífico).

### 11/12/2026 — FIRE & GRACE: mini documentário "A Tentação de Jesus" (Mateus 4:1–11)
- Usuário mandou o vídeo (9:16, 1:30, cenas prontas), a trilha "Light in the Desert", os 9 mini títulos + referências e o texto da narração. A narração dele vinha espremida (frases coladas); ele autorizou refazer com o Antonio usando **o texto dele, palavra por palavra**.
- `projetos/tentacao-cristo/`: voz por cena (edge-tts, grátis) → `linha.py` (cada cena dura a sua fala; o trecho do vídeo é esticado ou acelerado até 25% para caber) → `retime.py` (60 fps → câmera lenta sem quadros inventados) → trilha do usuário em 2 trechos (início + final da música junto com o fim do vídeo) → `mix.py` (24% da voz) → `render.py` (títulos Cinzel + referência dourada, legenda palavra por palavra, brilho no "Vai-te", cartão MATEUS 4:1-11, selo "Ouça o louvor Ele Venceu no Deserto", convite + sticker).
- Revisão: títulos longos quebram com "|" no lugar certo ("2ª TENTAÇÃO:|TESTAR A DEUS").
- Entregue versão Antonio (1:38). Pendente: aprovação, versão Thalita para comparar, publicação.
- Versão Thalita do mesmo texto entregue (1:38).
- **Versão 2** (texto novo do usuário, 7 cenas + encerramento, voz Thalita): `projetos/tentacao-cristo/v2-thalita/`, 2:07. Mini títulos novos por cena (Tiago 1:12 e 1 João 5:4 escolhidos por mim nas cenas sem referência). Trilha **mais alta** a pedido (30% da voz na fala, −1,5 dB nos respiros) e **descida/subida gradual** (~1,8 s, começa a baixar 0,5 s antes da fala). Câmera lenta acima de 1,9× usa quadros intermediários (minterpolate). Pendente: aprovação e publicação.
- Ajuste pedido na v2: **sticker novo do canal** (leão + SUBSCRIBE + like + sino, `/home/user/clipe-deserto/sticker_fg`) no **começo (5 s), meio e convite final**, no lugar do sticker antigo; **título animado** "A tentação / DE JESUS" (`ferramentas/titulo_animado.py`, tam 0,74 em 1080x1920) nos primeiros 4 s, depois some; o mini título da cena 1 só entra aos 5 s.
- Trilha mais alta a pedido ("para dar emoção"): **39% da voz durante a fala** (−7,8 dB) e −0,5 dB nos respiros, mantendo o corte de 1,5–4 kHz na fala. Novo padrão de volume para mini documentário com música do usuário.
- Trilha subida de novo a pedido ("ainda está baixa"): **~55% da voz na fala** (−5 dB), +1 dB nos respiros, corte 1,5–4 kHz da trilha mais forte na fala (65%). Pendente: aprovação.
- ✅ **Aprovado: "Ficou muito bom"** (versão 2, Thalita, trilha a 55%). Tudo o que aprendemos foi para o `GUIA-PRODUCAO.md` seção 19, o manifesto FIRE & GRACE e `projetos/tentacao-cristo/PROJETO.md`. O usuário vai baixar e publicar manualmente (passei título, descrição e tags no modelo de SEO).
- Dúvida do usuário: 2:07 ainda é Short? Sim (até 3 min, vertical, desde out/2024); Short longo retém menos e, acima de 1 min, reivindicação de Content ID bloqueia.
- Miniatura do Short (`projetos/tentacao-cristo/miniatura.py`): quadro do tentador oferecendo a pedra (16 s do vídeo) + "A tentação" cursiva + "DE JESUS" amarelo + selo vermelho MATEUS 4 (escala 0,7 para não encostar nas bordas).

## 12/12/2026 — Novo formato "histórias em capítulos" (referência do usuário) + teste em aquarela
- O usuário mandou um vídeo de referência (gravação de tela: "como morreu cada inimigo de Jesus", capítulos,
  gancho "eu te conto no final", ilustração de livro). Técnicas anotadas no `GUIA-PRODUCAO.md` (seção 20), sem copiar.
- Propus 3 estilos; **ele escolheu livro ilustrado (aquarela) e voz do Antonio**. Tema escolhido por mim (ele deixou):
  **"Como terminou a vida de cada apóstolo"**. Projeto: `projetos/apostolos-capitulos/` (detalhes no PROJETO.md).
- Feito o **teste: abertura + Capítulo 1 (Tiago)**, 16:9, 2:03, −15 LUFS, sem quadros pretos (só o fim).
  8 ilustrações no vidIQ (96 créditos; **sobraram 5 até o dia 27**). Trilha original (piano + cordas), efeitos de pincel/folha/trovão.
- Revisão: a 2ª linha do título entrava tarde (a página virava antes) → adiantada.
- Entrega: `entregas/apostolos/` (mestre e cópia leve).
- **Pendente:** opinião do usuário sobre o teste; decidir se o vídeo longo terá todos os 12 capítulos
  (~12–15 min) e os Shorts por capítulo. ⚠️ Para as ilustrações dos outros capítulos (~8 por capítulo)
  faltam créditos do vidIQ até 27/12 — avaliar outra ferramenta grátis ou esperar a renovação.
- (12/12, 2ª rodada) Pedido do usuário: **sem som nas trocas de tela**, **trilha um pouco mais alta** (48% → ~57%)
  e **versão 9:16**. Feito: `render_v.py` (página em pé, prancha com a ilustração, legenda em 2 linhas em y≈1400).
  Entregues 16:9 e 9:16 em `entregas/apostolos/`. Regras anotadas no manifesto FIRE & GRACE.
- (12/12) Aprovado: "Ficou exatamente conforme eu queria". Feitas miniaturas (longo e Short, padrão do canal: cursiva + TIAGO? amarelo + selo OS 12 APÓSTOLOS · CAP. 1) e PUBLICACAO.md (modelo de SEO). O usuário publica manualmente. Próximo: Capítulo 2 (Pedro).

## 13/12/2026 — Os 12 Apóstolos, Capítulo 2 (Pedro)
- Créditos do vidIQ acabaram (5 até 27/12): o usuário **gerou as 8 ilustrações no app Gemini** com os prompts de
  `cap2-pedro/PROMPTS-GEMINI.md` + a imagem de referência de estilo. **Nenhum crédito gasto.**
- Código agora é por capítulo: `cap2-pedro/cap.py` guarda tudo o que muda (cenas, câmeras, notas, efeitos, música);
  linha/render/render_v/musica/mix leem dele. Para o próximo capítulo: copiar a pasta e trocar só `voz.py` e `cap.py`.
- Entregue: 16:9 e 9:16, 2:18, −14,7 LUFS, sem quadros pretos (só o fim), miniaturas e `PUBLICACAO.md`
  em `entregas/apostolos/`. Pasta de trabalho: `/home/user/apostolos2`.
- **Pendente:** opinião do usuário sobre o Cap. 2; Capítulo 3 (André, cruz em X) — imagens de novo pelo Gemini
  ou esperar o vidIQ renovar em 27/12.
- (13/12) Pedido: **música de fundo ainda mais alta** → trilha a ~80% da voz (−2 dB na fala, +4 dB nos intervalos),
  só o som foi trocado (vídeo copiado). Regra atualizada no manifesto. Passei títulos, tags, hashtags e o passo a passo
  do comentário fixado.

## 13/12/2026 — Jogatina Fácil: análise da referência "canal dark de GTA 6"
- O usuário mandou pelo Drive a gravação de tela (3:48) de um documentário sobre um canal de GTA 6 feito com Claude.
  Lições no `manifestos/gta.md` (última seção). Canal hoje: 17 inscritos, 15,5 mil views, 65 vídeos (vidIQ, grátis).
- **Pendente:** o usuário escolher o próximo passo (proposta: 1º vídeo "explicado" longo + Shorts, tema por outlier de fora).
- (13/12) Pesquisa de tema (vidIQ outliers, **5 créditos gastos → 0 até 27/12**) + checagem grátis no YouTube BR:
  - "Finais explicados" e "easter eggs": **lotados no Brasil** (até 880 mil e 2 mi, inclusive títulos traduzidos de canais gringos).
  - **Mistério do Juízo Final** (Ilha Dalton, Porta de Bronze, Quatro Cavaleiros): fora 34 mil (4x); no BR 23–70 mil, assunto **ainda em andamento** (dá série).
  - **"20 minutos de informações inúteis"**: 455 mil em 1 dia lá fora (7 mil views/hora); versões BR pequenas (1–49 mil).
  - Recomendado: mistério do Juízo Final (longo + Shorts, em episódios). Reserva: detalhes inúteis. Depende da gameplay do usuário.
- (13/12) ★ Usuário escolheu **Mistério do Juízo Final**. Ele vai gravar a gameplay (Ilha Dalton, Porta de Bronze,
  símbolos dos Quatro Cavaleiros) e mandar pelo Drive. **Pendente:** receber a gravação → roteiro (conferir fatos),
  voz Suno, longo + 2–3 Shorts, capa e título "Ninguém entendeu o mistério do fim do mundo do GTA 6".

## 13/12/2026 — Jogatina Fácil: 1º vídeo LONGO + Short (invasão da gangue Capítulo Final)
- O usuário mandou uma gameplay de 8:15 (missão em Ambrosia, não era o Mistério do Juízo Final). Pediu: longo + Short
  com os aprendizados novos e narração natural do Will (ElevenLabs) que não atrapalhe o jogo.
- Narração: 8 frases curtas só onde ninguém fala no jogo (legendas do jogo lidas quadro a quadro). **430 créditos do
  ElevenLabs gastos; sobram ~63 até 19/12.** Projeto: `projetos/gta-gangue-capitulo-final/` (longo.py, NARRACAO.md, PUBLICACAO.md).
- Longo 16:9 1080p, 6:37, −15 LUFS: gancho com a fala da gangue "Ninguém entra e ninguém sai!" + cartão de título,
  5 partes com etiqueta, menus/mapas cortados, legenda da narração no meio, efeito sonoro nas viradas, cartão final
  "Sniper ou invasão? Comenta aí!" com o sticker. Sem música (regra ★ do canal).
- Short Painel 39,5 s, −14 LUFS ("ESSA GANGUE ERROU FEIO!"), reaproveita 5 falas. Miniatura "NINGUÉM SAI?" (mira do sniper).
- Entregas: `entregas/gta-gangue/`. **Pendente:** opinião do usuário; ele publica (Short com "vídeo relacionado" = longo).
  Mistério do Juízo Final continua esperando a gravação.
- (13/12) **Revisão a pedido do usuário:** Short com **mais mortes de sniper** (14 s de mira, ~7 abates + killcam);
  no longo, **cortada a caminhada nos trilhos** — da escada vai direto ao telhado, ele **pula do galpão e já entra
  atirando** (fala nova do Will "E agora? Pula do telhado e entra atirando.", **42 créditos; sobram ~23 até 19/12**).
  Partes agora: 01 sniper, 02 invasão, 03 mercadoria, 04 fuga. **Trilha de ação original** nos dois vídeos
  (`trilha.py`: cordas rápidas, bumbo, caixa, metais, Ré menor 128 bpm, feita no sampler do lemo-opuscar, sem direitos
  autorais), −9 dB abaixo do jogo e mais −10 dB sob a narração. Longo 5:41, −14,3 LUFS; Short 39,8 s, −14 LUFS.
  `montar.py` aceita agora a chave `"musica": [wav, dB]`.
- (13/12) Miniaturas refeitas a pedido: **Jason segurando a sniper** no alto da caixa d'água com o galpão ao fundo
  (quadro 35,8 s). Longo "NINGUÉM SAI?" + selo GTA 6; Short vertical "ESSA GANGUE ERROU FEIO!" + "SNIPER DE LONGE".
  Lição: o usuário prefere o **personagem com a arma na mão** na miniatura (não só a visão da mira).
- (13/12) Miniatura do Short reclamada ("qualidade não ficou boa": recorte 380 px ampliado 2,8x). Refeita com
  **ampliação 4x por IA (Real-ESRGAN ONNX, grátis, `ferramentas/ampliar/`)** e recorte mais aberto (Jason + galpão),
  título em cima sobre fundo desfocado. A do longo também passou pela ampliação.
- (13/12) Voz e monetização: ElevenLabs grátis **não** permite uso comercial; CapCut diz que a voz dele pode
  ser monetizada (só vozes sem Pro, sem vozes de famosos). ★ Correção: os documentários do FIRE & GRACE (Elias,
  Apóstolos) usam a voz **Antonio da Microsoft via edge-tts**, que também **não tem licença comercial** (é o
  leitor do navegador Edge). A versão oficial da mesma voz é o Azure Speech (camada grátis mensal). Teste
  combinado: capítulo 3 (André) com voz do CapCut. Roteiro em frases: `projetos/apostolos-capitulos/cap3-andre/ROTEIRO-CAPCUT.md`.
  **Pendente:** o usuário gera as cenas no CapCut e manda pelo Drive; imagens em aquarela pelo Gemini.

## 13/12/2026 — FIRE & GRACE: Apóstolos, capítulo 3 (André) entregue
- **1º vídeo com voz do CapCut** (licença comercial, segundo o CapCut): o usuário mandou um vídeo com as 15 cenas;
  `cap3-andre/voz_capcut.py` usa só o áudio, alinha o roteiro com a transcrição (faster-whisper), corta cada frase
  no silêncio e põe as pausas dramáticas. Cena 4 ("Capítulo três. André.") precisou de tempos medidos à mão.
  Conferido: a transcrição de cada cena bate com o roteiro, e a voz se entende sob a trilha.
- 8 imagens do Gemini (geradas pelo usuário; vieram fora de ordem → reordenadas em `$W/img3`).
- **Trilha nova, mais envolvente (pedido):** pulso de cordas curtas + tambores graves nas cenas de tensão, subida
  com rufo antes de Patras, batida no clímax e final calmo só com piano/cordas suaves (cap.PULSO/TAMBOR/CALMA).
- Pintura em código nova: **lança** (gancho do cap. 4, Tomé). Miniaturas com a imagem ampliada 4x por IA.
- Entregas: `entregas/apostolos/APÓSTOLOS cap3 ANDRÉ - 16x9 / 9x16 (+ leve)`, miniaturas, `PUBLICACAO cap3 André.md`.
  2:16, −14 LUFS.
- ⚠️ Disco encheu no meio do render (quadros não gravados em silêncio). Apagados quadros de vídeos já entregues
  (apostolos, apostolos2, gta-juizo/longo_bruto) e refeitos só os quadros faltantes. **Lição:** conferir `df -h`
  antes de render longo e checar se todos os quadros abrem antes de montar o vídeo.
- **Correção "picotado" (pedido do usuário):** a 1ª versão cortava frases no meio da palavra (tempos do whisper
  imprecisos) e colava uma frase na outra. `voz_capcut.py` v2: corta **só em silêncio real medido** (envelope abaixo
  de −45 dB por mais de 0,1 s), lista `PED` com os trechos exatos, **pausa de 0,4–0,7 s entre frases** e +0,4 s no
  fim das cenas com imagem. Vídeo foi de 2:16 para 2:25 (capítulos do PUBLICACAO atualizados).
- ⚠️ O 1º render da v2 falhou sem aviso (render.py lia o roteiro com o marcador antigo) e o script entregou os
  vídeos velhos. **Lição:** depois de render, conferir a **duração** do vídeo entregue contra a linha do tempo.
- **2º ajuste (pedido):** cartão "Capítulo 3 · André · o primeiro chamado" ficava ~3 s → +2 s (dá para ler);
  final ainda picotava porque eu cortava em 119,16 s ("duvidou" / "e que"), onde não há silêncio → trecho inteiro.
  **Lição:** nunca dividir a voz onde o volume não cai; se o CapCut emendou, deixar emendado. Cartão com texto
  para ler: no mínimo ~4 s de tela parada. Vídeo: 2:26.
- Usuário aprovou ("Ficou muito bom"). Miniaturas e textos de publicação reenviados em blocos de copiar e colar.
- **Cap. 4 (Tomé) começado:** `projetos/apostolos-capitulos/cap4-tome/ROTEIRO-CAPCUT.md` (15 cenas, gancho do
  cap. 5 = Bartolomeu) e `PROMPTS-GEMINI.md` (8 imagens; Tomé de túnica ocre).
- **14/12 — Automação do Gemini testada:** o usuário salvou a chave da API (nível gratuito) nos Segredos de rede,
  pelo navegador do celular (passo a passo funcionou). A chave funciona, mas **todos os modelos de imagem têm cota
  grátis 0** (erro 429). Nada gasto. Imagens seguem no app do Gemini. Ver `ferramentas/gemini/LEIA.md`.
- **14/12 — Tomé:** 8 imagens do Gemini recebidas (Tome1–8, já em ordem, ótimas) → `/home/user/tome/img4/`.
  Prompt da trilha no Suno em `cap4-tome/PROMPT-SUNO.md`. CapCut aceita só 500 caracteres → voz em 4 partes.
- Trilha do Tomé: **a minha** (decisão do usuário: "envolvente, que chame a atenção"), no modelo da do André.
- **14/12 — Cap. 4 (Tomé) entregue:** voz do CapCut (um arquivo, 1:58) cortada em 16 cenas só nos silêncios
  (conferido com transcrição cena a cena); o "Ele" do começo ficou mais lento e +3 dB (pedido: "não ficou claro").
  Cena nova separada para a igreja (imagem 8). Trilha original em ré menor com **parte indiana** (flauta, dan tranh,
  tambores de mão, sinos) nas cenas da Índia e clímax em "Meu Senhor e meu Deus!". Gancho do cap. 5 (Bartolomeu) com
  a **faca** pintada em código, fincada no monte. 2:15, −14 LUFS, sem quadros pretos. Miniaturas com a imagem 7 ampliada.
  Entregas: `entregas/apostolos/APÓSTOLOS cap4 TOMÉ - 16x9 / 9x16 (+ leve)`, miniaturas, `PUBLICACAO cap4 Tomé.md`.
- **Ajuste pedido:** tirar a parte indiana da trilha (mesma trilha o vídeo todo) e caprichar na emoção → violino
  cantando na Índia, no martírio e na igreja; silêncio de ~0,8 s na trilha antes de "Meu Senhor e meu Deus!" e a
  orquestra volta com tudo na palavra. Só o áudio foi refeito (quadros reaproveitados).
- ⚠️ O computador da nuvem reiniciou no fim do render: os quadros ficaram salvos em disco; bastou rodar o final.sh.
- **Pendente:** o usuário publica os caps. 3 e 4; próximo: cap. 5 (Bartolomeu) — roteiro e prompts quando pedir.

### 14/12 — Tomé: cena 13 com a lança e capas v2
- O Natan gerou no Gemini a imagem nova da cena 13: Tomé ajoelhado orando e o soldado indiano com a lança levantada (`tomeprestesamorrer .jpg`). Ela foi ampliada com Real-ESRGAN x4 e trocada no `img4/7.jpg`; o original ficou guardado como `7_orig`.
- Só a cena 13 foi renderizada de novo, no 16:9 e no 9:16. A trilha, os textos e a duração não mudaram: 2:15 (134,73 s). Nenhum quadro preto.
- As capas (longa e Short) foram refeitas com essa imagem, que é mais dramática (`miniatura.py` v2: texto à direita no vídeo longo e recorte em 0,47 no Short).
- Tudo foi entregue com notificação no celular. O Natan publica os capítulos 3 e 4 por conta própria.
- Próximo passo: capítulo 5 (Bartolomeu), quando ele pedir.
- **16/12:** o Natan pediu uma chamada final na narração ("inscreva-se, like, comente qual a próxima história"). Ela entrou como bloco 5 no roteiro do capítulo 5 e virou **regra para todos os próximos capítulos** (está em `manifestos/fire-grace.md`). Aguardando a voz e as 8 imagens do Bartolomeu.

### 17/12 — Capítulo 5 (Bartolomeu) entregue
- **Material recebido:** 8 imagens do Gemini (Bartolomeu1–8, já na ordem, todas ótimas, Bartolomeu de túnica azul) e a narração do CapCut (`narraçãobartolomeu.mp4`, 120 s, 5 blocos).
- **Voz:** cortada em 17 cenas só nos silêncios. Em dois pontos o CapCut emendou frases ("Nazaré. E Natanael" e "Armênia, ali"); usei os vales reais de −50 a −65 dB que existem ali (36,64/36,86 e 77,08/77,32). Transcrevi cada cena e todas bateram com o roteiro.
- **Novidades no código:**
  - cena 17 nova (tipo `inscreva`, regra do canal): "Gostou da história?", botão vermelho INSCREVA-SE que pula e vira INSCRITO, like que pula e balão "Qual a próxima história?";
  - um "toque" leve no botão e no like; esse cartão fica sem legenda;
  - forma `espada` para o gancho do cap. 6 (Mateus).
- **Trilha:** a mesma orquestra do Tomé. Clímax em "Rabi, tu és o Filho de Deus!" (silêncio antes); outro silêncio antes de "deu a vida".
- **Resultado:** 2:16 (136,17 s), −13,8 LUFS, nenhum quadro preto, folhas de contato do 16:9 e do 9:16 conferidas.
- **Entregue:** vídeo longo, Short, as 2 capas (imagem 7 ampliada; texto no céu) e `PUBLICACAO cap5 Bartolomeu.md`.
- **Espaço em disco:** apaguei os quadros do cap. 4 em `/home/user/apostolos4` (eram meus, temporários).
- **Pendente:** o Natan publica os caps. 3, 4 e 5. Próximo: cap. 6 (Mateus), com roteiro e prompts quando ele pedir.
- **17/12 — a pergunta não soava como pergunta:** o Natan avisou que "De Nazaré pode sair alguma coisa boa?" saiu como afirmação no CapCut. Medi o tom: ele caía para 60–90 Hz no "boa". Com o Praat (`praat-parselmouth`, PSOLA), em `cap5-bartolomeu/pergunta.py`, subi o tom: "coisa" vai a ~120 Hz e "BOa" a ~190 Hz. A voz e a duração ficaram iguais, então só refiz a voz, a mixagem e o `final.sh`. Resultado: 136,17 s, −13,8 LUFS, entregue.
- **17/12 — a mudança na pergunta foi desfeita:** o Natan achou artificial a subida de tom ("não ficou natural"), tanto a forte quanto a suave, e preferiu o **primeiro vídeo**. As entregas foram refeitas com a voz original do CapCut. Lição: subir o tom depois de gravado (PSOLA) não convence numa voz de IA. Quando a pergunta sair errada, gerar a frase de novo no CapCut.

### 17/12 — Capítulo 6 (Mateus) entregue
- **Material:** 8 imagens do Gemini (Mateus de verde, ótimas, na ordem) e a narração do CapCut (`narraçãodemateus.mp4`, 139,7 s, 6 blocos).
- **Voz:** dividida em 17 cenas, sempre nos silêncios reais (não houve frase emendada). Conferi cada cena com transcrição e todas bateram.
- **Pergunta dos fariseus:** a voz não sobe no fim, mas a frase é contada pelo narrador ("perguntaram… por que…"), então ficou natural e eu não mexi (lição do cap. 5).
- **Novidade:** forma `latina` (cruz em pé) para o gancho do cap. 7 (Filipe); a espada abre o capítulo.
- **Resultado:** 2:36 (156,03 s), −14,0 LUFS, nenhum quadro preto, folhas de contato do 16:9 e do 9:16 conferidas. Entregues o vídeo longo, o Short, as 2 capas (imagem 7 ampliada) e `PUBLICACAO cap6 Mateus.md`.
- **Pendente:** o Natan publica os caps. 3 a 6. Próximo: cap. 7 (Filipe), com roteiro e prompts quando ele pedir.

## 18/12/2026 — Capítulo 7 (Filipe): roteiro e prompts
- Feitos `projetos/apostolos-capitulos/cap7-filipe/ROTEIRO-CAPCUT.md` (6 blocos ≤500 caracteres, bloco 6 = chamada fixa; perguntas com "…") e `PROMPTS-GEMINI.md` (8 imagens; Filipe de vermelho-vinho; anexar Jesus do Mateus e Natanael do Bartolomeu).
- Gancho do cap. 8: Tiago, o Menor (lançado do templo, "segundo uma antiga tradição"). Forma nova para a pintura da cena 16: clava (a fazer no render).
- Pendente: Natan gerar a voz no CapCut e as 8 imagens no Gemini e mandar pelo Drive.
