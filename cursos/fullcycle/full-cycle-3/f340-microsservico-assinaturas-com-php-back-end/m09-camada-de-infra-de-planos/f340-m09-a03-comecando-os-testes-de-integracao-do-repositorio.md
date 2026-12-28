---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 3
titulo: "Começando os testes de integração do repositório"
duracao: "10:54"
status: transcrita
conteudo_id: 13088
video_id: "e4ca093c-252c-4d85-a2b8-f87e669cf8b8"
temas: []
---

# Começando os testes de integração do repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Implementando a interface do repositório](../m09-camada-de-infra-de-planos/f340-m09-a02-implementando-a-interface-do-repositorio.md) · [Corrigindo erros de migrations nos testes com pest php](../m09-camada-de-infra-de-planos/f340-m09-a04-corrigindo-erros-de-migrations-nos-testes-com.md) →

## Transcrição

**[00:00]** Então agora vamos começar efetivamente a chegar aos nossos testes de integração. Pra ser sincero, o teste de integração é algo bem legal de fazer. Identity Tests, Identity Feature, Identity Feature. Eu vou começar testando exclusivamente o repositório, ver o comportamento dele. Por enquanto eu vou testar, por exemplo, entre o repositório e os métodos dele. Eu poderia testar o Use Case pra ver se está a comunicação. Então eu posso fazer de mão dupla. Eu posso fazer o repositório especificamente, que é o que eu vou fazer. Ou eu poderia fazer já, inclusive eu vou fazer isso também, o repositório mais o Use Case. Então é isso, bora lá. Aqui é um novo diretório. Caderno de App. Eu vou passar exatamente o péfalo do nosso repositório.

**[00:45]** Repositórios. Aqui a gente tem o Eloquent. Aliás, eu não vou pescar qual que é o rm não. Repositório. Teste. Não esqueça esse sufixo teste. Beleza. Porque a gente gosta de começar a brincadeira. Então, o primeiro teste que eu vou fazer. Vou abrir aqui o nosso repositório. Repositório. Eu vou testar esse método Insert. Vamos começar brincadeirando nele. Vou criar um com teste. Posso criar com teste, com it, tanto faz. Insert.

**[01:33]** Base. Então, o que a gente faz? Cria um novo repositório. Repositório. Vou pegar a nossa class mesmo. Eu posso verificar... O que eu poderia fazer aqui? Se fosse um unit test, eu poderia verificar se ele está estendendo a interface. Então, aqui eu posso verificar se ele está implementando a interface. Então... Expect. Vou verificar se esse carinha. Instance off. Está na nossa interface. Repositório.

**[02:20]** Interface. Beleza. Então, estou verificando se ele se endeu dessa interface. Para rodar todos os testes. Composer. Check. Ele já faz aquele health check ali. Corrige os arquivos que estiver com g. Aplicando o pinte. E rodou todos os testes. Então, aqui já dá o nosso primeiro erro. Eu posso dar um teste específico nesse cara. Então, aqui. Vou colocar um PHP item. Teste. Roda todos os testes também. Dá na mesma. Agora que roda apenas os testes. Mas aqui eu posso especificar qual class. Então, tem de testes. Feature. Tem de app. Repositório. Aí. Roda apenas esse teste aqui. Está rodando aqui. Veja que está indefinido. Nossa. Instance off. Ok.

**[03:07]** Instance off. Ainda está falando aqui. Está indefinido. Vou conferir aqui na doc do test. Aqui é to be instance off. Assim. Porque no PHP 11 é simplesmente instance off. Perfeito. Então, veja aqui. Ele já está acertando. Ou seja. Ele acendeu a nossa interface. Importante. Implementou a interface. Vou deixar esses specs lá para trás. Então, agora. Eu vou pegar esse repositório. E. A gente tem o nosso arrange. Agora a gente faz a nossa action. E aqui tem o expect. O assert.

**[03:53]** Repositório. A gente tem o método insert. Nesse método insert. A gente tem que passar um objeto de plano. Vamos passar aqui. Não tem problema agora a gente criar o plano aqui. Se abrir o plan. Lembrando que o plano. Se você tiver o plano também do model. Que a gente vai ver depois. Tem que tomar cuidado qual que você importou. Então, plano. Aqui no plano a gente passa as informações que eu preciso passar. No caso do plano eu passo o nome. Test. Teste. O que mais a gente tem no plano? Description. Se tem mais alguma coisa que eu precise passar.

**[04:42]** Nome, Description e o ID. Então, apenas é isso que eu preciso passar. O nome e Description. Então, está ok. O ID ele vai gerar para mim. Então, eu passo esse plano aqui para lá. Beleza? E o que ele me devolve? Ele me devolve um plano. Eu vou chamar de Entity. Ele me devolve a entidade. No caso que a gente está em Entity. Ele me devolve essa própria Entity. Beleza, agora simplesmente fazer as nossas sessões. Primeira sessão que eu vou fazer. Eu posso bater no banco de dados e verificar se realmente persistiu isso. Olha que legal. Posso aqui fazer um Expect. No caso aqui o Laravel tem esse teste específico do Laravel. Assert Database Has. Aí eu falo qual tabela. No caso é a tabela de planos. Vou verificar se essa tabela de planos contém um plano.

**[05:30]** Por enquanto, eu posso passar aqui todas as colunas. Ou eu posso passar coluna por coluna. Vou verificar se tem um plano cujo ID bate com o Entity ID. Apenas esse teste por enquanto. Vou vir aqui. Vou fazer esse teste e vamos ver. Olha, não passou. Por que? Não foi implementado. Verdade, porque realmente foi um Except. Obviamente não vai persistir. Então, agora o que a gente faz? Eu venho aqui e persisto isso no banco. Então, para persistir isso aqui no banco, eu tenho que ir no nosso Model. Model. Nosso Model de plano. Eu já vou lá no nosso Model de plano.

**[06:17]** Agora o Model. Aqui no nosso Model de plano. Eu já vou criar o nosso Fillable. Selected. Fillable. No Fillable a gente tem o nome. E eu tenho a Description. Eu vou ter também o ID. O ID aqui antes. Precisa. Nosso plano está definido. E a partir desse plano, aqui eu posso utilizar ele. Vou colocar aqui um consultor. Public Function. Script. Eu vou injetar o nosso plano. Então eu faço um. Selected. Plano. Agora o plano do Model. A de.

**[07:05]** Model. Beleza. Então a gente declara que é o nosso Model. Beleza. E agora para persistir. Eu faço um. This. Model. Create. E aqui no Create. Eu posso pegar, eu passo um Array. Mas eu posso converter esse cara aqui para um Array. Fazer um Casting dele. Deixa eu ver se isso vai dar certo. Array. Beleza. E agora só falta retornar o nosso plano. Então Return. Aí o plano. Eu posso simplesmente retornar o próprio plano que eu recebi. Por enquanto eu vou fazer assim só para passar.

**[07:51]** E depois a gente vai refatorando aqui. Aqui está dando erro agora. Nosso plano repositório. Porque eu preciso passar ali o nosso Model. Beleza. Temos o nosso Model. Então eu preciso passar ele ali. Posso pegar aqui o nosso Model. Deixa eu cortar ele aqui também. Corta aqui o nosso Model. E aqui eu faço um New Model. Ok. Modo aqui de novo. Opa. Modo o teste de novo. Agora já está caminhando. Não tentou inserir aqui. Não tentou inserir o Plane. Não tentou inserir aqui.

**[08:37]** Não tentou inserir o Plane. Created. Updated. Os valores. Olha só. Veja que não inseriu. Não tentou inserir. Legal para a gente entender. Não inseriu. Inseriu apenas esses valores. Não passou pelo nosso Fillable. Deixa eu ver se meu Fillable ficou certinho. Plane. Fillable. E de Name Description. Beleza. E a gente pode dar um dedo nisso. Para ver o que tem aqui. Para entender. Aqui. Fazendo o Caching certinho. Entre aspas. Porque a propriedade ali. Então o que eu vou fazer?

**[09:24]** Eu não vou passar a fazer esse Caching dessa forma. Eu poderia ter um método chamado, por exemplo, True Array lá na nossa entidade. Que retorna os dados em formato de Array. Seria uma alternativa. Create. Name. Plane. Name. Não tem Price. Description. Deixa eu completar. Description. E eu tenho um Id. Id. Plane. Id. Id que eu retorno através do método Id. Beleza. Então basicamente é isso. Voltar aqui de novo. Já está indo. O pg aqui está tentando inserir no banco de dados SQL.

**[10:11]** O nosso pgSQL. Então tem uma coisa errada aqui no teste. Então no teste também. O que eu vou fazer? Eu vou deixar isso aqui para a próxima aula. Essa configuração. Porque aqui no nosso teste. Ele está pegando aqui. O nosso Connection. Ele não está pegando o SQLite. Então só para finalizar aqui. Depois a gente termina. O nosso DB Connector vai pegar o SQLite. E o banco de dados em memória. Assim. Ele não tenta inserir no Postgres. E agora a gente vai simplesmente validar. Entender o porquê que. Está dando esse erro aqui. Mas basicamente é porque também a gente não rodou os Migrations. Faltou uma configuraçãozinha no teste. Então a gente continua essa configuração. Na nossa próxima aula. É isso aí. E bora continuar.

---

← [Implementando a interface do repositório](../m09-camada-de-infra-de-planos/f340-m09-a02-implementando-a-interface-do-repositorio.md) · [Corrigindo erros de migrations nos testes com pest php](../m09-camada-de-infra-de-planos/f340-m09-a04-corrigindo-erros-de-migrations-nos-testes-com.md) →
