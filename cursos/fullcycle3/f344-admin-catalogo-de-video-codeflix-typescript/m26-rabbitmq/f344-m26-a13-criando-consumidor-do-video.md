---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 13
titulo: "Criando consumidor do video"
duracao: "08:41"
status: transcrita
conteudo_id: 12186
video_id: "bf6332fb-448c-49a5-80f9-9de7c4c6aea2"
temas: []
---

# Criando consumidor do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Testes importantes para a publicação do evento de integração no RabbitMQ](../m26-rabbitmq/f344-m26-a12-testes-importantes-para-a-publicacao-do-evento-de.md) · [Lidando com mensagens nao JSON](../m26-rabbitmq/f344-m26-a14-lidando-com-mensagens-nao-json.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuamos essa saga aqui no nosso CodeFix. Na verdade, agora a gente acaba mudando para uma mini-saga, que primeiro foi a saga da configuração do ReptMQ, a organização dos eventos e a publicação deles. Agora a gente muda para o consumo. Então, essa mensagem aqui vai lá para o microserviço do encoder de vídeo. Vamos entender muito bem o que vai acontecer lá. A gente subiu o arquivo do trailer ou do vídeo para o Google Cloud Storage, o .mp4, e aí esse .mp4 vai ser convertido para um formato MPEG-DASH, inclusive até um formato que você está vendo as aulas com esse formato. A gente usa ele aqui dentro da Full Cycle, que ele serve dentro de vários motivos para a gente poder aplicar, por exemplo, a DRM, que é essa tecnologia de proteção de conteúdo que pode ser aplicada a vários tipos de arquivos, e um deles é o próprio conteúdo de vídeo.

**[01:06]** Então, o .mp4 vai ser convertido nesse MPEG-DASH, que acaba sendo fragmentado em centenas ou até milhares de pedacinhos, dependendo do tamanho do vídeo. Toda vez que você está vendo um conteúdo, esses pedacinhos estão sendo baixados, e aí nós aplicamos essa proteção da DRM, mas também essa fragmentação acaba tendo outros benefícios. A questão não é falar disso nessa aula, mas é só para a gente poder entender que esse microserviço vai pegar esse .mp4, vai converter para esse formato, ele vai publicar esse caminho ao qual ele fez essa conversão lá no Google Cloud Storage de novo, ele vai publicar esses pedacinhos lá, e ele publica a mensagem no Web2MQ falando opa, fiz aí a publicação, deu tudo certo, então pega aí e nós, como admin, nós vamos capturar isso para poder acessar aquele caso de uso lá de processar, porque aí o vídeo vai estar completo, ele pode estar publicado, ele vai poder estar acessível para os assinantes via o segundo microserviço que nós vamos desenvolver depois.

**[02:23]** A ideia é justamente essa. Então, o nosso objetivo daqui para frente é criar esse consumidor que recebe essas informações e que termina de fazer esse processamento com o vídeo, e com isso a gente fecha todas as regras de negócio que a gente teria de fato do core business da nossa aplicação. Então, bora criar o nosso consumidor. Eu não quero fazer muita coisa nessa aula, só quero criar o consumidor de fato. Então, o consumidor, como eu já tinha falado para vocês algumas aulas para trás, ele vai ser um serviço também do Nest, com essa lib, né? Então, a gente pode criar assim, ó, videos.consumer. Então, vou ter aqui uma classe que vai ser videos.consumer, então aqui em cima tem um injectable.

**[03:19]** Poderia, se a gente quisesse, até chamar isso aqui de consumers, tá? Eu vou explicar o porquê. Vamos colocar consumers aqui. Então, nós vamos ter lá o processamento com um caso de uso que se chama process audio-vídeo-media. Então, vamos colocar assim, ó, on process video, que vai ser o método que vai receber a mensagem lá do ReptMQ. E essa mensagem vai ter um vídeo, que nós vamos ter o resource ID, o encoded video folder, qual é a pasta lá que ele colocou os pedacinhos, né?

**[04:08]** Não vai ter somente o quê. Eu mando só um arquivo de vídeo para o MP4, ele vai acabar gerando vários. Então, vai ter a pasta lá. E qual é o status, né? Qual é o status disso aqui? Que pode ser completed ou failed. Beleza. Então, esse aqui é o nosso formato, tá? A gente já vai receber a mensagem, bonitinho aqui dessa forma. Aí, para que isso aqui receba as mensagens do ReptMQ, nós vamos chamar aquele decorator rept-subscribe e que nós vamos passar as informações, tanto da fila, da exchange, do routing key, que ele já vai gerar tudo para a gente.

**[05:04]** Nós já vimos isso aqui. Então, eu vou usar a exchange amq-direct com a routing key, que vai ser videos.convert, e a fila. Aí, é bom colocar pelo menos um prefixo, né? Para o nosso microserviço. Vamos colocar assim, microvideos, que é o nosso ecossistema, barra admin, tá bom? O traço admin, enfim. Foi de bola. Aí, para a gente já poder fazer um teste nessa aula, vamos colocar um console.log da mensagem recebida. Lembrando que isso aqui é apenas a tipagem, né?

**[05:50]** A mensagem pode chegar com qualquer outro formato não esperado. Eu tenho o consumidor que precisa ser registrado, nós podemos colocar export-consumers, aí aqui. Na verdade, eu acho que isso aqui nem vale a pena. Vou colocar direto no módulo aqui. Em uma configuração além, eu poderia depois transferir para lá, mas tá bom aqui por enquanto, tá? Então, vamos rodar npm run, start dev, e ver o que ele vai aprontar lá no RabbitMQ.

**[06:45]** Vou acessar aqui admin, então nós temos aqui a nossa fila, com o bind feito videosconvert. Então vai ser a fila que a nossa aplicação vai receber a mensagem. Aí lembrando que a Lib só aceita o formato JSON, então se a gente publicar qualquer coisa fora aqui, o nosso consumidor nem vai receber a mensagem, porque a Lib lá vai acabar descartando ela. Vamos colocar aqui um hello world, só para demonstrar que pode chegar qualquer coisa lá, publiquei aqui, então tá aqui o hello world, chegou aqui no nosso consumidor. Por que eu acabei colocando videosconsumers?

**[07:30]** Porque uma vez que eu posso colocar esse decorator aqui num método, eu posso colocar ele em outros métodos, então eu posso concentrar vários consumidores num método só. Cuidado quando eu tô falando disso aqui, tá? Eu tô falando de vários consumidores, eu não tô falando que ele vai rodar vários processos. Tô falando apenas que ele vai abrir vários channels.consume, focado na classe que nós estamos colocando esses decorators. Então às vezes pode ser interessante que você coloque tudo num serviço só, fica mais fácil para eu poder manusear todos os eventos que estão chegando.

**[08:21]** Maravilha, pessoal. Então já temos aqui o nosso consumidor, agora a questão é pegar aí o nosso caso de uso, fazer o processamento, nós vamos ter validação de dados, tratamento de erros, nós vamos ter muitos assuntos legais aí nas próximas aulas. Vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Testes importantes para a publicação do evento de integração no RabbitMQ](../m26-rabbitmq/f344-m26-a12-testes-importantes-para-a-publicacao-do-evento-de.md) · [Lidando com mensagens nao JSON](../m26-rabbitmq/f344-m26-a14-lidando-com-mensagens-nao-json.md) →
