---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 16
titulo: "Observabilidade"
duracao: "07:44"
status: transcrita
conteudo_id: 9086
video_id: "898350ac-d66e-4bda-9ec7-528cca342638"
temas: []
---

# Observabilidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Idempotência e políticas de fallback](../m04-resiliencia/f324-m04-a15-idempotencia-e-politicas-de-fallback.md) · [Últimas palavras](../m04-resiliencia/f324-m04-a17-ultimas-palavras.md) →

## Transcrição

**[00:00]** Bom pessoal, e aqui a gente está chegando no último ponto que eu gostaria de falar com vocês sobre resiliência, que é observabilidade. Não tem como você subir um sistema nos dias de hoje sem ter observabilidade. É como você voar num voo cego, ou tenta pegar o seu carro hoje, bota uma fita isolante ali no painel, no dashboard, cobrindo a quantidade de combustível que você tem. Você tem coragem de dar uma volta com esse carro? Acredito que não. Por quê? Porque você está cego, você não tem métricas que são importantes para garantir que os sistemas estão em ordem. Quando você tem observabilidade, você vai entender o porquê, isso acaba ajudando.

**[00:48]** Legal? Obviamente, isso aqui são alguns pilares que você tem que entender que existem sobre observabilidade. Está longe de ser qualquer tipo de módulo sobre observabilidade, a gente tem módulos sobre observabilidade, mas são algumas coisas que a gente tem que ter em mente. Observabilidade vai nos ajudar muito com APM, Application Performance Monitoring, então você consegue ver o que está acontecendo na sua aplicação, você consegue ver em qual momento você teve aquele problema, como estava o seu banco de dados, você vai conseguir ver em qual linha de código que deu aquele erro. Então, APM é um recurso extremamente importante quando a gente está trabalhando com observabilidade.

**[01:36]** Outro recurso, Tracing Distribuído. Isso aí é uma das principais coisas quando você está trabalhando com observabilidade em um ambiente baseado em microserviços. Por quê? Você vai receber uma requisição do serviço A, que vai chamar o serviço B, que vai chamar o serviço C, e aí o que acontece no meio dessas coisas? A gente tem um erro. Em qual microserviço esse erro aconteceu, galera? Então quando a gente está falando em Tracing Distribuído, a gente está falando que a gente consegue ver através de um painel, aqui é somente um exemplo do Jaeger, de conseguir entender aonde que o erro aconteceu.

**[02:21]** Como que a request caiu? Você consegue ver a request atravessando todos os microserviços, então você consegue pensar bastante sobre Tracing Distribuído. Outra coisa que é muito importante, e muitos devs acabam deixando isso de lado, que são métricas personalizadas. Essas métricas personalizadas, você consegue trazer métricas específicas do sistema para garantir que está tudo do jeito que você imagina, mas também você consegue trazer métricas de negócio. Vamos imaginar que você está em uma loja virtual, e você tem 100 vendas por hora, e daí de repente você teve 10 vendas por hora, o que será que aconteceu? Como que você sabe que você tem 100, e como que você sabe que você tem 10?

**[03:09]** Porque você tem métrica, e se você tem métrica, você tem essa informação, você consegue acertar um alarme, porque a gente tem uma anomalia ali. Existem muitos sistemas, hoje em dia inclusive, que usam essas métricas, e usam, como se diz, Machine Learning, para conseguir já disparar alarmes, mostrar essas anomalias automaticamente para você. Mas o grande ponto é que você precisa ter essas métricas para conseguir fazer essas detecções de anomalia, legal? Outra coisa interessantíssima, e que às vezes muita gente acaba não utilizando, é que acontece o seguinte, quando a gente trabalha com APM, a gente tem uma opção de trabalhar com auto-instrumentação. O que que isso significa?

**[03:55]** Você pega uma lib da sua APM favorita, ou do seu vendor, sei lá, um New Reddit da vida, um Datadog, etc, e daí você sobe esse cara, e esse cara auto-instrumenta e traz-lhe informações todas do que está acontecendo. Vou dar um exemplo, você tem um programa em Java, você consegue auto-instrumentar e ele consegue mostrar tudo o que está acontecendo dentro do seu software. Mas às vezes, você quer personalizar o que está acontecendo, ou trazer essas informações do seu software, de forma mais clara. Então ao invés de você ficar utilizando auto-instrumentação para tudo, você consegue também trazer, por exemplo, Spans personalizados. O que são Spans?

**[04:41]** São cada etapa que você pode colocar que está acontecendo no seu sistema. Basicamente, cada linha dessa que você pode ver aqui, é uma espécie de um Spam, mas você consegue adicionar uma linha personalizada no seu código. Vou dar um exemplo claro. Imagina que você tem uma função no seu programa, e essa função, ela chama uma API e ela grava um arquivo bem grande no disco. Essa função, você olha ali no sistema de observabilidade, no APM, e você vê que é essa função que talenta. Aí você vai pensar, qual é o meu problema, é a API ou é a gravação do arquivo em disco?

**[05:28]** Você nunca vai saber. Então a melhor forma de você fazer isso é com Spans, o que você faz? Você fala, olha, daqui até aqui é um Spam e daqui até aqui é um Spam. Então quando você cai no Tracing, você consegue ver quanto tempo demorou a API e quanto tempo demorou ali a gravação do arquivo em disco. Então isso aí acaba trazendo muita, muita sacada. E obviamente, galera, existe um projeto que chama OpenTelemetry. O OpenTelemetry é uma iniciativa muito bacana, que vai ajudar a você ter observabilidade, ele vai ajudar você a trabalhar com métricas, vai ajudar você a não depender diretamente de um vendor.

**[06:20]** Você manda todas as informações para um collector, que é um serviço, e esse serviço seu manda essas informações para o seu provider. Então se hoje eu estou utilizando o New Relic e eu quiser mudar, eu posso mudar o meu coletor mandando as informações para um Datadog. Então eu consigo trabalhar, consigo filtrar. Então dê uma olhada em OpenTelemetry. É uma iniciativa muito bacana, ele já tem SDKs para diversas linguagens de programação e muita coisa ali já está totalmente estável para você trabalhar e utilizar em produção. E é muito fácil, é muito simples para você conseguir trabalhar com essas libs, beleza?

**[07:07]** Então é isso, galera, basicamente, que eu queria passar aí para vocês. Tem essas referências aqui, que é aquele link da Amazon, que eu vou disponibilizar aí para vocês. Tem um vídeo no YouTube muito bacana de uma galera que eu conheço, e os caras são muito tops, onde eles falam com um pouco mais de profundidade, inclusive, sobre esse artigo falando sobre retry, retry se ele é remédio ou veneno. Então eu vou deixar disponível aí para vocês conseguirem trabalhar. Maravilha?

---

← [Idempotência e políticas de fallback](../m04-resiliencia/f324-m04-a15-idempotencia-e-politicas-de-fallback.md) · [Últimas palavras](../m04-resiliencia/f324-m04-a17-ultimas-palavras.md) →
