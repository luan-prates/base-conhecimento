---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 4
titulo: "Plano do figma e limites do MCP"
duracao: "07:26"
status: transcrita
conteudo_id: 17922
video_id: "1fbbead0-c169-41e2-9a06-85afe19c786b"
temas: []
---

# Plano do figma e limites do MCP

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Teste piloto no Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a03-teste-piloto-no-figma.md) · [Configuração do MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a05-configuracao-do-mcp-do-figma.md) →

## Resumo da plataforma

### Plano mínimo para integrar Figma com IA
A integração prática com MCP no Figma exige, no mínimo, um plano Professional. O plano Starter serve apenas para experimentação muito limitada, porque oferece poucas tool calls mensais e não sustenta um fluxo real de trabalho. Em ambiente corporativo, os planos Organization e Enterprise costumam atender essa necessidade por meio da inclusão do usuário no workspace da empresa. A decisão relevante não é apenas “ter Figma”, mas ter o nível de acesso que libera Dev Mode e uso operacional do MCP.

### Dev Seat e Full Seat no plano Professional
Dentro do plano Professional, o ponto de corte funcional é o Dev Seat. É esse acesso que libera o Dev Mode, onde ficam a inspeção técnica do frame, informações de CSS, cores utilizadas e dados relacionados ao MCP. O Full Seat adiciona outras ferramentas do ecossistema do Figma, como o Figma Make, e amplia o conjunto de recursos disponíveis. Se o objetivo é integrar design e desenvolvimento com IA, o Dev Seat é o mínimo viável; o Full Seat passa a fazer sentido quando o fluxo também depende das ferramentas extras.

### MCP remoto: leitura e escrita com agente de primeira classe
Retomando o papel do MCP já apresentado anteriormente, o servidor remoto é a opção que habilita o agente como first-class citizen no fluxo com Figma. Ele permite leitura e escrita, e a escrita ocorre por meio do Use Figma. Isso viabiliza cenários em que o agente não apenas inspeciona design tokens, componentes e estrutura visual, mas também altera o arquivo diretamente. Quando o processo exige automação bidirecional entre IA e design, o MCP remoto é a configuração mais completa.

### MCP local: leitura mais rápida, porém limitada
O MCP local é configurado via Figma Desktop e opera com acesso somente de leitura. Essa limitação impede alterações no arquivo, mas reduz a dependência de comunicação com a infraestrutura remota do Figma, o que tende a melhorar a responsividade. Ele funciona bem quando o objetivo é inspecionar o design existente sem editar nada, ou quando outra pessoa continua responsável pelas mudanças no arquivo. O ganho de desempenho vem acompanhado de uma restrição funcional clara: velocidade maior, capacidade menor.

### Trade-off entre nuvem e execução local
No MCP remoto, o arquivo permanece estritamente associado ao ambiente em nuvem e à autenticação do Figma. No MCP local, embora exista sincronização com a nuvem, o arquivo está aberto na máquina do usuário, o que explica a maior eficiência operacional em leitura. A escolha entre os dois modelos não é apenas técnica; ela depende do tipo de autonomia que o agente precisa ter. Em muitos casos, vale manter ambos configurados e alternar conforme a tarefa: remoto para editar, local para consultar.

### Desempenho real da integração
Mesmo com a vantagem estrutural do MCP local em leitura, o MCP remoto tem se mostrado rápido porque foi otimizado pelo próprio Figma. Na prática, o gargalo frequentemente deixa de ser a comunicação com o servidor e passa a ser o tempo de raciocínio e execução da própria IA, tanto ao coletar contexto quanto ao escrever no arquivo. Isso muda a avaliação arquitetural: nem sempre a opção teoricamente mais eficiente produz o maior ganho percebido no fluxo completo. Por isso, instalar o Figma Desktop não é obrigatório quando o uso principal já é bem atendido pelo servidor remoto.

### Limites diários de tool calls
As tool calls representam operações feitas pelo servidor MCP, como buscar contexto de design system, componentes ou design tokens. No plano Enterprise, o limite informado é de 60 chamadas por dia; em Professional, Dev ou Full dentro de organização, o valor sobe para 200 chamadas diárias. Esses números funcionam como controle de uso e prevenção de abuso computacional, especialmente quando agentes fazem consultas excessivas. Para desenvolvimento normal, 200 chamadas por dia tendem a ser suficientes para produzir várias telas e iterar com folga.

### Limitação aplicada apenas à leitura
O ponto operacional mais importante é que a limitação diária incide sobre leitura, não sobre escrita. Consultas como “me dê os componentes”, “me dê o design system” ou “me dê os design tokens” consomem tool calls, porque exigem recuperação de contexto. Já as operações de escrita via Use Figma não entram nesse teto, segundo o comportamento descrito. Isso afeta a estratégia de uso: otimizar prompts e reduzir leituras redundantes é mais importante do que economizar ações de edição.

### Planejamento de uso no dia a dia
O consumo de tool calls depende menos da quantidade de telas e mais da forma como o agente consulta o Figma. Um fluxo bem organizado evita leituras repetidas do mesmo contexto e preserva orçamento diário sem comprometer produtividade. Em muitos casos, o uso real fica abaixo de 100 chamadas por dia, mesmo em desenvolvimento ativo. A restrição, portanto, deve ser tratada como parâmetro de governança e não como impedimento imediato ao trabalho.

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre os planos de contratação do Figma, o que é necessário ter para que você possa usufruir dessa integração com a inteligência artificial. Nós temos esses planos que estão disponíveis, Iniciante, Profissional, Organização, Enterprise. Esses dois últimos são para a empresa. Se a sua empresa tiver o uso do Figma, provavelmente ela deve ter um desses dois planos, então você pode ser incluído ali no grupo. Para poder fazer os testes. Mas, no mínimo, você tem que ter o Profissional, porque o Iniciante te dá seis chamadas de tools do MCP por mês. Então, não dá para poder trabalhar. É apenas para poder fazer um teste muito básico.

**[00:46]** Dentro do Profissional, nós temos três níveis de planos que podem ser contratados. O acesso colaborativo, que é mais básico, que é só para poder incluir uma cadeira. O acesso Dev, que é o mínimo que você deve ter. Com o acesso Dev, você vai ter acesso a esse painel apenas nesse Dev Mode, onde eu estou aqui com o mouse, porque tem a parte do design, eu posso selecionar esse frame e fazer as edições, mudar as propriedades. E na parte de Dev Mode eu faço a inspeção. Tem aqui até a informação do MCP, tem informações de CSS, as cores que estão sendo utilizadas. Então são esses 15 dólares por mês, ou se você pagar anual, vai para 12 dólares.

**[01:34]** Então você tem acesso a esses três serviços do Figma, que ele descreve todos os serviços que estão disponíveis. Se você coloca o acesso full, que tem essa diferença de 4 dólares, aí você vai ter acesso ao Figma Make, as outras ferramentas também. Tem ferramenta de site, tem muitas ferramentas interessantes do Figma. Uma vez feita essa contratação, precisamos decidir como fazer a configuração do servidor MCP. Então, imaginando que nós temos a nossa ferramenta de API, qualquer que seja, nós temos duas opções de servidores MCPs com Figma. O servidor MCP remoto e o servidor MCP local. O servidor MCP remoto permite aquela situação do agente ser um agente de primeira classe.

**[02:26]** Ele tem acesso total de leitura e escrita. Inclusive a escrita usa o Use Figma. Então quando eu quero, do meu agente de A, escrever as coisas e pegar, posso configurar esse servidor remoto. Mas posso configurar o MCP local através do Figma Desktop. Você vai ali no site do Figma, baixa, a ferramenta e faz a ativação dela. Nós vamos fazer isso depois. Mas esse servidor MCP local vai permitir acesso apenas para leitura. Eu não consigo fazer escrita ali no meu palco. Então, para uma situação que você tem o design e não tem que fazer mudanças ou...

**[03:15]** outra pessoa que faz a mudança, você vai apenas ler, vale a pena configurar esse cara, porque ele vai ser mais rápido, ele está rodando dentro da sua máquina, não precisa bater lá no servidor do Figma, às vezes pode ter algum delay, enfim, então a escolha disso aqui é extremamente importante, Inclusive dá para configurar os dois ao mesmo tempo e pedir para o agente de IA usar hora 1 ou hora outro, enfim, dá para fazer algo nesse sentido. A questão é que quando eu tenho O servidor MCP remoto, os arquivos do Figma ficam estritamente ali na nuvem via autenticação. Quando tem um MCP remoto, apesar dele sincronizar com o que está na nuvem, o seu arquivo está aberto no seu computador.

**[04:03]** Então sempre o MCP local vai ser mais eficiente, mas mais limitado. Então tudo tem... Um trade-off. O remoto é a melhor opção. E, na verdade, hoje o remoto tem sido uma opção interessante porque ele foi tunado pelo Figma, então ele é muito rápido para poder fazer a comunicação. O que vai demorar mais vai ser a IA para poder fazer as coisas, tanto de pegar as informações quanto de escrever lá no próprio Figma. Então, obrigatoriamente, você não precisa ter o Figma Desktop instalado, você pode apenas fazer a contratação do seu plano, faz ali o login para que você possa acompanhar as mudanças e aí já é mais que suficiente.

**[04:53]** Outra informação relevante é sobre as limitações de uso do servidor MCP. Nós temos um limite diário. Se você é um usuário Enterprise, do plano Enterprise, você pode fazer 60 tool calls por dia, que são as operações ali do servidor MCP. Então, se você está fazendo alguma coisa de buscar as informações, conta como uma tool call. Qualquer chamada é uma tool call. Se você é um usuário full ou dev numa organização, ou se o seu plano é pró, você tem 200 tool calls diárias, o que já é bastante coisa. Então aqui nesse plano profissional, se você tem aqui o Dev ou o Foo, você vai ter essas 200 tool calls.

**[05:42]** Mas eu digo que eu já passei muitos dias desses 200 e não fui barrado. Eu vejo que isso aqui serve mais como uma referência. Pode ser que outras pessoas já tenham passado por outras experiências, mas o ponto é para não ter abuso. Muitas vezes a IA pode fazer... chamadas excessivas, e tudo isso, obviamente, vai custar recursos computacionais. Então, é importante saber dessas limitações, mas essas limitações, elas valem para a leitura. Quando nós estamos pedindo para o Figma, me dá o design system, me dá os componentes, me dá os tokens de design. Então, tudo isso conta como uma tool call nessa limitação. Quando nós utilizamos...

**[06:31]** O useFigma, acho que ele nem está sendo mencionado aqui, que é atual para fazer mudanças lá de escrita. Não temos limitação para escrita. Então, esses limites só contam para leitura. 200 por dia já dá para você poder desenvolver muita coisa. Você consegue desenvolver muitas telas com seus devidos componentes e tudo mais. Às vezes você vai... chegar nem em 100 tool calls por dia, dependendo de como for o seu desenvolvimento. Depende muito da forma que você utiliza, mas organizando muito bem, dá para você poder fazer tudo o que você precisa diariamente. Então, nós consolidamos aqui as informações básicas, deixando bem claro o que é necessário ter.

**[07:21]** Agora nós vamos começar a fazer algumas configurações.

---

← [Teste piloto no Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a03-teste-piloto-no-figma.md) · [Configuração do MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a05-configuracao-do-mcp-do-figma.md) →
