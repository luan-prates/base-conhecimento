---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 28
titulo: "Teste e2e deletar video"
duracao: "03:13"
status: transcrita
conteudo_id: 9220
video_id: "cf3c9164-19e1-4268-8b74-0bf92faf7085"
temas: []
---

# Teste e2e deletar video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Update do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a27-update-do-video.md) · [Deletar video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a29-deletar-video.md) →

## Transcrição

**[00:00]** Então agora a gente vai fazer o nosso próximo teste, que é justamente para verificar se um vídeo é ou não removido. No caso a gente tem a exclusão lógica, onde a gente simplesmente preenche aquela coluna deletet, onde coloca o timestamps atual, indicando que aquele registro foi deletado. Então agora vamos fazer esse teste para isso, lembrando que ele é forçado. O nosso update, o nosso create aqui, tem muita coisa que a gente vai refatorar, depois a gente pode pensar em algum pattern, talvez decorator, enfim, para melhorar aquele código ali, evitar aquela duplicação, aquele código bem linguição, mas enfim, simplesmente relaxa que a gente vai melhorar isso. Vamos escrever o nosso código de delete, para o BPFunction, vamos testar o processo de chamar de delete mesmo, chamar destroy, que é o mesmo nome do método, vou indicar que esse cara aqui é um teste, para não ter que colocar o prefixo teste, beleza, vou criar um registro, pronto, agora eu tenho um registro e eu posso deletar esse registro, então para deletar a gente faz um dis, agora a gente faz aqui um delete JSON, passa a nossa URL, então diz, URL, que é o nosso resource, ou seja, não resource, é o nosso endpoint, deixa eu copiar daqui, do nosso update, e a gente já passa tudo certinho, cadê o update aqui, a gente já passa o endpoint e o id, eu vou deletar o id que existe, ou seja, a gente está passando o id válido, vamos dar uma response, e o terceiro cara, eu vou

**[01:46]** indicar que esse response vai ser, no content, porque ele retorna aqui, deixa eu ver, no content, é justamente um 204, encontrei outro, que é o que tem que ser, o que mais, eu vou identificar agora, se esse registro, efetivamente, foi incluído no banco, embora que eu não tinha necessidade de fazer isso, porque a gente já tem cidade de integração no repositório, no use case, que garante isso, mas eu vou persistir aqui, então faço um dis, basta, database, no caso a gente tem um soft, soft deleted, vou indicar que esse registro foi deletado, na tabela de vídeos, e aqui eu passo um array, com alguma informação única do vídeo, algumas informações, no caso o id, vai verificar se esse vídeo aqui, ele realmente foi removido, então o árvore retorna esse processo aqui, bem de graça para a gente, o radar obviamente vai falhar, falhou, porque esse nosso destroy não existe, mas o teste é implementado, e é isso que a gente precisa, eu vou pausar aqui, e na próxima aula, para acabar esse ciclo de uma aula de teste e outra aula de implementação, na próxima aula a gente volta e faz essa implementação, que é algo bem simples de fazer, aliás, é a implementação mais fácil de fazer essa daqui, então é isso aí, e bora para nossa próxima aula.

---

← [Update do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a27-update-do-video.md) · [Deletar video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a29-deletar-video.md) →
