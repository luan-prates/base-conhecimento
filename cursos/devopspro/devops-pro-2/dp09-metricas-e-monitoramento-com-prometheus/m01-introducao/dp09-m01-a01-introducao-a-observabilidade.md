---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Métricas e monitoramento com Prometheus"
modulo: "Introdução"
aula: 1
titulo: "Introdução a Observabilidade"
duracao: "08:39"
status: transcrita
conteudo_id: 215
video_id: "1a51bf60-c7c5-4483-8644-201ccb27552e"
temas: []
---

# Introdução a Observabilidade

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Métricas e monitoramento com Prometheus](../dp09-metricas-e-monitoramento-com-prometheus.md) › [Introdução](dp09-m01-introducao.md)

[Introdução ao Prometheus](../m01-introducao/dp09-m01-a02-introducao-ao-prometheus.md) →

## Transcrição

**[00:00]** Você já sabe agora como operar a sua aplicação no Kubernetes. Mas eu vou te fazer uma pergunta. Você sabe o que está acontecendo com ela dentro do Kubernetes? Provavelmente não faz a mínima ideia. E uma parte muito importante na cultura DevOps é o feedback contínuo. Porque não se trata só de pegar o seu código, transformar isso num entregável e executar esse entregável no ambiente de operação você precisa saber o que está acontecendo com ele, você precisa saber o que está acontecendo com a sua aplicação para saber o que precisa ser alterado, para saber se a aplicação melhorou em uma atualização com uma troca de versão e onde tem gargalo operacional na sua aplicação, onde tem o gargalo de requisição na sua operação.

**[00:50]** E a forma de você ter esse feedback, você ter esse controle da sua operação e da sua aplicação é utilizando o conceito de observabilidade. É justamente isso que eu vou falar com vocês agora. Quando se trata de trabalhar em um ambiente monolítico, você tem ali a sua aplicação com vários módulos dentro dela e você tem ideia do que está acontecendo na sua aplicação? É relativamente simples, porque está tudo ali em um processo só e você sabe exatamente onde pode estar o problema dentro daquela aplicação então nesse cenário é muito comum nós temos ali o nosso arquivo de log onde eu registro os eventos ali que estão acontecendo na aplicação e caso tem alguma coisa eu vou lá nesses arquivos e visualizo para tentar entender o que tá acontecendo. Nem sempre o log é bem feito e você tem essa visibilidade, mas beleza, antigamente era dessa forma. Hoje, com o cenário que temos de microserviços, onde você tem uma aplicação sendo formada por vários serviços independentes e totalmente desacoplados, fica difícil você ter esse controle só baseado em log, porque o erro que está acontecendo em um microserviço pode ter vindo de um erro que aconteceu antes de chegar nele mesmo, num serviço anterior. E como é que você tem ideia de como trabalhar com esse monitoramento, ter ideia desse comportamento, se você só tem o login em cada aplicação?

**[02:32]** É por isso que hoje nós temos o conceito de observabilidade. A ideia da observabilidade é você ter total controle do comportamento da sua aplicação, você ter ideia exata do que está acontecendo naquele momento na sua aplicação. Você não espera o cliente ligar para você para falar, olha, o sistema está fora. Não, você vai prever que o sistema está fora, você vai ver no seu ferramental que a aplicação está fora. E antes disso, você vai ter ideia de que está existindo algum gargalo, está acontecendo alguma anomalia na sua aplicação e você precisa intervir e fazer alguma coisa antes que a aplicação fique fora e o seu cliente te ligue.

**[03:17]** Então, para você trabalhar com a observabilidade, você tem três pilares básicos para trabalhar com ela, que são a coleta de métricas, a coleta de logs e também o tracing. As métricas são medições numéricas de algum elemento ou algum comportamento do seu software ou da sua infraestrutura. Normalmente, esses valores numéricos são associados a uma linha do tempo. Assim, você consegue saber exatamente o valor de algo que está acontecendo naquele momento ou até o que aconteceu anteriormente e quem sabe até prever o que vai acontecer daqui para frente. Alguns exemplos de métricas que eu posso falar aqui é consumo de CPU, quantidade de requisições, consumo de memória, quantidade de instâncias que eu tenho rodando naquele momento.

**[04:12]** Tudo isso são dados numéricos e que você também consegue uma amostragem baseada em uma linha do tempo, porque você sabe nesse momento quantas requisições estão batendo ali na sua aplicação e novamente você consegue voltar no tempo e ver a uma hora atrás eu tive quantas requisições por segundo agora eu tenho quantas requisições por segundo nesse momento aí você vai conseguir prever ou pelo menos se preparar para quantidade de requisições futuras. Então, a métrica tem exatamente essa ideia, coletar dados de valores numéricos associados a algum elemento da sua aplicação ou da sua infraestrutura, utilizando uma linha do tempo.

**[04:59]** Já o log está associado a evento de um processo, a evento de uma aplicação. O que aconteceu em um determinado momento? Novamente, associado a um instante em linha do tempo. O que aconteceu naquele exato momento? E é muito comum também, junto com o evento, com o registro do evento, você ter ali o dado estruturado que foi utilizado naquele momento. Ah, eu cadastrei um produto. Você tem ali a estrutura do produto que você cadastrou. Ah, eu tive um problema no fechamento do pedido de um usuário. Beleza, você tem ali os dados do pedido e possivelmente os dados do usuário para você entender o que aconteceu.

**[05:46]** O log é muito utilizado para debug da aplicação, para você ter ideia do que aconteceu para solucionar um problema. Lembrando que nós estamos em momentos de LGPD, então você tem que tomar cuidado com o dado que você armazena no seu log, porque você pode ferir algum dado sigiloso do seu usuário. Então, muito, muito cuidado com isso. Já o Trace é ligado à rastreabilidade de eventos. Ele é muito similar ao log, só que o ele está vendo os eventos daquele processo em si, de um processo isolado. O tracing, ele percorre os eventos relacionados a uma requisição.

**[06:34]** Porque quando nós trabalhamos com cenários microserviços e aplicações cloud native, você não tem só um processo que cuida de uma requisição. Você tem vários. E você precisa saber quais eventos foram disparados conforme você transitou entre os microserviços nessa requisição. Assim você consegue ter a rastreabilidade dos eventos e reproduzir o que aconteceu nesse fluxo, novamente para resolução de problemas com debug você consegue entender que que aconteceu você pode reproduzir e entender se aquele erro no microserviço aconteceu por conta desse microserviço ou por algum erro que veio antes a partir de um outro microserviço com o você consegue isso com o não porque você só tem aí os eventos daquele processo em si. Aí o momento que você expande os eventos, expande os Logs para todo o percurso do projeto, fica muito mais claro. Então para você trabalhar com observabilidade, você precisa desses três pilares, métrica, log e trace.

**[07:50]** Com isso, você vai ter justamente o comportamento da sua aplicação e o controle total sobre o que está acontecendo com ela. E a proposta desse curso de introdução à observabilidade é justamente você entender não só os conceitos de métrica, log e trace, mas também implementar utilizando ferramentas 100% open source e que você consegue rodar todas no ambiente Kubernetes. Se trata do Prometheus para métrica, do Lock e do Fluent Bit para log e o IEgger para coleta de tracing. E tudo isso junto utilizando o Grafana para a criação de dashboards de visualização. Porque não adianta só coletar os dados se você não tem uma ferramenta legal para montar o seu dashboard e melhorar a visualização desses dados.

**[08:36]** Então, bora lá entender todos esses conceitos.

---

[Introdução ao Prometheus](../m01-introducao/dp09-m01-a02-introducao-ao-prometheus.md) →
