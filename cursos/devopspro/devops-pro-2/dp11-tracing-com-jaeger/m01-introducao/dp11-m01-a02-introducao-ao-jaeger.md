---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Tracing com Jaeger"
modulo: "Introdução"
aula: 2
titulo: "Introdução ao Jaeger"
duracao: "05:06"
status: transcrita
conteudo_id: 361
video_id: "a55941b8-260b-44c1-99f8-101b746df3ac"
temas: []
---

# Introdução ao Jaeger

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Tracing com Jaeger](../dp11-tracing-com-jaeger.md) › [Introdução](dp11-m01-introducao.md)

← [Introdução a Tracing](../m01-introducao/dp11-m01-a01-introducao-a-tracing.md) · [Instalação com Docker](../m02-instalacao/dp11-m02-a01-instalacao-com-docker.md) →

## Transcrição

**[00:00]** Bom, agora falando sobre o Jager, o Jager é um projeto open source criado pelo Uber. Ele foi justamente criado para ser uma solução de tracing distribuído para ser utilizado pela empresa. Ele é escrito em Go e também tem uma interface web escrita em React. Algumas vantagens que eu tenho no uso do Jager é que ele tem suporte a diversos Stories eu posso utilizar Cassandra eu acho que sorte eu posso utilizar em memória então isso me dá extrema flexibilidade quando se trata de armazenar os dados coletados e recebidos pelo Jager certo Além disso ele tem uma arquitetura extremamente escalável, porque como ele é dividido em vários módulos, e esses módulos têm a possibilidade de ser executado todo em um processo único ou em processos separados, isso torna fácil você rodar ele em um ambiente local ou em uma solução em produção com alta escalabilidade e disponibilidade.

**[01:06]** Então, isso faz com que ele seja extremamente escalável. Além disso, ele é um projeto cloud native. Todos os elementos da arquitetura dele rodam em containers. Então, você pode muito bem ter ele rodando no seu cluster Kubernetes, que é o que a gente vai fazer aqui, nesse modo além disso eu tenho suporte a várias linguagens já que o Jäger ele é utilizado em conjunto com o Open Tracing e o Open Telemetry além disso ele tem suporte nativo à exposição de métricas com o Prometheus então você pode utilizar o Prometheus para coletar as métricas do IEG nativamente não tem nada que utilizar e nenhum coletor nenhum exporter nada disso ele vai coletar diretamente utilizando os recursos do IEG ele tem uma interface de visualização também como eu falei escrito em React então você já consegue consultar os dados direto com o Jäger mas ele também tem aí integração com o Grafana então você pode ter ali o uso do Grafana para integrar todos os dashboards para agrupar todos os dashboards da sua solução de observabilidade junto com Jäger porque o Grafana consegue ler os dados do Jäger também, certo?

**[02:27]** E como eu falei, a arquitetura do Jäger era extremamente flexível e escalável, porque você pode ter todos os elementos dele sendo executados em um único processo ou separadamente em um ambiente com maior disponibilidade. A arquitetura do Jäager é formada por esses elementos. O Jager Client, que é a implementação do padrão Open Tracing e o Open Telemeter para cada linguagem, são eles que criam os spans, os tracings e enviam os dados para o meu Jager Agent. dados para o meu Jager Agent. O Jager Agent é quem recebe os dados das aplicações e acumula os dados para enviar para os coletores, para os colectores. É importante ter os agentes na mesma infraestrutura, como mostra aqui nesse diagrama, porque com isso eu tenho menos perda e menos latência já também que o IEG utiliza o protocolo o DP para envio, então é sempre uma boa prática você ter junto com o IEG Client, o IEG Agent seja ele rodando no host ou rodando no container certo? O collector é justamente quem recebe os dados de tracing e faz o processo de validação dos dados indexa esses dados e armazena no storage recebe os dados de tracing e faz o processo de validação dos dados.

**[03:48]** Indexa esses dados e armazena no storage. No caso da implementação onde envolve o Kafka, eu tenho também esse cara enviando para o Kafka. O storage é onde eu armazeno os dados, pode ser um Cassandra, um Elasticsearch ou um InMemory, como eu falei. O query é quem vai ser o componente de consulta dos dados armazenados e é nele que o IEG e o IE é executado. Então, quando você for acessar a interface do IEG, a interface de consulta, você vai consultar aqui pelo e é gostar certo e eu tenho também o ingestor que é um componente que é utilizado quando eu tenho o cápita atuando como um buffer que vai acumular os dados do coletor e depois fazer toda a indexação e armazenamento no banco de dados aí aqui ó eu e entra fazendo a ingestão dos dados do capta tem quando eu tenho o cá fica entre o colector e o meu db eu tenho aqui o e é de ingestão bem é esses são os elementos que formam a arquitetura do ieg vamos entender agora como fazer a instalação dele no doc e também no kubernetes

---

← [Introdução a Tracing](../m01-introducao/dp11-m01-a01-introducao-a-tracing.md) · [Instalação com Docker](../m02-instalacao/dp11-m02-a01-instalacao-com-docker.md) →
