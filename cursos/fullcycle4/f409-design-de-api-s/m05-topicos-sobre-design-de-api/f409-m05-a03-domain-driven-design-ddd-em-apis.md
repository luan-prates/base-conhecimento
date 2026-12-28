---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design de API's"
modulo: "Tópicos sobre design de API"
aula: 3
titulo: "Domain-Driven Design (DDD) em APIs"
duracao: "03:21"
status: transcrita
conteudo_id: 17030
video_id: "3b70fdf1-e99b-4356-8b54-c819365d3c6b"
temas: []
---

# Domain-Driven Design (DDD) em APIs

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design de API's](../f409-design-de-api-s.md) › [Tópicos sobre design de API](f409-m05-topicos-sobre-design-de-api.md)

← [Técnicas de otimização para Alto Throughput](../m05-topicos-sobre-design-de-api/f409-m05-a02-tecnicas-de-otimizacao-para-alto-throughput.md) · [Arquiteturas orientadas a recursos vs. capacidades](../m05-topicos-sobre-design-de-api/f409-m05-a04-arquiteturas-orientadas-a-recursos-vs-capacidades.md) →

## Transcrição

**[00:02]** Olá, pessoal. Então, agora a gente vai falar sobre DDD em APIs. Aqui é um exemplo rápido de como seria a utilização de um Domain Driven Design numa API. Então, a gente tem bounded context, a gente tem conceito de nomenclatura de linguagem, a gente tem o context mapping e a gente tem APIs que falam a linguagem do negócio. Aí que vem o conceito de DDD em APIs. Então, a gente tem o objetivo de criar uma API que reflete domínio de negócio, que é o mais importante. Então, isso geralmente basicamente nos permite que define um limite claro de um domínio específico. Então separação clara de responsabilidade, a gente já viu também. Independência entre conceitos, contexto, não fazer um depender do outro, a gente viu bastante. E evolução independente. Então a gente tem um catalog context, ele tem produtos, categorias e inventory.

**[00:48]** Order Contacts, a gente tem Orders, Cards e Checkouts. Customer Contacts, a gente tem Customers, Profiles e Preferences. Então, a gente coloca o contexto com base no fluxo que a gente tá fazendo, tá? Isso cria uma facilidade muito maior da utilização da nossa API, tá? Então, a gente tem a linguagem do domínio, a gente consegue utilizar a linguagem do domínio nos endpoints. Então, ao invés de eu colocar a API e ver um EntitiesCollections, o que é EntitiesCollections? Não dá pra saber. A gente pode colocar a barra Products, barra Orders. Então, ao invés de eu colocar coisa genérica, AccountsTransactions, a gente coloca o nome do fluxo. E isso se a gente tem um fluxo todo por trás. Se acaso for um Resource e só um CRUD, a gente pode utilizar o ResourceOriented, que a gente viu, aí tudo bem. Mas se a gente coloca mais funcionalidades lá dentro, ou seja, não é só uma criação em um get de account, é bom a gente colocar o fluxo que aquele endpoint faz, tá? Por exemplo, um check em account money transfer, por exemplo.

**[01:45]** Então a gente tem APIs alinhadas com domínio, como elas seriam. A gente teria um barra product catalog, que a gente tem o itens, que a gente tem o pricing lá dentro. A gente poderia ter o customer profiles, que tem o preference lá dentro, tem o histórico lá dentro. A gente pode ter um sales opportunities, que tem o quotes, status e timeline lá dentro. Então eu sei a funcionalidade que eu busco dentro daquele domínio, daquele endpoint. Isso cria uma facilidade de utilização muito grande, fica muito legal. Então, a gente tem a estratégia de context mapping para fazer esse mapeamento de contexto, onde a gente tem um contexto que serve o outro, implementação para APIs específicas e, por exemplo, um inventário que serve as ordens. Então, a gente tem ordens dentro de inventário. A gente compartilha dados entre contextos, a gente mantém a ID consistente, por exemplo, o Customer ID entre orders e payment.

**[02:32]** Então, ao invés de eu ficar copiando as informações do Customer do usuário para dentro de várias tabelas, eu utilizo um ID único do meu usuário. E aquele ID representa o meu usuário, seja lá onde for dentro da minha aplicação. A gente pode ter um Anti-Corruption Layer que a gente protege o nosso sistema legado. Então, a gente consegue colocar adapters para poder proteger o nosso sistema e interconectar ela com uma API moderna, por exemplo. Então, a gente consegue fazer algumas estratégias para mapear contextos diferentes, principalmente quando a utilização de legado, que acaba sendo mais difícil. Então, esses são os formatos de DDD que a gente pode ter para mapear um contexto de domínio. Então, a gente já viu um pouquinho sobre o Resource Oriented. É bom a gente lembrar que isso também entra um pouquinho no conceito de DDD e fica legal na aplicação de APIs, beleza? Então, vejo vocês na próxima aula.

---

← [Técnicas de otimização para Alto Throughput](../m05-topicos-sobre-design-de-api/f409-m05-a02-tecnicas-de-otimizacao-para-alto-throughput.md) · [Arquiteturas orientadas a recursos vs. capacidades](../m05-topicos-sobre-design-de-api/f409-m05-a04-arquiteturas-orientadas-a-recursos-vs-capacidades.md) →
