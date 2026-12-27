---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 26
titulo: "Feedback da fundação de IA pós implementação"
duracao: "16:06"
status: transcrita
conteudo_id: 17901
video_id: "b4c98233-da5d-435c-8af6-1ff291a19954"
temas: []
---

# Feedback da fundação de IA pós implementação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Testando fase 02](../m08-projeto-pratico-workflow-base/fc08-m08-a25-testando-fase-02.md) · [Front-end na era da IA](../m09-projeto-pratico-workflow-base-design/fc08-m09-a01-front-end-na-era-da-ia.md) →

## Resumo da plataforma

## Revisão pós-implementação como parte do workflow

Concluir a funcionalidade não encerra a fase quando o objetivo é melhorar um workflow com agente de codificação. O ponto crítico é inspecionar a execução depois da entrega para descobrir falhas recorrentes, lacunas de instrução e decisões que ficaram implícitas demais. O arquivo `.progress.md`, já usado como memória operacional nas etapas anteriores, vira aqui uma fonte de feedback estruturado: cada Step Implementation registra desvios, correções, comandos executados e problemas encontrados. Sem essa revisão, os mesmos erros reaparecem em sessões futuras porque a fundação do projeto continua ensinando instruções incompletas para a IA.

## Arquivo de progresso como insumo para evolução da fundação

As observações registradas por SI permitem transformar problemas pontuais em melhorias permanentes de processo. Em vez de tratar um erro de tipagem, um comando executado no lugar errado ou um teste instável como incidente isolado, o correto é convertê-los em ajustes de skill, CloudMD ou rules. Essa prática aumenta a assertividade do workflow porque reduz a dependência de memória humana e explicita expectativas operacionais para execuções futuras. A revisão precisa ser periódica; adiar esse trabalho só prolonga os mesmos sintomas ao longo de várias sessões.

## Critério de pronto com verificação de compilação

Retomando as correções de TypeScript já identificadas anteriormente, o novo ponto é transformar esse aprendizado em definição formal de “pronto”. Uma SI não deve ser considerada concluída apenas porque os testes passaram; ela também precisa passar por `tsc --noEmit`, e idealmente por lint, para detectar erros de tipagem e inconsistências estáticas antes do build final. Esse critério pode ficar na skill de implementação, no CloudMD global ou em ambos, quando se deseja redundância intencional. O ganho é simples: um erro corrigido na fundação deixa de se repetir em cada nova sessão.

## Regras arquiteturais derivadas da execução

A extração de `ChannelsModule` a partir de `UsersModule`, já realizada nas correções anteriores, gerou um aprendizado novo: princípios arquiteturais precisam virar gatilhos operacionais. Não basta declarar Single Responsibility de forma abstrata; é mais útil registrar uma regra objetiva dizendo que, quando um módulo passar a concentrar entidade e lógica que pertencem a outro contexto, a extração deve ocorrer imediatamente. Esse tipo de Working Principle reduz ambiguidade durante a implementação e ajuda a IA a agir antes que o acoplamento cresça. A regra deixa de ser filosófica e passa a ser executável.

## Clareza operacional sobre host e container

No projeto NestJS, dizer genericamente que “tudo roda no container” não é suficiente quando existem comandos que, por natureza, rodam no host, como `docker-compose`, e outros que precisam de `docker-compose exec`. A instrução precisa explicitar quais comandos são host-only e quais são container-only, de preferência em blocos visuais inequívocos. Isso evita que a IA ou o desenvolvedor disparem `npm test` diretamente no host por conveniência, contrariando o ambiente previsto. Transparência operacional reduz erro de execução e torna o comportamento esperado menos interpretável.

## Serialização de testes de integração e E2E

Lembra dos problemas com banco compartilhado já observados antes. Aqui o avanço é transformar esse diagnóstico em regra explícita: testes de integração e E2E devem rodar com `runInBand` quando compartilham a mesma infraestrutura de banco. O Jest favorece paralelismo por padrão, e a IA tende a reproduzir esse padrão se nada disser o contrário. Em cenários com um único banco, a execução paralela aumenta a chance de competição por dados, violações de foreign key e deadlocks; por isso, a serialização deixa de ser detalhe e vira requisito do projeto.

## Assets não TypeScript no build do NestJS

Templates de e-mail, arquivos JSON e arquivos Handlebars não entram automaticamente no artefato final só porque existem em `src`. Quando esses assets participam do runtime, eles precisam ser declarados no `nest-cli.json`, em `compilerOptions.assets`, para que a cópia ocorra durante build e watch. Esse ajuste evita a diferença entre código funcionando em desenvolvimento local e falhando em execução real por ausência de arquivos em `dist`. A regra vale para qualquer recurso não TypeScript consumido pela aplicação.

## Limite das rules com frontmatter

Rules com frontmatter só são carregadas quando o contexto de arquivo combina com os padrões declarados. Isso significa que uma regra de nomeação ou estratégia de teste colocada apenas em um arquivo especializado pode não participar do momento de planejamento, porque ainda não existe um arquivo correspondente sendo lido ou editado. Quando a instrução precisa influenciar decisões anteriores à criação do arquivo, ela deve subir para o CloudMD global ou para o CloudMD do projeto. A escolha do local da regra depende menos do assunto e mais do momento em que ela precisa estar visível para a IA.

## Nomeação de testes como regra de projeto

A divergência entre `integration.spec.ts` e `integration-spec.ts` mostrou que uma convenção de nome não é detalhe cosmético. Se a convenção usada na implementação não coincide com os padrões que ativam as rules, a IA deixa de receber instruções importantes justamente nos testes que mais precisam delas. Por isso, a nomeação de testes de unidade, integração e E2E deve ser definida em um ponto carregado durante planejamento, não apenas durante edição do arquivo. Convenção inconsistente quebra a cadeia de orientação do workflow.

## `TestingModule` como padrão também em integração

Retomando o cenário dos testes do módulo de usuário, o problema não foi apenas o nome do arquivo: a montagem manual de `UserService` e `ChannelService` ignorou o padrão recomendado com `TestingModule`. Quando essa orientação não está visível no contexto certo, a IA tende a construir setups ad hoc, mais frágeis e menos alinhados ao framework. Colocar a regra no lugar correto faz com que a recomendação influencie a criação do teste desde o início, e não apenas durante uma revisão posterior. O resultado é maior consistência entre testes unitários, de integração e a infraestrutura real do NestJS.

## Distribuição correta entre CloudMD global, CloudMD do projeto e rules

A fundação precisa separar instruções por alcance e momento de uso. Regras globais de nomenclatura, critérios de pronto e princípios que afetam planejamento devem ficar em CloudMD global ou no CloudMD do projeto; rules com frontmatter ficam reservadas para orientações contextuais dependentes de arquivo. Essa distribuição evita o erro comum de colocar uma instrução importante em um lugar tecnicamente correto, mas invisível no instante em que a IA decide como implementar. Refinar a fundação é, em grande parte, decidir onde cada conhecimento deve morar para ser carregado na hora certa.

## Estabilização progressiva do workflow

Cada revisão pós-implementação adiciona pequenas correções estruturais: comandos mais claros, critérios de pronto mais rígidos, convenções de teste mais precisas e regras melhor posicionadas. O efeito acumulado dessas mudanças é uma fundação mais estável, capaz de produzir sessões futuras com menos retrabalho e menos correções humanas. A assertividade não surge de uma configuração perfeita inicial, mas de ciclos curtos de execução, observação e ajuste. Projetos que institucionalizam esse feedback evoluem mais rápido do que projetos que apenas acumulam funcionalidades.

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre as melhorias na fundação de IA. Nós terminamos a implementação da fase 2, as coisas funcionaram, fizemos as correções necessárias. Aqui, nós já poderíamos passar para a próxima fase, enfim, continuar o nosso desenvolvimento. Mas o ponto é que nós não avaliamos o que foi desenvolvido, e aí que mora o erro. Por que será que não ficou nenhuma ponta solta? A IA executou de forma totalmente correta? Nós só vamos saber isso a partir de uma análise de toda a sessão que foi realizada. Nós poderíamos pegar aquela sessão, fazer um export e permitir que a IA faça uma avaliação, mas nós já fizemos isso.

**[00:53]** Com o arquivo do progresso, esse que está aqui na tela, a cada step implementation, temos as observações de acordo com o que aconteceu, coisas inesperadas, o que ele teve que fazer, atiou na hora de rodar os testes, ele vai documentando tudo isso. Então, nós temos várias questões que podem ser analisadas, podem mudar as skills, podem mudar o CloudMD e podem mudar as regras de modo geral. Nós podemos olhar para essa execução e ficar satisfeitos porque ele executou, na verdade não foram os 18 de uma vez, foi, se eu não me engano, 13, e fez quase 100% da funcionalidade. Nós fizemos algumas correções pontuais, mas são essas questões pontuais que devem ser analisadas para que nós melhoremos a nossa experiência com o agente de codificação.

**[01:47]** Não subestime isso. Assim como nós subestimamos... ou subestimávamos a questão de testes, que não fazia parte do desenvolvimento, nós podemos considerar que essa atualização da fundação da IA pode ficar sempre para depois. Eu não preciso revisar agora. Depois que eu desenvolver mais algumas coisas, eu vejo. E aí, você vai ficar tendo aqueles mesmos problemas, os mesmos sintomas ao longo de várias sessões. Aqui nós temos uma oportunidade valiosa. A partir das observações, para atualizar, melhorar o CloudMD Global, o do NestJS e também as regras. Nós temos muitas questões. Se você fizer isso com uma periodicidade razoável, então você vai ter um workflow de desenvolvimento muito mais assertivo do que ficar deixando isso para...

**[02:46]** Quando você achar que deve. E é essa que está a questão. Nós temos que trabalhar sempre dentro de um paradigma. Eu fiz uma sessão com o Cloud Code para que ele fizesse uma análise do arquivo de progresso olhando as observações de cada SI implementado. Foi para ele pensar que poderíamos melhorar no CloudMD Global, no CloudMD do NestJS e nas regras. Então, ele propôs várias mudanças. Começando pelo CloudMD Global. Ele viu que nós tivemos um SI específico para corrigir erro de tipagem do TypeScript.

**[03:33]** Então, ele está propondo que nós especifiquemos que, para considerar uma SI pronta, temos que rodar o TSC no emit. Isso aqui é uma melhoria, inclusive, para a nossa skill. De implementação da fase. Mas nós podemos adicioná-la de forma global no CloudMD, que aí nem é necessário adicionar na SQL. Poderia adicionar nos dois lugares também para ter reforço. A questão é que é um erro que, se eu não corrijo agora, eu vou ficar tendo esses problemas de tipagem com o TypeScript a cada sessão que eu tenho. Em questão de escopo de limite, isso é o que eu achei muito interessante, porque teve... o S2-15, em que fizemos a extração do ChannelsModule do UsersModule, para que tivéssemos a segregação dos módulos. Então, ele está considerando aqui que violamos o princípio de single responsibility lá do Solid, e aí eu precisaria adicionar um WorkingPrinciple para quando o módulo passar a possuir lógica e entidade que não é dele, então eu preciso extrair imediatamente. Ótimo.

**[04:54]** Para o caso do NestJS Project, ele viu que já no 2.2 nós tivemos uma execução no host, olha só. E ele diz que, apesar do CloudMD dizer que tudo tem que ser rodado dentro do container, mas isso é fácil de ignorar quando a gente faz o npm test direto. Então, ele está sugerindo trocar a seção de comandos por um bloco em negrito explícito e listar comandos run only. Então, ele está falando em ter mais transparência. Se eu estou rodando um docker-compose, isso não vai ser no container, vai ser no host. Mas às vezes ele precisa fazer um cloud, ou melhor, um docker-compose exec, então ele vai ter que rodar aqui o comando.

**[05:51]** Vai ser dentro do container, enfim. Então, ele está propondo essa mudança. Também, adicionar o run in band para a execução dos testes, porque nós tivemos dois SIs que tiveram problema com isso. Eu só tenho um banco de dados, eu poderia até fazer aqui uma melhoria para usar um banco de dados dinâmico para cada teste, mas se eu quero trabalhar dessa forma, eu preciso falar que, para teste de integração E2E, tem que rodar de forma assíncrona para não ter competição com o banco de dados. Teve aquela questão também dos assets não TS, tivemos os templates de e-mail que não foram copiados, então também eu posso adicionar, porque se eu tiver arquivos como templates, arquivos JSON, Handlebars ou qualquer outra coisa, eu poderia já adicioná-los no net.js.cli.json para que ele faça a cópia através do compilerOptions.assets.

**[06:51]** Já na parte das regras, teve algo muito interessante para o NestJS Testing, que é aquele arquivo que descreve como vai escrever os testes. Nós temos que lembrar que esses arquivos de regras que têm esse FrontMatter aqui, eles só vão atingir se o que está ali em cima bate com os arquivos. Então, antes nós tínhamos... somente esse FrontMatter aqui. Então, qualquer arquivo que terminasse com .spec.ts ou que terminasse com e2e-spec.ts ou qualquer coisa dentro da pasta de testes que acaba sendo só os e2es que vão vir para cá mesmo.

**[07:40]** Às vezes nós podemos ter outros arquivos aqui também. Mas o ponto é que os arquivos de integração, os testes de integração foram criados com o sufixo integration -spec.ts ao contrário do que até está especificado aqui. Poxa, mas não estava... Na verdade, estava dessa forma. integration.spec.ts. Mas se estava assim, ele não seria incentivado a criar com integration.spec.ts? Na verdade, não. porque esse arquivo só vai ser carregado se ele estiver lendo ou se ele estiver escrevendo, fazendo operações ali no arquivo.

**[08:32]** Na hora dele pensar em criar esses arquivos, não bate com isso aqui. Então, é aí que mora a diferença, e nós já discutimos isso, de morar a regra no Cloud MD versus as regras com o FrontMatter. Então... É importante definir no Cloud MD Global, ah, teste de integração tem que ser esse tipo de nomeação, teste de unidade tem que ser esse tipo de nomeação, teste end-to-end também tem que ser. Então, como ele não estava com esse, vamos voltar aqui, ele não estava com integration-spec.ts, toda a execução dos testes de integração não considerou esse arquivo.

**[09:24]** Foi isso que aconteceu. Até mesmo isso influiu aqui no módulo de usuário, aqui no teste de integração, nós podemos ver que ele não usou o teste em mod, que seria a recomendação de como ele criaria esses testes. Ele teria que usar algo nesse sentido aqui. Ele fez a montagem do UserService, também do ChannelService, totalmente de forma manual. Ver como é importante fazer essa revisão, até mesmo que... no teste de integração, é que no de unidade fala para usar o teste em mod. Aqui também eu vou colocar... Ah, eu já tinha colocado essa parte também. Então, veja que interessante. Foi um achado isso aqui.

**[10:14]** Nós dificilmente conseguiríamos verificar isso, a não ser que a gente lapidasse e ficasse fazendo uma pesquisa muito mais minuciosa. Então, ele adicionou também outras coisas em relação às migrações, a configuração de TypeScript. Questões aqui de autoindicação. E aí eu fiz uma outra interação pedindo para ele editar, porque eu pedi só para ele listar. Logo depois, eu pedi para ele analisar alguns trechos que estavam na Cloud Rules que poderiam ficar no Cloud MD do Next.js. Nós temos que sempre lembrar dessa regra. Se algo está ali com FrontMatter, só vai ser carregado, nós imaginamos isso de forma errônea.

**[11:03]** Só vai ser carregado quando ele estiver escrevendo, lendo o arquivo. Se é um princípio que vai reger como ele vai ter que lidar com as coisas, quando ele estiver planejando os testes, aquele arquivo não vai ser carregado. Ele vai ser carregado quando ele estiver lidando com o teste. Então, ele fez uma análise, boa pegada, né? Então, ele fez ali uma revisão. Depois, eu fui selecionando alguns trechos. Dentro do NestJS Testing, que eu vi... não, isso aqui precisa ser carregado quando ele estiver lidando com o teste de qualquer forma. Então eu fui retirando alguns trechos do NestJS Testing até ele ficar exatamente daquela forma.

**[11:48]** Depois eu até pedi para ele listar todos os arquivos que foram modificados, que vão estar no controle de versão se você quiser olhar com mais detalhes depois. Se nós podemos olhar aqui o CloudMD... Então agora nos princípios de trabalho que nós já tínhamos, ele adicionou um trecho para single responsibility, que nós já tínhamos, mas ele melhorou esse trecho, adicionou uma definição de quando está feito, então nós precisamos ter a suíte de testes passando, quando afeta, isso aqui eu deixei claro, quando afetasse a mudança em si. Eu não quero ficar rodando todos os testes toda hora, porque nós já definimos ali no branch implement phase que ele vai acabar fazendo uma verificação final rodando tudo.

**[12:45]** Então todos os testes precisam passar antes de finalizar o teste, rodar o TSC no emit e rodar também o lint, que é algo até que se torna... saudável para o código, porque ele vai limpando o código, você pode rodar vários processos nesse sentido. Então, se alguma dessas tarefas falhar, alguma dessas etapas, na verdade, não está pronto. Para o CloudMD do NestJS, aí vai ter questões aqui de Docker, ele vai falar que cada um dos comandos, comandos de teste, rodam dentro do container, nunca no host, então ele adicionou algo aqui em negrito. Isso aqui esclarece um pouco mais.

**[13:34]** Adicionou também comandos do E2E que não estavam presentes aqui. O teste se não emite, porque às vezes ele pode não entender como isso é executado. Os comandos que vão rodar apenas no host. A forma de executar os testes. Vai ter o run in band, que afeta o teste de integração E2E. Testes paralelos vão violar a questão das forage keys. Causar deadlocks, enfim. Então, se a gente vai trabalhar dessa forma, tem que ter uma regra como essa. Porque o Jest é um framework que está no DNA rodar as coisas de forma paralela. E a IA foi treinada com isso. Então, se nós não adicionamos, vamos ficar passando esses erros toda hora.

**[14:24]** Tem a parte dos testes, o tipo dos arquivos que vão ser criados. Então, isso aqui eles tinham colocado dentro do NestJS Testing. E aí que mora o erro por conta das regras. Se eu coloco como que tem que ser os arquivos, na hora que eu estiver planejando algo para o Netgear, ele não vai carregar essa parte. Então, questões globais do projeto ficam no CloudMD, no caso aqui do projeto, não precisa ficar no CloudMD global. Ele precisa sempre considerar isso. Então, lembre-se sempre dessa regra. Ele vai carregar isso se tiver no... você pode colocar assim, ele vai carregar isso se tiver lá em rules. Eu coloquei o front matter? Não.

**[15:11]** Eu estou planejando, eu vou precisar ver essa regra, em outros momentos também eu vou, então precisa ser no Cloud Global. Então ele coloca outras coisas aqui também, de configuração do Jest, configuração também de variável de ambiente que ele viu ali, a questão do build assets. Então ele vai sempre colocar coisas que não são de TypeScript ali no compiler options. que é justamente esse arquivo que nós já tínhamos comentado, como o Handlebars, acabou indo para o disk direto dessa forma. Enfim, finalizou essa modificação, então veja, nós temos aqui quantas mudanças depois dessa implementação? Várias. Isso aqui já vai melhorar as próximas etapas, aí vai ser descoberto outras coisas, até que você entre num patamar de estabilização disso, e aí o seu nível de assertividade... É extremo.

**[16:03]** E é isso que você tem que fazer com o seu projeto.

---

← [Testando fase 02](../m08-projeto-pratico-workflow-base/fc08-m08-a25-testando-fase-02.md) · [Front-end na era da IA](../m09-projeto-pratico-workflow-base-design/fc08-m09-a01-front-end-na-era-da-ia.md) →
