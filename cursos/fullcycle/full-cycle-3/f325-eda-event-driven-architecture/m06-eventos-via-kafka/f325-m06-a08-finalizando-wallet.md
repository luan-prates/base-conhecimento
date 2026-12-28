---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Eventos via Kafka"
aula: 8
titulo: "Finalizando wallet"
duracao: "08:25"
status: transcrita
conteudo_id: 10647
video_id: "51986885-1bea-4710-b441-0c49fdd38d77"
temas: []
---

# Finalizando wallet

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Eventos via Kafka](f325-m06-eventos-via-kafka.md)

← [Adicionando evento ao caso de uso](../m06-eventos-via-kafka/f325-m06-a07-adicionando-evento-ao-caso-de-uso.md) · [Desafio EDA](../m07-desafio/f325-m07-a01-desafio-eda.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior, a gente conseguiu disparar os eventos, teoricamente aqui. Porém, na hora que a gente for rodar, o nosso CMD já está chorando sangue aqui. Por quê? Porque está faltando parâmetros, porque a gente precisa de um novo evento aqui para a gente conseguir trabalhar. Então, por conta disso, o que nós vamos fazer? Aqui que a gente tem o Transaction Created Event, eu vou adicionar aqui também Balance Updated Event, que é New Balance Updated, beleza? E agora, eu preciso começar a registrar esses caras aqui. Como que eu vou fazer?

**[00:45]** Primeira coisa que eu preciso fazer aqui é, no Create Transaction Use Case, eu preciso passar o meu evento, né? Balance Updated Event. Aqui está tudo ok. Porém, o que acontece aqui? Em algum momento, eu tenho que registrar aqui no meu Event Dispatcher que eu tenho esse novo evento para a gente conseguir trabalhar. Isso aqui é um dos pontos mais importantes, porque senão ele não vai disparar esse cara aqui. Então, o que eu vou fazer? Eu vou chegar aqui e eu vou dar um Event Dispatcher aqui, ele já completou para mim. Eu tenho o Balance Updated e eu tenho o meu Handler, que vai ser New Update Balance Kafka Handler, onde eu tenho o meu Kafka Producer aqui, beleza?

**[01:45]** Então, o que acontece? Quando eu registro esse evento, toda vez que esse evento for disparado, ele vai executar esse Handler que a gente criou, legal? E agora, em tese, o que eu vou precisar fazer? Eu vou ter que criar aqui para mim um novo tópico chamado de Balances, que eu fiz, né? E com esse novo cara aqui, em tese, a gente está All Set. Então, o que eu vou fazer? Eu vou aqui no meu terminal, vou aqui dentro da minha aplicação. Então, vamos lá, go run cmd e vou botar a minha aplicação para rodar.

**[02:40]** Show de bola. Em tese, ela vai rodar. Ela demora um pouco a primeira vez para conectar com o Kafka. Vamos ver se está tudo certo com essa parada. E eu tenho o meu arquivo do client HTTP aqui, que a gente utilizou a última vez. Vamos ver se ele tem algum saldo aqui para a gente colocar. Eu vou rodar esse cara aqui e vamos ver se o Kafka já funcionou e etc. Vamos ver se vai funcionar. Se não funcionar, a gente ajusta. É, a minha aplicação ainda não está no ar. Então, vamos ver. Aqui, vamos ver o meu Docker Compose. O meu Go app está na porta 8080, então isso é um bom sinal.

**[03:27]** Então, quer dizer que está de boas aqui. O que a gente tem que esperar é a nossa aplicação subir. Agora, povo, deixa eu falar uma coisa aqui para vocês que é muito, mas muito importante mesmo. Toda vez que você está trabalhando com uma arquitetura baseada em eventos, é super importante que você tenha um contrato. Perceba que, nesse caso aqui, a gente está mandando o JSON para um lado e para o outro. Porém, não adianta você mandar dados no JSON, sendo que o outro sistema que vai pegar vai serializar esses dados diferentes. E é por isso que, muitas vezes, trabalhar com gRPC é uma boa, porque você tem a definição formal para você conseguir trabalhar com aquele tipo de assinatura e o código já é totalmente gerado para você.

**[04:22]** Legal? Uma coisa que eu vou falar, que depois você pode estudar com um pouco mais calma, é que o Kafka tem um serviço chamado de Schema Registry. O que é o Schema Registry? É um registro de esquimas, o nome dele obviamente quer dizer isso, e isso faz o quê? Ele valida o JSON, por exemplo, ou qualquer outro tipo de dado, que na hora que você manda a informação, se a informação não bater com aquele esquema, ele não deixa a mensagem ser publicada no Kafka. Então, isso aí é algo realmente bem importante para você que está querendo, pelo menos, garantir um pouco mais de consistência na hora que você vai passar as informações para a sua aplicação.

**[05:13]** Legal? Deixa eu ver se ele já subiu. Aqui, subiu. Então, mandou aqui a nossa informação, o amount de R$ 1,00. Beleza, agora a nossa questão aqui é, será que o nosso evento foi chamado? Então, a primeira zoeada que a gente vai dar aqui vai ser no nosso terminal. O update balance foi chamado aqui para a gente, que é o que a gente estava querendo aqui naquela hora. Então, vamos ver o que vai acontecer. Eu vou aqui no balance, vou aqui em mensagens, e ele tem que trazer alguma mensagem aqui para a gente, galera. Jump to offset, colocar zero, e está aqui.

**[05:59]** Está aqui a nossa mensagem. O nome do nosso evento é balance updated, o payload, account defraud, account de two, e o balance de cada um dos valores que ficou em cada conta. Olha só que bacana, galera. Nós tivemos esse evento gerado. Agora, a gente tem que ter certeza também que a gente tem evento gerado no transactions. Então, se eu for aqui no messages, jump to offset zero, a gente tem a nossa transaction também gerada aqui para a gente. Galera, a nossa wallet, com essa ideia que a gente estava querendo de trazer eventos, ela ficou, vamos dizer assim, pronta. Por quê? Agora, tudo o que acontece, eu consigo pegar dados de transações e guardar no microserviços, e todos os dados que a gente precisa em relação a alterar balance, a gente também consegue pegar esses balance e trazer para outro microserviço também.

**[07:04]** Legal? Também um ponto importante para trazer aqui para você. Não significa que, pelo fato de você ter dois microserviços diferentes, esses microserviços não possam consultar o mesmo tópico do Kafka. Pode sim, e não tem nenhum problema com isso. O mais importante de tudo isso, agora, nesse momento, é saber que as informações que a nossa wallet core está trazendo para a gente são informações que vão poder ser utilizadas para outro microserviço. E daí, no final das contas, aqui nesse caso, apesar de ser um projeto simples que a gente desenvolveu, ele consegue, no final do dia, trazer o resultado que a gente está esperando.

**[07:53]** Microserviços específicos para entregar serviços específicos com bancos de dados diferentes. Esses bancos de dados, eles vão conseguir se atualizar através de eventos, mas lembrando sempre, a gente tem a nossa bendita consistência eventual. A gente não pode esquecer disso. Os dados, eles não são consistentes, eles são inconsistentes eventualmente, enquanto uma transação ocorre. Maravilha, galera? Bom, é isso aí. Um grande abraço e até mais.

---

← [Adicionando evento ao caso de uso](../m06-eventos-via-kafka/f325-m06-a07-adicionando-evento-ao-caso-de-uso.md) · [Desafio EDA](../m07-desafio/f325-m07-a01-desafio-eda.md) →
