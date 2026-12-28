---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design de API's"
modulo: "Design Patterns e otimizações em APIs"
aula: 3
titulo: "Anti-patterns e como evitá-los"
duracao: "05:42"
status: transcrita
conteudo_id: 17025
video_id: "05ab2078-5cae-4022-a51f-13a16427e62f"
temas: []
---

# Anti-patterns e como evitá-los

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design de API's](../f409-design-de-api-s.md) › [Design Patterns e otimizações em APIs](f409-m04-design-patterns-e-otimizacoes-em-apis.md)

← [Patterns Avançados (CQRS, Idempotency e Contract First)](../m04-design-patterns-e-otimizacoes-em-apis/f409-m04-a02-patterns-avancados-cqrs-idempotency-e-contract.md) · [Técnicas de compressão e transferência](../m04-design-patterns-e-otimizacoes-em-apis/f409-m04-a04-tecnicas-de-compressao-e-transferencia.md) →

## Transcrição

**[00:01]** E aí pessoal! Então aqui a gente vai falar um pouquinho sobre anti-patterns e como evitá-los. Então introdução aos anti-patterns aqui. Então a gente viu um pouquinho de prática na última aula. A gente vai ver um pouquinho agora sobre a teoria. Então o que são anti-patterns aqui? É a definição basicamente sendo padrões de design que inicialmente parecem úteis, mas levam a problemas. E o impacto disso é a degradação de performance, manutenabilidade, escalabilidade, etc. O custo disso, você teria refatoração do sistema inteiro e refatorar sempre é um problema. Porque você, basicamente, ao invés de estar criando novas features, você está reescrevendo algo que já deveria ter sido escrito de forma correta e já deveria estar funcionando. Então você causa um problema gigante. e Prevenção, Identificação Precoce e Correção antes da Implementação. Então, antiperantes comuns em APIs corporativas, o primeiro deles é o Got Endpoint. É um endpoint que faz tudo, então é o Severino dos endpoints. É muito perigoso isso, porque você tem um endpoint que vai fazer tudo, então...

**[00:59]** Basicamente você tem um Create User que faz um monte de coisa. Ele cria o usuário, cria o endereço, cria isso, cria aquilo, vai na PayTal, vai na PayTal, atualiza o usuário pra isso, faz aquilo, envia evento, então faz um monte de coisa. Tem que tomar cuidado com esse tipo de Endpoint, tá? N mais um carry problem, que basicamente é múltiplas carries desnecessárias. Então eu vou e faço um for each dentro de users que faz uma busca dos posts do user, ao invés de utilizar uma relação de banco de dados que já me retorne isso no select, por exemplo. Ou então eu vou fazer uma busca que o usuário nem precisa e fazer um monte de carry que eu já precisava. Eu coloco um iq, por exemplo, eu envio que eu quero buscar os dados de mil usuários. Só que dos mil usuários eu tenho que fazer uma busca para cada dos posts. Então por isso é n mais 1. Então não vira mil, né? Vira cada um dos mil fazendo mais de uma requisição. Então vira um problema gigante. Isso quando é n mais 1, né? N mais 1 aqui nesse cenário de 1 sendo a constante, mas você pode acabar enviando um 4-8 que cada 4-8 faz umas 10 aquisições. Aí cria um problema que a gente demora 10, 15, 20 segundos, 1 minuto para retornar. É muito perigoso, tá? Tunneling through POST. Aqui nesse caso a gente tem um problema de usar POST para a operação GET. Aqui eu sei que tem alguns pontos que a gente pode ver que o POST é um GET, mas um GET que não deveria ser um POST. Eu já vi cenários que um GET precisava enviar um BODY. Aí usou POST porque o GET precisava de um BODY. Aí você fica meio que se perguntando, então por que era um GET?

**[02:25]** body sendo enviado no get então vira uma confusão e não faz tanto sentido porque você coloca um post dentro do body você coloca um action get aí vira um problema muito grande de tal que deveria ser muito esquisito isso então é tipo colocar um campo que é booleano só que ele pode ser nulo também aí tipo ué que que significa sabe então fica meio confuso Breaking Changes Silenciosas, então ali na madrugada você sobe uma versão 1.1 que antes usava User e dentro dele tinha Name e Email, agora você colocou User para ser First Name, Last Name e Email. E aí a pessoa que sempre usou Name não sabe o que está acontecendo, porque está retornando só metade da informação. Isso na verdade ela nem vai ter mais o Name porque mudou para First Name. Então isso daqui entra com aquilo que a gente falou de atualização de versão. Tomem muito cuidado para não quebrar quem já utiliza a versão anterior, tá?

**[03:17]** Chat APIs e Chunk APIs. Tanto uma API que faz muita requisição pequena, ou uma API que faz poucas requisições grandes. Dos dois jeitos é ruim, tá? Porque aí você tem um const user que faz um getUser, aí ele vai um getUserPost, aí ele vai um getUserComments, getUserProfile. Você fez quatro requisições para buscar todas as informações de um mesmo usuário. Então nesse caso é melhor usar um banco de dados relacional e fazer relação entre eles, fazer o join e fazer uma requisição só, mesmo que ela demore o join, porque você consegue cuidar com o index também, e você faz ali uma requisição só que busca tudo, não precisa fazer várias requisições. ou então um Chunk API, que no caso você faz poucas requisições, porém grandes. E aí, nesse caso, também depende do que tem aqui dentro. Nesse cenário que você juntou tudo num Join, é perfeito para um Chunk API, mas cuidado para não colocar um método que faz tudo também e virar um Golden Point, tá? Então, a gente tem que ali saber dosar o que a gente vai colocar dentro de cada método, beleza? Uma melhor abordagem seria o equilíbrio entre os dois, tá? O Tight Coupling, problema e solução aqui nesse caso, seria um acomplamento, tá?

**[04:23]** e basicamente então a hypermedia. Lembra na aula anterior que a gente retorna na resposta qual a URL que você tem que chamar quando dá sucesso? Então eu criei um job e ele me retorna qual URL eu tenho que chamar para pegar o status do job. Esse seria um bom cenário, por exemplo, um GraphQL para flexibilidade, versionamento de API bem feito, documentação clara e estável, tudo isso fica perfeito para você conseguir resolver esses problemas, acoplamento e assim por diante, tá? Então, uma checklist de prevenção aqui seria, antes de implementar, fazer um design review, muito bem feito, um pull request review, um merge request review, depende de como você chama, validação de performance, fazer um teste de benchmark, se possível, fazer teste de carga em desenvolvimento, consideração de escalabilidade, documentação clara.

**[05:09]** Durante o desenvolvimento, fazer teste unitário de integração, importante fazer a pirâmide de teste, code review regular, monitoramento de métrica e validação de contratos, muito importante caso você faça alteração neles. Após o deploy, monitoramento de performance, feedback dos consumidores se você tiver, ou então olhar logs, análise de log e interação baseada em dados, beleza? Então são alguns checklists que a gente consegue fazer pra validação desses dados e ter um dado, uma aplicação mais saudável, beleza? Então é isso aqui pra essa aula, então vejo vocês na próxima aula.

---

← [Patterns Avançados (CQRS, Idempotency e Contract First)](../m04-design-patterns-e-otimizacoes-em-apis/f409-m04-a02-patterns-avancados-cqrs-idempotency-e-contract.md) · [Técnicas de compressão e transferência](../m04-design-patterns-e-otimizacoes-em-apis/f409-m04-a04-tecnicas-de-compressao-e-transferencia.md) →
