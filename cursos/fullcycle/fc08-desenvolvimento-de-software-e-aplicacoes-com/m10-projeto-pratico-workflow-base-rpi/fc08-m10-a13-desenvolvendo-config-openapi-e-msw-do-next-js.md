---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 13
titulo: "Desenvolvendo config, openapi e msw do Next.js - parte 1"
duracao: "23:16"
status: transcrita
conteudo_id: 17951
video_id: "7ab10746-d0df-43a1-9800-c68ad7c76c5e"
temas: []
---

# Desenvolvendo config, openapi e msw do Next.js - parte 1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Criando skill guia de testes do Next.js](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a12-criando-skill-guia-de-testes-do-next-js.md) · [Desenvolvendo config, openapi e msw do Next.js - parte 2](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a14-desenvolvendo-config-openapi-e-msw-do-next-js.md) →

## Resumo da plataforma

### Separação da fundação em decisões independentes
Quando a preparação do front-end envolve variáveis de ambiente, contrato OpenAPI e base de MSW, juntar tudo em uma única decisão aumenta o risco de implementação inconsistente. A estratégia mais segura é quebrar o trabalho em decisões técnicas independentes, porque a IA tende a produzir resultados melhores quando o escopo é específico. Nesse fluxo, a triagem identifica que cada tema exige um `research` próprio: configuração de env, tipagem via OpenAPI e estrutura de mocking com MSW.

### Validação de variáveis de ambiente no Next.js
A fundação de env no Next.js precisa validar os valores no carregamento da aplicação e distinguir corretamente o que pode ser exposto ao browser. Variáveis públicas, como as prefixadas com `NEXT_PUBLIC_`, exigem cuidado porque uma definição incorreta pode vazar informação para o cliente. A escolha de uma biblioteca como Zod permite validar formato, obrigatoriedade e falhar cedo, reproduzindo no front-end a mesma disciplina já aplicada anteriormente no Nest.

### Pipeline de decisão e planejamento
Depois da decisão técnica, o fluxo segue com `planContext`, `planValidate`, `planResolve` e `planBuild`. O contexto consolida decisões herdadas, referências de bibliotecas e convenções relevantes; o resolve fecha pontos pendentes, como biblioteca de validação e estratégia de URL da API; o validate confirma o estado `clean` antes do build. Esse encadeamento reduz improviso na implementação e transforma escolhas arquiteturais em Step Implementations executáveis.

### Front-end runtime como área distinta
Nem toda lógica do front-end pertence à camada de componentes. Validação de env, configuração de cliente HTTP e outras regras operacionais se encaixam melhor em uma área de `front-end runtime`, separada do código focado em HTML e UI. Essa distinção ajuda a IA a localizar onde implementar lógica de aplicação que não é visual, evitando que decisões estruturais acabem misturadas com componentes.

### Step Implementations orientadas por escopo
Cada Step Implementation pode ser associada a uma área específica do projeto, como `application-logic-only` ou `front-end runtime`. Isso permite que a execução do `/implement` consulte apenas o contexto relevante para aquela mudança, em vez de percorrer todo o repositório sem critério. O resultado é uma implementação mais previsível, com mapa de dependências mais claro e menor chance de alterações fora do escopo.

### Documentação operacional no CLAUDE.md
Retomando a integração com o NestJS já estabelecida, a comunicação do Next.js com a API precisa ficar explícita na documentação operacional. Há dois caminhos principais: chamadas feitas por Client Components via browser e chamadas feitas no lado do servidor por route handlers ou server actions. Registrar isso no `CLAUDE.md` orienta futuras implementações e reduz ambiguidades sobre onde cada tipo de acesso à API deve acontecer.

### Tipagem do contrato OpenAPI no front-end
Com o OpenAPI JSON já disponível do lado do NestJS, o próximo passo é gerar tipos consumíveis no front-end para tipar chamadas HTTP do BFF ao back-end e também dos componentes ao BFF. A combinação `openapi-typescript` com `openapi-fetch` é adequada porque transforma o contrato em tipos estáticos e em um cliente alinhado ao schema. Isso reduz invenção de campos, força aderência aos payloads reais e melhora a segurança das integrações.

### Compartilhamento de contrato entre BFF e componentes
O contrato gerado a partir do OpenAPI não deve ficar preso a um único ponto de consumo. Uma layer de contrato compartilhada permite que BFF e componentes usem a mesma fonte de verdade para tipos de request e response. Essa organização evita divergência entre o que o componente espera e o que o BFF realmente encaminha ao NestJS.

### Limite de filesystem em ambiente com Docker
Quando o front-end roda isolado em container, ele não pode depender de acessar diretamente arquivos do projeto NestJS fora do seu boundary de filesystem. Por isso, a geração de tipos deve usar uma cópia local do OpenAPI JSON dentro do próprio projeto do Next.js, e não um caminho externo para o repositório do back-end. Essa decisão elimina falhas de build e de codegen causadas por isolamento entre containers.

### Preparação incremental do MSW
A base do MSW não precisa nascer completa para ser útil. O importante é deixar a infraestrutura pronta — handlers, pontos de extensão e organização da API fake — para que cada fase futura adicione os endpoints necessários. Retomando a estratégia de testes já definida anteriormente, isso permite que o front-end evolua com mocks aderentes ao contrato sem depender da API real do NestJS em cada etapa.

## Transcrição

**[00:00]** Nesta aula, nós vamos criar algumas coisas no projeto do FrontEnd que são necessárias para que a gente possa fazer a fase 2. Na verdade, até poderia estar em conjunto, mas não entra no escopo em si da fase 2. Como nós tivemos a fase 1 para o Nest, fizemos a preparação ali da organização das variáveis de ambiente e outras coisas correlacionadas, nós vamos fazer a mesma coisa para o FrontEnd. Nós vamos organizar variáveis de ambiente. A questão do OpenAPI, porque já temos aqui o OpenAPI JSON, mas agora precisamos fazer a integração no front-end. Eu quero trabalhar fortemente tipado, quero tipar as chamadas HTTP que vão acontecer e, por último, quero configurar a base do MSW para que a gente não tenha que fazer isso na fase 2. Então, ele já vai criar ali a base para entrar os handlers e tudo isso vai acabar sendo a API fake.

**[00:56]** Então, cada fase que vai entrando, ele vai atualizando, fazendo o mock dos endpoints da API. Poderíamos fazer isso de forma separada, enfim, aí vai de como que nós preferimos fazer esse desenvolvimento. Então, eu vou usar o barra decide, porque isso vai ser uma tarefa esporádica, e obviamente ele vai acabar falando para eu fazer um barra research, então eu quero adicionar uma base de configuração do... NextFrontEnd para organizar variáveis de ambiente, tipo como fizemos para o NestJS Project. Eu quero integrar OpenAPI com o NextFrontEnd, permitindo que o NextFrontEnd trabalhe fortemente tipado nas chamadas HTTP do BFF para o Nest.

**[01:45]** Na verdade, aqui está errado, que é NestJS. E também tipar as chamadas dos componentes para o BFF. Quero criar toda a base do MSW, handlers e pilares para permitir que a cada fase seja incluído as partes pertinentes da API fake e os testes no front-end possam ter a experiência de fazer, de fazer a, aqui eu vou explicar melhor, possam ter a experiência de, a mesma experiência de fazer as chamadas para a API do NestJS. Então, pronto. Estou utilizando aqui o Opus. Vamos aguardar a triagem aqui dele. Esse resultado aqui da triagem foi interessante.

**[02:36]** Ele foi fazendo análise aqui das fases já desenvolvidas, da task do OpenAPI para o back-end. Então ele está falando que eu juntei três decisões distintas em um único decide. O skill é single select por design. Então ele está recomendando que eu faça um research primeiro para... A parte de configuração, um segundo research para a questão da tipagem do OpenAPI e a terceira para o MSW. E eu concordo com esse tipo de abordagem, porque quanto mais a gente mistura um monte de coisas, mais nós corremos o risco de isso não ser bem implementado.

**[03:23]** No momento que nós estamos vivendo com a IA, ela é muito boa em fazer uma tarefa específica. Nós podemos ser compelidos ou puxados para a ideia de fazer tudo de uma vez só. Então, o que eu vou fazer aqui é renomear essa questão aqui de decide, vou colocar assim: decide, preferent change. Então, depois eu consigo achar isso aqui. Porque se a minha ideia é fechar ou qualquer coisa do tipo, então vamos fazer aqui o barra search com esse trecho. Nós vamos desenvolver essa primeira parte. Então, daqui, como eu tenho 4%, posso fazer um fork.

**[04:09]** Aqui sim seria legal fazer um fork. Aí eu posso usar uma nova seção. Então, eu passo aqui o texto que ele mandou. Seria até interessante tirar essas questões aqui desses traços, mas eu vou deixar assim que ele mesmo tira. Então, eu tiro isso aqui. Então, nós vamos definir a fundação e validação das variáveis de ambiente para o subprojeto Next.js. A questão aqui das variáveis Next.js public, isso aqui é muito importante, nós podemos vazar variáveis dependendo de como elas são definidas. Então, aqui nós já definimos o slug, eu vou dar um enter e ele vai fazer o research para isso.

**[04:55]** Então, nós vamos fazer esses três researchs. Então, serão três etapas para que a gente possa desenvolver. Pronto, então nós temos aqui o nosso arquivo de decisão dessa fase, somente com o next-frontend, é um ad-hoc, não tem relação com nenhuma fase. Ele vai falar sobre a questão de biblioteca de validação de Env. Então, temos o Zod, o Valibot e o Joy. Na verdade, ele até acrescentou o ClassValidator. Ele vai escolher o Zod, é uma boa escolha. Enfim, nós vamos ter aqui toda essa decisão em volta dessa questão de configuração.

**[05:47]** Então, o que nós vamos fazer é o mesmo procedimento novamente. Então, eu vou rodar aqui o plain context, ele vai criar o contexto, depois vem o validate, vem o resolve, aí nós vamos voltar para o validate, se ele já estiver limpo do validate, vamos para o build. Pronto, agora vamos aqui para o contexto. Então, ele vai criar esse contexto que tem essas três decisões. Estamos usando algumas coisas de decisões herdadas. A questão aqui de Argon2 é que seriam decisões que não seriam necessárias. Aí temos convenções herdadas apenas como referência, porque também nós estamos usando...

**[06:41]** JavaScript, não temos nada de UI, enfim. Então, aqui temos os testes que não vão exatamente afetar essa funcionalidade, mas servem como referência também. Então, vamos fazer aqui o planValidate. No princípio, eu acho que também não vai ter nenhum problema. E depois nós vamos para o resolve e o build. Do Validate foi bem rápido, eu já acabei rodando o Resolve. Então ele vai me perguntar sobre as três decisões técnicas. Nós vamos usar o Zod, vamos usar esse Env Next.js recomendado, e em questão da estratégia da API URL Key, como referência o Next.js via o API URL. Então pronto, não tivemos aqui nenhuma...

**[07:51]** questão em aberto, ele faz aqui o play fight desses pontos, missing decisions e outras coisas também, então ele vai retornar ali para o validation que vai estar totalmente limpo e nós já vamos poder fazer o build. Depois de rodar o resolve, nós escolhemos todas aquelas opções, então ele fez as alterações no context.md, no library Criou o library halves, então ele vai colocar aqui as questões de Zod, exemplo da biblioteca e etc. Então, ele está pedindo para rodar o validate novamente, para que a gente veja se está ok.

**[08:40]** Aqui nós não temos todas as questões resolvidas, então ele deve estar no estado de clean, vai permitir o build. Status clean, vamos para o build. E não teremos muitas coisas a serem feitas, porque nós temos essas três libs, ele vai acabar instalando o Zod, instalando a outra lib. E o que mais que ele pegou aqui? Na verdade só tem as duas. Então nós devemos ter mais ou menos umas quatro Step Implementations. Então a segurança é justamente ter aqui o .env, validado, evitando problemas quando a nossa aplicação for carregar. Se estiver inválido, como o Nest faz, ela vai crachar.

**[09:31]** Então foi até bem rápido. Ele já está executando aqui a fase A para criar as especificações técnicas e vai perguntar se eu quero ir para a fase B para criar as Step Implementations. E já temos o nosso plano. Vamos olhar o que temos dentro dele. Então está aqui, o objetivo é configurar a fundação, então nós temos apenas duas Step Implementations, eu fui um pouco mais além, mas nós temos uma nova área em relação ao Front Change, nós vamos ver isso aqui depois com mais detalhes, que vai ser um Front Change Runtime, que vai ser específico para quando nós estamos não trabalhando diretamente só com os componentes, só com o HTML.

**[10:22]** mas quando nós precisamos fazer lógica nesses componentes, ou lógica ali no front-end, que muitas vezes a IA pode não entender ou não fazer corretamente. Então, essa questão de validação do Env está no front, mas não é algo específico do front-end, quando nós estamos falando ali de HTML, dos componentes e etc. Então, ela serve para dar essa referência, para que a IA não rateie. Olha só que legal. Ela vai pegar cada decisão técnica que é relativa a isso. Nós podemos até pegar aqui as... Temos Aqui o escopo de front-end. Então, ele vai analisar se é um runtime front-end, é uma nova área.

**[11:20]** Então, temos aqui a aplicação logic-only. Então, teremos o arquivo de envs e etc. Temos alguns exemplos e verificações. Então, o que acontece é que cada step implementation vai estar ligado com esse front-end runtime. Cada um que está envolvido, obviamente. Se eu tivesse outras coisas aqui, poderia ser algo de back-end e não estaria envolvido. Então, ele sabe, quando o implement for executar, que ele vai ter que olhar para essa área. Não temos... Nada além disso, porque não temos modelagem de dados, vamos ter somente o mapa de dependências. Então, aqui eu estou com 36% dos tokens, ou seja, 360 mil que eu estou no Opus. Eu vou apenas compactar isso aqui.

**[12:21]** Eu fiz todo o processo, né? Então, considerando tudo que nós temos, usar apenas 360 mil tokens é pouco. Eu vou usar o modo continuous, modo do implement, para poder implementar em uma tacada só e que a gente veja o resultado já de uma vez. Então, ele vai implementar o step implementation, vai rodar... Temos testes, no caso, aqui não temos testes, e nesse segundo... Esse aqui já é o segundo, não temos testes, e no primeiro eu acredito que não temos. Também não. Então, não temos testes em nenhum dos dois. Vai ser muito fácil implementar essa tarefa. Pronto, ele finalizou. E, na verdade, eu não tinha visto o segundo step implementation. Ele acabou mudando o CloudMD.

**[13:10]** Então, ele vai colocar aqui um novo trecho, aquele talking to NestJS API. Ele vai falar aqui do browser para client components. Do server com routeRendererServerActions. Porque, no momento que... Isso aqui nós poderíamos... Privar mais. São duas formas de comunicação. O que ele está querendo dizer é que eu posso comunicar com a API através de Client Components, que vai ser pelo browser, e pelo server, que é através da instância que está rodando do lado do servidor. Acrescentou também questões das variáveis de ambiente.

**[14:01]** Então também ele pode prover mudanças conforme ele identifica. Isso aqui é bom porque ele... já demonstra como que tem que ser processado as informações. Então, ele pede aqui um final verification. Na verdade, nem tem que verificar nada, porque ele só implementou esse arquivo aqui, na verdade, fora e instalou a biblioteca, óbvio, né? Aqui, se nós quiséssemos, poderíamos não referenciar a decisão técnica, como tem algum lugar que eu vi essa mudança, que, por exemplo, está referenciando...

**[14:50]** Essa decisão técnica poderia ser um arquivo livre disso, para ele não ter que ficar lendo necessariamente a decisão técnica. Porque tudo já está devidamente encadeado. Isso aqui poderia ser até resumido também. Então, nós temos que tomar esse cuidado para não aceitar diretamente o que a IA está demonstrando. Aqui na parte do progresso, ele só colocou o que ele fez, na verdade não teve nenhuma mudança. Agora vamos rodar aqui no Next Frontend o npm run dev. É se ele levantar tudo bonitinho. Então significa que deu certo. E aí podemos fazer um CRUD.

**[15:38]** E não estamos rodando na porta 3000. Na verdade é 3002 porque é 3000. E 1 está sendo usado pelo Docker. Tá aí o HTML. Ele vem com um monte de coisas. Esse aqui é o resultado esperado, apesar de parecer estranho. Então, temos essas mudanças, excelente, agora vamos partir para as outras. Eu voltei para o DecidePreferenceChange, então temos aqui o segundo passo, esse aqui vai ser interessante, que é o caso do Research para o OpenAPI.

**[16:25]** Então, nós vamos fazer chamadas... tipadas para os componentes, tanto server-side component quanto client. Ele até sugeriu aqui o OpenAPI Fetch, que seria a opção melhor. Então vamos fazer aqui um new. Vou colar o texto. Estranho que o texto não veio, talvez eu não tenha copiado corretamente. Então vamos retirar esse trecho daqui. e fazer o research.

**[17:11]** Essa escolha aqui da forma como ele vai fazer as coisas é extremamente relevante. Então, vamos ver quais decisões ele vai encabeçar. A Lib, a escolha da Lib vai ser uma delas. Tem o OpenAPI TypeScript, tem outras opções também. Então, vamos ver o que ele vai responder. Pronto, temos aqui o nosso arquivo de decisões técnicas agora para o OpenAPI do front-end. Isso aqui é muito importante. Vamos ver. Ele está falando que tem até um cross-doc, uma âncora, em relação ao que nós fizemos para o NestJS. Isso aqui é muito importante.

**[18:02]** Então, tem o OpenAPI Code de Jane Tooling. Nós vamos selecionar o OpenAPI JSON e ele vai gerar a tipagem. Então, nós temos a opção A do OpenAPI TypeScript mais o OpenAPI FAT, que eu imagino que é essa que ele vai acabar escolhendo. Vamos ver aqui a opção A. Então, OK. CodeGen ExecutionTime e OutputCommitPolicy, também escopo de front-end. Aí ele está criando aqui como vai ser o comando. para poder fazer essa execução, e alguma questão para poder gerar esse committed in CI freshness check.

**[19:07]** Na verdade, isso aqui não me interessa muito em questão do CI, mas já seria uma decisão relevante. Type sharing entre o BFF e o componente. Então nós vamos ter um compartilhamento de contrato, que seria a opção A. Vamos ver qual é a recomendada. Seria a opção A de ter essa lei de contrato, sendo que nas outras opções, ferir de páginas, enfim. Lá tem mais um do MSW, que ele já está antecipando o que a gente vai fazer, porque nós colocamos no Cloud MD. Se a gente não tivesse colocado, ele não iria fazer isso. Então, esse arquivo aqui, ele é muito importante.

**[19:56]** As decisões aqui vão impactar como a gente vai amarrar esse projeto com o contrato. do OpenAPI. Mas eu vi que ele está fazendo a cópia das... apontando para o NestJS e nós temos que tomar cuidado porque quando eu estiver dentro do Docker, como nós vamos estar aqui somente com o projeto, eu não vou estar com o NestJS acessível. Então, eu já vou colocar aqui um Barbell Research novamente. Eu quero que a decisão... recém criada, tem que mencionar que nós vamos pegar uma cópia do OpenAPI JSON do NestJS Project. Ou seja, vamos usar o arquivo local porque estamos usando Docker.

**[21:07]** Essa decisão aqui, ela evita problemas lá na frente, porque ele iria tentar acessar um arquivo do outro projeto que não está dentro do container. Ok. Então, faça as mudanças. Nós poderíamos chegar lá no resolve, que nós iríamos fazer essas escolhas, e ponderar essas mudanças. Ele faz as mudanças também nos arquivos, mas eu já estou antecipando. Eu estou chamando atenção para essas questões porque isso aqui são as revisões. É você como o projetor da funcionalidade pegando situações que a IA não está pegando.

**[21:55]** Terminadas as alterações, ele fez muitas alterações no arquivo. Veja só, desde aqui do nosso prompt, ele... já vai colocar a questão do file system boundary, nós temos o limite ali do nosso projeto, estamos trabalhando com isolamento de container, aí ele vai mudar muitas frases, adicionar algumas notas, enfim, isso aqui que nós precisamos. Então com esse ponto aqui que nós já temos o arquivo gerado, então temos essa nova decisão técnica, na próxima aula nós vamos terminar essa implementação deixando todo o nosso front-end...

**[22:40]** já preparado. Nós vamos ver o final dessa feature aqui, principalmente nós temos que ver como que ele está gerando as tipagens, como que ele vai fazer o encaixe disso, porque isso aqui vai ser o feedback dele e vai ser de grande valia para ela saber se ela está inventando coisas. Não, pera aí, eu tenho que obedecer aqui esses campos, eu tenho que passar essas informações, porque são essas informações que vão ser enviadas dessa forma para tanto o meu BFF quanto o meu front-end, não, na verdade, o back-end que é o NestJS.

---

← [Criando skill guia de testes do Next.js](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a12-criando-skill-guia-de-testes-do-next-js.md) · [Desenvolvendo config, openapi e msw do Next.js - parte 2](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a14-desenvolvendo-config-openapi-e-msw-do-next-js.md) →
