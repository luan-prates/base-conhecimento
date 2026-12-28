---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Smart Routing e segurança"
aula: 8
titulo: "Autorização baseada em contexto"
duracao: "04:25"
status: transcrita
conteudo_id: 16253
video_id: "47879819-35e6-4614-93c2-b67a6ef3f345"
temas: []
---

# Autorização baseada em contexto

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Smart Routing e segurança](f408-m04-smart-routing-e-seguranca.md)

← [Autenticação em API Gateway](../m04-smart-routing-e-seguranca/f408-m04-a07-autenticacao-em-api-gateway.md) · [Politicas de acesso](../m04-smart-routing-e-seguranca/f408-m04-a09-politicas-de-acesso.md) →

## Transcrição

**[00:00]** Agora falando sobre o fluxo de autorização, o primeiro modelo que a gente tem é o RBAC. Então basicamente é um modelo onde você tem o perfil e o perfil tem uma série de permissões. Talvez uma analogia aqui com a AWS seria mais ou menos a relação ali das roles, que é o que as nossas aplicações ou usuários assumem, né, dentro do contexto da conta AWS. Associadas a roles, você tem as policies, né, que são talvez as políticas e dentro das políticas você tem as ações, né, mais ou menos uma relação do que a gente tem aqui com a RBAC, né, e aí as vantagens que a gente tem aqui é sim RBAC. E aí as vantagens que a gente tem aqui é a simplicidade na gestão de permissões.

**[00:49]** A gente consegue ter um controle maior do list de privilégios nesse contexto, que é a segurança com o menor privilégio. É mais fácil de auditar. É mais fácil da gente delegar e governar. E é ideal para sistemas multi-usuários com perfis distintos, mas com perfis claros. Depois a gente tem um modelo do ABAC, que é o Attributed Based Access Control, então geralmente ele é um sistema mais dinâmico, ele pode olhar para uma cliente usuária onde você tem uma série de atributos ali, além da role que aquele usuário tem, além da função que ele tem, e aí você pode fazer um controle de acesso em cima desses atributos.

**[01:39]** Ele é uma autorização baseada em contexto real, então, às vezes vai retornar ali, por exemplo, eu sou um usuário admin, mas eu sou do departamento do RH, então, se eu sou admin, mas estou no departamento do RH, eu não posso usar, por exemplo, APIs que estão relacionadas ao departamento financeiro, por exemplo, ou se eu sou um usuário admin, sou do departamento financeiro, mas estou acessando num horário que não é autorizado, ou seja, que ele é fora do horário comercial, eu poderia talvez olhar esse atributo que está me trazendo a informação do horário de onde esse usuário está acessando.

**[02:25]** Enfim, dá para trabalhar várias coisas nesse sentido. Então, ele é mais flexível, ele é mais granular, ele é ideal para arquitetura zero-thrust e também para microserviços. Ele tem menos dependência com perfis fixos e ele pode ser complementar ao RBAC. Você pode acabar agregando mais contexto para a sua decisão de autorização. E aí, quando a gente vinha já falando um pouco sobre autorização contextual, ele não é muito diferente do ABAC, se parar para analisar, talvez é uma, é a forma como a gente usa o ABAC ali naquele contexto de autorização. Então, ele é um modelo de controle de acesso que a decisão de autorização não é exatamente estática, mas sim ela é avaliada dinamicamente no momento da requisição, com base em informações do contexto em tempo real.

**[03:18]** Então, além de você trazer coisas que é, talvez, departamento que o usuário atua, coisas que é talvez departamento que o usuário atua, alguma coisa desse sentido, que como exemplos aqui de variáveis que podem ser consideradas que já estão ali no claim do JWT, que é a identidade do usuário, o horário da requisição, localização geográfica, IP de origem, então se o IP daquele usuário não é da rede interna daquela empresa, você não pode autorizar o acesso àquela API, por exemplo. O tipo de dispositivo que o usuário está acessando, ou a acessibilidade do recurso que está sendo acessado, enfim, acho que é sem limites a forma que a gente pode fazer o controle de acesso aqui.

**[04:04]** E por que usar? Sup É sem limites, né? A forma que a gente pode fazer o controle de acesso aqui. E por que usar? Suporta revogação em tempo real, porque você está acessando atributos que são mais dinâmicos, né? Suporta políticas sazonais ou por local. Suporta restrições de uso com base também no risco, né?

---

← [Autenticação em API Gateway](../m04-smart-routing-e-seguranca/f408-m04-a07-autenticacao-em-api-gateway.md) · [Politicas de acesso](../m04-smart-routing-e-seguranca/f408-m04-a09-politicas-de-acesso.md) →
