---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 9
titulo: "Refatoração e ajustes na fase 01"
duracao: "16:32"
status: transcrita
conteudo_id: 17705
video_id: "e65c6e1b-62dc-4a06-b748-7cf6a3beb9bb"
temas: []
---

# Refatoração e ajustes na fase 01

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Implementando fase 01 do projeto](../m08-projeto-pratico-workflow-base/fc08-m08-a08-implementando-fase-01-do-projeto.md) · [Feedback do projeto e ajustes nas rules](../m08-projeto-pratico-workflow-base/fc08-m08-a10-feedback-do-projeto-e-ajustes-nas-rules.md) →

## Resumo da plataforma

### Corrigir implementação sem perder alinhamento com o plano
Quando uma fase já foi parcialmente implementada, a correção não deve acontecer como uma sequência de pedidos soltos no chat. O ajuste precisa voltar para o fluxo estruturado de research, decisão e planejamento, porque o valor não está só no código corrigido, mas no contexto persistido para as próximas etapas. Retomando o planejamento por fase já definido anteriormente, a mudança passa a existir também como documentação operacional da IA, e não apenas como edição local de arquivos.

### Research para decisões de configuração
A necessidade nova aqui é substituir o acesso direto a variáveis de ambiente por uma estratégia de configuração mais robusta no NestJS. Esse tipo de ajuste pede research quando a escolha técnica ainda não foi formalizada, porque envolve comparar abordagens, consultar documentação e registrar uma decisão reutilizável. O resultado esperado não é implementação imediata, mas um arquivo de decisão técnica que explique a adoção de `@nestjs/config`, Joi e organização por namespaces com `registerAs`.

### Decisão técnica antes da implementação
`process.env` acessado diretamente espalha leitura de configuração pela codebase e mantém tudo como string, o que dificulta validação, conversão e padronização. Ao centralizar isso com `ConfigModule`, a aplicação passa a ter um ponto único para carregar, validar e expor configurações. Joi entra como estratégia de validação de ambiente no startup, rejeitando a inicialização quando valores obrigatórios estão ausentes ou inválidos.

### Atualização do plano da fase
Depois que a decisão técnica existe, o plano da fase precisa ser reaberto e atualizado para incorporar os novos passos. Essa atualização altera objetivo, etapas, dependências, testes e critérios de aceitação, em vez de apenas acrescentar uma observação informal. O plano passa a incluir explicitamente a configuração dos arquivos, a validação das variáveis, a eliminação do uso direto de `process.env` e os artefatos esperados em `Deliverables`.

### Separar planejamento de execução
O agente precisa receber uma instrução explícita para não implementar durante a atualização do plano ou do arquivo de decisão. Essa separação evita mudanças prematuras na codebase e mantém o workflow rastreável: primeiro decide, depois planeja, só então implementa. Quando essa fronteira não é reforçada no prompt, o agente pode começar a instalar dependências ou editar arquivos antes da hora.

### Critérios de aceitação para a refatoração de configuração
A refatoração só está completa quando a aplicação inicia sem erro com variáveis válidas e falha no startup quando a configuração é inválida. Também é necessário remover o uso direto de `process.env` dos arquivos de aplicação, centralizando o acesso via `ConfigService` ou factories registradas. Como a infraestrutura da fase já existia, os testes end-to-end anteriores continuam servindo como verificação de regressão, e o `migration:run` precisa seguir funcionando com sucesso.

### Organização com `registerAs` e chaves de configuração
Retomando a configuração por grupos já planejada, `registerAs` permite agrupar variáveis relacionadas sob uma chave semântica, como configurações de banco. Isso reduz duplicação, melhora legibilidade e facilita injeção seletiva no NestJS. Em vez de cada arquivo conhecer nomes de variáveis de ambiente isoladamente, ele passa a depender de um contrato de configuração coeso.

### Efeito da refatoração no `DataSource` e no bootstrap
O bootstrap da aplicação deixa de decidir a porta com leituras diretas de ambiente e passa a consumir valores já validados pelo `ConfigService`. O mesmo raciocínio vale para o `DataSource`: mesmo quando ele precisa continuar independente do runtime do Nest para migrations, ele pode reutilizar a organização das variáveis definida para o projeto. O resultado é uma base mais enxuta, com menos acoplamento a detalhes de ambiente e menos risco de configuração inconsistente.

### Contexto persistido como insumo para próximas fases
Código implementado sem atualização de plano e de decisões perde valor para os próximos ciclos com IA, porque a mudança existe no repositório, mas não como contexto explícito de intenção e estrutura. Quando a decisão técnica e o plano são atualizados, a próxima implementação parte de um estado muito mais confiável. Esse acúmulo de contexto melhora rastreabilidade, reduz ambiguidades e orienta o agente a continuar o projeto na direção correta.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer alguns ajustes necessários nessa primeira fase de coisas que faltaram, que nós comentamos na última aula. Nós vimos que ele fez exatamente o que devia fazer, o TypeORM mod está configurado, ele criou o data source certinho, criou a seed de forma correta e também fez uma mudança aqui no teste que está ok, porque ele sempre cria esse before all, ele é executado uma vez só e não antes de cada teste. E aí ele cria aqui a instância e está fazendo aqui a chamada dele. Mas ele poderia ter usado uma parte do Nest chamada de ConfigModule para melhorar essas configurações. Aí que uma fase de pesquisa poderia ter dado esse up.

**[00:46]** E nós escolhemos não fazer essa fase. Mas quando nós temos uma implementação como essa, como que seria o processo de mudar, de corrigir alguma coisa que não está adequada? Aí nós podemos escolher: continuar aqui nesse chat pedindo um monte de coisas, e aí fica desconectado com o arquivo de planejamento, fica desconectado com o restante do projeto, porque você está pedindo as coisas aqui, ou nós podemos trabalhar de forma mais estruturada. A ideia é sempre conectar com o que nós já temos. Então, essa seção que está aqui, eu não preciso ter medo, ela está aqui, nós podemos continuar nela depois.

**[01:33]** Mas eu vou fazer um new, voltando para o Opus, vou colocar aqui o modo planning, e na parte do research, eu quero planejar a fase 1, mas quero adicionar um sistema de configuração para não ficar lendo as variáveis de ambiente diretamente no... Message.js. Importante também ver como organizar as variáveis de ambiente.

**[02:23]** Isso aqui é pesquisa, porque ele vai atrás disso na web, vai atrás com o Context7, vai gerar o documento de decisão para essa fase, e aí nós vamos pedir para que ele atualize novamente o planejamento. Pronto, ele chegou na parte de decisões, então ele vai deixar com que eu escolha o que eu quero, mas vamos dar uma olhada no histórico. Ele lançou os dois subagents, fez a consulta do tal do nest.js.config, config .module, ótimo. E agora está perguntando aqui, concorda com as recomendações das quatro decisões?

**[03:11]** nest.js.config, o Joy. e o Namespaced com o register s. Bom, aqui para mim está claro, mas claro que eu poderia pedir para ele esclarecer um pouco mais, porque como eu trabalho com a tecnologia, então eu sei exatamente o que ele está pedindo aqui. Ele vai colocar esse nest.js para puxar as informações das variáveis de ambiente, vai tratar essas informações com o Joy e vai colocá-las de forma com Namespaced. Ótimo. Ele até falou um pouco sobre o que ele acabou encontrando aqui. Então, eu acho que não tem mais nenhuma outra decisão.

**[04:10]** E agora ele vai gerar a atualização. Pronto. Agora, dessa vez, ele colocou que tem que atualizar... Atualizar não, gerar o arquivo. Agora aqui ele vai colocar tudo de forma detalhada. Então, ok. Vamos pedir para ele salvar. Esse arquivo, plano aprovado, então pasta de decisão. Agora ele vai salvar e aqui na parte de decisions teremos a decisão da fase 1. Ele já começou a fazer o que não devia, porque era apenas para ele colocar a decisão técnica, mas ele já está querendo implementar. Então, às vezes é bom a gente colocar ali no prompt para sempre ele só salvar e não fazer nada.

**[05:09]** Olhando o que ele colocou aqui... Vamos ver o que ele estava fazendo. Ele instalou dependências. Como nós não tínhamos feito o commit antes, ele só instalou as dependências. Ele colocou aqui o joy. Ok. Então, vamos olhar o contexto existente. Para gerar esse research, ele gastou apenas 64 mil tokens. Aqui, como nós vamos continuar no planejamento, eu vou continuar. Aqui não vai ter problema. Agora, eu vou planejar a fase 01.

**[06:00]** Ela já existe. Vou colocar ela: já existe. Queremos atualizá-la com as decisões de... Vamos colocar aqui as Decisões Técnicas 1, que é a parte de configuração. Então, antes de fazer isso, vamos dar uma olhada nesse arquivo. Então, ele falou sobre a questão... do process.env, que não é seguro, ele vai pegar tudo em string e com esse configMod nós conseguimos validar as informações.

**[06:49]** Nós fizemos a escolha do pacote oficial do Nest, mas tem outras opções de forma manual, um pacote de terceiros também. Aí o joy é para fazer a validação, que é a lib validation strategy. Dá para usar também o class-validator, que é da... do DNA dele. Enfim, então temos aqui embaixo as decisões tomadas. Obviamente seria bom fazer uma revisão. Mas vamos colocar aqui o modo plan. É só para atualizar o plano.

**[07:36]** Não implemente nada na codebase. Apenas que a gente não tenha surpresas. Pronto, então ele vai lá de novo, vai... puxar os arquivos, Na verdade, muitos nem serão puxados porque ele já vai estar aqui com muita coisa na memória e vai atualizar o nosso arquivo. Vamos aguardar. Ele já terminou a ideia do que ele tem que fazer, não viu nenhuma inconsistência, nenhuma ambiguidade, nenhuma decisão faltante e nenhum gap, então ele não tem que fazer mais nenhuma pergunta. Aí ele já está me perguntando se ele está autorizado a fazer a atualização no nosso plano. Então, fizemos a atualização e ele vai adicionar ainda uma etapa 3. Então, o objetivo já mudou.

**[08:46]** Então, agora temos a etapa 3 adicionada. Configuração dos arquivos e validação. Aí ele vai colocar ali o config mod com o join e vai lidar com essas variáveis aqui. Nós temos um bom pacote para lidar com essas validações, fazer conversões de dados. Aí tem os critérios. Cada config factory vai ser chamado com uma função. Isso aqui eu sei que está certo. O JoyValidation vai rejeitar no start da aplicação. Isso é ótimo, porque se as variáveis não estiverem ok, ele vai rejeitar. E ele vai criar o arquivo de variáveis de ambiente, que é o que estava faltando. Na verdade, ele até incluiu mais um. Achei que era só... Então, tem agora o quarto. Tem a integração com o process.env.

**[09:35]** Na verdade, é a eliminação dele, a integração do config mod com o projeto, que vai vir com esse pacote. Então, temos aqui o que ele vai fazer em relação aos testes, que ele está confiando ainda no test end-to-end existente. E nos critérios de aceitação, a aplicação precisa iniciar sem erros, no process.env usado nos arquivos, ótimo. E aí ele deveria executar o migration run. Com sucesso, enfim, então ótimo. Ele deve atualizar a parte do que está no Deliverable. Vamos dar um Enter. Exatamente o que eu falei agora, então temos a dependência dessa fase 4, depende da 3, e agora que é entregue.

**[10:45]** Centralizou tudo no ConfigModule, JoyValidation e .env. O restante são detalhes dentro dos próprios arquivos. Pronto. Então, vamos dar uma olhada no plano. A questão é justamente essa, porque eu atualizei o plano e daqui para baixo ele não implementou. Então, tem o que ele vai fazer, não tem código fonte em si, é somente a intenção. Então, agora vamos voltar para o Cloud Code.

**[11:36]** Eu posso colocar um /Resume novamente e fazer um /Context. Vamos ver. Nós tivemos dois planejamentos. No caso aqui, para o Opus, não fez nem cócega. Então, nesse ponto, você deve entender se às vezes vale a pena iniciar uma sessão ou não. Agora aqui é diferente. Vamos fazer um new, model. Eu estou sempre colocando o sonnet mais fraco para sempre forçar-nos a fazer uma boa engenharia de contexto. E o modo medium, inclusive o Opus, antes que eu tinha colocado estava no medium, poderia ser o RAI, mas... Não tem nada demais também do que nós fizemos. Ótimo. Então, agora eu vou usar a implementação. Implemente a fase 1. Tem coisas já feitas, como o SI01 e SI02.

**[12:42]** Precisamos implementar apenas o que está faltando. Enfim, isso aqui já vai dar um bom contexto. Ele já vai carregar as skills logo de cara. E agora ele precisa explorar um pouco do projeto, porque ele vai precisar ler o package.json, ver que já tem até o que a gente deixou do nest.js.config, já tem algumas coisas. Então ele vai montar o planejamento dele para adequar ao nosso pedido que está aqui. Prontinho, ele terminou a implementação dele. Temos que ser maníacos por olhar contexto. Quanto de contexto ele gastou?

**[13:29]** Apenas 41,9% de todo o total, carregando tudo o que é necessário. Agora veja como que ficou bem diferente. Agora eu tenho um database config que vai organizar as variáveis e já vai colocar aqui, não precisa ficar fazendo esse process end, pegando o valor ou alguma coisa. O arquivo já fica muito mais enxuto. No bootstrap do... Neste JS, como agora esse config service administra tudo, eu posso pegar qual é a porta já validada ou usar a 3000. O config mod mudou radicalmente. Antes tínhamos os acessos diretos, agora ele depende desse config mod, olha só.

**[14:17]** Ele importa o config mod e injeta o grupo de variáveis que são necessárias. um database config key. Isso aqui é uma forma muito legal de organizar no Nest. Nós temos esse registers, que você organiza um grupo de variáveis, por exemplo, a dos databases estão aqui. O próprio data source agora tem esse grupo de variáveis, então aqui eu não carrego, isso aqui é usado para as migrations. Eu não carrego nada específico de Nest, mas acaba que o Nest já está organizando essa parte com Então, gastamos tudo isso aqui e implementamos novamente, fazendo com que o plano aqui da fase esteja atualizado.

**[15:17]** E são esses detalhes que fazem a diferença, porque depois ela vai ler que ela fez toda essa implementação, isso está aqui presente. É diferente de ficar fazendo coisas aqui e não atualizar a sua devida documentação. Nós poderíamos ter níveis muito mais apurados, marcar... Nós não estamos trabalhando nisso, mas eu poderia ter aqui na fase o que está implementado e o que não está. Tem um task checklist. Mas a IA já consegue fazer isso muito bem. Porque se você tem as divisões como nós fizemos, só de você falar para ela que está implementado ou não, ela fez o rastreamento. Mas eu tenho o arquivo de decisão atualizado, tenho a minha documentação atualizada, então agora a próxima fase já vai ser implementada totalmente diferente.

**[16:03]** Imagina se eu ficasse só fazendo as correções aqui necessárias e não atualizasse o planejamento da fase e gerasse um arquivo de decisão técnica. Tudo isso aqui é riquíssimo, tudo isso é contexto, que se não estiver presente aqui vai fazer com que a IA não implemente da maneira que você quiser. Pronto, terminamos a nossa primeira fase. E aí, posso fazer um ajuste ou outro aqui, mas está muito bem implementado.

---

← [Implementando fase 01 do projeto](../m08-projeto-pratico-workflow-base/fc08-m08-a08-implementando-fase-01-do-projeto.md) · [Feedback do projeto e ajustes nas rules](../m08-projeto-pratico-workflow-base/fc08-m08-a10-feedback-do-projeto-e-ajustes-nas-rules.md) →
