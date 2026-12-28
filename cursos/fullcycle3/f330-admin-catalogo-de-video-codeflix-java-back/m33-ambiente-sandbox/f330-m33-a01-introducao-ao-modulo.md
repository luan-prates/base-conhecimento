---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Ambiente Sandbox"
aula: 1
titulo: "Introdução ao módulo"
duracao: "01:45"
status: transcrita
conteudo_id: 10711
video_id: "f621a8a1-c0dd-4a2b-9317-c49d9b18be70"
temas: []
---

# Introdução ao módulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Ambiente Sandbox](f330-m33-ambiente-sandbox.md)

← [Suporte ao security nos testes](../m32-autenticacao-com-keycloak/f330-m32-a08-suporte-ao-security-nos-testes.md) · [Configurando o profile sandbox para da aplicação](../m33-ambiente-sandbox/f330-m33-a02-configurando-o-profile-sandbox-para-da-aplicacao.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula e bem-vindos a mais um módulo também, né? Então, nesse novo módulo, que é um módulo super rápido, a gente vai basicamente organizar a nossa aplicação porque ela tá crescendo, né? Ela cresceu muito rápido, na verdade, e o profile de development que deveria ser um profile ágil e fácil de subir pra gente começar a identificar os features, testar e depois levar pra produção ele já tá um profile muito complexo, né? Muito acoplado a várias coisas, como Key Cloak, como MySQL, como Google Cloud Storage, como Rabbit e às vezes a gente só quer desenvolver uma feature e fazer um teste ali em memória mesmo pra ver se tá funcionando ou não e não tá permitindo com que a gente faça isso, né? Então, nesse módulo, a gente vai organizar melhor o ambiente eu estou criando um ambiente novo chamado de Sandbox, que vai ser basicamente o que a gente conhece como development hoje e o que a gente conhece como development hoje vai se tornar totalmente em memória e assim vai ficar fácil então, desenvolvimento tudo em memória, vai ser rápido subir a aplicação no IntelliJ, testar aquilo que a gente tem que testar e quando a gente precisa de um teste mais extensivo, mais de ponta a ponta, a gente tem esse profile Sandbox que vai se integrar a todos os containers, né? E junto disso, a gente também vai refatorar um pouquinho a parte dos Docker Composes porque no próximo módulo, quando a gente introduzir Elastic Stack, ele vai ser um outro Docker Compose então tá ficando muita coisa e eu vou separar tudo numa pastinha Sandbox, vai ficar muito organizado a gente vai fazer os volumes adequados pra ter persistência da informação e não ser totalmente efêmero então tem bastante coisa, vai ser muito legal, espero que vocês gostem, vamos pro hands-on!

---

← [Suporte ao security nos testes](../m32-autenticacao-com-keycloak/f330-m32-a08-suporte-ao-security-nos-testes.md) · [Configurando o profile sandbox para da aplicação](../m33-ambiente-sandbox/f330-m33-a02-configurando-o-profile-sandbox-para-da-aplicacao.md) →
