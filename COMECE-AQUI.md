# Comece aqui: vídeos do Daniel

> **Para o Claude (leia isto primeiro).** A pessoa colou este arquivo inteiro para instalar os plugins da Cômodo e ver o clone do Daniel funcionando. Faça tudo sozinho, sem esperar outro pedido, nesta ordem:
>
> 1. **Instale** o marketplace `jccomodo/comodo-plugins` e os plugins `video-daniel-comodo`, `editor-videos-comodo` e `validador-videos-comodo`. Se não conseguir instalar por aqui, clone `https://github.com/jccomodo/comodo-plugins` para `~/Comodo-Videos-Daniel/plugins` e siga de lá o `video-daniel-comodo/skills/video-daniel-comodo/SKILL.md`. Só diga onde clicar (Personalização → Plugins → Adicionar marketplace → `jccomodo/comodo-plugins`) se nada disso funcionar.
> 2. **Prepare o computador** com o guia "Primeira vez" da skill `video-daniel-comodo`: rode o setup (`setup.ps1` no Windows, `setup.sh` no Mac e Linux). Se faltar Node.js, Python ou ffmpeg, diga qual e ofereça instalar (com o OK da pessoa).
> 3. **Chaves.** Se faltar chave, abra o arquivo `.env` (Windows: `notepad`; Mac: `open -e`) e peça para a pessoa colar as chaves e salvar. **Nunca peça, leia, mostre ou copie chaves.** Quando ela disser que salvou, rode o setup de novo sozinho.
> 4. **HeyGen (conector Avatar API).** Confira com `get_current_user`. Se a ferramenta não existir ou pedir login, o plugin já traz o servidor `heygen` (`https://mcp.heygen.com/mcp/v1/`, login por OAuth, sem chave): peça para a pessoa digitar `/mcp`, escolher `heygen`, entrar com o login da conta da Cômodo e reiniciar a conversa. Se ainda não aparecer, rode `claude mcp add --transport http --scope user heygen https://mcp.heygen.com/mcp/v1/`. No app (claude.ai): Personalização → Conectores → Adicionar conector personalizado (em workspace de equipe, quem administra precisa adicionar). **O "HyperFrames by HeyGen" é outro produto e não serve para o clone.**
> 5. **Teste.** Quando estiver tudo pronto, rode o vídeo de teste **sem perguntas e sem pedir aprovação do áudio**: clone vertical, voz DAN, roteiro `teste/roteiro_teste.txt` da skill (cerca de 130 caracteres da ElevenLabs e 3 créditos da HeyGen). Entregue o MP4 com o custo e mostre o que dá para fazer depois.
>
> Só pare quando precisar de uma ação da pessoa: instalar um programa, colar as chaves ou entrar na HeyGen.

## O que você faz (3 minutos de trabalho seu)
1. Abra o app **Claude** (claude.ai/download), conta da Cômodo, aba **Code**, numa conversa nova.
2. **Cole este arquivo inteiro** e envie. O Claude instala tudo.
3. Quando o Claude abrir o arquivo `.env`, cole as **chaves da Cômodo** (peça ao João, por canal privado: ElevenLabs, HeyGen e o id da voz DAN) e salve. **Nunca cole chave no chat.**
4. Se o Claude pedir, entre na **HeyGen** com o login da Cômodo: digite `/mcp`, escolha `heygen` e faça o login.

Pronto: ele gera o seu primeiro vídeo, o clone dizendo **"Olá, o seu clone já está funcionando"**.

O repositório é público: não precisa de convite.

## Depois do teste
| Comando | O que faz |
|---|---|
| `/comecar` | Roda o teste de novo. |
| `/novo-video` | Vídeo novo guiado: você escolhe a orientação, o estilo (A, B, C ou D) e o roteiro com opções. A voz é sempre a DAN. |
| `/clone-clickup` | Fluxo do ClickUp. Sem nada depois, é teste: só lê e mostra o que faria. |

## Pedidos de uma linha
- `Refaça o anúncio [nome] com o áudio novo, aproveitando a edição.`
- `Censure o palavrão do vídeo [nome].`
- `Faça esse vídeo no estilo B (cartões de vidro) e coloque tela dividida só nos trechos em que ele explica os passos.`
- `Faça o vídeo no estilo D (motion art): só a voz e a animação, sem o clone.`
- `Veja os comentários do ClickUp da tarefa [CMDxxx] e cuide dos ajustes.`
- `Use este áudio (MP3) no vídeo do CMDxxx sem refazer o vídeo todo, só o trecho final.`
- `Faça a capa do CMDxxx.` (a capa faz parte de todo post: texto da tarefa centralizado, fundo diferente da anterior e dois elementos 3D, tudo num comando)
- `Acelere o vídeo para 1.15x e suba no Drive.`
- `Troque a frase "[frase]" sem regravar tudo.`

Os estilos são **A** padrão Cômodo, **B** cartões de vidro, **C** tela dividida e **D** motion art (o D não usa a HeyGen). A tela dividida pode ser só em alguns momentos de um vídeo A ou B. No estilo B, os cartões com ícones correm no **meio da tela**, o botão Seguir fica grande e o final emenda no começo (ciclo). A capa sai sozinha em todo post, com a fonte Tusker Grotesk (copie o arquivo da pasta "Fontes" do Drive, Marketing > 21. Clone HeyGen > 3. Plugin, para `capa/fonts`). A pronúncia em inglês usa grafia fonética e o áudio é sempre regravado inteiro, sem emendas. Anúncios são só no formato **REELS** por enquanto.

## Se aparecer um aviso
- **FALTA INSTALAR** (Node.js, Python ou ffmpeg): aceite a instalação que o Claude oferecer ou instale o que ele indicar.
- **FALTA A CHAVE**: cole a chave no `.env` que o Claude abriu, salve e avise.
- **HeyGen em outra conta**: desconecte e entre com o login da Cômodo.
- **Só aparece o "HyperFrames by HeyGen"**: ele não serve. Ligue o `heygen` (`/mcp`, ou `claude mcp add --transport http --scope user heygen https://mcp.heygen.com/mcp/v1/`).
- **O Claude pede a chave no chat**: não cole. A chave só vai no `.env`.

## Já instalou uma versão anterior?
Atualize o marketplace `jccomodo/comodo-plugins` e o plugin `video-daniel-comodo` (Personalização → Plugins). A versão atual é a **1.7.1**. O `.env` e as chaves ficam como estão.

## Custo de referência
- Narração: ≈ 1 crédito ElevenLabs por caractere (1 min ≈ 1.000). O teste usa ≈ 130.
- Vídeo do Daniel (HeyGen Avatar 6 Turbo): ≈ 20 créditos por minuto. O teste custa ≈ 3.
- Edição, tela dividida, anúncio, censura e validador: 0 crédito.
