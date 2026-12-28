---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Boas práticas e dicas"
aula: 3
titulo: "Teoria da implementação da idempotência"
duracao: "13:41"
status: transcrita
conteudo_id: 16348
video_id: "ecd92ff5-ab20-4366-9274-82e21305b35c"
temas: []
---

# Teoria da implementação da idempotência

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Boas práticas e dicas](f418-m10-boas-praticas-e-dicas.md)

← [Teoria da idempotência](../m10-boas-praticas-e-dicas/f418-m10-a02-teoria-da-idempotencia.md) · [Implementação da idempotência](../m10-boas-praticas-e-dicas/f418-m10-a04-implementacao-da-idempotencia.md) →

## Transcrição

**[00:00]** Nesta aula eu quero mostrar o conceito da implementação, porque nós já poderíamos ir direto para ela, mas eu quero mostrar a ideia, porque ela vai servir tanto para o App Team Q quanto para outras ferramentas. O ponto é que existem várias formas de implementar e se você entender a ideia, a questão de ver o código fica muito mais fácil. Então, vamos começar esse processo aqui, a mensagem está chegando no consumidor. A primeira coisa que nós temos que fazer é pegar o message ID que nós falamos na última aula, toda mensagem tem que ter um message ID que pode ser um UID, pode ser um inteiro, pode ser um UID, pode ser um inteiro, pode ser um hash qualquer, o que você quiser, que faça sentido para o negócio.

**[01:07]** Então nós vamos verificar se essa informação está no nosso storage, e o storage vai ser usado como forma de garantir que a mensagem não seja processada mais de uma vez. Nós vamos ter aqui um cenário que vai ser usado tanto o banco de dados como a outra ferramenta para que nós façamos essa barreira de processamento duplicado, mas eu não vou falar disso agora. Eu quero começar falando apenas de um banco de dados comum. Aí você pode pensar no MySQL, no Postgres, no SQL Server, Oracle, tanto faz. Então, verifiquei se já foi processado. Beleza. O próximo passo vai ser guardar a mensagem nesse Storage. Então, vou fazer lá o meu insert into message, passando o message id. E aqui é uma recomendação para não se criar uma chave primária com id que não é nativo do banco, porque senão você perde performance.

**[01:59]** Então esse message id poderia ser uma chave única e você poderia deixar um tipo nativo do banco como chave primária. Enfim, aí já entraria em outras questões. Ok, você faz esse armazenamento, depois processa a regra de negócio. Aí você pode ter os seus tantos updates, inserts, HTPs e tudo mais. updates, inserts, HTTPs e tudo mais. Mas aqui eu já tenho um problema, porque se eu fizer esse insert e eu tenho outras manipulações do banco de dados, corre o risco às vezes da segunda... Eu posto aqui um delete, que deu erro, mas eu já fiz dois inserts, três com esse aqui. Então tem uma regra de negócio feita pela metade ainda, mostrando que a mensagem foi processada.

**[02:51]** Nós deveríamos manter consistência, porque eu tenho a minha regra de negócio, mas acaba que essa questão aqui de guardar a mensagem do banco de dados, ela faz parte de forma implícita da regra de negócio também. Então, deveria manter consistência, que significa ou tudo isso aqui deu certo, ou eu descarto tudo. A ideia vai ser abrir o modo transação do banco de dados aqui no início e fechá-la depois de processar a minha regra de negócio. Porque se tudo deu certo, ok, ótimo, vai ser tudo persistido lá no banco. Caso dê errado, nós fazemos um rollback.

**[03:41]** E aí tudo é descartado. Esse insert, o meu delete, update e tal. E também com esse modo transação num nível que eu estou chamando de shared. Se eu tiver um outro consumidor que recebeu essa mensagem duplicada nesse mesmo momento, um deles vai conseguir fazer esse insert com esse message id que é uma chave primária ou uma chave única o outro vai falhar porque nesse modo shared transação, uma transação consegue ver o que está sendo feito na outra isso nos ajuda nessa regra de negócio uma transação consegue ver o que está sendo feito na outra. Isso nos ajuda nessa regra de negócio.

**[04:35]** Eu já descarto logo de cara, o consumidor falhou. Ok. Então, quando ele voltar, se a mensagem duplicada estiver lá na fila e ver que já foi processado aqui, né? Ele vai simplesmente descartar até aquela mensagem. Aqui eu poderia já fazer um hack daquela mensagem duplicada. Mas também eu tenho que tomar cuidado Porque às vezes Eu já Eu estou com aquele insert Ali, mas eu não terminei Então tem que tomar cuidado Para ver se ela está sendo Se ela está em processamento Ou processada Isso aqui também é importante Porque se eu eu já fizer o EC logo de cara, quando o outro que está fazendo tudo certinho chegar depois aqui do commit, ele já fez o hack dessa mensagem.

**[05:49]** Esse modo shared da transação pode ter um problema para a execução da nossa regra de negócio. Dentro de bancos de dados tradicionais, nós temos vários níveis de transação. Esse shared, oficialmente, é chamado de read uncommitted, que é permitir que transações diferentes leiam os efeitos que ainda não estão comitados seria legal aqui, né? porque eu estou fazendo o insert, se outro estiver fazendo o insert ali, o banco de dados já dá um erro na hora se eu estiver trabalhando com outro modo se eu fizer um readCommitted então nós Se eu estiver trabalhando com outro modo, se eu fizer um read committed, então nós só vamos saber do erro do insert aqui no commit.

**[06:39]** Agora, imaginando que a sua regra de negócio fez aqui HTTPS. HTTPS, HTTPS tenta colocar um uma apóstrofe aqui então se você descobrir que teve um problema isso serve também para a sua regra de negócio ela tem que ser organizada, mas você vai ter que reverter os seus HTTPS, isso pode não ser muito legal, pode ser difícil de fazer. Então, o que eu quero dizer aqui é que, às vezes, o modo transaction que o seu processo de negócio pode necessitar não vai bater com a necessidade que nós temos que é já dar esse erro logo aqui de cara. Você pode dar o erro depois. Às vezes, a sua regra de negócio é difícil de desfazer, são apenas bancos de dados, enfim.

**[07:30]** Você vai tomar a sua decisão de como fazer a implementação. Mas o ponto que também às vezes pode não ser ideal é usar o seu banco de dados para realizar essa proteção. Então você pode usar uma ferramenta adicional, é isso que eu quero mostrar aqui agora, como um Redis ou N ferramentas, não importa, existem várias ferramentas, mas o Redis como um banco de dados também, mas muito utilizado para cache, é um banco de dados chave-valor, ele vai permitir como a proteção adicional para que a gente faça aqui o lock, aí entra essa questão aqui do lock. Então imaginando aqui agora que eu vou ter esse modo transaction, na verdade ele vai acontecer depois.

**[08:20]** Então eu tenho aqui o lock do id, vou colocar aqui no reduce, e aí eu tenho a transação que foi aberta aqui. Vou colocar aqui um begin. Begin transaction. Então, quando o consumidor vai verificar se a mensagem já foi processada, ele pode bater no banco, ela pode não estar no banco ainda, mas ela já pode estar no Redis.

**[09:12]** Se ele verificar que já está no Redis, eu posso usar esses dois modos aqui, em processamento ou processado. Se ele já estiver processado, significa que aqui embaixo nós mudamos o estado da informação para processado, então aqui ele já poderia fazer o hack. Se ele está em processamento, eu simplesmente poderia descartar, porque senão, quem está fazendo não vai conseguir fazer esse hack. Mas o ponto é que quando eu faço aqui o lock, se ele chegou aqui, eu vou armazenar no Redis, mas eu vou falar assim, Redis, armazene uma informação aqui para mim, mas somente se ela não existe. Então o Redis me retorna um resultado. Se ele me retornar uma negativa, significa que alguém já fez.

**[10:00]** Então eu poderia pedir aqui para o Redis me devolver qual o resultado que está lá, se está em processamento ou processado, depende do nível que você quer. Porque se estiver também em processamento eu não faço nada, processado eu já posso fazer o EC logo aqui de cara. Mas se eu não conseguir fazer, eu não faço mais nada daqui para baixo. Mas uma vez que eu fiz o lock, guardo a mensagem no banco de dados da mesma forma, processo o meu negócio, faço aqui o commit, e aqui depois de fazer o EC, aí eu posso fazer o meu unlock.

**[10:48]** Vou colocar aqui, faço o commit do banco de dados, o EC e unlock. Ou eu poderia deixar ainda esse lock lá, porque ele serve aqui para quando alguém já vai bater logo de cara, o Redis pode ser mais rápido que o meu banco de dados e sempre esse armazenamento desse log no Redis, o Redis não é um banco de dados pra poder ficar usando de forma infinita vai ter uma limitação, posso colocar um timeout um time to leave da minha informação, quanto tempo ela vai durar? Ah, 5 minutos então durante esses 5 minutos minutos vai ser o tempo para poder fazer o processo de negócio aqui. Qualquer um que bater já vai ser descartado.

**[11:36]** Mas depois essa informação é removida para outras chegarem. Para eu não fludar o meu Redis. Ele ficar cheio, isso acontece demais, de não delimitarmos, entendermos que ele vai ter uma limitação, ele chega ao limite ali que depois não está funcionando mais. Mas veja, uma vez feito esse lock com o time to leaving, às vezes pode acontecer do meu consumidor ser encerrado abruptamente, aí eu não fiz aqui nenhuma regra de negócio, não aconteceu nada, mas eu não consegui fazer um lock nem aqui na... Aconteceu uma exceção, eu consegui fazer. Então, outros consumidores que vão receber a mensagem do ReptMQ ali vão bater ou aqui, para poder consultar a informação, ou aqui, até poder consultar a informação. Ou aqui.

**[12:26]** Até que essa informação perca o tempo de vida dela e aí sim abra a possibilidade novamente. Então não existe o cenário perfeito. Nesse tempo aqui, vai conforme você quiser. Na verdade, ele nem vai conseguir bater aqui no lock a não ser que... No momento ali concorrente não tenha nada e alguém tenha feito primeiro. Mas se o consumidor morreu e ele fez o lock, logo aqui na primeira verificação nós já vamos ter barrados. A ideia é justamente essa. Então, como você quer fazer essa implementação? Você quer gerar apenas com banco de dados ou com Redis?

**[13:14]** Tudo depende de todo o contexto. Então, a gente vê aqui que não é fácil tomar essas decisões. É necessário, de fato, conhecer do negócio quais são as necessidades técnicas e as não técnicas para de fato tomar as melhores decisões. Então na próxima aula nós vamos ver isso aqui implementado na prática.

---

← [Teoria da idempotência](../m10-boas-praticas-e-dicas/f418-m10-a02-teoria-da-idempotencia.md) · [Implementação da idempotência](../m10-boas-praticas-e-dicas/f418-m10-a04-implementacao-da-idempotencia.md) →
