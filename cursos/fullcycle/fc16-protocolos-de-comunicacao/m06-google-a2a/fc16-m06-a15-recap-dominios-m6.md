---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 15
titulo: "Recap & Domínios (M6)"
duracao: "06:25"
status: transcrita
conteudo_id: 18929
video_id: "3d51a2c7-743f-4f71-8126-5e66d598d3cc"
temas: []
---

# Recap & Domínios (M6)

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [LAB Orquestração Direta part 3](../m06-google-a2a/fc16-m06-a14-lab-orquestracao-direta-part-3.md) · [MCP + A2A: Design Patterns](../m07-arquiteturas-multi-agente/fc16-m07-a01-mcp-a2a-design-patterns.md) →

## Transcrição

**[00:01]** Pessoal, vamos para a sessão de fechamento do nosso módulo sobre A2A. Nas últimas aulas, nós mergulhamos profundamente na mecânica técnica, falamos de manifestos, detalhes de ciclo de vida de task, exploramos a anatomia do agent card, enfim. Hoje, nosso objetivo é consolidar. Vamos elevar o olhar para entender como essas peças se encaixam na arquitetura de domínios e garantir... que você tenha clareza absoluta sobre interoperabilidade horizontal. E esta não é apenas uma aula de revisão, é um momento em que transformamos conceitos isolados em uma visão sistêmica, pronta para ser aplicada. Pessoal, é aquele esquema de sempre, pergunta, a gente para um pouco, vocês pensam e eu passo a resposta junto com vocês.

**[00:50]** Então vamos agora à primeira questão. Talvez mais comum em fóruns técnicos. Por que o Google Gateway precisa existir dado que o MCP, o Model Context Protocol, já é uma realidade de mercado? Ou seja, se o MCP já permite que modelos se conectem a ferramentas, por que criar uma nova camada de complexidade? Pense nisso por um instante. Bem, a resposta reside na direção do eixo de integração. O MCP é uma solução vertical. Ele foca na relação agente para ferramenta. É excelente para dar braços ao modelo, permitindo que ele leia um banco de dados ou acesse o sistema de arquivo local. Já o Google H2A, por outro lado, é horizontal. Ele foca na relação agente para agente.

**[01:37]** Enquanto a MCP resolve a função específica, o H2A resolve a colaboração complexa. No H2A, lidamos com tasks longas, agentes que são opacos uns aos outros, e principalmente uma interface padronizada via agent cards e task API. O A2A é onde a orquestração acontece, permitindo que um agente de viagens, por exemplo, colabore com um agente de finanças, sem que nenhum dos dois precise conhecer a implementação interna do outro. Nossa segunda pergunta foca na experiência do desenvolvedor e na escalabilidade. Então, como que um cliente descobre um agente A2A sem precisar de configuração manual? Imagina um ecossistema com milhares de agentes. Seria impossível configurar manualmente cada endpoint, cada permissão e cada capacidade.

**[02:22]** Como o ETIUEN resolve o problema da descoberta dinâmica? Tempo para vocês pensarem ou darem uma pausa no vídeo. Vamos lá. A resposta está na padronização do agente CARD. Pense nele como um manifesto de identidade do agente. Em vez de uma documentação estática, o CARD é um objeto legível por máquina que descreve três coisas. O que o agente faz, como ele deve ser chamado e quais são os seus requisitos de autenticação. É através do card que o orquestrador entende a capacidade de forma programática e se elimina a necessidade de hardcoding. Ou seja, quando um novo agente entra no domínio, ele publica seu card e instantaneamente o sistema de descoberta o torna disponível para colaboração.

**[03:10]** É a automação da confiança e da capacidade. A terceira pergunta, pessoal, nos leva para o campo da execução. Uma solicitação foi feita, e agora? Como garantimos que o trabalho não se perca e que o cliente saiba exatamente o que está acontecendo em processos que podem levar minutos ou até horas? Ou seja, como o A2A gerencia a persistência e o estado de uma entrega? Tempo aí para vocês pensarem, darem pausa no vídeo. Vamos lá. Aqui o herói é o ciclo de vida da task. Diferente de uma chamada de API tradicional de Request-Response, que morre em milissegundos, A Task Gateway é uma unidade de trabalho persistente. Ela navega por oito estados operacionais bem definidos, onde o Submitted ou até o Completed ou Failed.

**[04:00]** Aliás, desde o Submitted até o Completed ou Failed. Na verdade, é o Task Status Submitted, só para lembrar disso, pessoal. Aqui é só uma... Uma forma condensada de explicar. Inclusive, pessoal, era com o padrão da versão 0.3, que era basicamente muito utilizada, ela usava. Mas, enfim. Até que o API permite que o cliente faça acompanhamento via streaming de eventos ou webhooks. O segredo da clareza técnica, que é a separação entre methods, que é o ruído da conversa, e os artifacts, que é o valor entregue. Isso aqui é peça-chave, tá pessoal? Esse ciclo garante que mesmo em tarefas assíncronas complexas, haja rastreabilidade total de um contrato de entrega respeitado. Bem, agora é o seguinte, o que afinal é um domínio, o que é afinal um domínio no ecossistema Google 2A e qual sua função prática na organização de múltiplos agentes?

**[04:55]** Até agora falamos de indivíduos, o domínio fala de sociedade. Bem, o domínio é nosso guarda-chuva de governança. Tecnicamente, ele funciona como um agregador de agent cards. Imagine que sua empresa tem um domínio de recursos humanos. Dentro dele, existem agentes de folha de pagamento, recrutamento e benefício. O domínio é o ponto de entrada único que expõe essas capacidades de forma coesa. Ele define as fronteiras de segurança, as políticas de compartilhamento de dados e simplifica a descoberta para o cliente final. Em termos simples, pessoal, se o agent card é o currículo do agente, o domínio é o departamento onde ele trabalha. Ele organiza a complexidade para quem olha de fora, o ecossistema parece um organismo único e inteligente. Bem, a gente concluiu aqui, pessoal, a nossa jornada com a visão... com uma visão clara.

**[05:43]** Diferenciamos a integração vertical do MCP da colaboração horizontal D2A. Entendemos que a descoberta nasce no agent card e que a execução amadurece no ciclo de vida da task. E finalmente vimos que o domínio é que permite tudo isso escalar em ambiente corporativo. Você agora possui o vocabulário e o modelo mental para desenhar sistemas onde agentes não apenas executam comandos, mas colaboram para entregar valor real. E no próximo módulo, nós colocaremos a mão na massa para construir o seu primeiro domínio. Até lá, revisa os conceitos de estado e garanta que a diferença entre mess e jet effect esteja gravada no seu DNA de desenvolvedor A2A. Obrigado. Valeu, pessoal.

---

← [LAB Orquestração Direta part 3](../m06-google-a2a/fc16-m06-a14-lab-orquestracao-direta-part-3.md) · [MCP + A2A: Design Patterns](../m07-arquiteturas-multi-agente/fc16-m07-a01-mcp-a2a-design-patterns.md) →
