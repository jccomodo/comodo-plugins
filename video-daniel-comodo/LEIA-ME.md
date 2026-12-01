# Plugin video-daniel-comodo

Faz vídeos com o clone de IA do Daniel: você escolhe a orientação e o estilo, aprova o áudio e recebe o MP4. Sem precisar escrever prompt.

## Orientação
- **Horizontal:** 16:9 para o YouTube (look Podcast Horizontal).
- **Vertical:** 9:16 para Shorts, Reels e posts (look Podcast Vertical).

## Quatro estilos de edição
- **A — Padrão Cômodo:** corte, zooms, legenda e palavras-chave grandes.
- **B — Cartões de vidro:** copy animada e cartões de vidro com ícones sobre o Daniel (vertical).
- **C — Tela dividida:** animações em cima, o Daniel embaixo e a legenda em pílula laranja no meio (vertical).
- **D — Motion art:** só a voz DAN e animação, sem o Daniel na tela. **Não usa a HeyGen**: depois do áudio aprovado vai direto para a animação.

A **tela dividida não precisa ser o vídeo todo**: em A ou B ela pode entrar só em alguns momentos, para explicar um trecho, e voltar ao vídeo normal depois. Tudo isso é montado no computador, sem gastar créditos.

## O que mais ele faz (1.7.0)
- **Post/Reel orgânico no estilo B:** cartões de vidro com ícones no meio da tela, gancho em texto grande, botão Seguir e final em ciclo.
- **Capa 3D em um comando, em todo post** (Tusker Grotesk, dois objetos 3D, fundo diferente da anterior): `capa/capa_auto.py`. A fonte fica na pasta "Fontes" do Drive.
- **Áudio:** pronúncia em inglês pela grafia fonética, regravação inteira (sem emendas), final em ciclo (`scripts/fim_ciclo.py`).
- **MP3 novo sem refazer o vídeo todo:** `scripts/warp_video.py` ajusta o vídeo antigo ao áudio novo e a HeyGen gera só o trecho final.
- **Ajustes do ClickUp:** lê os comentários e prints da tarefa em "ajustes - edição" e corrige só o que foi pedido.

## Comece por aqui
1. Instale o marketplace **jccomodo/comodo-plugins** e este plugin (Personalização → Plugins → Adicionar marketplace).
2. Digite **`/comecar`**. O Claude confere o computador, abre o arquivo das chaves, conecta a HeyGen e **roda o vídeo de teste**: o clone vertical, com a voz DAN, dizendo "Olá, o seu clone já está funcionando". Sem perguntas e sem aprovação: é só para você ver funcionando.

Se `/comecar` ainda não aparecer, abra uma conversa nova ou escreva "quero começar a usar o clone do Daniel": o Claude segue o mesmo roteiro.

## Comandos
| Comando | O que faz |
|---|---|
| `/comecar` | Primeira vez: instala, confere e roda o vídeo de teste. |
| `/novo-video` | Vídeo novo guiado: escolhe orientação, estilo e roteiro com opções. |
| `/clone-clickup` | Fluxo do ClickUp. Sem nada depois, é teste: só lê e mostra o que faria. |

## O que você precisa ter
App **Claude** (aba Code), conta da Cômodo, as **chaves** que o João manda por canal privado e o login da **HeyGen**. Node.js, Python e ffmpeg o Claude avisa se faltarem. **Nunca cole chave no chat**: elas só vão no arquivo `.env` que o Claude abre.

## Pedidos de uma linha (depois do teste)
- "Faz um vídeo do Daniel, vertical, estilo B, falando este texto: ..."
- "Faz esse vídeo no estilo D, só com a voz e motion art."
- "Coloca tela dividida só nos trechos em que ele explica os passos."
- "Refaça o anúncio X com a voz DAN, aproveitando a edição."
- "Censure o palavrão do vídeo X."

O Claude grava a narração, espera você aprovar, gera o vídeo e entrega o MP4 com o custo.

## Custo de referência
- Narração: ≈ 1 crédito ElevenLabs por caractere (20 s ≈ 300).
- Vídeo do clone, horizontal ou vertical (Avatar 6 Turbo): ≈ 7 créditos HeyGen a cada 20 s; 5 min ≈ 100.
- Estilos A, B, C e tela dividida em trechos: 0 crédito de edição.
- Estilo D (motion art): 0 crédito HeyGen (só a narração).
