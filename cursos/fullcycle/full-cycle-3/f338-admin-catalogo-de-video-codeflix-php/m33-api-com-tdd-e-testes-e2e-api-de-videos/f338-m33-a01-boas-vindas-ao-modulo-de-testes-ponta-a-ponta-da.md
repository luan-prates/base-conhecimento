---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 1
titulo: "Boas-vindas ao módulo de testes ponta a ponta da api de vídeos"
duracao: "01:08"
status: transcrita
conteudo_id: 9059
video_id: "e78702fe-d3f7-4fde-8239-7d86356685fd"
temas: []
---

# Boas-vindas ao módulo de testes ponta a ponta da api de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Refatorar namespaces tests do vídeo](../m32-testar-excecoes-de-eventos/f338-m32-a08-refatorar-namespaces-tests-do-video.md) · [Teste e2e com tdd](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a02-teste-e2e-com-tdd.md) →

## Transcrição

**[00:00]** Bom, agora o que nós vamos fazer? Nós vamos criar o nosso teste end-to-end do vídeos, que são uns testes mais complexos, com várias possibilidades. A gente pode também pensar em melhorias, como que a gente pode deixar a nossa dinâmica de testes ainda mais interessante. E também a gente vai fazer a implementação da API, desde ali os próprios endpoints, o controller e todos esses recursos, para utilizar aquilo que já está pronto, para utilizar o nosso use case, que o nosso fluxo sempre é A API passa para o controller, o controller passa para o use case, o use case chama o repositório, chama a camada de domain, e a gente consegue então fazer toda a nossa dinâmica, trabalhando assim com o Larvel e arquitetura limpa. E agora então a gente vai fazer justamente isso, que é trabalhar justamente com os nossos testes, primeiramente, teste end-to-end, onde a gente vai simular agora o evento de usuário, qual que é o evento de usuário?

**[00:49]** Patrão no endpoint, o que é que ele retorna? Passar dados em válidos? Então, ou seja, a gente vai testar todos os status codes, todas as informações, qual que é o response, e a gente vai focar nisso agora neste módulo. Então, espero que você esteja empolgado por este módulo, que eu estou bastante empolgado para criar ele. É isso aí, e bora para a prática!

---

← [Refatorar namespaces tests do vídeo](../m32-testar-excecoes-de-eventos/f338-m32-a08-refatorar-namespaces-tests-do-video.md) · [Teste e2e com tdd](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a02-teste-e2e-com-tdd.md) →
