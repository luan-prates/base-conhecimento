---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Eventos via Kafka"
aula: 5
titulo: "Disparando eventos"
duracao: "06:14"
status: transcrita
conteudo_id: 10626
video_id: "c08b12d3-72c9-4a1b-8b96-eabbc1fc990f"
temas: []
---

# Disparando eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Eventos via Kafka](f325-m06-eventos-via-kafka.md)

← [Registrando handler](../m06-eventos-via-kafka/f325-m06-a04-registrando-handler.md) · [Criando evento para atualizar balance](../m06-eventos-via-kafka/f325-m06-a06-criando-evento-para-atualizar-balance.md) →

## Transcrição

**[00:00]** Bom pessoal, agora chegou a hora então de a gente colocar e ver tudo isso funcionando. Como eu falei para vocês, eu trouxe aqui um control center mais enxuto, somente para a gente conseguir utilizar, legal? E agora tem algumas coisinhas apenas que eu mudei, não é nem algumas coisinhas, uma coisa que é o seguinte, na hora de subir esse serviço, eu aqui, eu estou utilizando o chip M1 Ultra da Apple, e todos os chips da série M são plataforma ARM, que é diferente do que a gente está utilizando, normalmente AMD 64, x86, 64 e etc. Então o que eu fiz aqui?

**[00:46]** Aqui no meu Docker Compose eu coloquei Platform Linux AMD 64, legal? Com isso aqui, aí você não vai ter problemas na hora de subir, você não vai ter problema com aquela librdk que não suporta a plataforma ARM. Uma coisa importante também, é que na hora que você vai subir novamente, você dá um Docker Compose app-d, menos menos build, para ele recriar a sua imagem, tá? Eu já fiz isso aqui para a gente não precisar ficar perdendo tempo, estou com a minha imagem normalmente aqui, que eu já subi no meu Docker, o meu container rodando, mas com essa opção do Platform AMD 64 aqui para mim, legal? Seguinte, não sei se você percebeu, aqui eu tinha colocado 8080, e aqui na nossa aplicação estava 3000, tá?

**[01:36]** Então o que eu fiz? Eu coloquei 8080, eu mudei de 8080 e adicionei essa linha aqui, apenas para a gente saber que o nosso servidor está rodando, que ele chegou nesse ponto aqui para a gente. Outra informação importante, Bootstrap Servers do Kafka está 2.90.92, porque é a porta que ele está rodando quando ele se comunica internamente entre as redes dos containers, legal? E o que mais? O MySQL, o host dele é MySQL, não é MyLocalhost, senão vai dar problema, legal? Então o que a gente vai fazer? A gente vai acessar o Control Center, que é na porta 9021, tá?

**[02:26]** Então se você entrar aqui, Control Center 9021, ele vai cair aqui em Clusters, você vai acessar, vai chegar aqui em Tópicos e a gente vai criar um tópico chamado de Transactions, é isso aí. Quando eu criar esse tópico aqui meu, todas as mensagens que eu enviar, quando eu criar uma nova transação, tem que cair aqui nesse tópico, tá? Como que isso vai funcionar no final das contas? Basicamente é o seguinte, a nossa dinâmica é quando eu crio uma nova transação, ele dispara um evento, o evento vai disparar o nosso Handler e o nosso Handler tem a conexão com o Kafka e vai mandar a mensagem ali para a gente. Então vamos ver esse negócio funcionando.

**[03:12]** Eu vou pegar aqui uma transação de, sei lá, 110, vou dar um Request aqui para a gente, antes disso eu tenho que subir, né, go run cmd main.go, então eu vou esperar aparecer a mensagem server is running, então beleza, e agora eu vou dar um Send aqui para a gente. Então vamos lá, Send, olha só, ele deu 200, ok, apareceu a minha transação, mas olha só aqui embaixo o que apareceu aqui. Ele deu um warning, beleza, não tem problema aqui, mas olha só que interessante, ele apareceu o seguinte, olha só, a transação foi criada e aqui ele tá mostrando em bytes, né, aquele nosso cara.

**[03:58]** Então a gente conseguiu mandar essa nossa informação para o Kafka. Se você queira ver o JSON aqui, o que a gente pode fazer, a gente vai em Event, Handler, e aqui ao invés de colocar mensagem, eu posso colocar mensagem .getPayload, eu acho, somente para ver como é que fica aqui. Deixa eu rodar novamente, vamos ver se a gente consegue fazer aparecer a mensagem inteira ali. Vou mandar mais uma transação, pum, agora sim, olha só a mensagem, tá trazendo aqui o nosso ID, basicamente é esse cara aqui, a gente não tá só apenas trazendo o JSON, a gente tá trazendo no formato serializado.

**[04:50]** O mais importante de tudo é aqui no Kafka, olha só, as duas mensagens que a gente enviou, elas estão aqui, ó, legal, e se a gente olhar o payload da mensagem, né, você vai perceber que a gente tem o ID, Account ID From, Account ID To e o Amount, ou seja, todas as máquinas, né, todas as máquinas, não, todos os consumidores que pegarem todas as nossas transações vão conseguir ler essa mensagem aqui do Kafka e conseguir atualizar os seus próprios microserviços. Então, esse aqui, vamos dizer, a gente chegou no ápice da nossa aplicação, porque agora a gente já tem esse mecanismo pronto de comunicação para o Kafka e agora basta a gente implementar para criar uma conta, criar um novo cliente, esses tipos de coisa, basta mandar mensagem.

**[05:44]** Então agora a coisa, ela ficou muito mais simples, uma vez que nós já temos esse dispositivo fácil de ser utilizado aqui na nossa aplicação. Show de bola? Então, esse é o momento que a gente encerra um marco aqui nessa parte desse Event Driven Architecture, porque agora tudo que a gente vai trabalhar, a gente consegue trabalhar baseado em eventos. Beleza? Um grande abraço para você, tudo de bom e até o nosso próximo vídeo.

---

← [Registrando handler](../m06-eventos-via-kafka/f325-m06-a04-registrando-handler.md) · [Criando evento para atualizar balance](../m06-eventos-via-kafka/f325-m06-a06-criando-evento-para-atualizar-balance.md) →
