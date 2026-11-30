# Comece aqui — vídeos do Daniel

Você não precisa saber programar nem montar prompt. Cole **um texto**, responda às perguntas e, no fim, você já tem o seu primeiro vídeo: o clone dizendo **"Olá, o seu clone já está funcionando"**.

## Antes de começar (uma vez só)
1. Instale o app **Claude** (claude.ai/download) e entre com a conta da Cômodo. Use a aba **Code**.
2. Peça ao João as **chaves da Cômodo** (ElevenLabs, HeyGen e os ids das vozes), por canal privado. Você só cola no arquivo `.env` quando o Claude abrir. **Nunca cole chave no chat.**
3. Tenha o login da **HeyGen** da Cômodo para conectar no Claude.

Este repositório é público: não precisa de convite. O endereço do marketplace é **`jccomodo/comodo-plugins`**.

## Passo único — instalar e rodar o teste (cole na aba Code)
```
Quero fazer vídeos do Daniel com os plugins da Cômodo.
1. Instale o marketplace jccomodo/comodo-plugins e os plugins video-daniel-comodo, editor-videos-comodo e validador-videos-comodo. Se você não conseguir instalar sozinho, me diga exatamente onde clicar.
2. Depois, siga o guia "Primeira vez" da skill video-daniel-comodo: prepare meu computador, abra o arquivo .env para eu colar as chaves (não me peça as chaves no chat), confira a HeyGen e rode comigo o vídeo de teste "Olá, o seu clone já está funcionando".
```
Se o Claude pedir um clique: **Personalização → Plugins → Adicionar marketplace → `jccomodo/comodo-plugins`**. A HeyGen fica em **Personalização → Conectores → HeyGen** (login da conta da Cômodo).

## O que o Claude vai fazer com você
1. Preparar o computador e avisar se faltar algum programa (Node.js, Python, ffmpeg).
2. Abrir o `.env` para você colar as chaves e salvar.
3. Conferir a HeyGen e mostrar o saldo de créditos.
4. Gerar o áudio do teste, já com o **clone vertical e a voz padrão do plugin** (sem perguntar nada) e mandar para você ouvir. Você responde **"aprovada"**.
5. Gerar o vídeo (cerca de 3 créditos da HeyGen), conferir e entregar o MP4 com o custo.
6. Mostrar o que dá para fazer depois: horizontal, voz nova, anúncio, ClickUp.

Depois do teste, o plugin passa a ter comandos prontos:

| Comando | O que faz |
|---|---|
| `/comecar` | Roda o teste de novo (ou na primeira vez, se o texto acima ainda não tiver rodado). |
| `/novo-video` | Vídeo novo guiado: você escolhe modelo, voz e roteiro com opções. |
| `/clone-clickup` | Fluxo do ClickUp. Sem nada depois, é teste: só lê e mostra o que faria. |

## Pedidos de uma linha
- `Refaça o anúncio [nome] com a voz DAN, aproveitando a edição.`
- `Censure o palavrão do vídeo [nome].`
- `Agora faça a versão tela dividida desse vídeo.`
- `Troque a frase "[frase]" sem regravar tudo.`

## Se aparecer um aviso
- **FALTA INSTALAR** (Node.js, Python ou ffmpeg): instale o que o Claude indicar e peça para continuar.
- **FALTA A CHAVE**: cole a chave no `.env` que o Claude abriu, salve e peça para continuar.
- **HeyGen em outra conta**: desconecte e entre com o login da Cômodo.
- **O Claude pede a chave no chat**: não cole. A chave só vai no `.env`.

## Custo de referência
- Narração: ≈ 1 crédito ElevenLabs por caractere (1 min ≈ 1.000). O teste usa ≈ 130.
- Vídeo do Daniel (HeyGen Avatar 6 Turbo): ≈ 20 créditos por minuto. O teste custa ≈ 3.
- Edição, tela dividida, anúncio, censura e validador: 0 crédito.
