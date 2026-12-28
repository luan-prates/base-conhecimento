---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 13
titulo: "Teste de integração no caso de uso recuperar único plano"
duracao: "04:40"
status: transcrita
conteudo_id: 13270
video_id: "d5141330-9f22-4350-8560-1de80c4a20c5"
temas: []
---

# Teste de integração no caso de uso recuperar único plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Teste de integração no caso de uso de paginação testar filtros](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a12-teste-de-integracao-no-caso-de-uso-de-paginacao.md) · [Boas-vindas a modelagem das entidades](../m11-finalizando-as-entidades/f340-m11-a01-boas-vindas-a-modelagem-das-entidades.md) →

## Transcrição

**[00:00]** Continuando, agora o próximo user case, próximo e último na realidade, é este daqui, o getPlan Beleza? E vamos trabalhar nele Esse method findBind aqui é bem importante, porque ele garante, por exemplo, que quando não encontra registro, ele estoura no exception E novamente a gente tem que usar a sessão para isso E indiretamente outros recursos também utilizam isso mesmo, o findById Vamos pegar aqui o conteúdo de algum outro getAponto, por exemplo, esse aqui Não necessariamente esse, mas o teste Vamos testar primeiramente Testes Beleza?

**[00:59]** Eu vou pegar um outro aqui, por exemplo este E vamos pegar um outro que tenha mais coerência Edit Já temos dois testes que basicamente a gente vai precisar no nosso Então aqui vamos ter o nosso getPlan, userCase, postArticulate, tudo aquilo que eu não vou usar Show Return Então a gente criou um novo plano aqui No execute desse cara, a gente recebe o input PlannedTo Return new input PlannedTo Passando aqui o id Ok?

**[02:02]** Essa resposta tem que ser um output PlannedTo A gente valida os nomes É o nome aqui Pra ver se realmente eu estou no valor certo No name E a description Eu removo isso E está ok Nosso primeiro teste Eu vou testar apenas isso, de baixo daqui a pouco a gente refatora ele Passo um on Pega o teste Só dar apenas um teste aqui, que é o nosso GetPlan, userCase, teste A gente está passando certinho Está ok, está perfeito, é exatamente o que a gente precisa No segundo cenário, eu vou passar aqui um valor que não existe Nosso id, eu passo um takeId Id Então ele vai ser um IntNotFoundException Vamos ver o texto que eu não estou utilizando Aqui, e vamos ver Perfeito, vamos ver se está funcionando certinho Então com isso a gente também zerou o nosso último userCase Só pra encerrar aqui, deixa eu só comitar isso

**[03:48]** Teste E Vem aqui no terminal e dá um composerPinch ComposerCheck, foi justamente o comando que a gente criou ali O nome do alias que roda o pinch e depois roda o patch Veja que o pinch fez uma pequena correção ali, e rodou o patch para verificar se está tudo ok Deixa eu dar um refactor aqui Pronto, então com isso a gente zerou os testes de userCase Então é isso aí e bora continuar

---

← [Teste de integração no caso de uso de paginação testar filtros](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a12-teste-de-integracao-no-caso-de-uso-de-paginacao.md) · [Boas-vindas a modelagem das entidades](../m11-finalizando-as-entidades/f340-m11-a01-boas-vindas-a-modelagem-das-entidades.md) →
