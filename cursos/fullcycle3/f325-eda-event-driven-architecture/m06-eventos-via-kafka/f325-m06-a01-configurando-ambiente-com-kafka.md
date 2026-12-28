---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Eventos via Kafka"
aula: 1
titulo: "Configurando ambiente com Kafka"
duracao: "06:18"
status: transcrita
conteudo_id: 10622
video_id: "a897a955-6237-4b1d-bf2e-299230e93f02"
temas: []
---

# Configurando ambiente com Kafka

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Eventos via Kafka](f325-m06-eventos-via-kafka.md)

← [Testando endpoints](../m05-unity-of-work/f325-m05-a06-testando-endpoints.md) · [Apresentando o pacote do Kafka](../m06-eventos-via-kafka/f325-m06-a02-apresentando-o-pacote-do-kafka.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que nós já temos essa pegada toda funcionando, nós temos que dar mais um avanço em toda essa história, que no final das contas, deixa eu até fechar todos os arquivos aqui, para deixar tudo mais simples aqui para a gente poder visualizar, que é o seguinte, quando nós executarmos a criação do nosso evento, o que que o nosso evento acontecer, o evento de uma nova transação, que é o transaction created, a gente vai criar um handler, e esse handler ele vai ser o camarada que vai mandar uma mensagem, adivinha para quem? Para o Apache Kafka, é isso mesmo, então para isso, o que que a gente vai precisar fazer?

**[00:46]** A gente vai precisar rodar a nossa aplicação em Go dentro de um container que tenha o Go obviamente, e também a librdkafka, que vai ser responsável para conseguir falar com o Kafka internamente, lembrando que a lib que a gente vai usar da Confluent, ela exige isso, existem outras bibliotecas que você não necessariamente precisa ter o librdkafka, ela não depende, ela foi 100% utilizada o Go, beleza? Então o que que eu vou fazer? Para que a gente possa fazer isso, eu vou criar um docker file aqui para gente, e nesse docker file eu vou fazer o seguinte, from golang 2.1.20, por exemplo, e agora dentro, não é sbuilder, não vou usar nada, e agora o que que eu vou fazer?

**[01:40]** Eu vou fazer o seguinte, workdir barra app, barra app só tá bom aqui para gente, e agora eu vou dar um run aqui, apt-get update, e apt-get install menos y, e agora eu vou colocar aqui a nossa librdkafka, essa lib aqui é o que o Go vai precisar para poder falar com o Kafka, legal? E agora depois disso eu vou dar um cmd e eu vou colocar um tail menos f barra dev barra nu, o que que isso significa?

**[02:25]** Significa que eu tô prendendo o meu container num processo que não vai fazer nada, mas para o nosso container ficar de pé, basicamente é isso que a gente vai fazer, galera. Então como que a gente resolve esse ponto agora aqui? Eu vou criar aqui no nosso docker compose, onde a gente já tem o nosso mysql, eu vou colocar aqui, eu vou chamar esse cara aqui, gol app, legal? E nesse gol app eu vou colocar o seguinte, eu não vou precisar colocar uma imagem, eu vou colocar simplesmente build ponto, porque daí ele vai utilizar o docker file que a gente tem aqui, legal? Outra coisa que eu vou precisar fazer aqui é acertar os volumes, então eu vou colocar aqui volumes, aqui pra mim, e eu vou falar que esse volume ele vai utilizar ponto, dois pontos barra app, ou seja, ele vai compartilhar o volume do meu computador com a pasta barra app que a gente criou aqui, beleza?

**[03:32]** O que mais que a gente precisa fazer? Porta, né? A gente precisa trabalhar com as portas e a gente trabalha com a porta 8080 aqui na nossa aplicação, então toda vez que eu acessar a porta 8080 eu vou conseguir acessar de dentro do container, beleza? Então esse aqui é o nosso primeiro passo, vamos rodar esse camarada aqui para ver como é que fica, tá? Eu vou dar um docker compose app, e ele vai dar um build agora aqui nesse meu docker file pra gente acessar, ele tá fazendo o build pela primeira vez, e maravilha, se eu der agora um docker compose ps, tá rodando aqui a minha aplicação, então o que eu vou fazer?

**[04:20]** Eu vou dar um docker compose exec app bash, opa, é go app, né? Go app bash, e prontinho meu povo, tô dentro aqui do container com todos os meus arquivos, tudo bonitão, e tudo que a gente executar aqui a gente vai conseguir rodar com o Kafka. Porém, o que que acontece? A gente precisa subir o Kafka, tá? E como que o Kafka sobe no final das contas? A gente precisa do zookeeper, que é um camarada que é o serviço de descoberta e orquestração dos clusters Kafka, e o Kafka rodando aqui pra gente. Então eu tenho esse cara aqui numa colinha, isso mesmo galera, eu vou copiar esse cara aqui pra gente poder colocar, depois você pega aí no repositório.

**[05:14]** O que que esse cara faz aqui no final das contas? Opa, ele colocou o zookeeper dentro do MySQL, né? Então o que que esse cara faz? A gente sobe o zookeeper e a gente sobe o Kafka aqui pra gente, e depois a gente consegue acessar o Kafka. Novamente, como é que eu vou fazer? Eu vou docker compose app-d para eu poder subir o Kafka aqui pra gente, legal? Ele tá dando uma, vamos ver se ele subiu, docker compose ps, e o Kafka tá rodando aqui pra gente, né? Show de bola, então o Kafka subiu, então eu tô feliz da vida que estamos com o nosso ambiente setado pra gente poder utilizar o Kafka para que nós possamos mandar as mensagens quando alguma coisa acontecer, quando o evento, vamos começar pelo evento de criar uma nova transação.

**[06:14]** Beleza? Então vamos nessa até o nosso próximo vídeo.

---

← [Testando endpoints](../m05-unity-of-work/f325-m05-a06-testando-endpoints.md) · [Apresentando o pacote do Kafka](../m06-eventos-via-kafka/f325-m06-a02-apresentando-o-pacote-do-kafka.md) →
