---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 29
titulo: "Deletar video"
duracao: "02:36"
status: transcrita
conteudo_id: 9221
video_id: "6457ad45-7f7a-47e3-963a-579c235af03a"
temas: []
---

# Deletar video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste e2e deletar video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a28-teste-e2e-deletar-video.md) · [Teste e2e delete video not found](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a30-teste-e2e-delete-video-not-found.md) →

## Transcrição

**[00:00]** então agora que a gente tem o nosso teste pronto, o que nós vamos fazer? vamos efetivamente implementar o nosso método de delete, ou seja, o nosso destroy aqui no nosso controller, vamos implementar o nosso destroy aqui no destroy eu vou implementar, injetar primeiramente o nosso useCase que deleta o vídeo, delete, vídeo useCase, image useCase eu vou receber o ID do vídeo que eu vou deletar, perfeito? e agora, eu pego o nosso useCase para o nosso useCase, temos o nosso metaseq, aqui a gente passa um delete, input, vídeo, edit, show delete, input, vídeo, edit, show, aqui eu passo o ID dessa forma, nós temos um response vou ver o que está dando erro aqui, vamos tentar pescar beleza, aqui eu tenho o response, poderia verificar esse response, mas se tiver qualquer exceção ele vai instalar essa exceção para mim, e agora aqui eu simplesmente faço um response, return, response, no content, que já vai retornar aqui com status code 204 exatamente o que a gente precisa, vamos ver se o nosso delete, input, vídeo, edit, show, está errado, deixa eu ver vou importar esse cara por que não tem importaneiro, eu pego aqui em cima

**[01:45]** ó importei ele aqui, deixa eu ver o namespace dele está errado, alguma coisa do tipo ah, faltou um nil, faltou para dois nils agora sim, está tudo ok, então aqui a gente deleta o registro, se não encontra vamos rodar esse teste aqui e voilá, passou, então com isso a gente tem o nosso processo de remoção do registro com sucesso então veja, a gente fez nossa implementação, fez o código, o teste do código e depois a gente fez a implementação em si, e passou de primeira então é isso aí, bora para a nossa próxima aula

---

← [Teste e2e deletar video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a28-teste-e2e-deletar-video.md) · [Teste e2e delete video not found](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a30-teste-e2e-delete-video-not-found.md) →
