---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Domain category"
aula: 15
titulo: "Usar trait nas entidades"
duracao: "03:02"
status: transcrita
conteudo_id: 10823
video_id: "6c060d98-b14d-42ac-aa83-ca8d05d984ab"
temas: []
---

# Usar trait nas entidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Domain category](f339-m05-domain-category.md)

← [Tdd e atualizar a entidade](../m05-domain-category/f339-m05-a14-tdd-e-atualizar-a-entidade.md) · [Boas-vindas a camada de aplicação](../m06-category-application/f339-m06-a01-boas-vindas-a-camada-de-aplicacao.md) →

## Transcrição

**[00:00]** Agora, pensando em algo a longo prazo, vamos avaliar a nossa entidade e categoria. Ela tem coisas respectivas que só fazem interesse a ela, tudo ok, coisas que a gente pode reaproveitar, no caso nosso objeto de valor, a gente colocou ele em 2 elevadas dentro de SeedWorks, que é coisa que a gente pode reaproveitar. Ok, porém tem mais coisas que a gente vai aproveitar em outros lugares, nosso próprio Domain Validation, a gente já colocou dentro de SeedWorks que eu vou aproveitar. O que mais que eu vou aproveitar, ou seja, outras entidades também terão os mesmos comportamentos, a gente vai ter esse Getter, vou precisar ter esse Getter lá, vamos ter também esse CreateAt, porque todas as nossas entidades vão ter esse CreateAt, o Id, porque toda a entidade tem um Id, Activate, Disable é algo específico daqui, o Update também e o Validate também é específico daqui, por isso que o Validate é um método privado.

**[00:51]** Então esses 3 carinhas aqui eu vou ter em todas as nossas entidades, o que o PHP, especificamente o PHP é o que permite fazer, poucas linguagens tem isso, pelo menos nesse nível aqui, que é a nossa extensão horizontal. Trabalhar com Trade, como é algo que eu vou reaproveitar, não só nesse nosso domínio, mas em todos, eu vou vir aqui então, dentro de Core, SeedWorks, nós temos aqui nossos Domains, e eu vou criar um novo Diretório, um novo Folder, chamado Trades, eu vou criar uma Trade para ter isso, essa Trade eu posso dar um nome bem legal, por exemplo, normalmente se chama de Methods, MethodsMagics, são os métodos mágicos que eu vou utilizar, em vez de chamar de Getters, eu vou colocar o sufixo trade.php, vamos criar essa Trade, só para ter aqueles métodos lá, ou seja, aqueles recursos que eu posso reaproveitar, aqui no Namespace, Namespace é Core, SeedWorks, aqui dentro do Domain, nós temos nossas Trades, certo?

**[01:57]** O nome dessa Trade é MethodsMagicsTrade, Trade, MethodsMagicsTrade, Trade criada, o que eu faço? Eu dou um CTRL X nisso daqui, CTRL X em tudo isso, colo aqui, perfeito? Aqui, se eu rodar agora o nosso teste, vai falhar, tem que falhar mesmo, falhou, uma série de erros, e agora o que a gente faz? Eu venho aqui e uso aquela Trade, e toda a entidade que eu criar, utiliza a mesma Trade, MethodsMagicsTrade, rodo o teste de novo, e passou, porém agora a gente criou uma maneira onde eu posso reaproveitar esses recursos que são, teoricamente, não teoricamente, mas são recursos que eu vou reaproveitar em todas as nossas entidades, então a gente fez uma refatoração aí bem interessante, e deu uma enxugada também na nossa entidade, e ficou agora coisas que é apenas específico dela, e a leitura dessa nossa Clássica é melhor.

**[03:00]** Então é isso aí, e bora pra nossa próxima aula.

---

← [Tdd e atualizar a entidade](../m05-domain-category/f339-m05-a14-tdd-e-atualizar-a-entidade.md) · [Boas-vindas a camada de aplicação](../m06-category-application/f339-m06-a01-boas-vindas-a-camada-de-aplicacao.md) →
