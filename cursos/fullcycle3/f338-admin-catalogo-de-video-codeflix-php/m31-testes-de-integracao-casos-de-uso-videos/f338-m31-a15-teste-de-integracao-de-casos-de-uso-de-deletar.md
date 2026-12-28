---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 15
titulo: "Teste de integração de casos de uso de deletar video testar exception"
duracao: "01:55"
status: transcrita
conteudo_id: 9054
video_id: "865bbf29-ea75-42a9-ba3a-3831131ad1a7"
temas: []
---

# Teste de integração de casos de uso de deletar video testar exception

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Teste de integração de casos de uso de deletar video](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a14-teste-de-integracao-de-casos-de-uso-de-deletar.md) · [Teste de integração de casos de uso de listar video](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a16-teste-de-integracao-de-casos-de-uso-de-listar.md) →

## Transcrição

**[00:00]** Para melhorar aqui a nossa cobertura de testes no próprio Delete mesmo, agora vou fazer um teste onde eu passo um ID inválido, quero ver o que vai acontecer. Esse ID eu poderia passar através de um Provider, mas é algo bem simples, posso duplicar esse método aqui, tranquilo também. Eu não vou criar esse vídeo ID, vocês não tem nenhum valor no banco, aqui eu vou passar um fake ID, então esse aqui tem que esperar um exception para mim, nem fazer essa inserção porque vai esperar um exception antes, porque eu estou passando um valor fake.

**[00:52]** Então, eu faço simplesmente vir aqui em cima, vou fazer aqui um this, excepted, exception, e aí o exception que ele gera aqui para mim, a gente pode ter comprido aqui no nosso próprio repositório, aqui é o nosso vídeo, repositório, eloquente repositório, e aqui é o nosso update, update, update, update ou delete, porque a gente está trabalhando, quando eu encontro ele estoura esse exception aqui, inclusive com essa mensagem, a gente cuida de trazer essa mensagem, não tem necessidade, a mensagem é relevante, o importante é que ele estoura a exception, então a exception que a gente espera é essa aqui, notFoundException, está lá no domain, perfeito, então aqui vai esperar esse exception, ctrl alt f e voilá, então quando eu passo um ID inválido, ele estoura o exception para mim, e sobe esse exception lá para o domínio, e depois lá no kernel do lado a gente valida isso, pronto, é isso aí pessoal, espero que tenham gostado do vídeo, espero que tenham se divertido,

---

← [Teste de integração de casos de uso de deletar video](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a14-teste-de-integracao-de-casos-de-uso-de-deletar.md) · [Teste de integração de casos de uso de listar video](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a16-teste-de-integracao-de-casos-de-uso-de-listar.md) →
