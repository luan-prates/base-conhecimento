---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 11
titulo: "Extends"
duracao: "10:55"
status: transcrita
conteudo_id: 14695
video_id: "f597d78a-c17f-4f65-bdae-37fa8930ed14"
temas: []
---

# Extends

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Includes](../m04-compose-para-desenvolvimento/f403-m04-a10-includes.md) · [tmpfs](../m04-compose-para-desenvolvimento/f403-m04-a12-tmpfs.md) →

## Transcrição revisada pela plataforma

Continuando essa saga aqui do nosso curso de Docker para desenvolvimento, nós vamos ver agora um outro recurso novo que também ajuda a gente a organizar os nossos Dockerfiles, chamado de **extends**. É um conceito que você já pode colocar na sua cabeça e correlacionar com orientação a objetos, já que, provavelmente, você trabalha com uma linguagem orientada a objetos.

A gente consegue estender Docker Composes e também serviços dentro do próprio arquivo, se eu tiver um único arquivo, por exemplo. Então eu consigo reutilizar trechos e isso, aliado ao include que a gente viu na última aula, dá um outro panorama para organizar os Docker Composes. Antes, isso não existia.

Então, a gente vai ver aqui um cenário que é muito comum com aplicação Node. Normalmente, a gente não expõe o Node diretamente para a internet. Se eu colocar isso em produção, geralmente eu vou ter um servidor na frente, como o Nginx ou qualquer outra coisa. Então eu posso querer simular o ambiente local em que eu tenho duas aplicações Node rodando e, por trás, um Nginx.

Então eu vou fazer o seguinte: esse web aqui vai virar web1, porque eu quero criar uma outra cópia, que eu vou chamar de web2. E aqui eu passo o extends. E aí eu posso falar, o próprio Copilot aqui já me ajudou, eu posso passar o file apontando para outro arquivo docker-compose de referência, mas eu também posso passar apenas o service, apontando aqui para o web1.

Então eu vou fazer um docker-compose up. Inclusive, deixa eu fazer um docker-compose stop aqui, porque eu não sei se eu tenho outras coisas rodando, para ele parar qualquer outra coisa que eu tenha. Aí vem aquela demora do Docker e pronto.

Então vamos fazer aqui um up. Vamos aguardar um pouquinho, que ele já subiu o external API. E aí ele deu um erro aqui, falando que a porta não está disponível. Quando eu faço o extends, ele vai usar quase todas as instruções que estão dentro de um service.

As únicas duas coisas, no momento, as únicas duas limitações, até para deixar esse extends mais flexível, são configurações que eu não vou aprofundar aqui. Eu posso fazer volume_from e depends_on. Principalmente o depends_on seria complicado, porque às vezes essa nova cópia que eu estou estendendo precisa de uma configuração diferente de depends_on, e aí ficaria difícil fazer uma sobrescrita em cima do que já está definido. Então essas duas configurações você tem que definir novamente.

Mas o problema aqui foi a porta. Ele tentou rodar as duas aplicações na porta 3000, então eu não consigo. Agora, se eu tirar a porta, só para a gente poder fazer um teste, a gente vai conseguir rodar as duas aplicações. E, no caso, a aplicação 2 não fica com depends_on, teria que fazer a replicação disso novamente.

Então deixa ele criar aqui. Olha lá, web1 e web2 tiveram a mesma execução. Mas isso aqui não vai fazer muito sentido, porque eu quero deixar cada uma disponível em uma porta diferente, para que a gente possa brincar com elas.

Então, nesse caso aqui, o que seria interessante de fazer? Criar um outro arquivo de Docker Compose. A gente pode colocar, por exemplo, um common, como se fosse uma base, uma classe abstrata, fazendo um paralelo com orientação a objetos, mesmo que aqui não exista exatamente esse conceito de classe abstrata.

Aí eu posso pegar tudo isso aqui, esse carinha todo, e colocar nesse arquivo comum. Esse arquivo de Docker Compose eu posso executar a qualquer momento. Então eu vou deixar a configuração do Node, o contexto, o Dockerfile, volumes e tudo isso já configurado. O depends_on, como não vai ser usado nesse caso, eu nem vou colocar. Acho que eu vou deixar esses comentários todos aqui, não vou tirar.

Então deixa isso tudo aqui sem a porta, porque cada um vai definir a sua própria porta. Aí agora eu chego nesse carinha aqui, ele vai ficar bem menor. Eu coloco **extends**, apontando para o meu arquivo **common**, e eu vou pegar lá o serviço **web**, que é o serviço comum que eu estou definindo.

Beleza, então eu aponto para o arquivo e tenho o meu **depends_on**, e essa parte aqui também sai. Aponto lá para o arquivo, tenho o meu **depends_on**, e essa parte aqui também sai.

Então eu vou copiar essa configuração, porque a porta, se eu não tiver a porta aqui, em **ports**, aqui vai rodar na 3000 do container, e aqui tem que rodar em uma porta diferente. Só a porta da nossa máquina precisa ser diferente. Dentro do container continua sendo 3000. Beleza.

E agora eu posso rodar o meu **docker-compose up**. Levantou o banco de dados, levantou o external API, os dois são dependência do banco. Aí estão os dois levantados.

Então eu consigo entrar no **web1** e fazer **npm start**. Consigo entrar no **web2** e fazer **npm start**. Agora eu consigo acessar uma API na porta 3000 e a outra API na porta 3001. Beleza.

Onde é que entra o Nginx nisso? Eu vou pegar aqui a configuração que eu tenho de Nginx. Aí ficaria assim. Vou tirar esse profile aqui por enquanto. Eu coloquei aqui um **restart always**, eu já tinha falado dele para vocês, porque às vezes pode acontecer de o nosso serviço Node não estar rodando. O Nginx vai depender dos dois, então eu coloco um **always** para ele sempre ficar sendo executado.

Então aqui agora, isso é uma forma que eu uso para organizar. Eu crio uma pasta **docker**, depois uma pastinha **nginx**, e aí eu coloco o **nginx.conf**, que vai ser a configuração que vai balancear as requisições entre os dois.

Então aqui vem o **nginx.conf**. Aqui está a definição do arquivo. Nós definimos esse **myapp**, que vai apontar para os dois serviços na porta 3000. Lembrando que a porta 3001 é na máquina host. Então, quando acessar na porta 80, ele vai fazer o proxy reverso e vai balanceando entre os dois.

Então o Nginx funcionando como balanceador de carga. E aqui está o apontamento do volume, usando essa imagem do Nginx.

A gente poderia colocar que o **restart always** é importante, porque se eu colocasse um **depends_on** nesse caso e fizesse um health check, isso ficaria complicado, já que a gente não está levantando as duas aplicações logo de cara. Elas só vão ser executadas no momento em que eu entrar no container e rodar o **npm start**. Então eu deixo o **restart always** para ele ficar reiniciando até os serviços ficarem disponíveis.

Ele vai falhando e tentando novamente até ficar disponível aqui na porta 4000. Então vamos rodar tudo novamente. Subiu o banco de dados, está aqui o Nginx.

O Nginx falha, porque ele não consegue acessar o **web1**. O **web2** também não está acessível. Aí ele vai ficar fazendo restart até isso acontecer.

Então vamos fazer o seguinte. Vamos entrar no **web1** e fazer **npm start**. Vamos entrar no **web2** e fazer **npm start**. Aí vamos rodar um **docker compose ps** para ver se o Nginx está de pé.

Agora, aparentemente, ele está **up**. A gente pode até olhar os logs dele, os logs do Nginx. Está vendo? Ele reiniciou algumas vezes e agora está **ready**.

Então, se a gente acessar aqui na porta 4000, vou acessar também o teste de DB, aí conectar no DB, e ele vai balanceando ali para os dois, né?

Então, em um cenário de desenvolvimento, eu já poderia replicar esse ambiente de produção. Mas sabe por que eu replicaria isso? Poxa, você pode estar trabalhando com certas funcionalidades da web, o payload e outras coisas, e já testar com o servidor na frente é importante.

Mas veja só, se eu quiser continuar acessando nas portas avulsas, eu consigo. Se eu quiser manter aqui o **web1** como container, para que eu possa fazer os meus acessos diretos, e até testes e outras coisas, eu posso. E está aqui o **web2** rodando, beleza.

Então, vê como a gente juntou tudo aqui para poder satisfazer uma necessidade de desenvolvimento. E qualquer mudança central fica aqui no **common**, e até o **common** pode ser rodado diretamente também, se você quiser.

O único problema aqui do **common** é que ele não está definindo porta. Aí eu teria que fazer essa definição de porta. Em um cenário mais extremo ainda, daria para usar variável de ambiente para porta, mas eu não vou entrar nesse cenário, porque aí já é piração, pessoal.

Mas olha que legal isso. Com o **common** e com o **include**, a gente consegue ter um cenário muito bacana para organizar os nossos Docker Compose. Vai ficando cada vez melhor a execução desses ambientes e a prática do dia a dia.

Então, vamos seguir a nossa saga. É isso aí e até a próxima.

## Transcrição

**[00:00]** E aí, beleza? Continuando essa saga aqui do nosso curso de Docker para desenvolvimento, nós vamos ver agora um outro recurso novo que também ajuda a gente a organizar os nossos Dockerfiles, chamado de Extends. E é um conceito que você já pode ficar na sua cabeça e coorientar o seu objeto com a sua linguagem de programação, provavelmente você trabalha com uma linguagem orientada a objeto. A gente consegue estender Docker Composes e também coisas dentro do nosso arquivo, se eu tiver um arquivo só, por exemplo. Então eu consigo reusar trechos e isso aliado ali com o include que a gente viu na última aula, poxa, dá um outro panorama pra organizar os Docker Composes, né? Antes não tinha isso. Então, a gente vai ver aqui um cenário que é muito comum com a aplicação Node, que normalmente a gente não expõe o Node para a internet, se eu colocar em produção ali, normalmente eu vou colocar um servidor na frente, o Nginx ou qualquer outra coisa. Então eu posso querer simular o ambiente local em que eu tenho duas aplicações Node rodando e por trás tem o Nginx, tá?

**[01:03]** Então eu vou fazer o seguinte, esse web aqui vai virar web 1 porque eu quero criar uma outra cópia, vou chamar web 2. E aqui eu passo extends. E aí eu posso falar, o prop.copilot aqui já me ajudou, eu posso passar o file que é apontando para o qual é o arquivo, outro arquivo docker-compose de referência, mas eu posso passar apenas o service apontando aqui para o web1. Então vou fazer um docker-compose up. Inclusive deixa eu fazer um docker-compose stop aqui que eu não sei se eu tenho outras coisas rodando. para ele parar qualquer outra coisa que eu tenha. E aí a demora do Docker, pronto.

**[01:52]** Então vamos fazer aqui um up. Vamos aguardar um pouquinho aqui que ele já subiu o external API. E aí ele deu aqui um erro, falando que, olha, a porta não está avaliada. Quando eu faço o Extend, ele vai usar quase todas as instruções que estão dentro de um service. As únicas duas coisas, no momento, as únicas duas limitações, para deixar, inclusive, esse Extend mais flexível, é uma configuração que eu não vou falar dela aqui, que eu posso fazer um Volume From e o Depends On principalmente o Depends On seria complicado, porque aí as vezes essa nova cópia que eu estou estendendo, eu quero fazer uma outra configuração de Depends On e aí ficaria difícil fazer uma sobrescrita aqui sobre o que está então essas duas configurações você tem que definir de novo.

**[02:47]** Mas a porta, ele tentou rodar as duas aplicações na porta 3000. Então, eu não consigo. Agora, se eu tirar a porta, só para a gente poder fazer um teste, a gente vai conseguir rodar as duas aplicações. E, no caso, a aplicação 2 não fica com DependsOn, teria que fazer a replicação dele novamente. Então deixa ele criar aqui, olha lá, Web1 e Web2 tiveram a mesma execução. Mas isso aqui não vai fazer muito sentido, porque eu quero deixar elas disponíveis cada um em uma porta, para que a gente possa brincar com elas. Então, nesse caso aqui, o que seria interessante de fazer? Criar um outro arquivo de Docker Compose. A gente pode colocar, por exemplo, um common, como se fosse um base, uma classe abstrata que você está fazendo, porém aqui não existe esse conceito de classe abstrata.

**[03:41]** Aí eu posso pegar aqui, vamos pegar esse carinha todo aqui aí eu coloco o serviço esse arquivo aqui de dockerfile eu posso executar de docker composer eu posso executar a qualquer momento então vou deixar a configuração do node mon contexto dockerfile etc volume também já configuradinho, tudo isso aqui, all depends on, como não vai ser usado, então não vou nem colocar, né? Acho que eu vou deixar esses comentários todos aqui, não vou tirar. Então deixa isso tudo aqui sem a porta, porque cada um vai definir a sua porta. Aí agora eu chego nesse carinha aqui, vai ficar bem menor, eu coloco Extend, apontando para o meu arquivo Common, e eu vou pegar lá do Web, aqui eu vou chamar só de Web, que é o serviço comum que eu estou definindo.

**[04:38]** Beleza, então aponto lá para o arquivo e tenho meu Depend On e essa parte aqui também sai. lá para o arquivo e tem o meu depend on e essa parte aqui também sai. Então eu vou copiar essa na verdade, que a porta, né, se eu não tiver a porta aqui, é, ports, aqui vai rodar na 3000, 3000 do container, e aqui tem que rodar em uma porta diferente. Só a porta da nossa máquina tem que ser diferente, dentro do container, continua sendo 3000. Beleza. E agora eu posso rodar o meu docker-compose-up. Levantou o banco de dados, levantou o standard API, os dois são dependência do banco. Aí estão os dois levantados. Então eu consigo entrar no Web1 e fazer NPM Start.

**[05:51]** Consigo entrar no Web2 e fazer NPM Start. Então agora eu consigo acessar uma API na porta 3000 e a outra API na porta 3001. Beleza. Aonde que vai entrar o Nginx nisso? Eu vou pegar aqui a configuração que eu tenho de Nginx. Aí ficaria aqui, ó. Vou tirar esse profile aqui por enquanto. Eu coloquei aqui um restart hours, eu já tinha falado dele para vocês, porque às vezes pode acontecer do nosso serviço Node, o Nginx vai depender dos dois, às vezes ele pode não estar rodando, então eu vou colocar um hours aqui para ele sempre ficar sendo executado.

**[06:41]** Então aqui agora, isso aqui é uma forma inclusiva que eu uso para poder organizar, eu crio uma pasta docker, aí depois uma pastinha nginx, aí eu vou colocar o nginx conf, que vai ser a configuração que vai balancear as requisições entre os dois. Então, aqui vem o nginx.conf Aí aqui está a definição do arquivo, nós definimos o nginx.conf o nginx.conf aqui está a definição do arquivo, nós definimos aqui esse myapp que vai apontar para os dois na porta 3000 lembrando que está rodando 3001 é na máquina host então quando acessar na porta 80 ele vai fazer o prox reverso ele vai balanceando entre os dois aqui. Então o Indynex funcionando como balanceador de carga e tá aqui o apontamento do volume.

**[07:35]** Usando essa imagem aqui do Indynex. A gente poderia colocar aí que o restart always ali é importante porque se eu colocar um depends on nesse caso aqui, e fazer um health check, porque a gente não está levantando as duas aplicações logo de cara. Elas vão ser executadas no momento que eu entrar lá no container e rodar o npm start. Então eu fico fazendo aqui um restart always para ele ficar restart no momento que estiver disponível, ok. Ele pode ele vai falhando e fica disponível aqui na porta 4000. Então vamos rodar aqui novamente aí subiu o banco de dados, está aqui o Nginx aí o Nginx.

**[08:29]** Aí o Nginx falha, porque ele não consegue acessar o Web1. O Web2 também não está acessível. Aí ele vai ficar fazendo o restart eternamente até isso acontecer. Vamos fazer aqui então o seguinte. Vamos entrar aqui no Web1, fazer NPM Start. Entrar aqui no Web2 fazendo npm start, entrar aqui no web2 fazendo npm start. Aí vamos fazer um docker compose ps para ver se o Nginx está de pé. Agora, aparentemente aqui está up, né? A gente pode até fazer o logs dele, logs em Nginx. Está vendo? Aqui ele reiniciou aqui, agora está ready ali. Então, se a gente acessar aqui na porta 4000, vou acessar também teste DB, aí conectar para DB, e aí ele vai balanceando ali para os dois, né? Então, num cenário de desenvolvimento eu já poderia replicar esse ambiente de produção mas sabe por que eu replicaria isso? Poxa, é...

**[09:36]** você pode estar trabalhando com certas funcionalidades aqui da web, o payload e outras coisas e já testar com o servidor na frente aqui é importante. Mas veja só, se eu quiser continuar acessando nas portas avulsas, eu consigo. Se eu quiser manter aqui o web1 como container, para que eu possa fazer os meus acessos diretos, e até os testes e outras coisas, eu posso. E está aqui o 2 rodando, beleza. Então, vê como que a gente juntou tudo aqui para poder satisfazer uma necessidade de desenvolvimento. E qualquer mudança central fica aqui no common e até o common pode ser rodado diretamente também se você quiser. O único problema aqui do common é que ele não está definindo porta. Aí eu teria que fazer essa definição de porta, e num cenário mais absurdo ainda dá para usar a variável de ambiente em porta, mas eu não vou entrar nesse cenário também, que aí já é piração, pessoal.

**[10:35]** Mas, olha que legal isso, né? Com o common e com o include, a gente consegue ter um cenário muito bacana para poder organizar os nossos Docker Compose. Vai ficando cada vez melhor a execução desses ambientes e a prática do dia a dia. Então, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Includes](../m04-compose-para-desenvolvimento/f403-m04-a10-includes.md) · [tmpfs](../m04-compose-para-desenvolvimento/f403-m04-a12-tmpfs.md) →
