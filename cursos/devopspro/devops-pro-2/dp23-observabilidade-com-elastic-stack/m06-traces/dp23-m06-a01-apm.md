---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Observabilidade com Elastic Stack"
modulo: "Traces"
aula: 1
titulo: "APM"
duracao: "06:15"
status: transcrita
conteudo_id: 1532
video_id: "83fb4928-c4e5-4ce8-9e7a-c46ff3220c3a"
temas: []
---

# APM

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Observabilidade com Elastic Stack](../dp23-observabilidade-com-elastic-stack.md) › [Traces](dp23-m06-traces.md)

← [Downsampling](../m05-metrics/dp23-m05-a05-downsampling.md) · [APM Server](../m06-traces/dp23-m06-a02-apm-server.md) →

## Transcrição

**[00:01]** Fala pessoal, bem-vindos a mais uma aula e nesta aula falaremos o que de fato é o APM, Application Performance Monitoring. APM é a prática de acompanhar métricas de aplicações de software, como tempo de resposta, taxa de erro e saúde dos servidores, para garantir alta disponibilidade e experiência ideal para o usuário. Usar ferramentas para fornecer insights acionáveis, permitindo que as equipes detectem problemas, encontrem causais e otimizem o desempenho, muitas vezes aproveitando a IA. Legal! Vamos tentar utilizar exemplos claros aqui para tentar exemplificar o que seria o APM. Então vamos voltar para o nosso exemplo onde a gente tem a nossa aplicação, que são dois microserviços Python ali rodando, um worker e uma aplicação rodando o Flask, que elas interagem com dois outros serviços, Kafka e Postgres nesse caso.

**[00:51]** Legal. Nas nossas métricas, quando a gente fez a coleta de métricas de aplicação, a gente conseguiu coletar métricas do Postgres e do Kafka. A mais baixo nível, ou seja, o que é feito dentro da aplicação para entender como ela se comporta para depois conseguir entender os sintomas, que podem ser, por exemplo, o uso de CPU ou o uso de memória. Aqui nesse caso... Vamos tentar ser melhor para esse tipo de cenário, porque hoje a gente não tem visibilidade do que está acontecendo dentro dessas aplicações. No nosso caso, da nossa e-commerce web e da nossa e-commerce worker. A gente não entende o que está sendo processado, qual é o tempo que está sendo levado para o processamento de uma requisição. Nada disso está claro para a gente, qual é a taxa de erro, caso tenha tido algum erro durante essas requisições. A gente tem os nossos logs, mas eles por si só não respondem todas essas perguntas.

**[01:40]** Qual é a latência, por exemplo, quando eu faço um... request ali para o meu endpoint, quando eu faço uma compra, um pedido, qual que é o tempo que isso está levando para efetivamente ser completo, qual que é a latência desses meus requests, qual que é o meu throughput. Todas essas informações, elas não estão hoje disponíveis para que a gente possa analisar. E utilizando aplicações... que conseguem utilizar a APM, é justamente esse o nosso objetivo, poder ter mais visibilidade sobre a nossa aplicação como um todo, não só sobre a infraestrutura como onde ela está alocada. Então, por exemplo, o APM vai nos permitir ver justamente esses pontos que eu acabei de mencionar. A gente vai ter visibilidade sobre a latência das requisições que estão sendo feitas na nossa aplicação, taxas de erro, throughput, e até mesmo, isso é bem interessante, a dependência entre serviços. Então, se a minha aplicação, em uma transação, em uma API, ela chama outro microserviço, ou ela depende de rodar uma query no banco de dados externo, ou ela faz chamada para uma API externa.

**[02:39]** Tudo isso... é possível conseguir ver e mapear dentro do Elasticsearch. Então, a gente vai conseguir ver toda a cadeia de dependências entre esses microserviços, porque às vezes a gente tem um problema de, por exemplo, um response time muito alto, só que vai ver que o problema não é na aplicação em si, mas em alguma dependência dessa aplicação que está demorando mais do que devia. Então, a gente conseguiria identificar exatamente o... Quais são as dependências daquela aplicação para que a gente foque a nossa análise de causa raiz justamente nos pontos que devem ser analisados. Então, o APM justamente vai nos permitir ter essa visibilidade maior sobre como a nossa aplicação de fato está se comportando. Legal. Mas para entender APM, a gente precisa entender alguns conceitos fundamentais, que seriam traces e spans. Legal? Então, vamos tentar entender o que são esses conceitos de traces e spans. Traces.

**[03:28]** Seriam os fluxos completos de uma requisição ou uma transação end-to-end. Então, representa a história inteira de uma operação distribuída. Legal? Então, por exemplo, eu estou fazendo... A gente vai ter um exemplo mais claro aqui agora, onde eu vou exemplificar os dois. Então, os spans são cada passo dentro desse fluxo. Uma chamada HTTP, uma query, um job, representa um capítulo dessa história. Então, vamos para um exemplo prático. Aqui... a gente tem um usuário que está fazendo o checkout no e-commerce, por exemplo, ele está fazendo a compra dele. Então, o endpoint de checkout, o fluxo de checkout, é o nosso trace. Então, a partir do momento que o usuário clica no botão, por exemplo, pagar, ele vai... Efetuar uma transação que no final vai ser respondida para o cliente se aquela transação foi efetuada com sucesso ou não.

**[04:15]** Só que dentro dessa transação vão acontecer diversas outras operações que precisam ser feitas para que efetivamente no final aquele checkout, aquele endpoint te responda com sucesso. E é justamente cada uma dessas tarefas, cada uma dessas interações e operações aqui dentro que seriam esses nossos spans. Então, nesse nosso exemplo de checkout... A gente vai ter, por exemplo, esse endpoint vai chamar um outro microserviço, por exemplo, chamado validar carrinho, que por sua vez vai chamar um outro microserviço chamado pagamento, que vai fazer, por exemplo, uma chamada externa para o API Gateway de pagamento e que por final vai armazenar essa transação inteira num banco de dados. Todo esse passo a passo aqui foi justamente o que foi feito até chegar aqui no final, essa transação como a resposta final para o usuário. Por exemplo, talvez um status 200 que o checkout foi feito com sucesso.

**[05:06]** Então, essa forma de analisar aqui os dados com traces e spans é o que justamente nos dá uma visão mais granular de tudo o que está acontecendo na nossa aplicação. Porque às vezes você dá com o response time alto aqui na sua aplicação, no seu endpoint. mas agora você vai conseguir entender exatamente em qual desses espaços aqui que está acontecendo o gargalo. Então isso é muito útil para fazer troubleshooting justamente até mesmo antes de você subir uma aplicação para produção. Então você pode fazer alguma modificação do seu código e mesmo no ambiente de desenvolvimento você já consegue ir validando se o seu endpoint começou a ficar mais lento, se começou a ficar mais rápido, onde você tem espaço para otimização, não só para fazer troubleshooting de ambientes produtivos, mas justamente para evitar que esses problemas... efetivamente cheguem em produção. Então, isso acaba sendo muito útil para esse cenário, perfeito? Então, pessoal, era isso que eu queria explicar na aula de vocês hoje, tá bom?

**[05:57]** A gente vai ter nas próximas aulas alguns exemplos práticos de como ver isso e de como fazer isso dentro da Elastic Stack e também vamos entender o nosso fluxo de ingestão aqui de dados de APM da nossa aplicação e todos os passos que precisam ser feitos para isso. Aguardo vocês na próxima aula.

---

← [Downsampling](../m05-metrics/dp23-m05-a05-downsampling.md) · [APM Server](../m06-traces/dp23-m06-a02-apm-server.md) →
