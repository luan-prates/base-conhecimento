---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 18
titulo: "Planejamento o contexto da fase 02 de front-end"
duracao: "23:31"
status: transcrita
conteudo_id: 17956
video_id: "751d38ef-8129-475f-b4c5-83c75379768a"
temas: []
---

# Planejamento o contexto da fase 02 de front-end

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Criando inventários das telas da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a17-criando-inventarios-das-telas-da-fase-02.md) · [Melhorias nas instruções de playwright e msw](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a19-melhorias-nas-instrucoes-de-playwright-e-msw.md) →

## Resumo da plataforma

### Contexto consolidado como entrada do workflow
O `planContext` consolida decisões técnicas, inventário de telas e escopo da fase em um `context.md` que passa a orientar o restante do workflow. Retomando o inventário já definido anteriormente, o ponto novo aqui é o uso desse artefato como guia operacional para a fase 2 de front-end. O arquivo deixa explícito o que está coberto, o que está fora de escopo e quais capacidades serão entregues. Isso reduz ambiguidade antes de qualquer planejamento de implementação.

### Subagentes e leitura paralela do contexto
A montagem do contexto usa subagentes especializados, como o `Inventory Digest Reader`, para ler partes diferentes do projeto em paralelo. Esse paralelismo economiza tokens e acelera a consolidação de informações sem exigir que um único agente carregue tudo ao mesmo tempo. O resultado prático é um `context.md` mais completo, com decisões herdadas, telas mapeadas, componentes conectados ao servidor e questões abertas já agregadas. A vantagem não é só desempenho: a leitura distribuída também aumenta a chance de detectar lacunas cedo.

### O inventário de telas como fonte de perguntas de planejamento
O `Screen Inventory`, já estabelecido antes, deixa de ser apenas um catálogo de telas e passa a alimentar a validação com perguntas concretas. Cada tela contribui com rota, verbo de intenção, requisitos atendidos, componentes `server connected` e ambiguidades ainda não resolvidas. Quando o contexto incorpora esse inventário, o planejamento deixa de ser abstrato e passa a refletir decisões reais de interface e integração. Isso explica por que erros de UX, componentes faltantes e estados de tela aparecem como itens validáveis.

### `validation.md` como lista estruturada de pendências
O `validate` transforma o contexto em um conjunto explícito de pendências no `validation.md`. Essas pendências podem ser decisões técnicas ausentes, questões abertas do inventário, inconsistências de escopo ou gaps de UI. Em vez de seguir adiante com incertezas implícitas, o workflow exige que cada ponto seja nomeado, indexado e rastreado. Essa estrutura permite resolver problemas de forma incremental e verificar depois se cada um realmente saiu do estado pendente.

### Falso positivo de `Missing Decision` e correlação incompleta
Uma validação pode acusar ausência de decisão mesmo quando a decisão já existe, se a correlação entre artefatos estiver incompleta. Foi isso que ocorreu com a estratégia de sincronização do contrato OpenAPI entre front-end e back-end: a decisão existia, mas uma decisão correlata ficou fora da seleção inicial. O efeito é um `Missing Decision` falso positivo, causado não por falta de arquitetura, mas por leitura parcial do contexto. Nesses casos, o ajuste correto é refazer a correlação e regenerar o contexto, não criar uma decisão duplicada.

### Escopo `cross-layer` e sincronização de contrato
Quando uma definição afeta mais de um repositório ou mais de uma camada, ela precisa aparecer como decisão `cross-layer` ou `repo-wide`. A sincronização do contrato OpenAPI é exatamente esse tipo de caso, porque conecta a geração do artefato no back-end ao consumo tipado no front-end. Se o workflow não enxerga essa ponte, ele interpreta que a UI está ativa sem uma base contratual correspondente. Declarar corretamente esse escopo evita abortos indevidos no `resolve` e melhora a consistência da fase.

### `resolve` como etapa de fechamento arquitetural
O `resolve` não serve apenas para responder perguntas; ele força a explicitação de decisões que ainda estavam implícitas. Aqui entram escolhas como autenticação com cookie, uso de `Iron Session`, refresh transparente via BFF em respostas `401` e adoção de `React Hook Form`. Como essas decisões já tinham sido pesquisadas em etapas anteriores, o avanço agora está em registrá-las no contexto da fase para que a implementação futura não precise inferi-las. Resolver significa transformar intenção em instrução operacional.

### Declarar `defer` também é uma decisão de arquitetura
Nem toda lacuna deve ser implementada imediatamente. Telas ou fluxos como confirmação de conta, logout e reset de senha fora do Figma precisam ser marcados explicitamente como `defer`, para que o workflow entenda que a ausência é intencional e não um esquecimento. Essa declaração impede que a validação continue abrindo gaps sobre itens fora da fase corrente. Em planejamento assistido por IA, omissão silenciosa gera ruído; adiamento declarado gera previsibilidade.

### Fechamento de detalhes de UI para destravar a implementação
Questões aparentemente pequenas, como `form-level error feedback`, `Password Visibility Toggle`, card de sucesso no `Forgot Password` e links auxiliares, precisam ser resolvidas antes do `planBuild`. Esses detalhes não são cosméticos no workflow: eles definem comportamento esperado, componentes necessários e estados que a IA terá de implementar. O inventário detalhado é o que permite chegar nesse nível sem improviso. Quanto mais explícito o comportamento da interface, menor a chance de retrabalho na fase de build.

### Estado `clean` como pré-condição para `planBuild`
O `planBuild` só deve ser executado quando a validação estiver `clean`. Isso funciona como uma trava de qualidade: basta uma pendência aberta para o planejamento de implementação ser abortado. A consequência é deliberada: o workflow privilegia clareza arquitetural antes de geração de código. Quando o estado fica `clean`, o build passa a ser produzido sobre um contexto estável, com escopo, decisões e exceções já registrados.

## Transcrição

**[00:00]** Nesta aula nós vamos fazer o planejamento inicial da fase 2 de front-end, nós vamos chegar até a resolução de todos os problemas, que na próxima aula aí sim nós vamos gerar o planejamento de implementação. Então eu já tinha rodado alguns segundos atrás o plane context da fase 2 de front-end, então ele já foi na decisão técnica e já leu, mas agora ele vai pegar também... Então, nós teremos uma sessão nesse context.md voltada para essa questão do front-end, que vai ser o guia para o prosseguimento do nosso workflow. Então, vamos deixar que ele leia e caso venha alguma pergunta ou caso gere o arquivo, nós vamos analisar tudo o que está sendo feito para entender.

**[00:55]** aonde que esse workflow vai nos levar. Aqui nós podemos ver os subagentes sendo lançados. Então, nós temos o Inventory Digest Reader, que vai trabalhar lendo o inventário. Então, são um, dois, três, quatro, cinco, seis subagentes que estão lançados. Aqui nós vamos ter uma economia muito grande de tokens e também... um paralelismo do trabalho, então alguns já estão terminando, e aí ele vai dar continuidade à montagem do context.md. Pronto, ele não fez nenhuma pergunta, já recomendou que eu possa rodar o validate, vamos ver o que foi desenvolvido. Então, nós tínhamos feito antes o plane-alf-02, poderíamos até colocar aqui um traço back-end, ele vai acrescentar o sufixo de front-end usando o que ele criou aqui na decisão técnica.

**[01:57]** para poder casar os dois formatos. Então vamos ver aqui o arquivo, então ele vai colocar ali o source and time para os vários arquivos, as capacidades que estão cobertas, o que está fora de escopo, que no caso é o back-end, nós vamos entregar o fluxo completo de cadastro, confirmação, login e recuperação da senha funcionando. Projetos afetados, o Nest GS não tem nada... A declarar, aí vem aqui todas as decisões, vamos minimizando tudo aqui, as capacidades cobertas, decisões herdadas, isso nós já tínhamos visto. E agora vem o inventário.

**[02:47]** Então, eu tenho aqui apontamento para o inventário, são as três telas. Aí eu tenho o resumo sobre a tela, a rota, qual é o verbo e o que nós estamos solucionando ali nos requisitos. Server connected components, quais são os componentes que vão se conectar com o servidor, então o formulário de sign-up, o botão de submeter, a tela de cadastro, enfim. E aí vem as questões abertas, que estão sendo puxadas do nosso inventário, e ver se tem alguma outra coisa além. Ele identificou aqui uma questão em relação aos erros. Componentes planejados, mas não existentes detectados.

**[03:41]** E aí a parte aqui dos testes para o next front change. Já temos aqui um panorama do que precisa ser feito. E aqui nós poderíamos fazer uma revisão, vendo detalhes que foram esquecidos, ou consertar alguma questão. Então agora, voltando aqui, vamos fazer o validate. E dessa vez nós teremos alguns detalhes adicionados. Antes, todo o planValidation que nós tínhamos feito para as tasks, não tinha nenhuma contradição, não tinha nada, então ele passou direto. Agora, como ele vai identificar, nós vamos ver que o validation.md vai ter algumas questões que nós vamos resolver na resolução.

**[04:28]** Temos o validation.md, então temos 15 questões a serem resolvidas, os 7 decisões técnicas, e oito questões abertas do inventário, e uma decisão faltante, esse MD é Missing Decision, que é alguma questão aqui de Cross Layer em relação ao OpenAPI Typing. Então, pronto, vamos dar uma olhada aqui no arquivo. Então ele vai ter todas as questões, o índice delas, para que seja fácil olhar, então, de decisões faltantes. Fase 2 tem escopo de UI ativo, mas não tem decisão técnica com escopo cross-layer.

**[05:24]** Aí temos aqui a decisão da tipagem do OpenAPI, que herda ali as bibliotecas. Bom, depois nós vamos analisar isso. Aí aqui vêm as questões, as decisões técnicas e as questões abertas. do nosso inventário. Não temos gaps de UI, capability consistency também não, temos alguns conselhos aqui. Bom, então vamos, enquanto estou com 14% só, vamos fazer a resolução desses problemas.

**[06:17]** Então agora nós vamos ter uma sessão com bastante perguntas para resolver todos aqueles pontos. Ao rodar o resolving, nós tivemos uma abortagem do processo. Então, o resolve vai recomendar que você pare agora e faça uma pesquisa para poder adicionar um gap que precisa ser desenvolvido que não está coberto aqui. Nós até poderíamos adicionar isso no nosso arquivo atual. Mas ele está falando que não temos uma estratégia de sincronizar o contrato entre front-end e back-end, que tem o escopo cross-layer ou repo-wild, porque envolve os dois repositórios.

**[07:06]** Isso aqui faz sentido, porque nós temos aqui na parte de libs a parte do contrato, mas como que nós vamos fazer essa sincronização? Isso não foi definido. Nós só criamos aqui que tem um contrato, mas como isso vai ser feito? Então, ele fez essa recomendação. Isso não é obrigatório, se eu explicar para ele ou até atualizar o research, Nós poderíamos continuar aqui refazendo os arquivos novamente, mas essa ideia de cadenciar para pegar esses pontos que iriam fazer com que a gente ficasse rateando depois. Então, aqui eu vou... abrir outro Cloud Code e eu vou realizar a implementação disso, baseado no que ele recomendou para mim.

**[08:01]** Então, com esse outro Cloud Code, eu vou dar o Enter nisso. Eu poderia usar o Decide, mas não vejo necessidade, uma vez que ele já disse o que precisava ser feito. E aqui também nós teremos uma implementação bem pequena, mas uma vez que nós... fizemos essa implementação, isso vai fazer com que a gente reveja o nosso contexto novamente, o que vai afetar, vai amplificar a validação, vai olhar outras coisas. E esse modelo é que nós estamos puxando o freio de mão no planejamento para que a implementação seja essa commodity.

**[08:51]** Nós estamos sendo os arquitetos da IA. Então... Ele falou que já está decidido através de duas decisões. Na verdade, não é através de duas decisões existentes. Então, o que nós vamos fazer aqui? Nós vamos pegar todo esse trecho e aí eu vou falar para ele que, dado o que você disse, eu rodei o barra research.

**[09:47]** conforme recomendado, porque aqui o que ele está falando, que eu tenho essa decisão, que nós conseguimos fazer esse contrato. Então, vamos pedir para ele fazer uma análise. O contract sync já está definido como scope cross layer. Deixe-me verificar exatamente a decisão. Talvez ele não tenha visto aqui a questão do contrato, identificando que o OpenAPI é o que está fazendo essa ponte. Então, confirmado, nós temos o escopo. Então, esse Missing Decision é um falso positivo. Então, o que nós vamos fazer aqui é fazer um rerun. Eu posso rodar novamente. Ele está explicando que quando o contexto rodou, retornou quatro candidatos. E eu selecionei três ranqueados.

**[10:59]** Então, isso excluiu... o OpenAPI Docs nest.js, que está correlacionado. Então, nós podemos fazer aqui essa execução, que é essa primeira parte, aí depois, fazendo do contexto, acaba sendo resolvido para os outros. Então, eu vou deixar esse prompt, ou melhor, essa seção aqui, e vou rodar novamente o que ele pediu. Só para deixar o texto ali, eu colei tudo. Então, ele vai rodar isso aqui conforme as instruções e encaixar a decisão correlata de forma correta. Pronto, gerou aqui o novo context.md, agora nós temos essa decisão do OpenAPI, na Verdade, temos mais. São três decisões, quatro foram encaixadas.

**[12:06]** Agora vai mudar o panorama. Eu já tinha rodado aqui o planValidate, vamos aguardar também. Agora está incluindo o TD2, que é a questão do OpenPI Artifact Strategy. E a ideia desse fluxo é justamente essa. Eu posso chegar ali na resolução, ver que eu tenho que validar, entender, tomar outras decisões, ou até implementar alguma coisa antes, ou posso anexar nessa fase. Porque aí sim nós estamos trabalhando com essa ideia de ser um arquiteto, de planejar mais, E a implementação se torna, obviamente, ela é muito importante, mas ela se torna um detalhe no meio do processo, e não o ponto que nós estamos nos concentrando. Esse é o ponto agora com a IA.

**[12:59]** Nós estamos planejando, temos que planejar muito mais do que ficar importando necessariamente com o código, porque é esse planejamento que vai afetar totalmente o código. Agora temos a validação regenerada, vamos olhar. Como ficou? Então, tudo não, não, não. Somente questões em aberto. Aquela questão foi resolvida. E ela consta aqui embaixo. O que é resolvido justamente para que ele possa ir entendendo o progresso dessa validação. Então agora vamos rodar o resolve.

**[13:45]** Ele vai abrir a rodada de perguntas. E vamos tomar as decisões. Aí depois vai rodar o validate novamente. Se estiver tudo ok, podemos ir para o plan build. Agora a rodada de perguntas. Como nós vamos trabalhar com a orquestração da autenticação? Eu vou usar o cookie como já havíamos conversado. Iron Session também é legal. Transparente BFF Refreshing 401 também, porque quando tiver ali um problema, isso vai ficar transparente. Para o formulário React to RookForms, ok. Então essa aqui foi a primeira rodada com essas quatro perguntas. Ele vai fazer mais, nós temos que resolver outras.

**[14:34]** Mais perguntas. Aqui no caso de mutation submission pathway, quando fizermos o post mais fetch, ele faz a chamada direta para o BFF. Ok, aqui não temos nada a decidir. Session stage propagation to client components. Sempre vamos renderizar a seção do lado do servidor. Tudo provido ali pelo layout do projeto. Temos o layout .tsx. O link, ele vai processar o token e o client form.

**[15:28]** Isso aqui também não tem, eu não vou, estou dando uma lida para ver se tem alguma decisão relevante. Confirmação da conta, nós vamos fazer um defer. Não temos isso no momento. Esses são os pontos que nós precisamos declarar para ele, para não fazer nenhum tipo de implementação. Não tem nenhuma tela de confirmação da conta, como nós já vimos. Declarado. A parte do logout, não temos aqui, vou fazer um defer também. Precisa ficar declarado. O reset da senha não está no Figma, porque ele chamou de Forgot Password, reset da senha, também vou fazer o defer.

**[16:27]** E tanto os termos de serviço quanto a política de privacidade, vamos criar... Páginas estáticas. Ele está colocando aqui como um href de hashtag. Então já está bom o suficiente. Não temos form level, error, feedback em relação às telas. Nós podemos colocar um form message mais um alerta. Isso é suficiente, não definimos. São detalhes faltantes. Mostrar um erro embaixo do campo, quando eu estou digitando alguma coisa, ou somente quando eu pressionar o botão de submeter.

**[17:16]** Então, esses detalhes poderiam ser definidos no Screen Inventory e também no contexto, de forma menos técnica. Agora temos aqui o Forgot Password Screen of Footer Show... Ah, isso aqui está errado, né? Ele tinha identificado, então... Eu vou implementar como um Sign-in. O Forgot Password Success, nós podemos mostrar um card de sucesso quando envia. Agora ele está dizendo que os componentes planejados, mas não existentes, temos aqui login de formulário, temos formulários, backlink. O Password Visibility Toggle, aquela parte de você colocar... sem escondido ou não.

**[18:08]** Então, esses detalhes, ele está perguntando se nós queremos planejar isso. Óbvio, são várias questões que nós não decidimos. Então, vou colocar para ele implementar tudo isso. São detalhes que nós estamos acrescentando aqui que, com certeza, não deve gerar problemas para que a IA possa implementar. Mas ela só chega nesse nível justamente porque nós fizemos o inventário. E temos esse processo que é detalhista. Então, pronto. Com tudo isso, vamos ver se ele vai constar agora a validação como clean. Se vai estar... Na verdade, ele não muda como clean, mas se ele vai resolver todos os pontos para a validação constar como clean.

**[18:56]** Ele já fez as modificações no contact.md, adicionou as decisões. E agora está criando o Library Heaps, ele vai adicionar três bibliotecas. Então, o Iron Session, de fato, ele vai usar a biblioteca oficial, mas é um conceito que poderíamos... Na verdade, o Iron Session é a biblioteca, o conceito é Session Stateless, acho que se chama assim. React Hook Form e o React Hook Form Resolvers, que vai ser integrado aqui com essa biblioteca. Então nós já temos o arquivo. Ele adicionou as questões aqui das bibliotecas, alguns detalhes importantes, como que funciona o Require Session.

**[19:52]** E agora teremos o Validation.md atualizado. Acredito que ele só vai fazer as edições porque ele tem que constar tudo. Então, vamos ver se restou alguma coisa. Pronto. Então agora vamos rodar novamente o Validation. Como ele já está colocando para confirmar o status, a princípio estamos... Clean. Ao rodar o validate, ele acusou aqui um UIG, que é um UIGap, justamente por conta da confirmação da conta. Então, essas questões que nós não queremos implementar, elas custam explicar para que nós não tenhamos nenhum problema. Então, ele está falando aqui das telas que eu tenho, a tela de cadastro, login, confirmação da conta e recuperação da senha.

**[20:46]** Então, confirmação da conta está adiada. Eu vou colocar aqui que a tela de confirmação da conta não será implementada nesta fase corrente. Será adiada. Ele conseguiu encontrar o casamento com todas as três telas. Agora, confirmação de conta, eu não tenho nenhum planejamento nesse sentido, mas nós já vemos a evolução. Todos os outros problemas foram resolvidos, não temos mais nada em aberto.

**[21:37]** Não é aquela situação que você fica ali num loop e a IA fica achando sempre um novo detalhe que você tem que ficar numa solução infinita. Então, com isso aqui respondido agora, vamos ver como ele vai solucionar esse detalhe. Então, ele vai adicionar lá no contexto. que é defer para a tela de confirmação, não será implementada na fase corrente, será adiada. Pronto, então não temos nenhum detalhe mais, está resolvido aqui a questão, essa situação, ela vai ser removida lá para as questões solucionadas, nós vamos rodar novamente o plan validate.

**[22:27]** Então vai ficando cada vez mais fácil, uma vez que ele vai evoluindo, ele demora cada vez menos. Quando eu tenho poucas questões. Pronto, então estamos clean, tudo resolvido, agora fica bem mais claro ainda todo esse processo que é criado justamente para poder resolver tudo obscuro que iria dar problema depois, agora nós podemos gerar o build. E mesmo que antes só tínhamos um problema, aqui dentro do validate startDuring ia fazer com que o plain build abortasse. Então nós temos uma trava. Adianta ter uma questão aqui. Ele vai fazer uma validação para as coisas estarem nos trilhos. Sendo aqui o próximo passo o planejamento, nós vamos executar o plan build.

**[23:22]** Mas antes disso, vamos fazer algumas configurações para que o nosso planejamento ainda seja melhor.

---

← [Criando inventários das telas da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a17-criando-inventarios-das-telas-da-fase-02.md) · [Melhorias nas instruções de playwright e msw](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a19-melhorias-nas-instrucoes-de-playwright-e-msw.md) →
