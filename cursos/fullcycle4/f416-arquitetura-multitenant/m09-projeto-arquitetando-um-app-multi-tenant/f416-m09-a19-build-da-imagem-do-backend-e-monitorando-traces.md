---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Projeto: Arquitetando um app multi-tenant"
aula: 19
titulo: "Build da imagem do backend e monitorando traces com Jaeger"
duracao: "07:17"
status: transcrita
conteudo_id: 17627
video_id: "e7d03037-31d4-4b69-839c-073a7cd57eb2"
temas: []
---

# Build da imagem do backend e monitorando traces com Jaeger

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Projeto: Arquitetando um app multi-tenant](f416-m09-projeto-arquitetando-um-app-multi-tenant.md)

← [Testes de Consumers](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a18-testes-de-consumers.md) · [Conclusão](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a20-conclusao.md) →

## Transcrição

**[00:00]** Olá, pessoal. Tudo bem com vocês? Espero que sim. Nesta aula, vamos falar de OpenTelemetry e monitoramento dos traces utilizando o Jaeger, tá bom? Vamos fazer o seguinte. Voltei ali para o nosso código com o qual nós estávamos trabalhando, remontando. Vou descomentar o que nós tínhamos comentado ali. Lembra que a gente comentou aqui para poder codificar, testando ali o nosso o nosso back-end diretamente, agora nós vamos subir a imagem dele, tá bom? Então, eu descomento aqui o Docker Compose, volto o Nginx e volto ele aqui para o Composer, chamo aqui o nosso terminal, vou dar um make build image, ou seja, vou pedir para ele buildar a imagem baseando-se no nosso back-end aqui, ele está buildando a imagem, tá? Essa imagem vai ficar disponível para você aí no teu Docker, ou seja, O binário está aqui, o compilado, e a imagem está lá no nosso Docker Images, tá bom? E agora é subir. Make. Start. Logs. Vamos subir ali os containers. Aguardar ele subir e ficar todos saudáveis.

**[01:21]** Subiram todos. Vamos dali, antes de chamar o nosso Jaeger, vamos fazer umas chamadinhas aqui, tá? Vou entrar ali no NGINX, começar a chamar ali via NGINX, né? Vamos pegar um tokenzinho novo. Então, tá aqui. Vamos pegar um token e vamos cadastrar ele aqui nas variáveis. Então, vamos colocar esse token aqui e vamos pegar também o task aí de novo, tá? Vou fechar aqui, não vou mais utilizar. Se eu bater aqui, ele vai me retornar vazio, não tem nenhuma tarefa cadastrada. Vamos criar uma tarefa aqui. E, opa, vamos pegar esse ID. Vamos chegar aqui em teste EMS também. Está correto? Eu acho que nós mudamos aqui para o outro aspecto. Sim, isso mesmo.

**[02:09]** Nós pegamos um token, cadastramos uma env, e agora vamos cadastrar o ID que nós fizemos, tá bom? Aí vamos chamar aqui o getTasks, a série fixa aqui, e a tarefa que nós criamos agora, tá certo? Vou fazer também o updateTask, para poder aparecer. Vou executar aqui o paginator, beleza? Agora, vamos subir aqui um Chrome na nossa máquina. Eu vou chamar aqui o Jaeger, vamos lá, localhost Na porta 16686, é a porta que você consegue conferir aqui no Docker Compose, qual é a porta do Jaeger. Você consegue vir aqui se tiver alguma dúvida. Procure ele aqui, a porta dele aqui. Vamos ali no serviço TaskFlowService, todas as operações, mas você pode filtrar também, eu quero só ela, FindTrace. Opa, todos os traces aqui, olha que legal. Vamos pegar aqui, por exemplo, o do PUT. Esse PUT, ele demorou 13.57 milissegundos, porque ele fez tudo isso aqui, ó. Vamos lá.

**[03:15]** O nosso sistema levou esse tempo aqui para processar a requisição. Depois ele abriu aqui esse SQL Query, o qual ele executou o Exist. O Exist demorou esse tempo. Depois levou mais um pouco processando e fechou os row close. Depois ele preparou uma outra chamada lá de SQL para fazer a atualização, ou seja, a atualização dos dados foi mais rápida do que o Exist. Depois ele foi lá, fez a execução, está vendo agora, do update? Aqui foi o prepare e aqui foi a execução do update, está vendo? E aqui foi o tempo que o producer levou para enviar a mensagem para o local stack. Por isso que demorou 13.57 total nessa chamada. Voltando aqui, vamos pegar um outro. Cadê o create aqui? Aqui o post, está vendo? Levou 15 também. Esse daqui levou... O consumer levou 4 milissegundos. Vamos pegar esse aqui, por exemplo, o nosso consumer.

**[04:14]** Ele levou esse tempo aqui para inserir na task history um novo histórico, 736 microsegundos. Então, o Gol levou esse tempo aqui na nossa aplicação, depois o banco levou esse tempo no prepare, depois levou este tempo aqui na execução do SQL e, ao finalizar, levou este tempinho aqui para, após a inserção, finalizar ali o consumo. Olha que legal, pessoal. Eu consigo ter uma visão geral do que está acontecendo a cada chamada, tá vendo? Essa aqui foi bem rápida, não sei de que referente é essa, vou descobrir aqui. Foi o SQL das migrations, né? Muito rápida até. Essa daqui é do consumer, essa daqui vai pegar ali o histórico do SQL, quando a gente bateu ali para trazer o histórico, ele fez um count.

**[05:02]** que é o que o Colibri faz, ele faz um callout, depois ele vai lá e faz o zero close, ele faz uma query para trazer os dados que você pediu e fecha essas queries, tá bom? Isso aqui é o YAG, gente, isso se chama trace, você consegue pegar insights muito bacanas com ferramentas como essa. Vou mostrar aqui o Flame Graph, você consegue ver aqui em forma de cascata, você também tem outra visão de gráfico aqui também, que legal, você consegue ver quem demorou, em que etapa foi, ou seja, a chamada, ele fez ali um query e depois fez um row close, tá? Tem estatísticas também gerais, que você consegue pegar em sites aqui, e um span table ali geral, que você consegue pegar todos os spans que aconteceram nessa chamada. Pessoal, o valor dessas ferramentas é gigante, tá? Tem várias ferramentas que você pode utilizar de mercado para poder ver esses traces de diversas formas. Tem o Jaeger, tem o New Relic, tem o Grafana e, nossa, tem a da Elastic, Tem da galera da Grafana Labs. Pessoal, tem muita coisa boa ali. Muita coisa importante. É fundamental que, na era atual, você precise muito de observabilidade. Você precisa muito enxergar o que está acontecendo no seu sistema. Vou lhe dar um exemplo. Você recebeu um chamado. Está demorando muito para atualizar essa tarefa aqui.

**[06:23]** Basta você vir na sua ferramenta de tracing e olhar. Essas requisições estão demorando por quê? Quem é que está sendo gargalo? Está sendo gargalo é que existe o Byredi, por exemplo, aqui. Toda vez que vai verificar se existe por esse tenant, por esse ID, está demorando bastante. Um milissegundo? Vamos dizer que fosse um segundo. Você ia lá, poxa, deve estar faltando algum índice, deve estar faltando alguma coisa, porque toda vez que eu faço essa consulta, está demorando muito. Aí você já tem ali o site, já vai no ponto de origem, corrige, volta a testar, e aí você nota aqui a diferença na sua ferramenta ou quanto melhorou a performance do teu código. Está entendendo a importância de ferramentas como essa? Pessoal, Fico por aqui, espero que vocês tenham visto a ferramenta de uma forma superficial, mas tenham pego o detalhe do sabor, do valor que ela tem, e te vejo na próxima aula.

---

← [Testes de Consumers](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a18-testes-de-consumers.md) · [Conclusão](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a20-conclusao.md) →
