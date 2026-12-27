---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 15
titulo: "Entendendo a skill de inventário das telas"
duracao: "13:47"
status: transcrita
conteudo_id: 17954
video_id: "799cb230-8daf-4abe-b749-acec8ac52c45"
temas: []
---

# Entendendo a skill de inventário das telas

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Desenvolvendo config, openapi e msw do Next.js - parte 2](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a14-desenvolvendo-config-openapi-e-msw-do-next-js.md) · [Criando arquivo de decisões técnicas da fase 02 de frontend](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a16-criando-arquivo-de-decisoes-tecnicas-da-fase-02.md) →

## Resumo da plataforma

### Por que o inventário de telas existe
Uma tela de front-end não é apenas uma composição visual; ela embute comportamentos diferentes que a implementação precisa distinguir. Na autenticação, por exemplo, a tela de login mistura elementos puramente visuais, interações locais e ações que dependem do servidor. Quando essas intenções não ficam explícitas, a IA tende a gerar uma implementação incompleta ou ambígua. O inventário de telas existe para transformar a interface em uma especificação operacional, dizendo quais componentes existem e o que cada um precisa fazer.

### O que o inventário registra
O inventário lista os componentes de cada tela e associa cada um à sua intenção de uso. Retomando o cenário do login, um campo de texto pode validar entrada e exibir erro localmente, enquanto o botão de submissão dispara uma ação no servidor. Esse mapeamento adiciona uma camada que o design sozinho não entrega com precisão suficiente. O resultado é um insumo mais detalhado para o workflow e também um ponto adicional de revisão humana.

### Quando a skill deve ser usada
Essa skill entra sempre que a fase ou task tiver foco em front-end. Se a mudança for apenas de back-end, ela não agrega valor. Se for somente estilização, basta auditar o Figma e atualizar tokens, sem gerar inventário completo. A decisão de executar a skill depende, portanto, de haver comportamento de interface a ser descrito, e não apenas aparência.

### Modos de execução: fase e task
A skill funciona tanto em modo de fase quanto em modo task. No modo task, ela depende de `context.md` para entender o escopo específico do que precisa ser inventariado. A URL do Figma pode ser passada manualmente, mas também pode ficar disponível no `CLAUDE.md` para automação. Isso reduz atrito operacional e padroniza a coleta de contexto visual.

### Preflight, progresso e economia de tokens
Antes de inventariar, a skill executa um preflight para verificar se existe arquivo de progresso e se há sinais de token drift. Esse cuidado importa porque inventariar muitas telas consome contexto e pode exigir execução incremental com modelos menores. O `progress.md` registra onde o processo parou, permitindo continuar sem refazer tudo. Essa estrutura torna o inventário viável mesmo em fases grandes.

### Descoberta das telas e criação inicial dos arquivos
Se as telas já forem conhecidas, a skill pode recebê-las diretamente e seguir para a execução paralela. Se não forem, ela infere quais telas estão envolvidas, permite informar URLs e faz o parse de cada uma. Nesse momento, já cria um `inventory.md` em estado pendente e o `progress.md`. O inventário, portanto, começa a existir antes da análise completa, o que facilita retomada e rastreabilidade.

### Paralelismo com subagentes por tela
Cada tela pode ser analisada por um subagente separado. Isso melhora performance porque múltiplos inventários são produzidos em paralelo e reduz pressão sobre a janela de contexto do agente principal. O subagente recebe o Node ID e a tela-alvo, consulta o Figma MCP e coleta tanto o contexto estrutural quanto o screenshot. A análise deixa de ser um processamento monolítico e passa a ser distribuída por unidade de interface.

### Classificação dos elementos da interface
Os elementos encontrados são classificados em três grupos. `Presentational` identifica itens apenas exibidos, sem comportamento acionável; `local interactive` cobre componentes com lógica no cliente, como validação, seleção ou mudança de estado; `server connected` marca elementos que disparam efeitos no servidor, como submissão de formulário. Essa taxonomia separa responsabilidades de implementação e evita tratar toda a tela como se tivesse o mesmo tipo de comportamento.

### Reuso de componentes e Code Connect
Depois de classificar o elemento, a skill verifica se ele já existe no Design System ou se precisa ser criado. Com Code Connect no Figma, cada componente visual pode apontar para um arquivo real, como `Components/UI/Button.tsx`, adicionando metadados que aproximam design e código. Esse vínculo melhora a tradução feita pela IA porque reduz ambiguidade sobre qual artefato deve ser usado ou estendido. O ganho é maior quando o time tem infraestrutura do Figma que suporte esse recurso.

### Intenções e capacidades no inventário
Cada item do inventário também carrega uma intenção descrita por verbo no infinitivo, como “submeter login”, “validar os campos” ou “exibir o erro”. Essas intenções são associadas às capacidades já definidas no planejamento do projeto, criando rastreabilidade entre interface e escopo funcional. O inventário deixa de ser apenas uma lista de componentes e passa a registrar por que cada componente existe. Isso é o que permite gerar depois `UI Contracts` e `traceability` no `planBuild`.

### Consolidação, validação e questões abertas
Os blocos produzidos pelos subagentes são agregados no `inventory.md`, onde duplicatas são consolidadas e ambiguidades viram user questions. Ao final, o arquivo traz sumário de capacidades, componentes, telas relacionadas e open questions para tratamento posterior em `planValidate` e `planResolve`. Quando a validação termina, o inventário sai de `pending` para `validated`, e o progresso vai para `completed`. Esse ciclo transforma observações de interface em artefato formal do workflow.

### Estrutura do documento final
O documento final inclui nome da tela, rota, URL do Figma, capacidades cobertas, intenções e componentes associados. No exemplo do login, `login-form` pode aparecer como `server connected` para “submeter login” e como `local interactive` para “validar os campos”, enquanto um `inline-alert` pode ser `presentational` para “exibir o erro”. O mesmo componente pode participar de intenções diferentes, desde que cada papel esteja explicitado. Essa granularidade muda a implementação porque fornece ao fluxo de build uma descrição funcional da UI, e não apenas sua aparência.

## Transcrição

**[00:00]** Nesta aula, nós vamos entender a skill de inventário das telas. Agora nós vamos começar a trabalhar na fase 2 de autenticação. Eu tenho um diagrama como para as outras skills, nós vamos entender o processo que acontece, mas mais importante do que entender o funcionamento da skill, é entender por que ela existe. Para essa fase 2, nós vamos implementar essas três telas. O login de usuário, o reset da senha e a criação da conta. Temos duas telas a serem construídas nesse processo, que é a confirmação da conta, quando o usuário recebe o link no e-mail, clica, vai aparecer ali sua conta, está confirmada, faço o login agora.

**[00:50]** E quando eu faço o requisito da senha, ele vai receber o link no e-mail e vai fazer a redefinição da senha. Então vou deixar essas duas telas como dever de casa para vocês, mas enfim. Pegando aqui a tela do login, nós vemos que essa tela tem alguns elementos que apenas aparecem na tela, eles não têm nenhuma interatividade. Campo de texto tem interatividade, pode desencadear uma lista de erros que pode aparecer aqui abaixo, password a mesma coisa, tem o forgot password, que vai ser um link. e o botão que desencadeia algo no servidor. É uma ação que vai fazer o envio dessas informações através, obviamente, do formulário ou que o botão faça alguma coisa.

**[01:41]** O que eu quero levantar aqui é chamar a atenção em relação a passar essa tela para ser implementada. Primeiro, nós teríamos que criar os componentes. Nós vimos ali que o Implement Design... já faria isso, mas aí resta que a IA entenda como ela vai fazer a construção dos campos de texto, vai criar o formulário conectado com o botão. Então nós temos elementos que são apenas mostrados, outros que têm interatividade local, outros que são conectados no servidor. Nós temos vários tipos de elementos. E quando essas intenções não estão claras, nós aumentamos a chance, isso varia de modelo, para que ele faça as coisas pela metade.

**[02:36]** Então, a ideia desse inventário das telas é que nós tenhamos a tela de login. Então, nós vamos ter um componente campo de texto, esse campo de texto, quando eu digitar alguma coisa, vai ter que mostrar mensagem de erro ou vai desencadear em alguma tarefa local. e o botão vai acabar fazendo uma ação de enviar esses dados lá para o servidor. Então, nós vamos ter uma listagem desses componentes de cada tela e o que eles vão fazer. Então, esse inventário de telas vai ser agregado no nosso workflow, dando muito mais detalhes do que a IA tem que fazer.

**[03:23]** E também é mais uma oportunidade... para que nós revisemos as coisas, porque não basta ter apenas essa tela declarada aqui. Tem muito mais informação por detrás dessas telas. Aqui nós não sabemos as interações que vão acontecer com os elementos. Nós conseguimos até presumir algumas coisas. Então, a ideia é que nós façamos esse inventário de telas toda vez que é uma fase ou um desenvolvimento... que é voltado para o front-end. Então, nós vamos chamar essa skill. Ela vai trabalhar tanto no modo de fase quanto no modo task. Ela faz o inventário diante do contexto. No caso de task, ela vai requerer o context.md para entender o que é necessário.

**[04:15]** Podemos passar a URL do Figma como opcional, mas já poderíamos adicionar isso no CloudMD para que ele pegue de forma automática. Então ela faz um rastreamento inicial, se o que nós estamos passando é apenas back-end ou só estilização. Se é só isso, eu não preciso fazer nada. Se é somente estilização, basta puxar os tokens. Se eu mudei apenas algumas coisas lá no Figma, faço aquela auditoria e atualizo os meus tokens. Caso ela passe dessa etapa, ela vai fazer um pré-fight, olhando se eu tenho um arquivo de progresso. Porque como nós temos muitas telas, isso gasta muitos tokens, nós podemos usar modelos mais modestos e querer fazer cada inventário das telas de forma separada.

**[05:10]** Então o progresso salva onde você está. E também nós já damos uma olhada em token drift, se tem alguma discrepância. Aí, caso isso passe... E nós já podemos aqui passar todas as telas envolvidas. Se eu passar essas telas, ele já vem para esse bloco aqui que vai lançar alguns subagentes. Caso ele não saiba quais as telas exatamente, porque eu tenho a fase 2, eu já sei que são as três telas envolvidas, mas ele não sabe. Então, ele vai fazer uma inferência das telas, vai perguntar o que eu quero.

**[05:56]** Vai dar a oportunidade de eu colocar as URLs, vai fazer um parse de cada URL que eu colocar, e aqui já vai criar o inventory.md de forma pendente, o arquivo vai sendo construído, e o progress.md para que ele saiba de onde parou. Mas, uma vez que chegou na hora de gerar esse inventário, nós vamos lançar subagentes paralelos, um por tela, assim nós ganhamos performance, porque estamos fazendo inventário ao mesmo tempo de múltiplas telas, e também economizamos janela de contexto, porque isso não fica no agente principal. Então, para cada subagente, nós vamos receber qual é o Node ID, qual é a tela que nós vamos trabalhar, ele vai identificar... Ele vai fazer uma classificação do que existe ali, de acordo com as intenções encontradas.

**[07:02]** Aí, ele vai usar o Figma MCP para pegar o contexto do design e também o screenshot. Então, para cada elemento que ele encontrar aqui dentro, ele vai classificar como... Presentational, que é apenas um elemento que é mostrado. Na tela e não tem nenhuma ação, não tem nenhum JavaScript que o usuário faça alguma interação, vai acontecer alguma coisa. Um local interativo, que é esse tipo de componente, como um botão, como um radio button, um campo select, vai ter alguma coisa por trás. E um server connected, que pode ser esse botão, um formulário, em que... nós vamos fazer alguma coisa, vai desencadear alguma coisa para o lado servidor.

**[07:51]** Então, ele vai ver se isso já existe, se já temos um Design System para ele. Coloquei aqui que nós vamos trabalhar com Code Connected, mas vai aqui uma dica. Se você puder ter um plano, se sua empresa puder ter um plano Enterprise do Figma, você consegue ativar esse recurso. Chegando em cada componente, você pode falar assim que esse componente aqui está ligado à pasta Components, barra UI, Button .tsx. Então, nós adicionamos metadados neste elemento, o que melhora mais ainda a tradução. A Yaja vai saber o que se refere no código. Aí nós vamos ter as intenções, eu tenho sempre os verbos no infinitivo.

**[08:39]** Com as capacidades encontradas, então tenho aqui o enviar os dados ou fazer o login, nós vamos ver isso depois. E aí ele retorna um bloco de Markdown com algumas questões que ele encontrou, tem ambiguidade também, mas para cada tela ele retorna. E aí, no agente principal, nós vamos adicionando esses blocos no inventory.md, tem uma bateria de... User Question, para que a gente possa resolver algumas questões. Aí ele vai editando o arquivo e consolidando duplicatas, coisas que poderiam ser... Porque às vezes eu tenho duas telas que têm os mesmos componentes e aí eu posso ter duplicação desses dados.

**[09:31]** Aí depois que ele faz isso, temos uma etapa de validação através das telas. Olhamos para todo o inventário ali e encontramos algumas situações. E aí tem a seção final do arquivo, que vai ter um sumário com as capacidades, os componentes, a tela que está relacionada. Vamos ter open questions, que vai ser validado lá na frente pelo plan validate, depois no plan resolve nós resolvemos essas questões. E aí ele muda... O inventário para dependente para validado e o arquivo do progresso para completed e gera o arquivo final na pasta de inventários, se é de fase ou se é de task dentro da pasta de tasks, porque é uma questão específica ali para a task em si que nós estamos desenvolvendo.

**[10:32]** Poderia ser até dentro da pasta de inventário também. Mas aí nós teremos os consumidores disso. O plain context vai lançar o subagente que vai ler esses inventários para consolidar o contexto. No plain build, vamos ter uma área que vai ser gerada ali no plano de implementação, que é UI Contracts, mais a traceability, para que nós possamos ter todo o rastreamento e... todo o panorama do front-end. Aí na parte de implementação, Nós vamos fazer o uso da skill Implemented Design, Isso já está dentro, inclusive, da skill, Ela vai lá na URL, por si e faz a implementação, Mas aqui ele não precisa ler o inventário novamente, Porque tudo já foi consolidado aqui pelo contexto e também usado pelo Plan Build.

**[11:32]** Então aqui embaixo nós temos... Uma prévia de como vai ficar esse documento. Então, Ele vai ter lá o Screen Inventory da fase e tal. Aí, eu coloco, na verdade, ele vai colocar o nome da tela. Vamos ter uma rota envolvida para essa tela, Porque ela vai ser acessível através de uma rota. Aí tem a URL do Figma, As capacidades que estão sendo cobertas, Lá no planejamento do projeto. E aí, os verbos da intenção. Então, tem o submeter login. Então, é coberto por aquela capacidade. Vai envolver o componente de login form.

**[12:22]** Então, isso aqui é um server connected. Ah, tem o validar os campos. Então, Tem o login form também e ele vai ter o local interactive. Então, significa que ele vai ter um JavaScript. Ah, vou exibir o erro. Então, está sendo coberto também pela mesma capacidade, vai ser o inline-alert, Isso aqui é apenas algo aleatório, e ele é presentational. Então, eu tenho uma lista desses componentes, Se ele é novo, se ele vai ser reusado, Que ele já existe em algum lugar, então ele vai colocar yes, Então, vai estar em determinado arquivo. E aí, tem as decisões que vão... Estar em volta desses componentes.

**[13:12]** Aí vamos ter aqui A parte final com as questões abertas e um sumário de tudo isso que foi feito. Então, Mais abaixo aqui nós temos alguns Detalhes sobre o que é ser Presentational, Local Interactive, Server Connected, para ele poder fazer essa Classificação. Então, uma vez que nós rodamos isso, temos esse documento. Vai mudar, já está claro, Vai mudar totalmente a forma como nós vamos Trabalhar no desenvolvimento do nosso front-end.

---

← [Desenvolvendo config, openapi e msw do Next.js - parte 2](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a14-desenvolvendo-config-openapi-e-msw-do-next-js.md) · [Criando arquivo de decisões técnicas da fase 02 de frontend](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a16-criando-arquivo-de-decisoes-tecnicas-da-fase-02.md) →
