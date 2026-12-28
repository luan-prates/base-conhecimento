---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Eventos via Kafka"
aula: 2
titulo: "Apresentando o pacote do Kafka"
duracao: "03:45"
status: transcrita
conteudo_id: 10623
video_id: "8484998f-ede0-4beb-a39d-6b717180b2ed"
temas: []
---

# Apresentando o pacote do Kafka

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Eventos via Kafka](f325-m06-eventos-via-kafka.md)

← [Configurando ambiente com Kafka](../m06-eventos-via-kafka/f325-m06-a01-configurando-ambiente-com-kafka.md) · [Criando TransactionHandler](../m06-eventos-via-kafka/f325-m06-a03-criando-transactionhandler.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente já tem o Kafka rodando aqui, o que nós vamos fazer? Nós precisamos nos comunicar com o Kafka na hora de criar nossa aplicação e, novamente, galera, existem bibliotecas e libs que te ajudam a trabalhar com o Kafka. Da mesma forma que a gente tem essa implementação de eventos, a gente teve essa implementação simples aqui de unit of work, eu tenho uma implementação simples de Kafka que você pode utilizar nesse ou em outros projetos. Aqui é uma coisa mais como exemplo e eu vou colocar aqui. Eu vou dar uma passada aqui com esse cara aqui com você, mas não é nada tão diferente do que você já pode ter visto quando você estudou Kafka e viu isso funcionar com o Go.

**[00:51]** Eu tenho um consumidor que vai utilizar essa lib da Confluent. Esse consumidor, você inicia o consumo da mensagem e ele consome as mensagens baseado nos tópicos que a gente se inscreveu. Então toda vez que eu for criar um novo consumidor, eu passo uma lista de tópicos que eu quero que ele se inscreva e fique recebendo resultado. Toda vez que ele receber um resultado, ele vai mandar esse resultado aqui para a gente, para um canal, para que a gente consiga pegar em outra thread quando a gente estiver rodando com o Go. Lembrando, a gente vai ter uma thread aqui consumindo os dados do Kafka e a outra thread provavelmente segurando o nosso web server, por exemplo.

**[01:38]** De tudo que a gente ia receber de uma thread de consumo do Kafka, essa thread a gente vai pegar esses dados ali. Legal? Aqui, o que ele está falando é que, assim, ele não, eu vou dar um Go mod tide para ele baixar o pacote. O meu Visual Studio está falando, poxa, você não tem essa lib aí no seu computador, então tem essa lib e beleza. Não sei porque ele está demorando, mas ele vai baixar aqui em algum momento. E aqui, galera, a gente tem a parte de producer. O producer é o mais simples, porque ele faz uma conexão com o Kafka, a gente passa os parâmetros de configuração, servidor e tudo mais, e a gente dá um publish.

**[02:26]** A gente fala qual é a mensagem que a gente quer mandar, qual é a key do Kafka que a gente vai mandar e qual é o tópico que a gente quer mandar essa mensagem. E daí, a gente vai pegar essa mensagem, converter ela sempre para JSON, então eu já estou deixando claro, a gente sempre vai trabalhar no JSON e a gente vai preparar a mensagem e depois produzir essa mensagem aqui. Legal? Lembrando que a gente está passando sempre uma key e a mensagem em JSON que a gente está trabalhando. Legal? Então, é basicamente isso aqui que a gente faz para iniciar todo o nosso processo com o Kafka. A ideia é que tudo isso seja muito simples para a gente conseguir trabalhar no nosso handler quando a gente criar uma nova transação, a gente conseguir, no final das contas, criar os tópicos ali e mandar as mensagens nesse tópico do Kafka quando a gente cria a transação através dos nossos eventos.

**[03:23]** Beleza? Então, o que a gente vai fazer? No próximo vídeo, a gente vai começar essa implementação e você vai ver que não tem nada de absurdo. Na realidade, grande parte do trabalho a gente já fez quando nós estávamos, no final das contas, trabalhando ali com o Event Dispatcher e etc. Beleza? Vamos nessa!

---

← [Configurando ambiente com Kafka](../m06-eventos-via-kafka/f325-m06-a01-configurando-ambiente-com-kafka.md) · [Criando TransactionHandler](../m06-eventos-via-kafka/f325-m06-a03-criando-transactionhandler.md) →
