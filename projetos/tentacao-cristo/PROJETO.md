# Mini documentário "A Tentação de Jesus" (Mateus 4:1–11) — FIRE & GRACE (11/12/2026)
**Aprovado pelo usuário ("Ficou muito bom") — versão `v2-thalita/`.** Receita: `GUIA-PRODUCAO.md` seção 19.

| Versão | Pasta | Texto | Voz | Duração |
|---|---|---|---|---|
| 1 | `./` | texto curto do usuário (9 cenas + "Ouça o louvor") | Antonio | 1:38 |
| 1b | `v-thalita/` | o mesmo | Thalita | 1:38 |
| **2 (aprovada)** | `v2-thalita/` | texto novo (7 cenas + encerramento) | **Thalita** | **2:07** |

Fonte: vídeo do usuário (Drive, 9:16, 60 fps, 90,5 s) em `/home/user/tentacao/tentacao.mp4`; trilha "Light in the Desert" (3:33).
Trabalho pesado em `/home/user/tentacao/v2` (quadros, áudio). Entrega: `entregas/tentacao-cristo/A TENTAÇÃO DE JESUS v2 - Thalita.mp4`.

Passos (v2): `VOZ=pt-BR-ThalitaMultilingualNeural python voz.py -4%` → `limpar_voz.py` → `linha.py` → `W=... python retime.py`
→ trilha (ffmpeg: início + final da música) → `mix.py` → `render_all.sh` (4 processos) → ffmpeg com loudnorm −14 LUFS.

Cenas v2 (trecho do vídeo original → mini título · referência):
1. 0–10 s → 40 DIAS NO DESERTO · Mateus 4:1-2
2. 10–20 → A CHEGADA DO TENTADOR · Mateus 4:3
3. 20–30 → A PRIMEIRA TENTAÇÃO · Mateus 4:3-4
4. 50–60 (reinos) → A TENTAÇÃO DO PODER · Mateus 4:8-9
5. 39,25–50 (templo + close) → A RESISTÊNCIA DE JESUS · Hebreus 4:15
6. 60–70 (gesto da mão) → A RESPOSTA FINAL · Mateus 4:10
7. 70–80,5 (anjos) → A VITÓRIA · Mateus 4:11
8. 80,5–85,5 (caminhada) → UMA GRANDE LIÇÃO · Tiago 1:12 (escolhida por mim)
9. 85,5–90,4 (caminhada) → A VERDADEIRA VITÓRIA · 1 João 5:4 (escolhida por mim) + cartão MATEUS 4:1-11
10. convite (último quadro) + sticker novo

Ajustes pedidos: título animado na abertura; sticker novo 3×; trilha 30% → 39% → 55% da voz.
Pendente: publicação (título, descrição, tags no modelo de SEO; playlist "Mini Documentários").
