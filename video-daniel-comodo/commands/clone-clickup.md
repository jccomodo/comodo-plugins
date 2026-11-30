---
description: Roda o fluxo ClickUp -> clone do Daniel -> Drive. Sem argumento = modo teste (só lê e mostra o que faria). Com "real" escreve no ClickUp e no Drive.
argument-hint: "[teste | real] [anuncios | posts]"
---

Use a skill video-daniel-comodo, seção "9. Fluxo do ClickUp (só com comando)".

Argumentos recebidos: $ARGUMENTS

- Sem argumento ou com "teste": modo teste. Leia as listas Anúncios e Postagens, ache as tarefas em "gravar" sem comentário com link, calcule o número e os nomes com `fluxo/fluxo.py` e mostre o relatório. Não escreva no ClickUp nem no Drive, não gere narração nem vídeo.
- Com "real": mostre primeiro o relatório do teste e peça o "sim" do usuário antes de escrever qualquer coisa. Depois siga a seção 9, parando para a aprovação do áudio antes de gastar créditos da HeyGen.
- "anuncios" ou "posts" limita a uma lista; sem isso, as duas.
