---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 3
titulo: "Conceitos iniciais"
duracao: "06:11"
status: transcrita
conteudo_id: 9933
video_id: "52b468bb-a03f-4276-afa9-818632662825"
temas: []
---

# Conceitos iniciais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Código-fonte](../m05-grpc/f316-m05-a02-codigo-fonte.md) · [gRPC HTTP2 e Protocol Buffers](../m05-grpc/f316-m05-a04-grpc-http2-e-protocol-buffers.md) →

## Transcrição

**[00:00]** Bom pessoal, conforme eu falei no vídeo anterior, a gente vai começar a falar especificamente agora sobre GRPC, beleza? Então vamos nessa pessoal, o seguinte, o que é GRPC? GRPC é um framework desenvolvido pela Google que tem o objetivo de facilitar o processo de comunicação entre sistemas de uma forma extremamente rápida, leve e independente de linguagem. Isso aí para a gente é extremamente importante, porque quando a gente fala que é um framework significa que é um conjunto de ferramentas, um conjunto de protocolos, um conjunto, entre aspas, de recursos para que você consiga realizar a comunicação entre sistemas.

**[00:45]** O mais bacana, você vai entender que esse cara aqui é extremamente leve e altamente performático quando você está trabalhando no dia a dia, legal? A outra coisa importante também é que apesar de o GRPC ter sido criado pela galera da Google, hoje em dia o projeto é mantido pela CNCF, a Cloud Native Computing Foundation, que é o mesmo órgão que cuida de projetos como Kubernetes, como OpenTelemetry e muitos outros aí. Beleza? Agora, a grande questão que você deve estar pensando aqui é o seguinte, Wesley, você está enchendo o peito para falar sobre GRPC e tudo mais, mas afinal de contas, em quais casos que eu consigo utilizar?

**[01:30]** Vamos lá. O seguinte, normalmente você vai ver muito a utilização de GRPC quando você está trabalhando com microserviços, por quê? Porque você precisa de comunicação entre sistemas o tempo todo. Então essa comunicação precisa ser leve, ela precisa ser rápida, ela precisa ter segurança das duas partes e o GRPC vai te ajudar com isso. Uma outra coisa também é que você vai perceber que você sim, você consegue trabalhar com apps mobile fazendo chamadas diretas GRPC. Os browsers, de forma geral, existem um projeto chamado GRPC Web, porém não é maduro o suficiente ainda. Então de forma geral você vai ver aplicações back-end se comunicando, mobile se comunicando com back-end utilizando o GRPC.

**[02:17]** E raramente você vai encontrar, por exemplo, um browser fazendo chamadas GRPC, beleza? Seguinte, uma coisa interessantíssima quando a gente está falando sobre GRPC é que existem algumas linguagens de programação que, baseado em uma estrutura de um arquivo, a gente vai falar sobre isso, você consegue fazer geração automática de código para que você tenha tudo configurado para você somente sair implementando os métodos das regras da sua aplicação. Uma outra coisa super importante é que você vai entender que o GRPC é uma plataforma, um framework novo, principalmente porque ele consegue rodar via web no protocolo HTTP2.

**[03:09]** E o porquê que isso para a gente é muito importante? Porque HTTP2 consegue trafegar dados em binário e também HTTP2 consegue fazer o que? Ter comunicação bidirecional, ou seja, quando você trabalha com HTTP 1.1, por exemplo, você manda uma request e recebe uma response apenas. No HTTP2 você consegue manter uma request, manter o canal de comunicação atualizado, aberto e receber diversas responses ou enviar diversas requests em apenas uma conexão. Então isso muda completamente o jogo. Uma dica que eu dou para todo mundo aqui, comece a utilizar HTTP2 para todas as suas aplicações.

**[03:54]** Você vai ter um ganho enorme de velocidade sem mudar uma vírgula na sua aplicação. Beleza? E agora, antes da gente encerrar esse vídeo, para que a gente não fique com vídeos muito longos e etc., eu queria falar sobre linguagens com suporte oficial ao GRPC. Vamos entender como é que ele organiza isso aqui. Você vai perceber que o GRPC tem um suporte oficial para a linguagem Go. Ele tem um suporte oficial para a linguagem Java e ele tem um suporte especial para C. Mas a grande sacada é que, como C é uma linguagem super coringa, ela consegue ter bibliotecas que conseguem compor outras linguagens de programação.

**[04:45]** Então, por exemplo, eu consigo através do GRPC C utilizar o C++, eu consigo utilizar no Python, eu consigo utilizar no Ruby, eu consigo utilizar no Objective-C, eu consigo utilizar no PHP, eu consigo utilizar no C Sharp, eu consigo utilizar no Node.js, por exemplo, eu consigo utilizar no Dart. Por quê? Porque todas essas linguagens de programação, elas conseguem fazer leituras de biblioteca em C. Então, com isso, você consegue ter as implementações, vamos dizer, como se fossem módulos que você bota para rodar nessas outras linguagens. Então, isso é muito inteligente ao invés de você querer sair fazendo uma implementação nativa para todas as linguagens de programação, uma vez que o C consegue resolver.

**[05:32]** Tanto o Go como o Java, os exemplos que a gente vai fazer daqui para frente, inclusive, vão ser feitos em Go. Não se preocupe como é que está aí o seu conhecimento em Go, tá? A gente vai conseguir superar esses pontos, mas eu acho que a grande sacada é que quando você tem um suporte mais nativo mesmo, você tem recursos que vão te ajudar, inclusive como os de geração de código. Beleza? Bom, galera, era isso que eu queria falar aqui nesses alguns slides, a gente tem alguns aí próximos, mas vamos seguindo aí, vamos seguindo para que você consiga entender essa ideia do gRPC. Vamos nessa.

---

← [Código-fonte](../m05-grpc/f316-m05-a02-codigo-fonte.md) · [gRPC HTTP2 e Protocol Buffers](../m05-grpc/f316-m05-a04-grpc-http2-e-protocol-buffers.md) →
