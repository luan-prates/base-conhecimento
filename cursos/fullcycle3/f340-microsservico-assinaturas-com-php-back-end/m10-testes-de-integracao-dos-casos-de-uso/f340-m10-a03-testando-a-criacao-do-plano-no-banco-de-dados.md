---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 3
titulo: "Testando a criação do plano no banco de dados"
duracao: "03:52"
status: transcrita
conteudo_id: 13260
video_id: "b6397e2a-8891-4194-9408-dca3aedec0fe"
temas: []
---

# Testando a criação do plano no banco de dados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Trabalhando com inversão de dependências](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a02-trabalhando-com-inversao-de-dependencias.md) · [Teste de integração no caso de uso de deletar um plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a04-teste-de-integracao-no-caso-de-uso-de-deletar-um.md) →

## Transcrição

**[00:00]** Vamos continuar os nossos testes, então o que a gente tem que fazer agora? A gente tem que o nosso... a validação valideu o tipo de retorno, então ele vai retornar de acordo com o nosso feature, vamos poder até validar aqui o valor que o retorno está batendo, porque por exemplo, se eu venho aqui, só para exemplificar um case, então aqui ó, a gente está passando os valores certinhos, mas se eu por exemplo, venho aqui nessa entidade e manipulo isso, embora aqui esteja bem implementadinho, mas para que eventualmente eu criesse esse New Output Planned To passando o valor em válido, não é um cenário muito real, mas eventualmente pode acontecer, vai que cai um cara aqui que tem um nível de sonoridade bem baixa e ele quer simplesmente fazer por conta própria, enfim, mudar os padrões, então eventualmente pode acontecer, a gente pode sim validar valor por valor se eu quiser, para verificar se o valor está realmente batendo, vamos passar aqui o response name, no caso aqui vamos dar um de outra saída, bate com este name aqui, e o efeito de descrição também bate com este aqui, vamos validar aqui, passando bonitinho, maravilha, o que mais que eu posso verificar agora?

**[01:20]** Posso fazer uma acertação no database agora, acerte database, pass, então eu passo o nome do nosso database, nossa tabela, pass, aí eu verifico se o nome está batendo e se a description também está batendo, se eventualmente o valor for violado ali no caminho, seja na nossa camada do use case ou na camada de baixo, a gente pega essa violação, bota aqui de novo e voilá, passando bonitinho também, então, com isso a gente conseguiu validar que o retorno está certinho, aqui mais que eu posso validar aqui também, é super importante, como a gente está criando, como eu criei, a minha entidade me devolveu um id, e depois foi persistido e a gente retornou esse valor, então preciso verificar também se retornou um id, ou seja, se o valor é diferente ou não, não sei exatamente qual foi o id, já que eu criei um novo, então ele vai criar de forma aleatória, então pode ser que um expect, eu vou fazer até aqui, passo um expect, no caso eu pego o nosso response id, e eu falo, não pode ser NULL, NOT, SUB, NULL, então esse valor tem que existir, aqui eu rodo os testes de novo, continuo passando, a gente poderia até verificar se ele é do tipo id, mas aqui já está ok, poderia verificar se é um string, não vai ser um tipo id porque ali a gente estava trabalhando com um string no próprio GTO, a gente lida com um id do

**[03:02]** tipo string e está tudo bem, está tendo muito bem, eu precisaria trabalhar com um velho objeto do tipo id aqui, sinceramente não, fica até mais simples trabalhar dessa forma aqui, já que o GTO é simplesmente um objeto burro para a gente transferir dados de um lado para o outro, então ele é para fazer essa comunicação, eu pego um dado do meu controller, jogo aqui no meu use case, mando esse dado para o repositório, mando isso para a minha entidade, para a minha entidade não, mas mando para todas as minhas camadas, para as entregações, e é isso, então com isso a gente terminou o nosso primeiro teste, veja que foi um pouco complexo no sentido de ter muitos detalhes, de ter que fazer o bind, coisa que a gente não tinha feito, mas no geral é isso aqui, e os próximos testes vai ser bem mais fácil de fazer, então é isso aí e bora continuar.

---

← [Trabalhando com inversão de dependências](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a02-trabalhando-com-inversao-de-dependencias.md) · [Teste de integração no caso de uso de deletar um plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a04-teste-de-integracao-no-caso-de-uso-de-deletar-um.md) →
