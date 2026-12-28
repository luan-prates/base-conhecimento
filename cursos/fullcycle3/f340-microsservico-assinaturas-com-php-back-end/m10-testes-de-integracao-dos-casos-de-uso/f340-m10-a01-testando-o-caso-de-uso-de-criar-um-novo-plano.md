---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 1
titulo: "Testando o caso de uso de criar um novo plano"
duracao: "07:11"
status: transcrita
conteudo_id: 13258
video_id: "b7060f33-2113-4957-b7d5-ce9ac5115dcc"
temas: []
---

# Testando o caso de uso de criar um novo plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Refatorar mover a interface de paginação](../m09-camada-de-infra-de-planos/f340-m09-a24-refatorar-mover-a-interface-de-paginacao.md) · [Trabalhando com inversão de dependências](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a02-trabalhando-com-inversao-de-dependencias.md) →

## Transcrição

**[00:00]** Continuando, o que a gente tem que fazer? Ainda tem muitos recursos para implementar, tem a parte da infra, especificamente do controller, onde seria a camada final de apresentação para o usuário, quando a gente criar o nosso API REST. Acho que essa parte eu vou deixar para o último, vou pôr em outros módulos, depois a gente faz tudo isso de uma vez com uma estratégia bem legal, bem simples. E agora o que a gente pode fazer para encerrar essa parte que toca o terror nas próximas partes, ou seja, ser mais produtivo. Então a gente está provando muitos bits aqui. Então, a gente tem que testar agora os nossos use cases. Eu acho de extrema importância testar o use case, porque eu passei um valor para o meu use case, beleza. Então, passei o valor para esse use case, o valor que foi persistido no banco é aquele valor que eu passei, ou esse valor foi adulterado no caminho, ou seja, lá na minha infra, no meu repositório, por algum motivo, esse valor sofreu alguma modificação. Então, a gente pode e deve validar isso a partir de agora. Então, aqui vamos começar aqui, por ordem. Vou começar por esse aqui, createPlanUseCase. Não controlo sem ele aqui, o meu nome. Então, posso ir aqui dentro de testes, eu vou criar manualmente mesmo. Dentro de testes, aqui dentro a gente pode criar uma nova pastinha SourceCore ou simplesmente Core. Aqui a gente coloca o nome do nosso recurso, caso plano, conforme a gente tem a estrutura ali. Dentro de plano, a gente tem o nosso application e dentro de application a gente tem o nosso use case. Vou chamar de createPlanUseCaseTest. Não vou colocar nenhum

**[01:47]** nesse teste, já que é um teste de integração. Maravilha. Como essa vai ser a nossa estrutura. E aqui a gente pode começar a brincadeira. Vou delegar o lado, pra gente ir entendendo o que tem que fazer. Ele já está implementado, então basicamente o que a gente faz aqui, eu chamo o nosso metasql, a gente já fez toda essa implementação, tudo bonitinho. Passando o nosso DTO e valida depois, se o que retornou está ok e especialmente o que está no banco de dados também está ok. Teste, aqui na descrição, show createPlan, ok. Beleza, então o que eu vou fazer? Eu posso criar o nosso use case, o nosso use case vai dar um erro agora porque, uma vez que eu criei ele espera um repositório interface, aí no caso aqui eu posso simplesmente fazer o bind, por exemplo, repositor, pra ficar mais fácil pra gente, pra não ter que passar a classe concreta do repositório. Poderia mockar, mas como é um teste de regressão eu não preciso fazer um mock. Vou usar aqui um nil, não é um nil, vou utilizar o helper app, pega o nosso interface, repositor interface, aí ele já faz o bind lá pra gente, uma vez que eu tenho o repositório, faço ele

**[03:32]** aqui, aqui já vai parar o erro, e agora a gente já pode chamar o nosso método execute, não importa o meu use case, agora aqui eu chamo o nosso execute, e no execute a gente tem que passar um DTO, que é o nosso createPlanDTO, então posso ver aqui, nil, createPlanDTO, quando faz, se eu quiser criar uma variável também, dá na mesma, e aqui a gente passa as informações, então eu vou passar aqui, aí se você quiser trabalhar com parâmetros e nomeados, pra ser mais explícito, o teu nome e a description. Beleza? Então aqui a gente tem a nossa action, pega aqui a nossa response, e agora é simplesmente começar as brincadeiras, então a primeira coisa que eu posso fazer aqui, é fazer a nossa primeira acertação, eu posso pegar aqui o nosso effect, o response, e aqui eu posso validar, poderia validar o retorno dele, só que a gente já tem isso indiretamente, mas eu posso aqui, to be instance of, e o que que esse cara retorna, execute, ele veja que retorna um OutputPlanDTO, OutputPlanDTO, com OutputPlan, não plans. Pronto? Então a gente tem nosso primeiro arrange, nosso expect, e nossa acertação, nosso AAA, então

**[05:12]** expect, action, e acertação, AAA, container, docker pose, containers, eu posso dar um PHP, acertação, está falhando aqui, repostar a interface, não é instanciável, beleza? Por que que não é instanciável? Se a gente olhar aqui, nossos providers, acabou no fim que eu não fiz o bind desse cara, e o que que a gente poderia fazer? Aqui, eu posso também simplesmente pegar a classe concreta, e ele faz o bind automaticamente de tudo que tem nele, eu também poderia ter feito esse createPlan aqui, utilizando esse próprio app, porque aí ele também faria o bind conforme tem que fazer, porque se a gente olhar aqui o nosso teste, só para demonstrar aqui, a gente fez o nosso teste desse cara aqui, aqui, a gente quando criou o nosso repositório, a gente passou no new model, então acabou no fim, a gente não fez nenhum tipo de bind, então o que que falta fazer? Fazer o bind, basicamente eu vou falar assim, quando tiver injetando esse cara aqui, esse cara aqui, quando tiver injetando essa interface, não injeta a interface, mas injeta uma classe

**[06:54]** concreta, então isso é algo muito importante, que faltou fazer, e a gente tem que fazer para funcionar justamente na última camada, a nossa camada do controller, que é a camada de infra final ali, onde tem um contato com o usuário, então é exatamente isso que a gente vai fazer na nossa próxima aula, isso aí, e bora continuar.

---

← [Refatorar mover a interface de paginação](../m09-camada-de-infra-de-planos/f340-m09-a24-refatorar-mover-a-interface-de-paginacao.md) · [Trabalhando com inversão de dependências](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a02-trabalhando-com-inversao-de-dependencias.md) →
