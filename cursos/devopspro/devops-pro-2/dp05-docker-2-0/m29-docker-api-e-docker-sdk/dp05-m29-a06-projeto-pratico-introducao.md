---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker API e Docker SDK"
aula: 6
titulo: "Projeto Prático - Introdução"
duracao: "11:31"
status: transcrita
conteudo_id: 616
video_id: "ca6d5721-268d-420a-b87f-e2d1f55b597c"
temas: []
---

# Projeto Prático - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker API e Docker SDK](dp05-m29-docker-api-e-docker-sdk.md)

← [Docker SDK - Python](../m29-docker-api-e-docker-sdk/dp05-m29-a05-docker-sdk-python.md) · [Introdução](../m30-docker-in-docker/dp05-m30-a01-introducao.md) →

## Conteúdo

```text
    Python Virtual Env:
    https://virtualenv.pypa.io/en/latest/#
    Arquivos do Projeto:
    https://drive.google.com/drive/folders/1vY7Ngc_CQf15i90m4xcihu3yQBxySy41?usp=drive_link
```

## Transcrição

**[00:00]** Bom, eu tenho certeza que você, cara, curtiu essa abordagem de interagir com o Docker utilizando API RESTful ou também utilizando o SDK, o Software Development Kit da sua linguagem. Mas provavelmente você deve estar pensando assim, pô, legal, Fabrício, é um recurso gerado, mas, cara, como é que eu vou utilizar isso, esse lance de programar utilizando o Docker? Quando a gente fala em programar utilizando o Docker, interagindo com o Docker ou outras ferramentas de DevOps, a gente está trabalhando muito mais com um ferramental, trabalhando com desenvolvimento de plataforma, diminuindo a complexidade para a equipe de desenvolvimento.

**[00:45]** Então, para ficar mais claro isso para você, eu trouxe um exemplo de algo que você pode fazer para simplificar a criação de bancos de dados para a sua equipe de desenvolvimento. O que eu vou fazer aqui? Muitas vezes, quando se vai criar um ambiente de desenvolvimento, se vai trabalhar desenvolvendo uma aplicação, você precisa de um banco de dados. E aqui, no caso, eu vou utilizar o MySQL como exemplo. E quando a gente tem um ambiente dinâmico, onde o desenvolvedor vai montar um ambiente remoto para trabalhar desenvolvendo a aplicação, você pode utilizar o RDS, o serviço de banco de dados da AWS, tem serviço também para Azure, enfim, mas esse tipo de serviço, ele não é barato, não é barato você criar um banco de dados na nuvem para desenvolver ali uma aplicação, e quando a gente fala em ambiente de teste ambiente de desenvolvimento normalmente esse ambiente ele não tem uma importância gigante uma relevância você é um ambiente que você vai criar e destruir com muita frequência então que tal ao invés de utilizar o ambiente da AWS do criando o banco de dados como um serviço, nós utilizássemos uma máquina virtual, eu vou colocar aqui, uma máquina virtual, e aí pode ser na nuvem, pode ser local, pode ser da forma que você achar melhor, instalar o Docker nesse ambiente, e dentro desse ambiente, colocarmos aqui os containers com os bancos de dados,

**[02:29]** aqui no caso, MySQL, para os desenvolvedores, as desenvolvedoras, utilizarem isso, simulando aqui um banco de dados como serviço. Cara, seria irado, né? Mas para fazer dessa forma aqui, onde eu simplifique a criação e não simplesmente cria ali um container, deixe a responsabilidade ali pro desenvolvedor, pra desenvolvedor de criar o container, eu posso criar uma ferramenta, aqui no caso vai ser um CRI, né? Escrito em Python, onde esse CRI CRI vai se comunicar com o Docker para fazer a criação desses containers de bancos de dados. Então, ao invés de você criar o container e fazer todo esse processo, você cria uma ferramenta que faça isso para você.

**[03:18]** E foi isso que eu criei aqui para simplificar, para exemplificar esse nosso capítulo aqui de interação com API e SDK do Docker, certo? E o código aí vai estar aqui embaixo, eu não vou programar aqui com você, ele vai estar aí embaixo, mas basicamente o projeto é esse carinha aqui, é um projeto escrito em Python, onde eu tenho algumas operações aqui de criação do banco de dados, listagem do banco de dados e a remoção, né, a exclusão do banco de dados. Basicamente, eu estou criando containers do usuário, nome do banco.

**[04:05]** E eu crio aqui, basicamente, um container e crio a porta dinamicamente. Eu crio ali, randomicamente, uma porta para criar o acesso com esse banco de dados. Na hora de listar, eu listo os containers que eu criei aqui no meu processo. E aí, como é que eu faço para fazer essa listagem já que eu posso ter mais containers executando ali no ambiente é muito simples eu adiciono aqui ó nos containers que fazem parte dessa aplicação aqui ó a label que são chaves e valores vinculados ao container escrito aqui ó gerador de banco igual a verdadeiro e aí quando eu isto aqui eu só isto esses containers aqui que são os meus bancos de dados e para excluir eu pego o id do container e excluo então dessa forma eu criei aqui uma mini plataforma né para criar bancos de dados de uma forma dinâmica, como se fosse um serviço.

**[05:08]** Deixa eu mostrar aqui para você que eu acho que vai ficar bem mais claro isso. Eu como criei aqui diversas operações, eu quando for executar o meu script aqui em Python, eu tenho que passar a operação. Então, aqui, ó, eu vou executar Python 3 index.py, que é o arquivo, e aí eu coloco aqui, ó, criar, porque eu vou fazer a operação de criação do banco de dados. Como eu não estou passando nada, ele já pega aqui os parâmetros e executa o default. Então, se eu vir aqui agora, ó, e executar, ele vai, ó, criar um banco de dados. E aí, ele vai retornar pra mim todas as informações pra acessar o banco de dados. Deixa ele terminar aqui, ele tá fazendo todo aquele processo, né, de pool do banco e tal. Deixa ele terminar. Deixa, vamos lá, demora um pouquinho aqui, né, tá fazendo aqui o pulo da imagem criando a Laura e retornou e aí ele retorna para mim aqui ó o ID na do meu container que vai ser o ID aqui do meu banco a senha de acesso aqui do root e a porta de acesso então se eu vir aqui no meu ambiente local agora e utilizar um cliente de banco dados, MySQL aqui no caso, eu vou conseguir acessar esse banco de dados.

**[06:33]** Aqui, no caso, eu tenho um local host, eu vou só editar aqui a conexão, certo? Vou editar aqui a conexão com MySQL. No caso, eu vou utilizar a porta 32769, vou colocar aqui, não é a porta padrão, porque eu vou ter diversos bancos de dados rodando nesse ambiente. Vou pegar aqui a senha do root e se eu colocar aqui, testar a conexão, conecta, beleza. Está aqui, eu consigo acessar o banco de dados. Eu posso criar aqui também de uma forma diferente, não só dando a instrução mas também passando os parâmetros como por exemplo aqui eu tenho os parâmetros o banco que eu vou botar aqui ó o banco que eu vou utilizar e aí eu vou botar aqui exemplo vou passar aqui também é o user vou botar aqui fabrício veronês e aí eu coloco a fab, Fabrício Veronese.

**[07:26]** Ou seja, eu criei uma ferramenta para equipe de desenvolvimento onde eles conseguem criar diversos bancos de dados sem saber o que está rolando. Não se sabe se esse cara está rodando em container, se está rodando na AWS, no Azure, não importa. Eu estou criando aqui uma ferramenta para ajudar a equipe a ser independente em relação à criação de banco de dados. Então, isso aqui ajuda muito e é um dos recursos que você pode utilizar aqui interagindo com o Docker diretamente. Se eu colocar aqui, ele já me dá mais detalhes. Eu consigo conectar aqui com esse banco. Deixa eu pegar aqui uma outra conexão.

**[08:13]** Vou colocar aqui. E aí eu posso botar Fabrício Veronese até aqui já. Aqui eu posso botar 1001234. E aí eu tenho dois bancos de dados aqui rodando no meu ambiente. Um está com a configuração padrão, vazia. E o outro aqui, opa, deixa eu ver aqui. Ah, tem que botar aqui o banco, na verdade, é o exemplo. Cadê? Aqui, ó. Está aqui, ó. É exemplo. E aí eu consigo conectá-la. Eu tenho aqui o meu database. Então, isso aqui é um exemplo do que você pode fazer. Se eu vir aqui e agora botar listar, eu vou ter aqui a lista dos dois bancos de dados.

**[09:00]** Eu posso pegar aqui e, por exemplo, também remover. Certo? banco de dados eu posso pegar aqui e por exemplo também ó é remover certo e botar aqui ó o id e ele vai remover esse banco de dados eu está agora eu só tenho um esse aqui não vai conseguir conectar. Né? Opa! Deixa eu vir aqui. Atualizar. Opa! Cadê? Ele desdeletou? Deixa eu dar uma listada aqui. Olha lá. Tá listando, beleza. Cadê? Aqui, ó. Ele já não consegue conectar. A conexão caiu, ó. Certo? E só ficou esse banco de dados.

**[09:47]** E se eu vir aqui. Docker container ls. Eu tenho aqui o banco de dados. Mais que l. Que foi o container que eu criei aqui. Mas se eu vir aqui. Docker container run. E colocar aqui. Menos de nginx, criando aqui um banco, ou melhor, criando aqui um container com nginx e botar lá pra listar o banco de dados ele não vai retornar esse container. Ele vai listar só o banco de dados. Então, esse tipo de ferramenta que você pode fazer aí com essa interação direta com o Docker. É claro, aqui eu fiz uma ferramenta Série I, via linha de comando.

**[10:32]** Mas você poderia criar uma aplicação web, com uma interface, para fazer toda essa criação, gerenciamento. E aí, depende dos requisitos do projeto e da necessidade que você tem. Mas esse é o tipo de coisa que você pode fazer como eu disse o código ele vai estar aí aqui embaixo na plataforma e você pode brincar e fazer algumas alterações pode criar uma versão web pode fazer uma versão na sua linguagem de programação enfim eu quero que você exercite isso criar aplicações interagindo com o doc vai lá manda ver utiliza esse cara como referência pode publicar criar artigo é botar lá no linkedin pra você também criar o seu marketing pessoal vai te ajudar bastante mas eu quero que você exercite essa idéia quando a gente fala em desenvolvimento de plataforma, em engenharia de plataforma, isso aqui é um dos requisitos para você atuar nessa área.

---

← [Docker SDK - Python](../m29-docker-api-e-docker-sdk/dp05-m29-a05-docker-sdk-python.md) · [Introdução](../m30-docker-in-docker/dp05-m30-a01-introducao.md) →
