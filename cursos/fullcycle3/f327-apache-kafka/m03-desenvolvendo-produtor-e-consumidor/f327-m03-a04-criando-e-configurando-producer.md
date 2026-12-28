---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Desenvolvendo produtor e consumidor"
aula: 4
titulo: "Criando e configurando producer"
duracao: "07:33"
status: transcrita
conteudo_id: 7205
video_id: "1f81d34e-1d45-46b9-9e6d-ffba99b61b61"
temas: []
---

# Criando e configurando producer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Desenvolvendo produtor e consumidor](f327-m03-desenvolvendo-produtor-e-consumidor.md)

← [Setando ambiente Go](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a03-setando-ambiente-go.md) · [Publicando primeira mensagem](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a05-publicando-primeira-mensagem.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora chegou um momento bem bacana porque a gente tem o nosso ambiente criado aqui e nós vamos começar a mexer com o Kafka. Então, somente para facilitar um pouco a nossa vida, eu vou renomear essa aba aqui para chamada de GoApp. E agora eu vou criar uma outra aba aqui, vou dar um docker compose ps e aqui eu vou colocar, vou entrar no container aqui do Kafka. Então, vou dar um docker exec-it, nome do container e bash ctrl L para ele limpar aqui o meu terminal. E agora eu vou dar um rename session colocando aqui chamado de Kafka Consumer. Eu vou chamar dessa forma. Por que que eu estou colocando aqui como Kafka Consumer? Porque eu vou deixar consumindo mensagens nessa abinha aqui para mim. Então, como eu vou deixar essa mensagem consumindo, eu vou fazer o seguinte, eu vou criar um tópico aqui para a gente agora. Então, eu vou colocar Kafka topics menos menos create, menos menos bootstrap traço server, 2.90.92, menos menos topic, eu vou chamar o meu tópico de teste novamente, legal. E eu vou colocar aqui menos menos partitions, partitions igual a 3. Maravilha! Então, eu vou criar esse tópico aqui para mim, menos menos bootstrap traço server, ah, pelo amor de Deus, menos menos bootstrap traço server

**[01:43]** igual a localhost 2.90.92. Vou dar um enter agora aqui e ele criou o tópico aqui para mim. Show! E agora, o que que eu vou fazer? Eu vou dar um Kafka Console Consumer aqui para mim, menos menos bootstrap traço server igual a localhost 2.90.92, menos menos topic é igual a teste. E agora, ele vai começar a consumir a parada aqui que eu esqueci, bootstrap traço server, menos menos bootstrap traço server é igual a localhost 2.90.92. Eu acho que está certo essa parada aqui, por que que ele está dando esse erro? Menos menos bootstrap traço server. Será que eu disse errado? Bootstrap traço server, ela é a né?

**[02:52]** Bootstrap traço server. E agora, ele está consumindo a mensagem. Então, você vai ver aqui que ele está piscando aqui, ele está consumindo a mensagem. Significa que toda mensagem que eu mandar aqui para esse nosso tópico teste, ela vai ficar aqui aguardando essa nossa chegada. Maravilha? E agora, o que que nós vamos fazer aqui? A gente vai começar a implementação de um producer nosso aqui, para a gente começar a mandar mensagens aqui para esse cara aqui, legal? Então, vamos ver como é que a gente consegue fazer isso aqui, legal? Então, somente para separar e para facilitar, não ficar tudo dentro do mesmo arquivo, eu até posso deixar dentro do mesmo arquivo, né? Eu vou criar uma função aqui chamada de funk new Kafka producer, legal? E esse new Kafka producer aqui no final das contas, eu quero retornar um producer da biblioteca do Kafka que a gente vai utilizar, é uma biblioteca da Confluent. Existem outras bibliotecas do Go para Kafka, eu estou utilizando, vamos dizer, a padrão zona da Confluent aqui para a gente. Então, nesse nosso caso, o que que eu vou fazer? Aqui no meu import, eu vou colocar a biblioteca da Confluent aqui para mim, a minha ideia vai instalar aqui automaticamente, legal?

**[04:23]** E agora, você vai começar a perceber, ó, falou que instalou, se você olhar agora aqui o meu gomod, você vai ver que ele instalou a biblioteca aqui no require, e ele gerou um arquivinho go.sun, que ele dá um freeze na versão que a gente está utilizando essa biblioteca também aqui. Bacana? Agora, o que que eu vou fazer? Agora que eu tenho essa biblioteca, eu vou fazer o seguinte, eu vou falar que essa minha função, ela vai retornar aqui para a gente um Kafka producer, legal? E aqui a gente vai produzir, a gente vai criar um novo producer, tá? E para a gente fazer a criação desse producer, eu vou fazer a configuração mínima e depois a gente vai avançando com alguns outros parâmetros, legal?

**[05:09]** Então vamos lá. Primeira coisa que eu preciso fazer é criar um config map. O config map basicamente é um mapa de configuração que a gente vai ter que passar parâmetros para o nosso producer, tá? Então eu vou colocar aqui o seguinte, Kafka.configmap, legal? E agora eu vou passar opções aqui para ele. A opção principal que eu tenho que passar nesse momento é o bootstrap.servers, tá? Onde eu vou passar todos os servidores que todos os brokers ali que a gente está trabalhando com Kafka. Como que eu sei quais são esses caras, tá? Então é aqui que você tem que prestar atenção. Se você chegar aqui e dar um docker compose.pf, você vai ver que o nome aqui desse serviço que foi gerado vai ser o nome do seu broker. Então você tem que colocar aqui. E esse nome normalmente é gerado baseado na pasta que você criou na sua máquina, tá? Então nesse caso eu vou colocar o nome desse cara aqui como meu broker, tá? Se for diferente aí na sua máquina, você coloca o valor que está aqui. Eu vou copiar, vou colar aqui esse camarada e vou colocar aqui a porta 9092, tá? Por enquanto eu só vou colocar isso. Show? Agora que eu tenho o meu config map pronto, o que que eu vou fazer? Eu vou criar o meu producer.

**[06:36]** Então como que eu crio um producer? Eu coloco o producer ou um erro e eu vou passar Kafka ponto new producer e eu preciso passar aqui para ele o meu config map, legal? Se tiver algum erro, eu vou falar o seguinte, log ponto println e eu vou colocar o erro que ele encontrou aqui na hora de criação do producer. Caso contrário, adivinha o que a gente vai ter aqui pra gente? Eu vou ter o meu producer retornado e configurado aqui. Então esse aqui é o nosso primeiro ponto que nós vamos fazer. A gente tem um producer que a gente vai utilizar. Uma vez que nós temos esse producer, a gente vai poder começar a produzir mensagens aqui pra gente, legal? E isso a gente vai fazer no nosso próximo vídeo.

**[07:31]** Então vamos nessa!

---

← [Setando ambiente Go](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a03-setando-ambiente-go.md) · [Publicando primeira mensagem](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a05-publicando-primeira-mensagem.md) →
