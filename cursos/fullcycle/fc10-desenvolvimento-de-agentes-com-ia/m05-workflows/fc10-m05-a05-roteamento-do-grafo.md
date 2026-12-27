---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 5
titulo: "Roteamento do grafo"
duracao: "11:46"
status: transcrita
conteudo_id: 18569
video_id: "b440c0be-6c0d-446b-a7f9-b37a31f0c1dc"
temas: []
---

# Roteamento do grafo

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [Criando nó function code para triage do ticket](../m05-workflows/fc10-m05-a04-criando-no-function-code-para-triage-do-ticket.md) · [Criando agente de atendimento com MCP](../m05-workflows/fc10-m05-a06-criando-agente-de-atendimento-com-mcp.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos dar continuidade ao conceito de Node e também de Function Code. Para aplicar uma melhoria e também aprender um novo conceito também com workflows. Nós temos esse nó de triagem do ticket, que consulta o ticket, vê se ele é fora do escopo, faz uma definição no ticket ou até mesmo se ele não foi encontrado, retorna uma mensagem. Então nós já podemos ver aqui que essa triagem ainda não terminou, nós vamos ter mais códigos sendo adicionados aqui. Daqui a pouco essa triagem pode ficar tão grande que ela incorpora muita responsabilidade, ficando difícil de testar, de manter, de acrescentar novos códigos.

**[00:47]** Essa parte, por exemplo, do Out of Scope, é responsabilidade da triagem? Não. Isso aqui é uma definição própria quando o ticket é fora de escopo. Deveria ficar em um outro lugar. Então aqui mais uma vez, nós não precisamos colocar em agente. Nós podemos continuar trabalhando de forma determinística. Para isso nós podemos então diluir isso em um outro nó. Então eu vou usar barra node, já vou colocar o async de uma vez, def, e aí nós devemos sempre, é bom que a gente sempre... coloque um nome sugestivo. A própria IA já está identificando que eu vou fazer um handle Out of Scope Ticket Node, seria um ótimo nome. Então sempre coloque um verbo para o que você vai fazer.

**[01:38]** A gente está fazendo uma triagem, eu estou lidando com isso, mas aqui eu vou colocar um nome melhor, um ticket, ou melhor, um Refuse Ticket Node. Então aqui eu recebo o contexto. E na verdade ele já fez tudo. Vamos fazer tudo logo de cara. Como nós vamos precisar aqui do Ticket ID, porque nós vamos precisar recuperar o ticket aqui mais uma vez. O state também é aceito como parâmetro no Function Code. Então eu não preciso pegar ele dessa forma. Você decide como você pegar. Então eu preciso desse trecho aqui, porque senão eu não tenho garantia que aqui eu tenho... um Ticket Model.

**[02:34]** Eu posso ter None on Ticket. Pode acontecer que alguém faça a exclusão. Então, é uma segurança que nós temos. Então, colocamos aqui a mesma mensagem e, obviamente, à medida que esse código vai crescendo, essas mensagens podem ser colocadas em constantes, nós podemos melhorar esse código. Então, vem esse trecho de código, que é o mesmo de cima. Só precisa estar alinhado, porque senão o Python não vai deixar que a gente execute corretamente o código. Então, aqui não preocupo se é um Out of Scope, eu sei que já é. Então, veja, mais uma vez a gente está consultando aqui e aqui também.

**[03:21]** E aí, nesse caso, não adiantaria se a gente quisesse colocar, por exemplo, um contexto de state colocando o ticket. Isso aqui até nos ajudaria a não ter que consultar novamente. Mas lembra do que eu falei do state lá atrás? Em relação a que a gente tenha que garantir que isso seja serializável ou deserializável Facilmente, colocar um objeto mais complexo como esse, de um RM, pode nos trazer surpresas. E até mesmo com um RM qualquer, quando a gente faz um get duas vezes logo em seguida, ele armazena isso em memória. Então, isso não é um problema.

**[04:15]** Então, você pode usar o state. Caso você veja que o seu objeto não vai trazer nenhum problema se ele for precisar ser deserializado novamente. Mas tome cuidado com isso. Aqui eu vou usar esse artifício do SQLAlchemy, que nem consulta ele vai fazer no banco de dados. E aí você pode ativar cache, enfim. A gente entraria em outras searas, mas aqui nós já vemos que pode acontecer de você ter que recuperar a informação, sendo que você não escolheu. Transmiti-la através do state. Então são várias formas da gente trabalhar. Mas agora a questão é, se eu ver que é out of scope, o que eu vou fazer? Como que eu vou conectar? Eu vou chamar esse node diretamente?

**[05:03]** Não, nós não vamos chamá-lo diretamente. Nós só vamos produzir um evento em que na actions, vamos passar um event actions e aqui em cima. Temos que importar de eventos. A gente ainda não colocou. Então, google.adk.events. Import event actions. Nesse event actions, nós temos muitas informações que podem ser passadas. Uma leva de informações. Mas tem informação chamada de route. E aqui eu vou colocar refuse. É um nome que vai permitir rotear através do nó no nosso workflow.

**[05:57]** Então, quando esse nó de triagem for executado, eu posso passar um dicionário falando assim, se for refuse, vai ser refuse ticket node. Então, olha só que legal isso. Nós estamos criando um evento que vai causar um redirecionamento no grafo. Na verdade é só o caminho. Então nós podemos colocar assim que nós temos a triagem e agora temos uma ramificação, um refuse. Então, da triagem vem para cá, mas se não for triagem vai para outro lugar.

**[07:07]** Então, através do... nós criamos esse redirecionamento. Agora, a nossa triagem fica exatamente só para fazer a triagem ou para já quebrar o comportamento logo de cara, permitindo que a gente adicione outras coisas. Então, temos mais um nó determinístico. Pronto. Vamos fazer o mesmo sistema de antes. Na verdade, aqui eu saí. Já vou deixar o SQLite aqui. Fiz dois Ctrl -C, não deveria ter feito, mas ele tinha quebrado já o servidor. Então, voltando para o Receptionist, temos esse aqui que eu quero falar de novela.

**[07:57]** Eu não vou reusar o ticket, eu tenho que criar um novo. Então, chamou o ticket classifier, registrou o ticket. Ok, então agora vamos pegar o ticket resolution, passar o state de ticket ID e esse valor. e vamos passar um A. Então, agora, nosso grafo já ficou um pouquinho mais complexo. Do start, ele foi para a triagem, da triagem foi para o nó function code de recusa, e aí teve o end.

**[08:46]** E aqui teve, obviamente, a operação do banco de dados, então aqui nós ficaríamos mais livres para fazer notificação e etc. Ou até mesmo, pense, Poderíamos nem ficar preocupando com notificação aqui do Refuge, poderíamos ter um Notification. Vamos pensar que, a não ser que aconteça algum problema muito grave, nós vamos querer notificar o usuário. Então, poderíamos considerar que a mensagem que vamos registrar ali como resultado é uma notificação, envio de e -mail, WhatsApp, qualquer coisa assim. Seria também essas notificações agregadas. Então vai de acordo com o seu entendimento. Mas aqui ele mostra que a triagem não tem um default.

**[09:37]** Porque uma vez que eu crio essa ramificação, como ela está presente aqui, e se acontecer, nós não fizemos ainda, mas se acontecer... de não entrar nesse if, ele vai ficar a ver navios. Então, ele está colocando esse default porque nós conseguimos criar aqui um default também. Aqui é o roteamento, chave valor. Então, eu consigo colocar um default. Ah, o default vai para tal lugar. Mas, obviamente, nós não estamos preocupados com isso no momento. Porque, no final das contas, vai sempre para algum lugar. Se quisermos usar o default, importamos o default route, que é apenas... uma string default declaramos aqui default route e aqui poderia ser um xpto node ou um agente ou um human input ou uma tool nós já falamos que o node pode ser qualquer coisa então você pode decidir qualquer coisa aqui, mas nós não vamos fazer nada aqui no momento.

**[11:04]** Então tivemos aqui o nosso roteamento e criação de mais um Node, que é o de Refuge. A ideia é sempre mantermos organizados, Que o Node execute um bloco específico, As mesmas boas práticas de funções menores, mais enxutas. Vai ser muito bom para esse contexto. No final das contas, Nosso processo até o momento é totalmente síncrono, não teve nenhum agente, Não tem nada que a gente consiga pegar de LLM, Porque nós estamos apenas produzindo um gráfico até o momento.

---

← [Criando nó function code para triage do ticket](../m05-workflows/fc10-m05-a04-criando-no-function-code-para-triage-do-ticket.md) · [Criando agente de atendimento com MCP](../m05-workflows/fc10-m05-a06-criando-agente-de-atendimento-com-mcp.md) →
