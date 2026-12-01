---
description: Roda o fluxo ClickUp -> clone do Daniel -> Drive. Sem argumento = modo teste (só lê e mostra o que faria). Com "real" escreve no ClickUp e no Drive.
argument-hint: "[teste | real] [anuncios | posts]"
---

Use a skill video-daniel-comodo, seção "9. Fluxo do ClickUp (só com comando)".

Argumentos recebidos: $ARGUMENTS

- Sem argumento ou com "teste": modo teste. Leia as listas Anúncios e Postagens, ache as tarefas em "grav. + edit. - clone" sem comentário com link, calcule o número e os nomes com `fluxo/fluxo.py` e mostre o relatório. Não escreva no ClickUp nem no Drive, não gere narração nem vídeo.
- Com "real": mostre primeiro o relatório do teste e peça o "sim" do usuário antes de escrever qualquer coisa. Depois siga a seção 9, parando para a aprovação do áudio antes de gastar créditos da HeyGen.
- Leia o estilo da tarefa (campo `Estilo de Vídeo` da descrição) com `fluxo/fluxo.py estilo`: A padrão Cômodo, B cartões de vidro, C tela dividida, D motion art. **Estilo D não gera vídeo na HeyGen.**
- Tarefa em `ajustes - edição`: siga a seção 10 da skill (ler os comentários, corrigir só o pedido, mesma pasta do Drive, comentar e mover só depois da aprovação).
- Em postagem, gere a **capa** com o "Texto na capa" da tarefa (`capa/capa_auto.py`, seção 13): fundo diferente da anterior, 2 objetos 3D, centralizada; sobe junto do vídeo.
- "anuncios" ou "posts" limita a uma lista; sem isso, as duas.
