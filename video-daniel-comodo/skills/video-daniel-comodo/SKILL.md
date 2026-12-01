---
name: video-daniel-comodo
description: Gera vídeos com o clone de IA do Daniel (Cômodo) em duas orientações (horizontal 16:9 para YouTube, vertical 9:16 para Reels/Shorts) e quatro estilos de edição — A padrão Cômodo, B cartões de vidro, C tela dividida (animações em cima, Daniel embaixo, legenda em pílula laranja) e D motion art (só voz + animação, sem vídeo do clone e sem HeyGen). A tela dividida pode entrar só em alguns momentos de um vídeo A ou B. Também faz o post orgânico estilo B com ícones, a capa 3D, o final em ciclo, troca de áudio sem refazer o vídeo e os ajustes pedidos no ClickUp. Narração com a voz dele na ElevenLabs (sempre a voz DAN), vídeo na HeyGen com Avatar 6 Turbo, edição de anúncio (ADS, só no formato REELS), censura de palavrão (pi + tarja na boca), refazer uma edição pronta com voz nova, troca de frases soltas sem regravar tudo e entrega do MP4. Usar sempre que alguém da Cômodo pedir "um vídeo do Daniel", "gerar com o clone", "narrar com a voz do Daniel", "versão vertical", "tela dividida", "método C", "formato A/B/C", vídeos de YouTube de 5 min dos ebooks, Shorts/Reels do clone ou vídeos curtos (avisos, testes do avatar), anúncios/ADS com o clone ("editar o anúncio", "REELS"), "rodar o fluxo do clone no ClickUp", "testar outra voz", "refazer com a voz nova", "censurar/bipar o palavrão", primeira vez, "instalar", "começar", "vídeo de teste", "o clone já está funcionando?", mesmo sem dizer "skill".
---

# Vídeos do clone do Daniel (ElevenLabs + HeyGen)

Quem usa: qualquer pessoa da Cômodo, sem saber programar. Você (Claude) faz tudo; a pessoa aprova o texto, o áudio e o gasto.

Ordem fixa: **texto → narração → aprovação do áudio → vídeo → conferência → entrega**. Nunca gerar o vídeo antes de a pessoa aprovar o áudio: áudio é barato de refazer, vídeo não. **Única exceção:** o vídeo de teste do `/comecar` (curto, ≈ 3 créditos), que segue direto.

### O fluxo inteiro, ligado (voz → HeyGen → edição)
| Passo | Comando / ferramenta | Gasta? |
|---|---|---|
| 1. Texto | roteiro.txt (passo 1) | — |
| 2. Voz | `node scripts/narrar.js roteiro.txt --saida PASTA/audio --voz DAN` (passo 2; a voz é sempre a DAN) | ElevenLabs ≈ 1 crédito/caractere → **pedir OK** |
| 3. Aprovação do áudio | mandar o MP3 para ouvir | — |
| 4. Vídeo | HeyGen look horizontal ou vertical (passo 4) + `scripts/baixar_video.py`. **Estilo D: PULAR este passo (não renderiza, não gasta HeyGen)** | HeyGen ≈ 20 créditos/min → **pedir OK** |
| 5a. Edição | estilo A, B, C ou D (seção "Os quatro estilos"); tela dividida pode entrar só em trechos de A/B (passo 5) | 0 |
| 5b. Edição de anúncio | `anuncio/anuncio.py` (passo 6): REELS (único formato de anúncio) | 0 |
| 5c. Censura | `anuncio.py censura` (passo 8) | 0 |
| 5d. **Capa** (todo post/Reels orgânico; anúncio não leva) | `capa/capa_auto.py` (seção 13): texto da capa da tarefa, fundo diferente do anterior, 2 objetos 3D | 0 |
| 6. Validar | agente `validador-videos` (plugin validador-videos-comodo) | 0 |
| 7. Entregar | MP4 + custo (Fechamento) | — |

Refazer um vídeo pronto com **outra voz** = passos 2 → 3 → 4 com o mesmo roteiro e depois `anuncio.py reaproveitar` (passo 7): a edição antiga é reaplicada no tempo da fala nova, sem refazer animação à mão.

## Primeira vez: instalar e rodar o vídeo de teste (comando /comecar)
Quando a pessoa acabou de instalar o plugin, pede para "começar", "instalar" ou "testar", ou roda `/comecar`, **não espere ela escrever prompt**: conduza tudo, uma pergunta de cada vez, com opções para escolher (`AskUserQuestion`). Termine sempre com um vídeo de teste pronto (sem pedir aprovação do áudio). Fale curto e sem jargão.

1. **Preparar o computador** (seção 0): rode o setup. Leia só o resultado: `FALTA INSTALAR` → diga em uma linha o que instalar e espere; `FALTA A CHAVE` → abra o `.env` para ela colar (nunca peça, leia ou mostre chave) e espere o "salvei". `TUDO PRONTO` → siga.
2. **HeyGen**: `get_current_user`. Conta da Cômodo e saldo em créditos: diga "HeyGen conectada, N créditos". Se a ferramenta não existir ou pedir login, o conector **HeyGen (Avatar API)** ainda não está ligado nesta conta: o plugin já traz o servidor `heygen` (`https://mcp.heygen.com/mcp/v1/`, login por OAuth, sem chave). Peça para a pessoa digitar `/mcp`, escolher `heygen` e entrar com o login da conta da Cômodo, e depois reiniciar a conversa. Se ainda não aparecer, rode `claude mcp add --transport http --scope user heygen https://mcp.heygen.com/mcp/v1/` e repita o login. No app (claude.ai): Personalização → Conectores → Adicionar conector personalizado, nome `HeyGen`, endereço acima (em workspace de equipe, quem administra precisa adicionar). **Não confunda com o "HyperFrames by HeyGen": é outro produto e não serve para o clone.** Outra conta ou desconectada: espere.
3. **Sem escolha: o teste já vem pronto.** Não pergunte modelo nem voz. O padrão está em `teste/padrao.json` ao lado deste SKILL.md: **vertical** (Podcast Vertical, 9:16), **voz DAN** e **sem aprovação do áudio**. Diga em uma linha o que vai fazer e quanto custa: "Vou gerar o vídeo de teste no clone vertical, com a voz DAN (≈ 130 caracteres e ≈ 3 créditos)", e siga, sem pedir confirmação. As outras opções (horizontal, voz A, tela dividida, anúncios) aparecem só no final, em `/novo-video`.
4. **Narração do teste**: o roteiro é fixo, `teste/roteiro_teste.txt` ao lado deste SKILL.md: "Olá, o seu clone já está funcionando e este é o seu primeiro vídeo. Se você está me vendo e me ouvindo, a instalação deu certo." Gere com `narrar.js teste/roteiro_teste.txt --saida PASTA/audio --voz DAN` (a voz de `teste/padrao.json`). Não mande para aprovar: o áudio é só uma frase.
5. **Vídeo**: vá direto à HeyGen (passo 4), sem esperar aprovação: look B vertical, Avatar 6 Turbo, ≈ 3 créditos.
6. **Conferir e entregar**: confira quadros e boca, rode o validador se existir, diga onde está o MP4, quantos créditos gastou (antes e depois) e o que a pessoa deve olhar: voz do Daniel, boca acompanhando, frase inteira.
7. **Próximo passo** (pergunta com opções): ver o horizontal, novo vídeo com roteiro próprio (`/novo-video`), anúncio, fluxo do ClickUp (`/clone-clickup`, começa em modo teste) ou terminar.

Pasta do teste: `Comodo-Videos-Daniel/teste-inicial`. Se algo falhar, explique em uma frase e diga a próxima ação; não despeje erro técnico.

## Novo vídeo guiado (comando /novo-video)
Para quem não quer montar prompt. Pergunte, com opções: **orientação** (Vertical ou Horizontal; anúncio REELS é vertical), **estilo de edição** (A padrão Cômodo, B cartões de vidro, C tela dividida, D motion art) e **roteiro** (a voz é sempre a DAN, não pergunte; a pessoa cola o texto, ou diz o tema e você escreve e ela aprova; YouTube segue `references/ESTRUTURA_ROTEIRO_YOUTUBE.md`). Se o estilo for A ou B, pergunte também se quer **tela dividida em alguns momentos** (e em quais falas). Depois siga a ordem fixa do topo, pedindo OK dos custos e esperando o "aprovada" do áudio. **Estilo D: depois do áudio aprovado vai direto para a motion art, sem HeyGen.**

## Orientação e os quatro estilos

Dois eixos separados (não confundir com os antigos "formatos A/B/C", que eram só orientação):

**Orientação** (só importa quando há vídeo do clone):
| Orientação | Para quê | Tamanho | Look da HeyGen | Custo do vídeo |
|---|---|---|---|---|
| **Horizontal** | vídeo de YouTube de 5 min | 16:9, 1920×1080 | Podcast Horizontal | ≈ 7 créditos a cada 20 s |
| **Vertical** | Shorts, Reels, posts | 9:16, 1080×1920 | Podcast Vertical | ≈ 7 créditos a cada 20 s |

**Estilo de edição:**
| Estilo | Nome | O que é | Precisa do vídeo do clone (HeyGen)? |
|---|---|---|---|
| **A** | Padrão Cômodo | corte, zooms, legenda Poppins, palavras-chave grandes (no anúncio: legenda em pílula vermelha) | sim |
| **B** | Cartões de vidro | copy animada + cartões de vidro com ícones sobre o Daniel (`anuncio/modelo`, seção 6) | sim (vertical) |
| **C** | Tela dividida | animação em cima, Daniel embaixo, pílula laranja na emenda (seção 5) | sim (vertical) |
| **D** | Motion art | só a voz DAN + animação, **sem o Daniel na tela** | **NÃO: pula a HeyGen** |

- Sem dizer nada: orientação horizontal e estilo A. "Celular", "Reels", "Shorts" = vertical. "Cartões", "vidro" = B. "Tela dividida", "método C", "com animação em cima" = C. "Motion art", "só animação", "sem rosto", "só a voz" = D.
- **Estilo D:** a ordem fica texto → narração → aprovação do áudio → motion art. **Não crie vídeo na HeyGen** (nem look, nem upload do áudio, nem crédito). Diga em uma linha: "Estilo D: não precisa do clone, só da voz". A animação é montada a partir do MP3 aprovado (tempos das palavras com `scripts/transcrever.py`), 1080×1920 para vertical, Poppins, margens da zona segura; legenda e regras de animação encenando a fala (seção 5, passo 2 e 3). Sem rosto, então sem recorte, sem zoom, sem `anuncio.py`.
- **Tela dividida não precisa ser o vídeo inteiro.** No estilo C ela ocupa o vídeo todo; nos estilos A e B ela pode entrar **só em alguns momentos** (para explicar um trecho) e voltar ao vídeo normal depois. Ver "Tela dividida em alguns momentos" na seção 5.
- Tela dividida e B são sempre verticais, partem de um vídeo vertical pronto (o mesmo áudio). Se não existir, gere o vertical primeiro.
- Um corte do horizontal para Shorts NÃO se faz recortando o 16:9: gere o vertical com o mesmo áudio (recorte perde qualidade e corta o Daniel).

Pastas: os scripts ficam em `scripts/` e `metodo-c/` ao lado deste SKILL.md (`<pasta desta skill>`). O trabalho e o `.env` ficam em `Comodo-Videos-Daniel` na pasta pessoal (Windows `%USERPROFILE%\Comodo-Videos-Daniel`; Mac `~/Comodo-Videos-Daniel`). Cada vídeo numa subpasta com nome curto (ex.: `atendimento-cena1`), com `horizontal/`, `vertical/` e `edicao/` dentro quando houver mais de um. Nunca em Downloads.
Python: no Windows `python` (ou `py`), no Mac `python3`.

## 0. Preparar o computador (só na 1ª vez)
1. Windows: `powershell -ExecutionPolicy Bypass -File "<pasta desta skill>\setup.ps1"`. Mac: `bash "<pasta desta skill>/setup.sh"`.
2. Se avisar FALTA INSTALAR, peça para a pessoa instalar o que faltou e rode de novo.
3. Se avisar FALTA A CHAVE: abra o `.env` para a pessoa (Windows `notepad "%USERPROFILE%\Comodo-Videos-Daniel\.env"`; Mac `open -e ~/Comodo-Videos-Daniel/.env`) e peça para colar as chaves **da Cômodo** (ElevenLabs, id da voz DAN, HeyGen) e salvar. **Nunca** peça chave no chat, nunca leia, imprima ou copie os valores do `.env`.
4. Conector da HeyGen (Avatar API): precisa estar conectado **na conta da Cômodo**, com login feito pela própria pessoa, como descrito no passo 2 acima. Confira com `get_current_user`; se a conta não for a da Cômodo, pare e avise. Se só existir o "HyperFrames by HeyGen", a skill não funciona: ligue o `heygen` (passo 2).
5. O setup também instala o que o formato C usa (`faster-whisper playwright pillow numpy` + `python -m playwright install chromium`, ≈ 300 MB na 1ª vez). Se tudo já estiver instalado, pule o setup.
6. Windows: rode os scripts com `$env:PYTHONIOENCODING='utf-8'` no PowerShell para os acentos aparecerem certos no console.

## 1. Texto
- Se a pessoa mandar um texto base, **seguir o texto base** (só ajustar pontuação para pausas). Não reescrever sem pedir.
- YouTube 5 min: siga `references/ESTRUTURA_ROTEIRO_YOUTUBE.md` (gancho 3×10 s, sem auto-apresentação, 3 passos, 780–830 palavras). Cada cena começa com `## CENA N | ...`.
- Não usar "Eu sou o Daniel, da Cômodo" (soa forçado).
- Pausas: reticências `...` e linhas em branco. Pausa longa (piada, suspense) se ajusta depois (passo 3).

## 2. Narração (ElevenLabs — pedir OK do custo antes)
Custo ≈ 1 crédito ElevenLabs por caractere: diga o total antes de gerar.
```
node "<pasta desta skill>/scripts/narrar.js" ROTEIRO.txt --saida PASTA/audio --style 0.5 [--voz DAN]   (DAN já é o padrão)
```
**Vozes** (cada uma é uma linha `ELEVENLABS_VOICE_<NOME>=id` no `.env`; `_MODEL_<NOME>`/`_SETTINGS_<NOME>` são opcionais, sem eles valem os de `ELEVENLABS_MODEL_A`/`ELEVENLABS_SETTINGS_A`):
| `--voz` | Voz | Quando |
|---|---|---|
| `DAN` (padrão e única voz dos vídeos) | voz do Dan | todos os vídeos e todos os prompts |
| outro nome | só se a pessoa pedir um teste de voz | testes de voz |
Voz nova: crie a linha vazia `ELEVENLABS_VOICE_<NOME>=` no `.env`, abra o arquivo para a pessoa colar o id e salvar (nunca peça o id no chat nem leia o `.env`). O script mostra só o nome da variável, nunca o id.
- Com `## CENA` → um MP3 por cena (`--so 3` refaz só a cena 3; `--pular 1,2`). Sem cabeçalhos → `narracao.mp3`.
- Ajustes aprovados:
  - YouTube, explicação com emoção: `--style 0.5`.
  - Fala firme, menos feminina: `--stability 0.35 --style 0.15`.
  - Frase que ficou forçada/exagerada: regravar só ela com `--stability 0.5 --style 0`.
- Mandar o áudio para a pessoa ouvir. Gerar uma variação por vez; apagar as descartadas quando ela escolher.
- O mesmo áudio serve para horizontal, vertical e todos os estilos (A, B, C, D): narra uma vez só.
- **Pronúncia e fonética (regras do time, 01/12/2026).** Palavra em inglês ou nome que a voz erra: escreva a grafia fonética **só no `roteiro_audio.txt`** (o roteiro que aparece na tela continua com a grafia certa). Se não souber a grafia, gere 3 ou 4 frases curtas com variações (≈ 90 caracteres cada), mande para a pessoa escolher e só então refaça o áudio inteiro. Aprovado: **"Social Selling" = "Sôushal Sélin"** e "Comenta social" = "Comenta Sôushal" (o "souciau" da IA foi reprovado). Números por extenso no áudio e com o gênero certo ("seiscentas e cinquenta oportunidades").
- **Nunca emende palavras soltas** para corrigir pronúncia ou final: o corte aparece ("ficou horrível", 3 vezes). Corrigiu a grafia → **regrave a narração inteira** e peça a aprovação de novo. Emenda (`emendar.py`) só para trocar uma frase inteira no meio, e com `--antes/--depois` ≥ 0.02 (0.0 gera um arquivo de GB).
- **Final em ciclo (Reels em loop).** A última frase tem que soar como se continuasse: gere o áudio com o começo do roteiro repetido depois da última frase, sem ponto, e corte logo após a última palavra com `python scripts/fim_ciclo.py NARRACAO.mp3 --ate surgiram --saida narracao_ciclo.mp3` (gera também o teste fim+começo). Mande esse teste junto para a aprovação.
- **MP3 mandado pela pessoa** vale como áudio aprovado: confira a duração, não regrave na ElevenLabs e, se o vídeo já existir, use a seção 12 (não refaça o vídeo todo).

## 3. Trocar uma frase sem regravar tudo
1. Tempo de cada palavra: `python scripts/transcrever.py narracao.mp3`.
2. Frase nova com contexto (mantém a entonação):
   `node scripts/narrar.js --frase "e eu acabei de ganhar." --antes "frase anterior" --depois "frase seguinte" --saida trecho.mp3 --stability 0.5 --style 0`
3. Emendar (tira o silêncio, iguala o volume, fades curtos):
   `python scripts/emendar.py narracao.mp3 trecho.mp3 INICIO FIM nova.mp3 --antes 0.25 --depois 0.25`
   INICIO/FIM no silêncio entre palavras. Para alongar uma pausa, aumente `--depois`.
4. Ouvir a emenda antes de entregar.

## 4. Vídeo na HeyGen — horizontal e vertical (pedir OK dos créditos antes)
**Pule este passo inteiro quando o estilo for D (motion art):** D não usa o clone.
Sempre **Avatar 6 Turbo** (20 créditos/min ≈ 7 créditos a cada 20 s). Avatar 6 Pro custa o dobro: só se a pessoa pedir.

| Orientação | avatarId (look) | reference_look_id | aspectRatio |
|---|---|---|---|
| Horizontal — Podcast Horizontal | `28c10c546533472ca3da7ed6446631ca` | `67cdf4fd28ed46a6819f7cebf3cdadd1` | `16:9` |
| Vertical — Podcast Vertical (Camisa Azul) | `bc28aa603072440397c832ec8b3a9c6a` | `67cdf4fd28ed46a6819f7cebf3cdadd1` | `9:16` |
| Vertical — **Dan Vertical - Camisa Preto** (look novo, 01/12/2026, CMD153) | `f255e204651c414f8a5913b6da82baff` | `67cdf4fd28ed46a6819f7cebf3cdadd1` | `9:16` |
| (antigo) cenário original "Daniel – 55" | `67cdf4fd28ed46a6819f7cebf3cdadd1` | (não precisa) | `16:9` |

O `reference_look_id` (Daniel – 55) faz o clone mexer as mãos e o rosto como o Daniel de verdade. Nunca pedir 9:16 com o look horizontal (a HeyGen corta as laterais): vertical é sempre o look vertical.

1. `create_asset_upload_batch` com `{filename, content_type: "audio/mpeg", size_bytes}` (tamanho exato do arquivo).
2. PUT do arquivo no `upload_url` com os headers devolvidos:
   `curl -s -o /dev/null -w "%{http_code}" -X PUT -H "content-type: audio/mpeg" -H "x-amz-server-side-encryption: AES256" --data-binary @ARQUIVO "UPLOAD_URL"` → 200.
3. `complete_asset_batch` com o batch_id.
4. `create_video_from_avatar`: `avatarId`, `audioAssetId`, `engine: {"type": "heygen-avatar-6-turbo", "reference_look_id": "67cdf4fd28ed46a6819f7cebf3cdadd1"}`, `aspectRatio` da tabela, `resolution: "1080p"`, `title`.
5. Em segundo plano: `python scripts/baixar_video.py VIDEO_ID PASTA/video.mp4` (só consulta e baixa). Se der timeout, `get_video` com o id. **Nunca recriar o vídeo para "ver se anda".**
6. Conferir quadros (`ffmpeg -ss 5 -i video.mp4 -frames:v 1 quadro.jpg`) e a sincronia boca/áudio antes de entregar.

**Plano B, sem o conector HeyGen (só com a chave `HEYGEN_API_KEY` do `.env`).** Use só se o conector não puder ser ligado (veja o passo 2 de "Primeira vez"); o conector continua sendo o caminho preferido. O script `scripts/heygen_api.py` faz o mesmo pela API v3 e nunca imprime a chave:
```
python scripts/heygen_api.py saldo                                  (não gasta)
python scripts/heygen_api.py upload PASTA/audio/narracao.mp3        (não gasta; imprime o asset_id)
python scripts/heygen_api.py criar --audio ASSET_ID --formato B --titulo "..."   (GASTA ≈ 20 créditos/min: só com o OK da pessoa)
python scripts/heygen_api.py baixar VIDEO_ID PASTA/video.mp4        (não gasta)
```
`--formato B` é o vertical (Podcast Vertical, 9:16) e `A` o horizontal (aqui A/B são só a orientação do look, não o estilo de edição); sempre Avatar 6 Turbo, 1080p. **Atenção:** a carteira da chave de API pode ser separada da assinatura (o `saldo` mostra o valor). Se o `criar` responder falta de crédito, **pare**, avise a pessoa e não tente de novo: o caminho certo é ligar o conector.

Vídeos longos: **uma cena por áudio** (cada `cena_XX.mp3` vira um vídeo). Se uma sair ruim, refaz só ela. Para juntar cenas use o filtro concat do ffmpeg (nunca `-c copy`: dá deriva de áudio) e normalize o áudio final em −14 LUFS para YouTube. Textos na tela de vídeos do YouTube: nada em caixa alta.

Look novo (outro cenário/roupa): a pessoa cria no Look Studio da HeyGen (referência Daniel – 55, "Retrato" para vertical, "Paisagem" para horizontal, modelo pessoal ligado, ≈ 1 crédito por geração) a partir de um prompt que você escreve; depois `list_avatar_looks` no grupo `becfcd04c73a48998272a0b4011748a7` para pegar o id.

## 5. Estilo C — tela dividida (método C)
Usado no vídeo inteiro (estilo C) ou só em trechos de um vídeo A/B (ver "Tela dividida em alguns momentos", no fim desta seção).
Layout fixo 1080×1920: **topo 0–960** = animação sobre fundo claro quadriculado; **embaixo 960–1920** = Daniel do formato B ampliado (≈ 1,25×, topo do cabelo ~66 px abaixo da emenda); **legenda** = pílula laranja `#FF3B1E`, Poppins SemiBold 64, 1–3 palavras, centrada na emenda (y = 960), cresce com as palavras.

Tudo pelo script `metodo-c/metodo_c.py` (nada gasta crédito):
```
python "<pasta desta skill>/metodo-c/metodo_c.py" preparar CAMINHO/DO/VIDEO_B.mp4 PASTA/C
python "<pasta desta skill>/metodo-c/metodo_c.py" chunks PASTA/C          (depois de corrigir o palavras.json)
python "<pasta desta skill>/metodo-c/metodo_c.py" daniel PASTA/C --cabelo Y --rosto-x X
python "<pasta desta skill>/metodo-c/metodo_c.py" teste PASTA/C 1.0,2.0,3.3,4.8,...   (10 a 15 tempos)
python "<pasta desta skill>/metodo-c/metodo_c.py" quadros PASTA/C
python "<pasta desta skill>/metodo-c/metodo_c.py" sfx PASTA/C --soft T,T --tick T,T --swish T,T
python "<pasta desta skill>/metodo-c/metodo_c.py" montar PASTA/C PASTA/C/video_C.mp4
```
O B pode estar em qualquer pasta: aponte o `preparar` direto para o MP4 dele (ele copia como `base.mp4` dentro de `C/`).
1. **preparar** transcreve (palavras.json), gera a pílula (chunks.js), copia o `overlay.html` de exemplo, os assets e salva `guia.jpg`. Corrija grafias no `palavras.json` ("para" falado como "pra", nomes) e rode `chunks`.
   **Medir para o `daniel`:** o `guia.jpg` é o quadro do meio do vídeo em metade do tamanho (540×960). Y = linha do fio de cabelo mais alto; X = ponto entre as duas orelhas. Multiplique os dois por 2. Se estiver difícil de ler, amplie a região da cabeça. Depois confira o `daniel_quadro.jpg`: cabelo 40 a 90 px abaixo do topo e rosto entre x 440 e 640 (o Daniel se mexe; uma pose diferente é normal).
   Se a cena for a mesma do `exemplo_cena.html` (atendimento, cena 1), o `overlay.html` copiado já serve: pule os passos 2 e 3.
2. **Plano de cenas antes de animar**: escreva frase → o que aparece (quem, o quê, onde). A animação **encena a fala literalmente** (pessoas, balão, loja, moeda, passos numerados), não metáfora abstrata; gráfico só quando a fala cita dado.
3. **Escrever as cenas** em `PASTA/C/overlay.html`. Use o `exemplo_cena.html` como modelo aprovado: motor de molas `P(nome, inicial, [[t, alvo, resposta, amortecimento]])`, `pop()` para posicionar, ícones prontos (`avatar`, `storeI` loja, `bubble`, `dblck` ✓✓, `coin` R$, `tile` número, `chk`, `tagP` etiqueta, logo do WhatsApp). Regras:
   - Cada elemento entra **0,05–0,25 s antes** da palavra, nunca depois. Nenhum trecho > 0,5 s parado (o `pop` já dá uma flutuação leve).
   - Conteúdo dentro de x 90–990 e y 262–930; ícones grandes (avatar ≈ 135 px de raio, blocos ≥ 140 px), com folga ≥ 30 px entre eles.
   - Um elemento sozinho fica no centro do topo (540, 480); contexto de cena anterior esmaece (30–50%).
   - Destaque sempre laranja Cômodo; neutros cinza; só Poppins; texto na tela só com palavras que o Daniel fala.
   - Nada de conversa/print de WhatsApp em vídeo orgânico (só logo e ícones).
4. **teste** com 10 a 15 tempos: um logo depois de cada entrada `P(...)` do overlay (+0,4 s) e um no meio de cada cena longa. Na `folha_teste.jpg` confira: cada elemento já está na tela quando a palavra aparece na pílula; nada sobreposto; nada fora de x 90–990 / y 262–930. Pílula com uma palavra só no começo de um trecho é normal (as palavras entram uma a uma).
   Depois **quadros**, **sfx** e **montar**. Os tempos do sfx saem das chamadas `P(nome, 0, [[t, 1, ...]])` do overlay: `--soft` = entrada de ícone grande (avatar, loja, balão); `--tick` = check, número ou moeda; `--swish` = saída ou movimento grande. De 10 a 20 sons para 25 s, nunca dois a menos de 0,15 s. O **montar** deixa o áudio em −14 LUFS e confere a sincronia: o deslocamento tem que ser 0,00 s.
5. **Validar antes de entregar**: rodar o agente `validador-videos` (se existir) ou revisar você mesmo os quadros contra: palavra cortada pela pílula, elementos sobrepostos, margem, trecho parado, elemento atrasado.

### Tela dividida em alguns momentos (estilos A e B com trechos em C)
A tela dividida **não precisa durar o vídeo todo**. Em A ou B ela entra só nos momentos em que há algo a mostrar (um passo, uma lista, uma cena) e o vídeo volta ao normal depois.
1. Monte e finalize o vídeo A ou B normalmente (ele continua sendo a base, com o áudio e a legenda dele).
2. Escolha os **trechos** pela transcrição: de onde a explicação visual começa até onde termina (ex.: `3-8.5,17-21` em segundos). Trecho de pelo menos ~2 s, sem colar dois trechos (deixe ≥ 1 s de Daniel normal entre eles).
3. `preparar`, `daniel` e o `overlay.html` como no estilo C (o overlay só precisa ter as cenas desses trechos).
4. Renderize só o que aparece: `python metodo_c.py quadros PASTA top,pill --trechos 3-8.5,17-21`.
5. Junte: `python metodo_c.py misturar PASTA VIDEO_EDITADO.mp4 SAIDA.mp4 --trechos 3-8.5,17-21 [--fade 0.25]`. Dentro de cada trecho entram, com fade de 0,25 s, a animação em cima e o Daniel embaixo com a pílula na emenda; fora dos trechos fica o vídeo A/B intacto, com o áudio original. O comando avisa se a duração do editado não bate com o `base.mp4`.
6. Confira `folha_mistura.jpg` e a entrada/saída de cada trecho; rode o validador.
**Quando houver tela dividida no estilo B:** o trecho cobre os cartões de vidro; não deixe um cartão abrindo no meio do fade.

## 6. Anúncio (ADS) — só formato REELS (0 crédito)
Parte do vídeo **vertical** da HeyGen (anúncio usa o estilo A, padrão Cômodo, em REELS). Motor em `<pasta desta skill>/anuncio/` (modelo pronto = anúncio "Visita Marcada 1"). Cada anúncio tem uma pasta de edição (ex.: `<anuncio>/edit`).
```
python "<pasta desta skill>/anuncio/anuncio.py" novo VIDEO_B.mp4 PASTA/edit
python "<pasta desta skill>/anuncio/anuncio.py" render PASTA/edit                  (REELS: o único formato de anúncio disponível)
```
- **novo** copia o modelo, transcreve (`palavras.json`) e monta o overlay de exemplo. Corrija grafias no `palavras.json` (nomes, "Cômodo").
- **O REELS é o único formato de anúncio por enquanto. Não existe STORY nem FEED: não ofereça, não gere e não mencione.** Todo anúncio começa por ele: `render` (sem formato) gera `saida_REELS.mp4`. Legenda de ADS em pílula vermelha `#E5322B` (y 1066), dois zooms ×1,166 trocando no início de frase, CTA final escurecendo + "clica no / **botão** / aqui embaixo" (as palavras que o Daniel fala), áudio −19,5 LUFS.
- **Margem de segurança do REELS** (`margem_A_reels_ads.png`): verde x 64–1015 e y 301–1161, mais um degrau até y 1265 só para x 64–922 (embaixo à direita fica livre, é a interface do Reels). Tudo que não é o vídeo (legenda, CTA) fica dentro do verde. O build confere sozinho e imprime "margem REELS ... OK, tudo dentro"; se imprimir FORA, ajuste antes de entregar. Cartões e copy do estilo B não cabem no REELS (a boca do Daniel fica em y ≈ 800): são do STORY.
- **Entrega do anúncio: só o REELS**, depois da aprovação da pessoa.
- Saída: `saida_REELS.mp4` na pasta de edição; copie para a pasta do anúncio com nome claro (ex.: `Visita Marcada 1 - REELS.mp4`).

## 7. Refazer com voz nova reaproveitando a edição (0 crédito na edição)
Mesmo roteiro, narração nova (outra voz ou outro take) → vídeo B novo na HeyGen → reaplica a edição pronta:
```
python "<pasta desta skill>/anuncio/anuncio.py" reaproveitar EDIT_ANTIGO VIDEO_B_NOVO.mp4 PASTA_NOVA/edit
python "<pasta desta skill>/anuncio/anuncio.py" render PASTA_NOVA/edit
```
- Transcreve a fala nova e casa palavra por palavra com a antiga (`tmap.json`). Copy animada, cartões, sons e intervalos sem pílula vão sozinhos para o tempo novo; legenda e zooms são recalculados da fala nova.
- Abaixo de ~90% de palavras casadas, o roteiro mudou: confira os tempos à mão.
- Sempre rodar o validador depois. Pontos que costumam aparecer: pílula de 1–2 palavras piscando (< 0,3 s) antes de uma copy animada → ajuste o início daquele `KIN`; cartão abrindo vazio.
- Nunca sobrescreva a versão anterior: pasta nova (ex.: `voz-dan/`) e arquivo com sufixo (`... - voz DAN.mp4`).

## 8. Censura de palavrão (pi + tarja preta na boca, estilo TV)
Depois do primeiro render (a boca é medida no vídeo montado, com zoom):
```
python "<pasta desta skill>/anuncio/anuncio.py" censura PASTA/edit --palavra merda 
python "<pasta desta skill>/anuncio/anuncio.py" render PASTA/edit
```
- Acha a palavra no `palavras.json`, mede o começo/fim pelo volume da voz (tabela com `PI` impressa: confira que não sobra o "m" antes nem corta a palavra anterior) e grava `censura.json`.
- O render então zera a voz no trecho, põe um pi de 1 kHz no mesmo volume da fala, uma tarja preta 210×104 seguindo os lábios quadro a quadro e troca a legenda por `m***a`.
- Ajuste fino: `--a 16.29 --b 16.84` (segundos). Pi encostando na palavra anterior → aumente `--a` uns 0,04 s; sílaba escapando → diminua.
- Confira com uma folha de quadros do trecho e ouvindo; o validador confere tarja em todos os quadros do pi.

## 9. Fluxo do ClickUp (só com comando) — anúncios e postagens
**Nunca roda sozinho.** Só começa quando a pessoa dá o comando (`/clone-clickup` ou "roda o fluxo do clone no ClickUp"). Sem teto de créditos do clone; o comando já vale como OK para gastar a narração (ElevenLabs). **O vídeo na HeyGen só é gerado depois que a pessoa aprova o áudio.**

Dois modos: **teste** (padrão; só lê o ClickUp e o Drive e mostra o que faria, não escreve em lugar nenhum, não gasta nada) e **real** (só se a pessoa disser "real" ou "pode rodar de verdade"; na 1ª vez, mostre o relatório do teste e peça o "sim" antes de escrever).

Onde está tudo (ClickUp, workspace da Cômodo; só estas duas listas, YouTube fora por enquanto):
| | Anúncios | Postagens |
|---|---|---|
| Lista ClickUp | `901325286367` | `901325291639` |
| Pasta do Drive | "1. Criativos" `15zPvUAbID_eDzi-1vwUDkOcUws8zTrZS` | "1. Instagram" `1aVwpe3-FUk4L0SdWNkIY1yAQNgUoBzdA` |
| Status de entrada | exatamente `grav. + edit. - clone` | exatamente `grav. + edit. - clone` |
| Status ao entregar | `validação - edição` | `validação - arte` |
| Pasta e arquivos | `CMD224 <título>` com só `CMD224 - REELS.mp4` | `CMD149 <título sem "Postagem ">` com `CMD149.mp4` e `CMD149_capa.png` |

Passos (os cálculos de número e nomes são do `fluxo/fluxo.py`, não de cabeça):
1. **Achar tarefas.** `clickup_filter_tasks` com `list_ids` das duas listas, `statuses: ["grav. + edit. - clone"]`, `subtasks: false`. Para cada uma, `clickup_get_task_comments`: se houver **qualquer** comentário com link (Drive, YouTube, http), a tarefa **não é tocada**. `python fluxo/fluxo.py elegivel --status gravar --comentarios COM.json` confirma. Tarefa em edição ou validação não entra mesmo sem link.
2. **Roteiro** = descrição da tarefa (`clickup_get_task` com `include: ["description"]`). Se estiver vazia, não é elegível: avise. Siga o texto, só ajuste pontuação para pausas.
3. **Número.** Junte os nomes de **todas** as tarefas da lista (`include_closed: true`, percorra todas as páginas, `has_more`) e das subpastas da pasta do Drive (`search_files` com `parentId`), grave num JSON e rode `python fluxo/fluxo.py proximo --lista anuncios|posts ENTRADA.json`. Se ClickUp e Drive não baterem, o script avisa: pergunte antes de numerar. Anúncios e posts são **sequências separadas** (os dois já usaram os mesmos números antigos). Se a tarefa já tem `[CMDxxx]`, mantenha o número.
4. **Nomes.** `python fluxo/fluxo.py nomes --lista ... --cmd N --tarefa "<nome da tarefa>"` devolve o novo nome da tarefa, da pasta e dos arquivos.
5. **Modo teste termina aqui:** mostre, por tarefa, a lista, o status, a descrição resumida, o número e os nomes que usaria, e as ignoradas com o motivo. Nada escrito.
6. **Modo real:** (a) renomeia a tarefa; (b) narra (`narrar.js --voz DAN`; a voz é sempre a DAN) e **comenta na tarefa** o áudio para aprovação, marcado `[clone-ia]`; (c) espera a aprovação; (d) **leia o estilo da tarefa** (`Estilo de Vídeo`/`Modelo` na descrição ou nos comentários; `python fluxo/fluxo.py estilo "<texto>"` devolve A, B, C ou D e se precisa de HeyGen) e, **se for D, pule a HeyGen** (só a voz + motion art); nos demais, HeyGen vertical (passo 4); (e) edição conforme o estilo: anúncio só REELS, com a margem de segurança (passo 6), e entrega depois da aprovação; post: A, B, C ou D, com tela dividida só nos trechos pedidos quando for A/B (passo 5); (e2) **capa** (só postagem): leia "Texto na capa" da descrição, monte as linhas e rode `capa/capa_auto.py` (seção 13); (f) validador (confere também a capa: texto centralizado, 2 objetos 3D, fundo diferente da anterior); (g) cria a pasta no Drive e sobe os arquivos com os nomes padrão; (h) comenta o link da pasta na tarefa; (i) muda o status. Para o ClickUp use `clickup_update_task` e `clickup_create_task_comment`; para o Drive, `create_file` (pasta, depois arquivos).
7. **Fechamento:** créditos usados (ElevenLabs em caracteres, HeyGen antes e depois com `get_current_user`).

Regras:
- Nunca mexa em tarefa fora de `grav. + edit. - clone` (o status `gravar` é de vídeo gravado pelo Daniel de verdade, não do clone), nem em tarefa com comentário de link.
- Não renomeie nem apague pastas que já existem no Drive: só crie pasta nova e arquivos.
- Pasta do Drive sem "CMD<número>" (ex.: "Ads Parceiros") não conta e não se mexe.
- Número com decimal (CMD147.2, CMD192.v1.2) conta como o inteiro.
- Tarefa Postagens com status `old` e número solto (ex.: "[CMD204] ... old") não conta.
- **Drive (arquivos grandes):** o conector só sobe até 10 MB. Crie a pasta pelo conector (`create_file`, `mimeType` de pasta) e copie os arquivos pelo disco do Drive (no Windows, `G:\Drives compartilhados\...`; ':' e '?' somem do nome local). A nuvem leva de 1 a 3 minutos para mostrar os 100 MB: confirme com `search_files` pelo `parentId` antes de comentar o link. Entrega nova do mesmo post = copie por cima (mesmo arquivo, mesmo link), nunca pasta nova.
- **Novo look do Daniel** (cenário/roupa): `references/PROMPT_LOOK.md`.

## 10. Tarefa que voltou com ajustes (status `ajustes - edição`)
Vale para as postagens e anúncios que o fluxo entregou e a pessoa do time devolveu. Comando: "veja os comentários do ClickUp e cuide dos ajustes".
1. **Ler tudo.** `clickup_get_task_comments` + `clickup_get_task` com `include: ["attachments","description"]`. Os comentários **depois** do `[clone-ia]` de entrega são o pedido. Imagem anexada (print): baixe com `clickup_download_task_attachment` **uma vez** e olhe a imagem. Não responda por inferência: ache o ponto exato (tempo e elemento) no vídeo.
2. **Classificar cada pedido** e agir só no que ele pede (outros trechos ficam como estão):
   - **Texto, posição, espaçamento, cor de um cartão ou etiqueta:** só o `overlay_mods.js` da edição daquele post. Remonte (`anuncio.py overlay PASTA`), confira uma prévia (`python rpB.py test T`), renderize **só os quadros do trecho** (`python rpB.py frames content|mask INI FIM`, quadro = segundos × 30) e monte de novo com o `args_STORY.json` (guarde a versão anterior como `saida_POST_anterior.mp4`).
   - **Pronúncia ou fala errada:** é áudio. Refaça a narração (grafia fonética no `roteiro_audio.txt`, ex.: "souciau Sélin"; o roteiro exibido na tela continua com a grafia certa) e **pare para a pessoa aprovar o áudio**. Se ela mandar o MP3 pronto, use esse arquivo. Áudio novo = vídeo novo na HeyGen (≈ 20 créditos/min, diga o custo) e `anuncio.py reaproveitar EDIT_ANTIGO VIDEO_NOVO PASTA_NOVA/edit` para reaplicar a edição pelo `tmap.json`. No `build_post_b.py` os tempos escritos à mão passam por `M()` (já vem assim no modelo).
   - **Ritmo ("lento", "rápido"):** acelere o vídeo montado inteiro, imagem e áudio juntos: `ffmpeg -i saida_POST.mp4 -filter_complex "[0:v]setpts=PTS/1.15,fps=30[v];[0:a]atempo=1.15[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k saida_1.15x.mp4`. Acelerar **depois** de montar mantém a sincronia da legenda e dos cartões.
   - **Capa:** refaça só a capa com `capa/capa_auto.py` (seção 13); o fundo varia sozinho em relação à anterior.
3. **Conferir** o trecho alterado em quadros (no estilo B o validador olha: texto cobrindo rosto/mãos, cartão vazio esperando a fala, texto vazando do cartão, balão sem rabinho, trecho > 7 s sem animação, Seguir pequeno ou fora do meio, final que não emenda no começo) (e o resto por amostragem); rodar o validador se o ajuste mexeu em muitos quadros.
4. **Entregar**: copie o novo `CMDxxx.mp4` (ou a capa) para a **mesma pasta do Drive**, mantendo o nome (o mesmo link continua valendo; não crie pasta nova nem apague a antiga). Guarde a versão anterior só no computador (`CMDxxx_anterior.mp4`).
5. **ClickUp:** só depois da aprovação da pessoa, `clickup_create_task_comment` com `[clone-ia]` dizendo o que foi corrigido e os links, e `clickup_update_task` para `validação - arte` (postagem) ou `validação - edição` (anúncio). Não responda por cima dos comentários dela.

Vídeo com áudio pronto enviado pela pessoa (MP3 próprio): vale como áudio aprovado. Confira a duração, suba para a HeyGen (passo 4) e siga; não regrave na ElevenLabs.

## 11. Post/Reel orgânico no estilo B: passo a passo (cartões de vidro com ícones)
Foi feito à mão nos CMD149, 150 e 153; o que ficou padrão está abaixo. O motor está em `anuncio/modelo`. Por post só mudam dois arquivos: `overlay_mods.js` (o que aparece e quando) e `post.json` (sons, palavras que a copy já mostra, entrada do Seguir).
1. `python anuncio/anuncio.py novo VIDEO_VERTICAL.mp4 PASTA/edit` copia o motor (inclui `build_post_b.py`, a pasta `seguir/`, `overlay_mods_post_exemplo.js` e `post_exemplo.json`) e transcreve.
2. Corrija o `palavras.json`: números que o Whisper escreve em dígito ("4" → "quatro", "5" → "cinco", "1135" → "1.135"), "Cômodo", e confira "Social Selling".
3. `cp overlay_mods_post_exemplo.js overlay_mods.js` e reescreva as cenas pela fala; crie o `post.json` (modelo em `post_exemplo.json`): `kinw` (tempos das palavras que a copy grande já mostra, a legenda pula essas), `pops` (entrada de ícone/cartão), `whoosh` (entrada de copy/cartão), `seg_t` (quando entra o Seguir), `seguir_largura/x/y`. **Todos os tempos no tempo do vídeo ANTIGO**; num vídeo reaproveitado o `tmap.json` converte sozinho.
4. `python anuncio.py overlay PASTA/edit` (monta o `overlay.html`; a duração das molas já sai da fala: antes ela era fixa em 68,5 s e cartões depois disso **nunca apareciam**).
5. Prévia: `python rpB.py test T1,T2,...` (agora aplica o mapa de tempo, como o render). Confira a folha antes de renderizar.
6. Render dos quadros em paralelo, 4 faixas por camada (quadro = segundos × 30), `content` e `mask`: `python rpB.py frames content INI FIM` (não use `anuncio.py frames` no Windows: falha ao apagar a pasta). Se faltar quadro, renderize só o intervalo que falta. Depois monte com o `args_STORY.json` (ffmpeg) e copie `saida_POST.mp4` para `CMDxxx.mp4`.
7. Validador **uma vez**, corrija o que for GRAVE/MÉDIO **uma vez**, sem revalidar em loop.

**Regras de layout (cliente, 01/12/2026): as animações correm no MEIO da tela, grandes.**
- Cartões de vidro **x140–920 (centro ≈ 530), y980–1340**; copy animada centrada em x540, largura 700, base y1360; legenda base y1482. O Daniel fica em tela cheia e as mãos/cabeça não podem ser cobertas por texto solto ("usa" cobrindo o queixo foi GRAVE).
- **Muito ícone e cartão, pouco texto solto.** Cada ideia da fala vira um cartão de ícones em fluxo (ícone → ícone → ícone, com setas e rótulo curto) ou um cartão de número. Copy grande só para o gancho, o "SÓ" de destaque e os termos-chave. Nenhum trecho > ~7 s sem animação.
- Ícones prontos em `overlay_mods_post_exemplo.js` (função `flow(id, ta, tb, itens, tempos_das_setas)`): loja, calendário, Instagram, moeda, moeda riscada, gráfico, usuário(s), megafone, documento/boleto, coração, estrela, check. Rótulo curto (1–2 palavras; senão sobrepõe).
- Mensagem de direct = balão com rabinho e linhas com check que entram com a fala; nunca uma caixa branca vazia esperando a mensagem.
- Botão **Seguir** da Cômodo no fim, **grande (860 px) e no meio** (x110, y1090), sem ser falado, com fade de saída; ≥ 2,5 s na tela quando a fala deixar.
- **Final em ciclo:** o vídeo termina exatamente na última palavra (sem silêncio sobrando) e o áudio tem fecho de ~60 ms; a última frase tem que emendar na primeira (ver "Final em ciclo" na seção 2). Sem cartão de abertura repetindo a pergunta.
- Ritmo: se pedirem "lento", acelere o vídeo montado inteiro (1.15x), não o áudio sozinho.

## 12. Trocar o áudio sem refazer o vídeo todo
Quando a pessoa manda um MP3 novo (outra gravação) ou o áudio muda pouco:
1. Não gaste ~20 créditos/min no vídeo inteiro. `python scripts/warp_video.py VIDEO_ANTIGO.mp4 PALAVRAS_ANTIGO.json AUDIO_NOVO.mp3 --corte T --pasta SAIDA` alinha as palavras e reajusta a velocidade do vídeo antigo até `T` (fatores 0,9 a 1,1). `T` = uma pausa entre frases perto do fim (veja com `transcrever.py`).
2. Gere na HeyGen **só o trecho final** (`final_trecho.mp3`, ~7 s, ≈ 2 créditos, mesmo look) e junte com o comando que o script imprime; o áudio é o novo inteiro.
3. `anuncio.py reaproveitar EDIT_ANTIGO VIDEO_NOVO PASTA_NOVA/edit`, ajuste o `post.json` se precisar e renderize. Menos de ~85% das palavras casando = o texto mudou: use o vídeo novo inteiro.
4. Se o áudio mudou só no final (ex.: pronúncia ou ciclo), o mesmo método vale: refaça só o trecho final.

## 13. Capa do Reel/post (faz parte de TODO post: passo 5d)
**Quando:** depois que a edição ficou aprovada e antes da entrega, em toda postagem/Reels orgânico (anúncio não leva capa). Entra no `/novo-video` (pergunte o texto da capa) e no `/clone-clickup` (o texto vem do campo "Texto na capa" da tarefa). A capa sai como `CMDxxx_capa.png`, 1080×1920, e sobe na mesma pasta do Drive do vídeo.

**Um comando:**
```
python "<pasta desta skill>/capa/capa_auto.py" --cmd 153 --pasta PASTA_DO_POST --objetos balao_msg,heart --linhas "APROXIMADAMENTE|base;650|alt;OPORTUNIDADES DE VENDA|base;PELO INSTAGRAM|alt"
```
**Como funciona (por dentro):**
1. **Fundo em rodízio:** laranja → escuro → claro. O script lê o histórico em `~/Comodo-Videos-Daniel/capas.json` e escolhe um fundo **diferente da capa anterior** (`--fundo` força um; ele avisa se repetir).
2. **Objetos 3D:** `--objetos` leva exatamente 2 dos 5 prontos (`balao_msg`, `heart`, `loja`, `album`, `popup`). Já vêm renderizados em `capa/three3d/*.png`; se faltar algum, o `run3d.py` renderiza no computador (three.js no Chromium do Playwright, sem API paga) e o `gerar_capa.py` recorta pela caixa do alfa. Para criar um objeto novo, copie um `.html` de `capa/three3d` e mude as formas.
3. **Posição:** os dois ficam em cantos opostos e **nunca tocam o texto**; o par alterna a cada post (um em cima à esquerda e outro embaixo à direita, depois o inverso).
4. **Texto:** Tusker Grotesk em caixa alta, linhas **justificadas pela tinta** (todas com a mesma largura de tinta e as mesmas bordas, não pela caixa da fonte), bloco **centralizado** na vertical e na horizontal. A largura padrão é 640 px (700 em título curto).
5. **Saída:** `capa.json` (o que foi usado) e `CMDxxx_capa.png` na pasta do post; o histórico é atualizado.

**Como montar as `--linhas` a partir do "Texto na capa":** 3 a 4 linhas, caixa alta, sem aspas e sem a tag "Case"; quebre onde a frase respira ("TROCOU DE NOME / E O CLIENTE PERGUNTOU / MUDOU DE / DONO?"); o dado ou palavra-chave vira uma linha própria e grande (ex.: o "650"). Papéis de cor por linha: `base` (cor do texto), `alt` (segunda cor) e `dest` (destaque), ou um `#hex`.
**Confira a imagem antes de entregar:** texto centralizado, dois 3D sem encostar no título, fundo diferente da anterior, nada cortado. Capa rejeitada: refaça só a capa (seção 10).
**Fonte Tusker Grotesk:** não vai no repositório público. O script procura em `capa/fonts/`, `~/Comodo-Videos-Daniel/fonts/` e na pasta **"Fontes" do Drive** (Marketing > 21. Clone HeyGen > 3. Plugin > Fontes); sem ela, diz onde copiar. Regras do cliente: nunca a tag "Case", sem aspas, texto compacto e centralizado, 2 elementos 3D, vetor improvisado não.

## O que não fazer (já reprovado)
- Fundo verde/chroma para recortar o Daniel. Cenário novo = look feito na HeyGen (Look Studio), nunca recorte.
- Enviar foto de cenário para a HeyGen ou criar look só por texto sem a pessoa aprovar.
- Recortar o vídeo 16:9 para fazer o vertical.
- Avatar 6 Pro sem pedir; API paga de imagem sem pedir.
- Criar conta ou digitar senha: a pessoa faz o login.

## Fechamento
No fim diga onde está o MP4 e o custo: caracteres ElevenLabs e créditos HeyGen (antes/depois via `get_current_user`). Os estilos de edição (A, B, C, D), a tela dividida em trechos, a edição de anúncio, o reaproveitamento e a censura não gastam créditos; o estilo D também não gasta HeyGen (só a ElevenLabs da voz). Antes de entregar, rode o validador (`validador-videos`) e corrija os achados GRAVE/MÉDIO.
