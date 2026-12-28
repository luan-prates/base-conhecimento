---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 14
titulo: "Preparando suite de testes"
duracao: "05:41"
status: transcrita
conteudo_id: 9800
video_id: "603aa6ae-aa2c-4a55-a30a-ade06a193622"
temas: []
---

# Preparando suite de testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Criando ClientDB](../m08-microsservico-walletcore/f324-m08-a13-criando-clientdb.md) · [Testando ClientDB](../m08-microsservico-walletcore/f324-m08-a15-testando-clientdb.md) →

## Transcrição

**[00:00]** Bom meu povo, agora chegou a hora de a gente criar alguns testes aqui. Então vamos fazer esses testes funcionarem. Eu vou criar aqui um client-db-test.go, vou colocar aqui para a gente começar os nossos testes. Porém, pessoal, para que nós não precisemos ficar repetindo todo o tempo a conexão com um banco de dados, a configuração de tudo, em todos os nossos testes, nós vamos trabalhar com switch de testes, como que essa switch de teste funciona. Basicamente ela vai trabalhar da seguinte forma, vou colocar aqui, type client-db-test-switch.

**[00:50]** E aqui para a gente, eu vou colocar switch.switch, o que é isso aqui? É um pacote do nosso Testify que nos ajuda nesse processo. Fora isso eu vou precisar de um banco de dados, que vai ser o nosso sql.db, e eu vou precisar também o nosso client-db, que vai ser o nosso client-db aqui para a gente. E agora, o que eu vou fazer? Para cada vez, para cada teste que seja executado, eu quero que esse método seja executado junto. Qual é esse método? Vai ser o seguinte, olha só, client-db-test-switch, setup-switch, legal? E agora nesse setup que a gente vai fazer a nossa brincadeira.

**[01:38]** Olha só que interessante. Eu vou fazer assim, db e error, dois pontos iguais, sqlopen do SQLite Tree para o nosso teste ser em memória. Nesse momento, eu não posso ter nenhum erro aqui também, ou eu posso já fazer assim, new, e eu posso passar o error aqui para garantir que a gente não tem nenhum problema. E agora, de cara, o que eu vou fazer? Eu vou falar que esse meu s.db é igual a essa minha conexão aqui, ou eu até poderia colocar s.db é igual a esse cara, mas daí a gente teria outro caso, é melhor fazer dessa forma aqui, s.client-db é igual a db aqui para mim, é isso?

**[02:34]** Não, minto galera, estou viajando, s.db é igual a db, ponto. Agora que eu tenho meu db, o que eu vou fazer? Eu vou querer criar uma tabela de cliente no banco de dados. Então como que eu vou fazer isso? Eu vou fazer o seguinte, eu já tenho até o comando prontinho aqui para mim, eu vou colar aqui para a gente, que é o db.exec, create table, clientes, todos os dados que a gente estava querendo aqui, legal? E agora o que eu vou fazer? Eu vou simplesmente falar que o meu client-db é igual a new client-db, passando a minha conexão com o banco de dados. Então com isso galera, eu não preciso mais ficar executando essa parada o tempo inteiro aqui para a gente.

**[03:23]** Uma outra coisa que para mim é extremamente importante também, é o nosso teardown, o que significa? Depois que ele executou o teste, o que ele vai fazer? Nesse nosso caso, nós vamos querer dar um drop nessa tabela de banco de dados, então eu vou fazer o seguinte, olha só, func tsdb teardown switch e eu vou dar um close, obviamente no meu banco de dados, eu posso até fazer assim, dar um defer aqui, mas o nosso ponto principal é o nosso exec aqui, que eu vou dar um drop table clientes aqui para mim, legal? Então com isso galera, eu estou tranquilo, toda vez que o meu teste rodar, ele vai criar a tabela, quando terminar de rodar os meus testes, ele remove as tabelas e assim vai para cada teste meu aqui, legal?

**[04:15]** Outra coisa importantíssima que eu vou precisar para fazer os meus testes rodarem, eu vou precisar ativar o meu teste switch como um teste normal, como assim Weisling? A primeira linha, segue o fio, func test client db test switch, ok? Ele vai receber, esse cara aqui vai ser como se fosse um teste normal, concorda? Test client db test switch, ele pode parecer um teste totalmente normal aqui, mas ele não é, por quê? Porque esse teste vai ficar incumbido de rodar todos os nossos testes switch, como que eu faço isso?

**[05:01]** Eu coloco switch.run, passo o meu T, e aqui eu passo o nosso new client db test switch, que é esse nosso cara aqui, e agora o que acontece? Quando esse teste rodar, ele vai ativar a possibilidade de todos os testes atrelados a nossa teste switch funcionar. Então era isso que eu precisava fazer para rodar a nossa switch de teste. Nosso próximo vídeo a gente vai testar efetivamente tanto o save quanto o get aqui para a gente. Então vamos nessa.

---

← [Criando ClientDB](../m08-microsservico-walletcore/f324-m08-a13-criando-clientdb.md) · [Testando ClientDB](../m08-microsservico-walletcore/f324-m08-a15-testando-clientdb.md) →
