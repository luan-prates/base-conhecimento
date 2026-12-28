---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 1
titulo: "Boas vindas a camada de aplicação use cases"
duracao: "01:32"
status: transcrita
conteudo_id: 12785
video_id: "4312e112-50dc-4459-b539-e3d9cf75fe19"
temas: []
---

# Boas vindas a camada de aplicação use cases

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Corrigindo o namespace da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a09-corrigindo-o-namespace-da-entidade.md) · [TDD criar o caso de uso e teste de recuperar plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a02-tdd-criar-o-caso-de-uso-e-teste-de-recuperar-plano.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vinda, seja muito bem-vinda. Neste capítulo, a gente vai entrar agora nos nossos use cases, ou camadas de application, como você quiser chamar. É justamente a forma como a gente vai orquestrar o nosso domínio. Então, o use case é justamente para isso. O use case tem uma responsabilidade bem simples, que basicamente ele orquestra o domínio e faz a ponte entre o domínio e o repositório. É justamente nessa camada que nós vamos trabalhar agora. A gente vai respeitar bastante os princípios aqui da Clean Code e da Clean Architecture. Justamente por uma camada não invadir o que é da outra. Por exemplo, nessa camada eu posso ter acesso à camada de cima, que é justamente a camada de Domain, sem erro algum, posso fazer isso. Mas, eu não posso, de forma alguma, ter ideia da minha camada de repositório, da minha camada de baixo, das camadas que, basicamente, é ali onde a gente chama de Gators, Presenters, dispositivos, bancos de dados. Enfim, eu não posso ter ideia do que tem implementado lá. Então, por isso, até mesmo por questão de estratégia, para realmente entender toda essa dinâmica, a gente nesse momento não vai ter ideia nem de que framework eu vou utilizar. Então, a gente tem já a nossa interface do domínio. Com base nessa interface, eu vou garantir essa comunicação com a camada de cima e a camada de baixo e, especialmente, sem nenhuma camada violar os princípios da outra. Trabalhando exatamente como a gente tem que trabalhar em Domain Drill Design combinado com Clean Architecture. Então, é isso aí e bora ver na prática como funciona.

---

← [Corrigindo o namespace da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a09-corrigindo-o-namespace-da-entidade.md) · [TDD criar o caso de uso e teste de recuperar plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a02-tdd-criar-o-caso-de-uso-e-teste-de-recuperar-plano.md) →
