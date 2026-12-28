---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "Service Discovery e Consul"
aula: 7
titulo: "Agent, Client e Server"
duracao: "06:32"
status: transcrita
conteudo_id: 7258
video_id: "c79c1383-8dcd-486d-a8e6-bcf4f74ff02a"
temas: []
---

# Agent, Client e Server

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [Service Discovery e Consul](f316-m06-service-discovery-e-consul.md)

← [Health check e Multicloud](../m06-service-discovery-e-consul/f316-m06-a06-health-check-e-multicloud.md) · [Iniciando um agente consul](../m06-service-discovery-e-consul/f316-m06-a08-iniciando-um-agente-consul.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Um dos conceitos extremamente importantes que você tem que saber sobre o console, tá? Senão você não consegue fazer nada com ele. É sobre agentes, clientes e servidores. Nesse vídeo a gente vai bater um papo sobre esse assunto e daí a gente já vai estar, vamos dizer assim, mais próximo pra começar a colocar a mão na massa, brincar com o console e ver como é que toda essa história funciona. Fechou? Então, vamos nessa aqui pra gente falar sobre agent, client e server. Primeira coisa que a gente tem que entender aqui. O que é o agent? O agent, ele é um processo, é uma daemon que fica sendo executado em todos os nós do nosso cluster.

**[00:46]** Ele pode estar sendo executado tanto em client mode ou em server mode. Então quando a gente fala do agente do console, esse agente pode ser um cliente ou ele pode ser um servidor. E no final das contas, como tudo vai sempre se falar, o client vai mandar as informações para o server, o server vai ficar capturando todas as informações, no final das contas, tudo aquilo que está rodando com o console em si é considerado o agente. Então quando a gente está falando em agente, a gente está falando, pode ser tanto o cliente quanto o servidor. Legal? Agora vamos entender um pouco mais sobre o client. O que o client do console faz? O client registra os serviços localmente.

**[01:33]** Esse aí começa o primeiro passo. O que acontece? Você vai ter um arquivo de configuração lá, você vai configurar certinho, na hora que o console sobe ele vai ler certinho de configuração, ele vai registrar os serviços ali que ele precisa, e vai ficar tudo bonitinho. Então primeira coisa, o client registra os serviços. Segundo ponto, ele também baseado nessas configurações, ele realiza o health check. Outro ponto que ele vai fazer, ele vai encaminhar as informações desses serviços que estão registrados, da saúde dos serviços, etc. Para o nosso servidor, tá? Normalmente são chamadas RPC que são enviadas ali do client para o server. O client faz um monte de outras coisas, mas de forma geral essas são as funções principais.

**[02:21]** E por último, aqui no final das contas, a gente tem o server. O que o server faz? O server mantém o estado do cluster, ou seja, ele garante que tudo ali está funcionando com as informações que foram enviadas ali de forma geral. Então ele é totalmente stateless, as informações foram enviadas, elas estão lá ali para a gente. Ok? Outro ponto importante. O server também registra os serviços que foram enviados ali, via RPC, para quem? Para, pelos clients. Outra coisa. O server, ele também tem um conceito ali que a gente chama de membership. O que isso significa? Eu posso ter diversos clients, esses clients vão se registrar nos servers, então esse server vai aceitar ou não, ele vai fazer parte, ele vai ser um membro ali daquele cluster.

**[03:18]** Um outro ponto importante também, os servers, normalmente eu não trabalho apenas com o server, a gente tem ali, tem uma recomendação, você trabalha pelo menos ali com três caras rodando pra garantir a resiliência e tudo mais, mas a gente sempre vai ter um líder no meio da história, né? E como que esse líder vai ser escolhido? Então ele entra ali num processo de consenso, tá? Onde esses caras vão ali fazer um sorteio entre eles e tudo mais, e daí vai falar, ó, esse cara é o líder. Se esse cara saiu, o outro cara vira o líder, ou qualquer coisa desse tipo, tá? O grande ponto aí, importante, é que o server, ele tem todos esses tipos de responsabilidade. Outra responsabilidade que o server tem aí pra gente, é retornar o resultado do registro dele. Então se eu for chamar um serviço chamado serviço A, e eu fizer essa chamada via DNS, ele vai ter que me retornar ali todos os IPs, todas as máquinas que estão rodando com aquele serviço A.

**[04:14]** Legal? Ou se eu chamar via API, esse cara também tem que me retornar. Então ele tem que retornar os resultados daquilo que eu preciso trabalhar. E ele também executa a troca de dados entre os data centers, porque eu posso ter os meus conjuntos de cluster tudo rodando. Então, de forma geral, a gente tem esses caras. O agente é o processo, o client, ele registra o serviço local, envia para o server, né? Ele roda o health check também, e o Server é o cara que gerencia tudo E a gente tem vários Servers rodando Sendo que a gente tem um Leader também Legal? Outro ponto importante aqui que você tem que se ligar É o seguinte O Console tem uma parada Que ele é chamado de Dev Mode Lembra que eu falei que a gente tem o Agente, o Client e o Server?

**[05:04]** Eu tenho mais um outro tipo Que é é o cara chamado DevMode. O DevMode, o que ele faz? Ele faz com que a gente consiga simular os servers do console, porém tem alguma coisa muito interessante. Você nunca vai usar isso em produção. Normalmente você vai utilizar isso para testar features, fazer exemplos, fazer demonstrações e coisas desse tipo, fazer algumas provas de conceito para você brincar normalmente você roda isso na sua máquina local e etc você nunca vai colocar em produção outra coisa interessante de roda como server você obviamente você não vai conseguir escalar quando você tá trabalhando ali em deve molde né e de forma geral ele não vai persistir nada vai guardar tudo de memória ali para você tá então normalmente quando a gente for brincar a gente vai etc o que que a gente vai fazer a gente usa um deve molde se você tiver noção disso já fica ali meio caminho andado para gente trabalhar Ok maravilha meu povo agora que eu espero que esteja as coisas um pouquinho mais claras aí para você sobre o que é o cô, o que é service discovery, o que é client, o server, o agente desse cara, o dev mode, o service registry, o health check, são esses conceitos que estão aí em torno do console, eu acho que a gente já está preparado aí para brincar e entender um pouquinho mais desse processo de Service Discovery. Então, vamos lá, vamos falar, vamos colocar a mão na massa com o Consul.

---

← [Health check e Multicloud](../m06-service-discovery-e-consul/f316-m06-a06-health-check-e-multicloud.md) · [Iniciando um agente consul](../m06-service-discovery-e-consul/f316-m06-a08-iniciando-um-agente-consul.md) →
