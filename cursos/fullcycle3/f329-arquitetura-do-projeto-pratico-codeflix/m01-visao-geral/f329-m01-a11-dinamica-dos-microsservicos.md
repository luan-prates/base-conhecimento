---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 11
titulo: "Dinâmica dos microsserviços"
duracao: "08:40"
status: transcrita
conteudo_id: 7615
video_id: "bf42beb9-35ea-42e0-9a96-b6495d7bf5bc"
temas: []
---

# Dinâmica dos microsserviços

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Microsserviços do sistema](../m01-visao-geral/f329-m01-a10-microsservicos-do-sistema.md) · [Autenticação](../m01-visao-geral/f329-m01-a12-autenticacao.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos entender um pouco melhor a dinâmica desse catálogo de vídeos. Então, por conta disso, o que que eu tenho aqui para te mostrar? A gente tem a administração do catálogo de vídeos. Como é que vai funcionar esse nosso processo? Então, basicamente, eu vou ter o back-end desse admin, eu vou ter o front-end desse admin, vou ter também o cloud storage onde eu vou armazenar os vídeos cruz da nossa aplicação, toda vez que alguém cadastrar um novo vídeo ali pra gente. Então, o que vai acontecer? Ah, e também, obviamente, tem o RabbitMQ. Então, o que vai acontecer aí no final das contas? Vai acontecer o seguinte, o front-end vai cadastrar um novo vídeo, obviamente, o back-end vai retornar um código 200 para o front-end, falando que está tudo ok. Na hora que o back-end ele receber esse vídeo ali, o que que acontece? Ele vai mandar imediatamente esse vídeo para um bucket, lá fora, e assim que ele fizer o upload desse camarada aí, o que que vai acontecer?

**[01:11]** Ele vai disparar uma mensagem para uma fila no nosso RabbitMQ, falando que o vídeo foi criado. Basicamente, é isso que acontece aqui nesse camarada, legal? E aí, o que que acontece? Quando o vídeo for processado por outro microserviço, eu não quero saber quem, o que que vai acontecer? O RabbitMQ, o back-end, vai estar lendo ali, junto com o RabbitMQ, e ele vai receber uma outra mensagem, consumindo, falando que o vídeo foi processado. Então, ele vai poder alterar o status desse vídeo no back-end, falando que esse vídeo agora vai estar pronto para a produção. Então, perceba que o nosso back-end aqui, do nosso admin, do catálogo de vídeos, ele é tanto um sistema que dispara um evento, dispara uma mensagem para o RabbitMQ, mas ao mesmo tempo é um sistema consumidor, que vai consumir dados do RabbitMQ, aguardando uma mensagem falando quando um vídeo foi processado, legal? Então, isso aí é um ponto super importante para a gente se ligar. Então, esse aí é o nosso admin do catálogo de vídeos. Próximo, vamos lá, encoder de vídeo.

**[02:27]** Como é que funciona esse cara? Basicamente, eu tenho um microserviço de encoding, eu tenho o RabbitMQ e eu tenho o nosso cloud storage. Então, o que que vai acontecer? Esse encoder do vídeo, ele vai ficar lendo o RabbitMQ, junto com o RabbitMQ, ele vai ficar consumindo o RabbitMQ, aguardando, ali numa fila, falando que um vídeo foi criado. Quando ele falar que um vídeo foi criado, o que que ele vai fazer? Ele vai acessar o cloud storage daquele vídeo que foi criado, que foi subido, vai fazer o download desse vídeo. Aí, o que que ele vai fazer? Ele vai processar esse vídeo, ou seja, ele vai fazer o transcoding ali do vídeo, vai picar esse vídeo em um monte de pedacinho e vai fazer o upload desses pedacinhos também para o cloud storage. Pode ser em buckets diferentes, tá? Só pra você saber. E aí, o que que acontece? Uma vez que ele terminou esse upload, o que que ele vai fazer? Ele vai produzir uma mensagem para o RabbitMQ, falando que o vídeo foi processado, legal? Então, esse é o papel do encoder que ele está fazendo nesse momento.

**[03:41]** Bacana? Então, a gente já viu a administração do camarada, a gente já viu o encoder de vídeo e agora a gente vai para a API barra a aplicação do catálogo de vídeos, que é onde o usuário final, ele vai ficar navegando, vai clicar, vai fazer o playback do vídeo. Então, basicamente, a gente vai ter uma API, essa API, ela vai ter também um outro cara, que é o nosso Elasticsearch, que é o banco de dados que essa API vai consumir, legal? E o que que vai acontecer? A API consome os dados do Elasticsearch e manda esses dados para o front-end. Então, o que que acontece? O usuário acessou o front-end, vai consultar a API, a API vai chamar o Elasticsearch, vai pegar os dados e vai exibir os dados ali no nosso front-end.

**[04:29]** Então, é algo bem simples, vai ter um banco de dados, um Elasticsearch, vai ter a API que consulta esse banco de dados e vai ter o front-end que lê essa nossa API. Aí não tem muito segredo ali pra gente, legal? Assinatura do CodeFlix. Então, a gente tem um momento que o assinante, para ele ter acesso ao catálogo de vídeos, ele vai precisar fazer uma assinatura. Então, basicamente, eu vou ter um micro serviço de assinatura, eu vou ter o Kikloke aqui pra gente. Então, o que vai acontecer? Toda vez que o usuário fizer uma nova assinatura, o que vai acontecer? A gente vai ter que registrar esse usuário, as credenciais dele no Kikloke, para que esse cara ele possa ser autenticado e acessar o nosso catálogo de vídeos.

**[05:26]** Então, é basicamente isso que acaba acontecendo. E agora, eu queria mostrar de forma geral aqui pra você a dinâmica desses micro serviços, dos principais processos aqui pra gente. Então, vamos lá. Eu tenho o meu Kikloke, eu tenho o meu RabbitMQ, eu tenho a administração do catálogo de forma geral, eu tenho o catálogo que o usuário vai utilizar de forma geral, eu tenho o micro serviço de assinatura, eu tenho o encoder de vídeo e eu tenho o Kafka Connect, que vai ajudar eu replicar esses dados. Então, vamos pensar em alguns casos aqui, galera. Por exemplo, assinatura. O que acontece? O cara, pra assinar, ele vai assinar, acessa o Kikloke. Ou, por exemplo, o cara que vai querer acessar a administração do catálogo. O que ele vai ter que fazer? Ele vai ter que fazer autenticação no Kikloke.

**[06:23]** Ou, o cara que vai querer acessar o catálogo em si, pra assistir os vídeos. O que ele vai ter que fazer? Autenticação no Kikloke. Legal? Então, esse é um ponto. Agora, a gente tem um outro ponto aqui. Quando o administrador do catálogo quer criar um novo vídeo ou fazer qualquer coisa desse tipo. Então, eu vou ter o admin, que vai ser o nosso front-end, vai acessar o admin do catálogo, que é o nosso back-end, ali pra gente. E, toda vez que um novo vídeo for cadastrado, ele vai informar pro RavichMQ que esse vídeo foi cadastrado. E aí, o que vai acontecer? O encoder de vídeo vai pegar essa informação que um novo vídeo foi criado, vai transpilar esse vídeo ali pra gente. Bacana? É basicamente isso que acontece.

**[07:15]** Aí, a gente tem uma outra situação. O vídeo foi transpilado, é mandado pro RavichMQ, e o do RavichMQ vai pra administração do catálogo falando que o vídeo está pronto pra ser publicado. Legal? Então, essa é uma outra dinâmica. Uma outra dinâmica aqui pra gente, galera. Kafka Connection. O que acontece aqui? Eu quero replicar os dados pro nosso back-end do catálogo do vídeo. Então, o que eu vou fazer? O meu Kafka Connection vai acessar o admin do catálogo, que, no final das contas, é o banco de dados dele. Vai ser um MySQL, aí, no caso. E, daí, ele vai pegar esses dados, vai gravar no Apache Kafka, obviamente, vai utilizar um outro conector, que é um SYNC, ali, no caso, e vai jogar esses dados aqui no nosso catálogo de vídeos. Legal? Então, essa aí é a principal dinâmica que a gente acaba tendo em relação aos nossos micro-serviços, e como que esses caras acabam trabalhando ali no dia a dia. Maravilha, então, meu povo!

**[08:21]** Então, essa tá aí a dinâmica dos nossos micro-serviços, como que ele vai funcionar. Agora, eu não sei se você percebeu, né? A gente fez setinha, flechinha, e qual é o jeito certo de fazer isso? A gente vai acabar falando sobre isso daqui a pouco. Um grande abraço e até a próxima!

---

← [Microsserviços do sistema](../m01-visao-geral/f329-m01-a10-microsservicos-do-sistema.md) · [Autenticação](../m01-visao-geral/f329-m01-a12-autenticacao.md) →
