---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Comunicação e resiliência"
aula: 6
titulo: "Websockets vs SSE"
duracao: "04:31"
status: transcrita
conteudo_id: 15397
video_id: "8f550d7e-8673-4881-b583-cc8f4e95930f"
temas: []
---

# Websockets vs SSE

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Comunicação e resiliência](fc02-m04-comunicacao-e-resiliencia.md)

← [Tópicos, Filas, Kafka e RabbitMQ](../m04-comunicacao-e-resiliencia/fc02-m04-a05-topicos-filas-kafka-e-rabbitmq.md) · [Protobuf VS Flatbuffers](../m04-comunicacao-e-resiliencia/fc02-m04-a07-protobuf-vs-flatbuffers.md) →

## Resumo da plataforma

### Tempo real como alternativa ao polling
Comunicação em tempo real reduz a necessidade de o cliente ficar consultando o servidor repetidamente para descobrir se algo mudou. Em vez de fazer polling em intervalos fixos, a aplicação mantém um canal aberto para receber atualizações assim que elas acontecem. Isso importa quando a latência percebida precisa ser baixa e quando consultar o servidor o tempo todo gera desperdício de requisições. O ponto central não é “usar tecnologia moderna”, mas escolher um fluxo contínuo quando o caso realmente pede atualização imediata.

### WebSocket
WebSocket é um canal persistente e bidirecional no qual client e server podem enviar mensagens a qualquer momento. Esse modelo serve quando a troca acontece nos dois sentidos durante a mesma sessão, como em chat e troca contínua de mensagens. A vantagem não é apenas velocidade; é eliminar o padrão de requisição-resposta para permitir conversa contínua. Quando o cliente também precisa publicar eventos ou comandos em tempo real, WebSocket faz sentido estruturalmente.

### Upgrade de HTTP para WebSocket
A abertura de uma conexão WebSocket começa em HTTP e depois faz um upgrade para um canal persistente sobre TCP. Esse passo inicial aproveita a infraestrutura já comum da web, especialmente no browser, e depois muda o protocolo para suportar comunicação contínua. O efeito prático é sair do ciclo tradicional de request/response e manter a conexão aberta para troca de mensagens. Esse detalhe explica por que WebSocket parece “nascer do HTTP”, mas opera com comportamento diferente depois do upgrade.

### Complexidade operacional de conexões persistentes
Manter conexões abertas continuamente aumenta a complexidade operacional da solução. Autenticação, isolamento entre usuários, controle de sessão e garantia de que uma mensagem chegue ao destinatário correto passam a exigir mais cuidado do que em chamadas HTTP convencionais. Além disso, conexões persistentes mantêm estado e consomem recursos por mais tempo, o que afeta escalabilidade e operação. Por isso, WebSocket não deve ser escolhido apenas por hype ou porque “tempo real parece melhor”.

### SSE
Server-Sent Events, ou SSE, é um canal persistente em que somente o server envia dados para o client. Ele atende cenários de atualização contínua unilateral, nos quais o cliente apenas escuta mudanças sem precisar responder pelo mesmo canal. A implementação costuma ser mais simples do que WebSocket porque o fluxo tem uma única direção bem definida. Quando o problema é “o servidor precisa empurrar atualizações”, SSE frequentemente resolve com menor custo conceitual e operacional.

### Critério de direção do fluxo
A decisão entre WebSocket e SSE começa pela direção do fluxo, não pela popularidade da tecnologia. Se client e server precisam trocar mensagens continuamente nos dois sentidos, o requisito é bidirecional e aponta para WebSocket. Se o cliente só precisa receber atualizações, como em dashboards e notificações, o fluxo é unilateral e SSE tende a ser mais adequado. Escolher pela direção correta evita superdimensionar a arquitetura.

### Dashboard e notificações contínuas
Retomando o cenário de atualização contínua, um dashboard que muda conforme os dados do servidor são atualizados não exige que o client envie mensagens o tempo todo. Nesse caso, o cliente apenas permanece conectado esperando novos eventos, o que encaixa naturalmente em SSE. O mesmo vale para notificações gerais da aplicação quando o papel do front-end é só receber e renderizar. Usar WebSocket aqui pode funcionar, mas introduz uma capacidade bidirecional que o caso não precisa.

### Erro de escolher WebSocket por hype
Um erro comum é abrir conexão WebSocket apenas para o servidor empurrar mensagens, ignorando que SSE já cobre esse padrão. Isso adiciona complexidade sem ganho funcional, porque a bidirecionalidade fica ociosa. Em arquitetura, tecnologia mais poderosa não é automaticamente tecnologia mais adequada. O critério correto continua sendo o requisito real de comunicação e o custo aceitável para operá-la.

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente está ficando na mesma página, a gente acabou de falar um pouco de algumas ferramentas e etc., algumas são hypes, algumas geram uma discussão danada toda vez que a gente fala isso, eu quero falar sobre uma outra forma de comunicação que é muito comum nos dias de hoje e que, assim, é amplamente utilizado. Esse tipo de comunicação a gente pode chamar de tempo real ou real time, da forma como você queira trabalhar. O grande ponto desses tipos de formato aqui de comunicação é que nesse caso eles dependem, tá? Existe existe sincronismo aqui nesse caso, tá?

**[00:45]** Que é o quê? Uma forma de a gente conseguir trabalhar pensando mais em tempo real é o quê? Trabalhar com, um, WebSockets, tá? E a grande sacada aqui do WebSockets, no final das contas, é que ele tem uma conexão bidirecional, tanto o client e o server conseguem enviar mensagens. Legal? Uma outra coisa interessante aqui do WebSockets é que ele usa o protocolo HTTP, mas depois a conexão é feita um upgrade na conexão, vamos dizer assim, e daí ele começa a trabalhar diretamente ali com o TCP, e daí a gente tem essa parada do solicitar o upgrade, né? Então, quando você manda e pede pra abrir ali, por exemplo, no browser pra você começar a trabalhar com o WebSocket, a sua requisição inicial é lá no HTTP, você vai ver que se você estudar, existe uma solicitação, como se fosse um upgrade falando, olha, essa conexão HTTP agora, eu quero upgradear ela, e a partir de agora a gente vai manter um canal aberto de comunicação TCP para que o client e o server eles consigam mandar mensagens, tá? WebSockets, ele é muito ideal, cara, pra chat, né?

**[02:10]** Troca de mensagens, qualquer coisa desse tipo, WebSocket ele acaba sendo muito eficiente porque ele permite tanto que o client e o server consigam trabalhar, né? Obviamente, tem muita complexidade porque você tem que ter ferramentas e formas de autenticação, né, garantir que uma pessoa não receba mensagem de outra tem muita coisa ali que você tem que tomar cuidado, não é simples né, mas novamente é mais uma forma de a gente colocar pra gente se comunicar outra forma aqui de comunicação galera, e essa forma é interessante porque eu vejo poucas pessoas utilizando e às vezes utilizam WebSockets do que essa forma, que é o famoso Server Sent Events, né?

**[03:01]** Ou o famoso SSE. O Server Sent Events, tá? Bas famoso SSE. O server-centered events, basicamente, ele tem comunicação em tempo real de forma unilateral. O que isso significa? Que somente o server envia dados. O que eu vejo nos dias de hoje é muita gente abrindo conexão WebSockets somente para o servidor mandar mensagem, porque essa pessoa não sabia que existia algo chamado de Server Center Events. Então, essa é uma forma muito fácil de se trabalhar. Pessoal, é muito fácil realmente de implementar Server Center Events. Basicamente, você permite que a gente tenha um canal aberto de comunicação, legal?

**[03:47]** Então se você precisa, por exemplo um dashboard que se atualize notificação de forma geral na sua aplicação cara, SSE é o que é imagina se você quer um dashboard conforme vai atualizando os dados, ele já vai mudando tudo em tempo real, tem muita gente que usa o WebSockets pra fazer isso sendo que o client nesse momento ele não precisa ficar mandando mais informação pro server eu só fico esperando novas informações do server, então o server sent events aí é uma abordagem fantástica simples de ser utilizada mas eu vejo ainda que muita gente acaba desconhecendo. Beleza? Então, próximo vídeo a gente tem mais coisa pra ver.

---

← [Tópicos, Filas, Kafka e RabbitMQ](../m04-comunicacao-e-resiliencia/fc02-m04-a05-topicos-filas-kafka-e-rabbitmq.md) · [Protobuf VS Flatbuffers](../m04-comunicacao-e-resiliencia/fc02-m04-a07-protobuf-vs-flatbuffers.md) →
