---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Boas-vindas"
aula: 2
titulo: "Motivadores do curso"
duracao: "05:55"
status: transcrita
conteudo_id: 18583
video_id: "e5c1438d-bc18-4984-bb5f-65d6041be5ab"
temas: []
---

# Motivadores do curso

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Boas-vindas](fc16-m01-boas-vindas.md)

← [Conhecendo o instrutor (Natan)](../m01-boas-vindas/fc16-m01-a01-conhecendo-o-instrutor-natan.md) · [O que você vai dominar](../m01-boas-vindas/fc16-m01-a03-o-que-voce-vai-dominar.md) →

## Resumo da plataforma

### O gargalo real está na comunicação entre IAs
O principal problema de sistemas agênticos em produção não é apenas escolher um bom modelo, mas fazer modelos, ferramentas e agentes se comunicarem sem criar acoplamento excessivo. Quando cada integração depende do formato específico de um provedor, trocar o LLM da aplicação pode exigir reescrever parte relevante da camada de integração. Esse cenário reduz a sustentabilidade do código e transforma evolução técnica em retrabalho.

### O ecossistema atual funciona como um Velho Oeste
O ecossistema de IA ainda é fragmentado: frameworks adotam convenções próprias, provedores expõem formatos distintos de tool calling e times constroem integrações ad hoc. O resultado é caos operacional, porque cada novo agente exige esforço extra para descoberta, compatibilidade e colaboração com outros agentes. Em vez de infraestrutura reutilizável, a organização acumula conexões pontuais difíceis de manter.

### Acoplamento a provedores e frameworks limita a arquitetura
Acoplamento acontece quando ferramentas, dados e fluxos de execução ficam presos à forma como um provedor ou framework específico opera. Isso parece aceitável em protótipos, mas se torna caro quando a empresa precisa trocar de GPT para Claude, ou conectar o mesmo conjunto de capacidades a múltiplos modelos. Uma arquitetura sustentável precisa isolar essas dependências para que a troca do “cérebro” da aplicação não force a reconstrução do restante do sistema.

### A analogia com o pré-LSP mostra por que protocolos mudam o jogo
Antes do Language Server Protocol, cada IDE precisava de integrações específicas para cada linguagem, o que multiplicava esforço e incompatibilidade. Um protocolo comum mudou esse cenário ao padronizar a comunicação entre ferramentas e ambientes, reduzindo a necessidade de plugins exclusivos para cada combinação. Em ecossistemas de agentes, a mesma lógica permite sair de integrações artesanais para uma base compartilhada de interoperabilidade.

### Interoperabilidade evita explosão combinatória
Quando cada agente precisa de uma integração customizada com cada outro agente, o número de conexões cresce de forma combinatória. Isso inviabiliza escala, especialmente em organizações com muitos times, linguagens e domínios de negócio. Protocolos existem para substituir conexões ponto a ponto por contratos comuns, permitindo que novos participantes entrem no ecossistema sem renegociar tudo do zero.

### MCP organiza a integração vertical entre modelos, ferramentas e dados
MCP, Model Context Protocol, trata da integração vertical: como um modelo acessa ferramentas, contexto e fontes de dados de forma padronizada. O ganho arquitetural está em desacoplar a ferramenta do modelo específico, expondo capacidades por meio de servidores que podem ser consumidos por diferentes IAs com mais segurança. Retomando o cenário de adoção em produção, isso evita que cada modelo exija uma implementação exclusiva para acessar a mesma base, API ou recurso operacional.

### A2A resolve a comunicação horizontal entre agentes
A2A, Agents to Agents, trata da integração horizontal: como agentes distintos se descobrem, trocam mensagens e colaboram mesmo sendo construídos por times diferentes e em stacks diferentes. Esse protocolo reduz a necessidade de escrever integrações sob medida para cada par de agentes, como um agente de RH falando com um agente financeiro. O efeito prático é permitir colaboração autônoma entre agentes heterogêneos sem transformar cada novo vínculo em um projeto de meses.

### Segurança e governança são requisitos estruturais, não detalhes finais
Dar permissão de escrita a um agente ou permitir acesso a bases e contexto sem controles adequados cria risco operacional real, inclusive por prompt injection. Por isso, governança precisa entrar no desenho desde o início, com mecanismos como OAuth 2.1, isolamento por sandbox e execução controlada em Docker. Esses elementos não servem apenas para proteger infraestrutura; eles tornam viável expor capacidades ao mundo real sem comprometer produção.

### A mudança de visão é sair de integração pontual para infraestrutura
Conectar um agente a um banco SQL resolve um caso local, mas não resolve a arquitetura da empresa. O salto técnico está em pensar em catálogos de ferramentas, servidores reutilizáveis, políticas de acesso, interoperabilidade e capacidade de plugar diferentes modelos ao mesmo ecossistema. Essa mudança transforma IA de consumo de API em infraestrutura organizacional.

### A prática consolida a arquitetura em código
A abordagem prática entra para transformar esses conceitos em implementação observável. Construir servidores do zero, configurar isolamento e expor capacidades reutilizáveis mostra como protocolos deixam de ser ideia abstrata e passam a organizar sistemas reais. A referência anterior à abordagem hands-on continua válida; aqui ela ganha foco específico em infraestrutura, segurança e comunicação entre agentes.

## Transcrição

**[00:00]** Bom, galera, conheceram agora o meu amigo Isaac. E aí, gostaram dele? Já segue ele, já começa a criar uma conexão também, que ele vai ajudar muito vocês no dia a dia. É um cara que manja demais e tem muita informação para contribuir, para compartilhar. Bom, vamos lá. Agora que vocês já conhecem a gente, vamos entender por que a gente está aqui? Primeiramente, então, sejam bem-vindos mais uma vez. Se você chegou até aqui, deixa eu entender como é que está o seu dia a dia. Possivelmente, você já passou daquela fase de brincar de Hello World ali na IA, de começar a usar um OpenAI para fazer brincadeiras no dia a dia, e você provavelmente já sentiu na pele a dor que a gente tem de tentar colocar um sistema agêntico em produção e se deparou com um grande monstro de acoplamento técnico. Isso acontece, tá, gente? Você deve ter passado por isso. Se não passou, ótimo, você já vai aprender antes de passar, o que vai te ajudar muito no dia a dia.

**[00:47]** Como que a gente, como liderança técnica, como quem está implementando isso no dia a dia... A gente consegue equilibrar a inovação com a sustentabilidade de código, ou seja, como que a gente vai integrar isso de uma forma que faça sentido e que seja perene. E vamos ser bem honestos aqui, integrar IA hoje parece um Velho Oeste ainda em grande parte das empresas. Cada framework vai ter seu jeito, cada LLM tem seu formato de tool calling, a gente tem ali uma necessidade de quando você vai trocar o cérebro da sua aplicação, quando você vai começar a usar uma IA diferente, ou seja, vai sair de um GPT e vai para um cloud, parece que você vai ter que reescrever metade da sua camada de... de integração, certo? Muitas pessoas estão nesse momento e isso acaba gerando um monte de dores no nosso dia a dia de como fazer as coisas acontecerem. A dor que trouxe a gente aqui é que o problema não é a IA, o problema é a comunicação entre as IAs, né?

**[01:34]** Como é que a gente vai trabalhar essa comunicação, como é que ela vai funcionar? Então, o acoplamento excessivo aqui que a gente tem das ferramentas que estão presas ao provedor. Então, a gente acaba... trabalhando isso de uma forma muito acoplada hoje. Tem um caos de integração. Toda vez que um novo time vai criar, por exemplo, um agente, você precisa de um projeto de integração de agentes ali para a descoberta. São três meses para eles conseguirem se conversar e se entender. E a gente tem uma insegurança operacional acontecendo também. O medo real... de dar permissão para um agente poder ter uma escrita ou um agente poder mexer na sua base ou no seu contexto sem sofrer um prompt injection que você pode não estar preparado e que vai comprometer todo o seu banco de dados, suas aplicações. Então tem esse medo também que aparece ali operacionalmente falando. Então a gente está vivendo ali um momento de pré-LSP, né?

**[02:20]** Um Language Service Protocol que a gente está vivendo no pré -ele e que quando a gente olha para isso, os agentes... Cada IDE precisava de um plugin específico para cada linguagem, etc. E depois de um protocolo desse tipo, o jogo muda, né? A gente consegue ensinar aqui como a gente vai aplicar essa mesma lógica para os protocolos de ecossistemas agentes. Então, como é que a gente muda isso para os ecossistemas agentes a gente usar essa mesma lógica de LSP. Então, a gente vai poder evoluir nesse sentido. E deixa eu fechar com vocês aqui o que esse curso é e o que ele não é. Fica mais fácil da gente se entender também, para vocês entenderem o que a gente vai abordar aqui, tá? O curso não é sobre como escrever um prompt melhor, não é para isso. Esse curso é além disso, muito além disso. Esse curso é um curso de engenharia e arquitetura.

**[03:07]** Ele está indo para uma profundidade bem maior do que a gente fala quando a gente está fazendo implementação de agentes. Nosso objetivo aqui é transformar você num profissional que consegue desenhar a infraestrutura de AI de uma empresa e não apenas alguém que vai consumir as APIs ali no dia a dia. Você vai ir muito além disso. A gente vai sair do básico. e vai mergulhar aqui nos pilares que estão redefinindo o mercado, no que está fazendo a transformação acontecer de verdade. Por isso que estou eu aqui, e o Isaac, que é quem está colocando a mão na massa, quem está fazendo isso acontecer no dia a dia, para conseguir trazer para vocês como isso está funcionando, o que está mudando, o que a gente está vendo, e o que a gente pode compartilhar com vocês, tá bom? Então a gente vai apresentar para vocês o MCP, o Model Context Protocol. A revolução que a gente tem ali, olhando uma integração vertical, que alguns de vocês já devem conhecer, já devem estar usando e assim por diante, mas que ajuda a gente a desacoplar as ferramentas dos dados dos modelos e que cria ali servidores em que qualquer IA pode consumir com segurança as informações.

**[04:02]** A gente também vai falar do H-Way. Dos Agents to Agents ali, que veio de um protocolo Google e uma revolução de comunicação horizontal também. Como é que a gente faz os agentes heterogêneos conseguirem ser construídos em diferentes times, diferentes linguagens, e que eles consigam se descobrir e colaborar de forma autônoma. Então, a gente vai trazer isso também para melhorar o nosso dia a dia. O que você vai levar aqui para o seu dia a dia, que é muito, muito importante, é que dentro dessa discussão que a gente vai ter aqui, a sua visão técnica vai mudar. Você não vai pensar mais só em como... conectar o seu agente a um banco de dados SQL, por exemplo, você vai pensar em escalabilidade, como que a gente vai criar um catálogo de ferramentas ali com MCP servers que conseguem se plugar a qualquer modelo, um Gemini, um Cloud, um GPT e assim por diante, GROC, qualquer um que você imaginar aí.

**[04:50]** A gente vai pensar um pouco em governança, como é que a gente vai implementar ali o ALF 2.1. Como é que a gente vai usar Sandbox, Como é que a gente vai ter Docker ali para a gente ter uma IA que interaja com o mundo real. Sem derrubar nada em produção. A gente vai falar um pouquinho também de interoperabilidade, tá bom? Como é que a gente desenha sistemas onde o agente do RH, por exemplo, fala com o agente financeiro via agent-to-agent, sem que você precise escrever toda uma linha de código de integração entre eles, customizada para só esses dois. Imagina que para uma empresa que você vai ter 500 milhões de agentes, como é que você vai fazer isso agente por agente? Então a gente vai trabalhar um pouquinho disso também. A gente vai ter uma jornada de hands-on aqui pesada, como eu falei para vocês, a gente vai acabar entrando bastante, já se prepara que vai ter bastante coisa de hands-on, onde... a gente preparou um conteúdo aqui com mais 60% de aula prática pra você pôr a mão no código mesmo, olhar a coisa acontecendo e assim por diante.

**[05:41]** A gente não vai apenas na parte teórica, mas vai ser teórica também, vai trazer pra vocês embasamento, mas a gente vai construir do zero aqui os servidores que vão ajudar vocês a expor esse tipo de estratégia, esse tipo de tecnologia e assim por diante. Beleza?

---

← [Conhecendo o instrutor (Natan)](../m01-boas-vindas/fc16-m01-a01-conhecendo-o-instrutor-natan.md) · [O que você vai dominar](../m01-boas-vindas/fc16-m01-a03-o-que-voce-vai-dominar.md) →
