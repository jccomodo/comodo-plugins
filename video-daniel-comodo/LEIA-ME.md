# Plugin video-daniel-comodo

Faz vídeos com o clone de IA do Daniel: você escolhe o modelo, aprova o áudio e recebe o MP4. Sem precisar escrever prompt.

## Três formatos
- **A — Horizontal (principal):** 16:9 para o YouTube, Daniel no estúdio (look Podcast Horizontal).
- **B — Vertical:** 9:16 para Shorts e Reels (look Podcast Vertical).
- **C — Tela dividida:** 9:16 com animações em cima, o Daniel embaixo e a legenda em pílula laranja no meio. É montado a partir do B, sem gastar créditos.

## Comece por aqui
1. Instale o marketplace **jccomodo/comodo-plugins** e este plugin (Personalização → Plugins → Adicionar marketplace).
2. Digite **`/comecar`**. O Claude confere o computador, abre o arquivo das chaves, conecta a HeyGen e **roda o vídeo de teste**: o clone vertical, com a voz DAN, dizendo "Olá, o seu clone já está funcionando". Sem perguntas e sem aprovação: é só para você ver funcionando.

Se `/comecar` ainda não aparecer, abra uma conversa nova ou escreva "quero começar a usar o clone do Daniel": o Claude segue o mesmo roteiro.

## Comandos
| Comando | O que faz |
|---|---|
| `/comecar` | Primeira vez: instala, confere e roda o vídeo de teste. |
| `/novo-video` | Vídeo novo guiado: escolhe modelo, voz e roteiro com opções. |
| `/clone-clickup` | Fluxo do ClickUp. Sem nada depois, é teste: só lê e mostra o que faria. |

## O que você precisa ter
App **Claude** (aba Code), conta da Cômodo, as **chaves** que o João manda por canal privado e o login da **HeyGen**. Node.js, Python e ffmpeg o Claude avisa se faltarem. **Nunca cole chave no chat**: elas só vão no arquivo `.env` que o Claude abre.

## Pedidos de uma linha (depois do teste)
- "Faz um vídeo do Daniel, formato A, falando este texto: ..."
- "Agora faz a versão tela dividida desse vídeo."
- "Refaça o anúncio X com a voz DAN, aproveitando a edição."
- "Censure o palavrão do vídeo X."

O Claude grava a narração, espera você aprovar, gera o vídeo e entrega o MP4 com o custo.

## Custo de referência
- Narração: ≈ 1 crédito ElevenLabs por caractere (20 s ≈ 300).
- Vídeo A ou B (Avatar 6 Turbo): ≈ 7 créditos HeyGen a cada 20 s; 5 min ≈ 100.
- Formato C: 0 crédito (usa o vídeo do B).
