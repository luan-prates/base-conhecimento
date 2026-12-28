---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validando a Entidade de Plano + TDD"
aula: 9
titulo: "Corrigindo o namespace da entidade"
duracao: "01:56"
status: transcrita
conteudo_id: 12784
video_id: "33f3bf49-471b-4b2c-9860-f56cb1e11072"
temas: []
---

# Corrigindo o namespace da entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validando a Entidade de Plano + TDD](f340-m06-validando-a-entidade-de-plano-tdd.md)

← [Implementar interface de paginação](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a08-implementar-interface-de-paginacao.md) · [Boas vindas a camada de aplicação use cases](../m07-camada-de-aplicacao-do-plano/f340-m07-a01-boas-vindas-a-camada-de-aplicacao-use-cases.md) →

## Transcrição

**[00:00]** Aqui eu vou usar a refatoração, embora opcional, acho interessante, porque aqui no nosso plano a gente define o nosso domínio e em um domínio eu posso eventualmente ter mais de uma entidade, posso ter várias coisas, posso ter um objeto de valor que faz dimensão apenas desse domínio ou a vários domínios, enfim, como eu posso ter várias entidades, vou criar uma paixão aqui dentro de Domain, chamada Entities, ou Entity, o nome tanto faz, é um nome diferente, vou rastrear esse plano para cá, uma vez que eu fiz isso vai quebrar todos os meus testes, tem que quebrar mesmo, atualiza aqui o namespace, a gente clica aqui e tem todas as entidades do nosso domínio de plano, vou rodar aqui meus testes, vamos aguardar que ele vai quebrar, veja que quebrou, perfeito, isso é o que tem que realmente acontecer, o teste é para garantir que se eu faço uma alteração ele vai garantir que as coisas continuam funcionando da forma como tem que ser, até o meu teste aqui eu posso mover também dentro de Entities para seguir a mesma estrutura, pego aqui e arrasto para cá, o meu plano está dando erro, porque o namespace agora não é mais este, agora é Entities Plano. Maravilha, corrigi aqui, se eventualmente tiver outro lugar a gente corrige também, modo test no para garantir que está tudo ok, pronto, essa é a importância do teste,

**[01:41]** pensa se a gente fizer uma alteração dessa sem o teste, eventualmente em outro lugar que estivesse utilizando a nossa mesma entidade, teria outros erros que a gente nem teria pegado, enfim, feito isso, a gente deu uma organizada um pouco melhor no nosso projeto, e bora continuar.

---

← [Implementar interface de paginação](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a08-implementar-interface-de-paginacao.md) · [Boas vindas a camada de aplicação use cases](../m07-camada-de-aplicacao-do-plano/f340-m07-a01-boas-vindas-a-camada-de-aplicacao-use-cases.md) →
