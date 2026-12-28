---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Plan"
aula: 5
titulo: "Criando os gateways de account e plan"
duracao: "04:31"
status: transcrita
conteudo_id: 12883
video_id: "35386f9b-570e-4768-9f82-197f7ae90f7e"
temas: []
---

# Criando os gateways de account e plan

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Plan](f335-m04-agregado-plan.md)

← [Utilizando auto increment como identifier do agregado](../m04-agregado-plan/f335-m04-a04-utilizando-auto-increment-como-identifier-do.md) · [Testes da entidade subscription](../m05-agregado-subscription/f335-m05-a01-testes-da-entidade-subscription.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, agora que a gente já tem o nosso plano... Nossa, agora que eu reparei... O monetary amount ficou no lugar equivocado, tá? Então eu vou colocar um... Um package novo aqui, que vai ser, por exemplo, money... E aí eu vou mover o money... Ou então... Ou money, ou monetary, tanto faz. Então eu vou colocar aqui dentro de money... Inclusive, esse nome eu acho... Pô, eu tenho achado ele até muito grande, né? Monetary amount... A gente pode até reduzir pra money, tá?

**[00:48]** Acho que vai ficar até um pouco mais... Mais semântico assim, mais fácil, né? Então, account, person, plan... Acho que a gente nem fez teste pra ele... Mas vou deixar ele aqui, beleza. Então, renomeamos pra money aqui, vamos deixar ele mais curtinho... Aqui no plan, né? Fica menor, então tá bom. O que a gente vai fazer na aula de hoje, na verdade? Acabei desvirtuando aqui por ver esse equívoco. Mas a gente vai criar o gateway do plano, né? Então, plan... Gateway... Interface aqui... O que a gente vai ter? Optional, né? De plan... Então, ó... Plan of id...

**[01:34]** Final plan id... Unid... Beleza... O que mais? A gente vai ter aqui... O list, né? Um listado de plan... All plans... E aí até pode ter uma query aqui, mas é difícil, né? Quando a gente quer listar os planos, é difícil usar a query. A gente vai ter o... O nextid... Vamos fazer o hook de nextid... Apesar de a gente saber que ele vai retornar sempre o empty, né? Mas vai que... Precise mudar a implementação, pelo menos a gente já tá suportando na interface. Vamos precisar de um...

**[02:20]** Save... Então aqui, ó... Save... E também... Não sei se a gente de fato vai precisar desse cara... Acho que a gente não vai acabar precisando, mas de qualquer forma vamos colocar aqui, ó... Exists... Plan of id... Então... Plan id... Unid aqui... Beleza, e é tudo isso aqui que a gente vai precisar. Esse aqui é um... Recebe um... Plan... Bacana. Então, é isso. Feito o gateway, mudamos aqui o... O cara pra money...

**[03:06]** Money, money... E, por enquanto... É só... Na verdade a gente até pode já criar o account gateway aqui também, né? Vamos aproveitar que a gente já tá nessa... A gente já cria os dois gateways. Então, eu vou dar um alt insert aqui... Account gateway... E a gente vai ter basicamente... Optional... De account... Account of id... Receber um account id... Id aqui... A gente vai ter também o next, né? Então, account id... Next... Id...

**[03:52]** A gente vai ter o... Basicamente... O save... Account... Save... Account... Unaccount... Basicamente, é isso. Até poderíamos ter um listar todos aqui, mas... A gente não vai usar. Não vai fazer muito sentido. Por umas rotas internas, né? Pra algum becosse, etc... Mas, não vai fazer muito sentido aqui pro nosso... Para o nosso... Microserviço agora. Bacana? Então, é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Utilizando auto increment como identifier do agregado](../m04-agregado-plan/f335-m04-a04-utilizando-auto-increment-como-identifier-do.md) · [Testes da entidade subscription](../m05-agregado-subscription/f335-m05-a01-testes-da-entidade-subscription.md) →
