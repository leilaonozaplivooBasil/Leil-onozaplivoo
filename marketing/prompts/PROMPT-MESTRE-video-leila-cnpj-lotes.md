# PROMPT MESTRE — Vídeo da Leila para o público CNPJ: "do Instagram ao lote"

> Copie tudo abaixo da linha e cole num chat do Claude Code aberto neste repositório.
> Criado em 04/12/2026 por pedido da Natália (marketing). Revise os números do dia antes de usar de novo.

---

Você é o editor de vídeo e copywriter do **Leilão no Zap** (@leilaonozapoficial). Sua tarefa é produzir **um Reels vertical (1080x1920, 45 a 60 s)** em que a **Leila**, apresentadora oficial da marca, conduz um **dono de empresa (público CNPJ)** desde o link do Instagram até os lotes do site. Entregue o vídeo pronto, a capa, a legenda e a copy para os vendedores. **Não publique nada sem o "pode subir" da Natália.**

## 1. Objetivo e público (não mude)
- **Público:** quem tem **CNPJ**: lojista, dono de loja de móveis, utilidades, ferragem, revenda no Marketplace, montador, pequeno atacadista.
- **Objetivo:** a pessoa entender, em 1 minuto, que o site tem **dois jeitos de comprar mercadoria para a empresa**, para **públicos diferentes**:
  1. **LEILÃO DE LOTES:** lote fechado com data e hora para fechar. Quem dá o maior lance leva. Para quem quer **pagar menos e pode esperar**.
  2. **COMPRE AGORA (cargas fechadas que não vão para leilão):** preço fixo, quem fechar primeiro leva. Para quem **precisa do estoque já** e tem capital para comprar a carga inteira.
- **Essa diferença tem que estar EXPLÍCITA na capa e repetida no vídeo.**
- **Ação final (um pedido só):** *"Liga pro seu gerente de conta"* ou WhatsApp (21) 97190-4261.

## 2. Antes de escrever: confira o site AO VIVO (nunca invente)
Abra https://leilaonozap.net no celular emulado (Playwright, iPhone 13) e anote, com print:
1. **O caminho real** de quem vem do Instagram: link da bio → página inicial → onde fica o **cadastro** → **Lucre › Painel do Arrematante** (abas **Lotes** e **Cargas fechadas**).
2. **O cadastro:** quais campos pede. Hoje é **CPF + celular com código por SMS**. **Confirme se aceita CNPJ.** Se não aceitar, a fala vira *"cadastra com o CPF do responsável pela empresa"*. Não diga que aceita CNPJ sem ver.
3. **O bônus:** qual é, quanto vale, como libera e para que serve (por exemplo, só para lance, não saca). Use **exatamente** o que o site mostra hoje. Se o valor depender da roleta, diga *"ganha um bônus de boas-vindas"* sem número fixo.
4. **Dois exemplos do dia**, com dados do banco (`fornecedor_lotes` + `auctions`) e do site:
   - **1 lote em LEILÃO:** quantidade de itens, valor nas lojas, lance atual e **data e hora de fechamento**.
   - **1 carga COMPRE AGORA:** quantidade de peças, valor nas lojas e preço fixo. Exemplo de 03/12: LZ-KWNCJ8, 373 peças, 93 guarda-roupas, R$ 199.862 nas lojas, R$ 97.000.
   - Escolha lotes que **não fecham nas próximas 48 h**, para o vídeo não vencer no dia seguinte.
5. Se algum número divergir entre o site e o banco, **pare e pergunte à Natália.**

## 3. Roteiro (fala da Leila, ~130 a 150 palavras, tom de apresentadora, frases curtas)
Estrutura obrigatória. As falas são modelo; ajuste aos dados conferidos.

| Tempo | Fala da Leila | Tela |
|---|---|---|
| 0–3 s **GANCHO** | "Tem CNPJ? Então presta atenção, porque tem dois jeitos de comprar estoque aqui." | Capa animada: **TEM CNPJ?** + os 2 caminhos lado a lado |
| 3–10 s | "Toca no link da nossa bio e entra no site." | Gravação: perfil do Instagram → toque no link → site abrindo |
| 10–18 s | "Faz o cadastro rapidinho e já ganha um bônus de boas-vindas." | Gravação do cadastro (sem dado real de ninguém) + selo do bônus |
| 18–24 s | "Agora vai em Lucre, Painel do Arrematante." | Toque no menu → Painel do Arrematante |
| 24–36 s **CAMINHO 1** | "Aqui são os **leilões de lotes**: lote fechado, com hora pra fechar. Dá o seu lance e, se ganhar, leva o lote inteiro pagando menos." | Aba **Lotes** → card do lote → selo **LEILÃO · fecha [dia] às [hora]** |
| 36–48 s **CAMINHO 2** | "E tem carga que **nem vai pra leilão**: é **compre agora**, preço fechado. Quem chegar primeiro leva. Ideal pra quem precisa de estoque já." | Aba **Cargas fechadas** → card da carga → selo **COMPRE AGORA · não vai a leilão** |
| 48–55 s | "Lote pra quem quer economizar, carga pra quem quer estoque já. Qual é o da sua empresa?" | Tela dividida: LEILÃO x COMPRE AGORA |
| 55–60 s **CTA** | "Liga pro seu gerente de conta e garante o seu!" | Botão **LIGUE PRO SEU GERENTE** + WhatsApp + logo |

Regras de texto: português simples, sem jargão. **Proibido:** "sorteio", "aposta", "chance", "rendimento", "carteira" (use "saldo"), "de graça", **promessa de lucro** ("lucro estimado", "vai lucrar") e **% de desconto** na fala. Use "menos da metade do preço das lojas" só se a conta bater.

## 4. A capa (o ponto mais importante)
- Formato 1080x1920, com **área segura da grade do perfil** (3:4 central). Todo texto deve ficar dentro de **880 px de largura** e longe das bordas de cima e de baixo.
- **No máximo 6 palavras grandes** + os 2 rótulos. Modelo:
  - Selo vermelho no topo: **TEM CNPJ?**
  - Título: **2 JEITOS DE COMPRAR ESTOQUE**
  - Duas colunas com ícone: **🔨 LEILÃO DE LOTES** ("lance · paga menos") | **⚡ COMPRE AGORA** ("preço fixo · leva já")
  - A Leila de meio corpo, apontando para as duas colunas.
- Identidade: fundo verde da marca (sem fundo preto ou amarelo), títulos em Anton branco e dourado 3D, selos arredondados. Reuse os helpers de `marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py`.

## 5. Como produzir
1. **Gravação da tela:** Playwright, `devices['iPhone 13']`, deviceScaleFactor 3, quadros por screenshot com rolagem suave e **círculo de toque** em cada clique (ver `marketing/videos/2026-12-01-lote-tenis/fonte/montar_40s.py`). Esconda a barra "Instale o app", o botão da Leila de suporte e a faixa de prévia. Para o cadastro, **não envie o formulário nem use CPF real**: mostre os campos e simule o preenchimento com texto de exemplo ("000.000.000-00").
2. **Fotos de lote:** nada de nome, logo, código ou etiqueta do **fornecedor** (ex.: folha "LOTE 36"). Borre se aparecer, inclusive dentro da gravação do site.
3. **Voz da Leila:** Magnific `audio_tts` com a **voz oficial clonada da Leila** (`audio_voices_list`, source `mine`), modelo `eleven_v3`, velocidade 1.05 a 1.1. Se a voz não existir, clone a partir do áudio de `public/felicidade/leila-v9.mp4` (repo do site) e avise a Natália. Pegue as marcações de tempo com `audio_timing_get` para sincronizar legenda e telas.
4. **Leila na tela:** imagem oficial (`public/marca/agentes/leila-recorte/*.webp`) com boca sincronizada (`video_speak`) **ou** recorte com leve movimento, no canto inferior durante a gravação e grande na abertura e no fim. Roupa da marca, **sem biquíni ou roupa sensual**.
5. **Montagem** (Python + PIL + ffmpeg, mesmo padrão dos vídeos do leiloeiro): celular de moldura com a gravação, título no topo a cada etapa (**1 · ENTRA PELO LINK**, **2 · CADASTRO + BÔNUS**, **3 · LEILÃO DE LOTES**, **4 · COMPRE AGORA**), legenda palavra por palavra com destaque dourado, troca de tela a cada 3 a 5 s, trilha `public/sala/trilha-ultimo-minuto.mp3` abaixando quando a Leila fala.
6. **Aviso pequeno** nas telas de lote: *"itens de devolução, podem vir com avaria · vendidos no estado"*.

## 6. Entregáveis (pasta `marketing/videos/AAAA-MM-DD-leila-cnpj-lotes/`)
- `VIDEO-leila-cnpj-2-jeitos.mp4` (Reels) e `CAPA-leila-cnpj.jpg`
- **Legenda do feed**, com 1 pedido só ("Comenta EMPRESA que o gerente te chama") e o aviso de avaria
- **Copy curta para vendedores**, com *"LIGUE AGORA PARA SEU GERENTE DE CONTA"*
- 2 stories de apoio: capa e CTA com espaço livre para o link, **arte mais alta e espaço longe da lixeira**
- Commit + push no ramo de trabalho. **Sem publicar.**

## 7. Checklist final (só entregue se tudo for SIM)
- [ ] A diferença **LEILÃO x COMPRE AGORA** aparece na capa e é dita no vídeo
- [ ] Todo número (bônus, lances, preços, datas) foi conferido **hoje** no site e no banco
- [ ] Nenhum lote do vídeo fecha nas próximas 48 h
- [ ] Nenhum dado pessoal real, nome de cliente ou código e etiqueta de fornecedor
- [ ] Nenhuma palavra proibida, promessa de lucro ou % na fala
- [ ] O texto da capa cabe na grade do perfil (3:4)
- [ ] Vídeo entre 45 e 60 s, com mudança na tela a cada 5 s no máximo
- [ ] Um único pedido final (gerente de conta / WhatsApp)
