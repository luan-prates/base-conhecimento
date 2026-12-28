---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Testcontainers"
aula: 4
titulo: "Debug com testcontainers"
duracao: "07:42"
status: transcrita
conteudo_id: 13789
video_id: "77f4c07f-e947-4299-a3fc-9bca340c7ebc"
temas: []
---

# Debug com testcontainers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Testcontainers](f345-m05-testcontainers.md)

← [Ryuk container](../m05-testcontainers/f345-m05-a03-ryuk-container.md) · [Criando helper para rodar o Elasticsearch com testcontainers](../m05-testcontainers/f345-m05-a05-criando-helper-para-rodar-o-elasticsearch-com.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos a nossa API do catálogo. Agora vamos falar sobre debug dos test containers, porque isso nos ajuda demais a entender o que está acontecendo, porque muitas vezes o container pode subir de uma forma inesperada, o test container pode não dar certo. Então a gente tem uma forma também de ver o que está acontecendo, que é idêntica ao que nós usamos ali com a Elasticsearch, que é usando aquela variável de debug, que acaba utilizando aquela lib debug, que é muito utilizada no Node.js. Então, bora aqui para a nossa prática. Aqui na documentação do teste containers, por causa do Node, isso é para o Node, nós temos os valores da variável debug, que podem ser habilitados para que a gente possa ver os logs de execução do teste container.

**[00:50]** Isso aqui vai ser bem legal. Então, vamos fazer aqui a execução dos testes, colocar debug igual a teste container, tudo no minúsculo, igual a testContainers, tudo no minúsculo. E aí, na documentação, testContainers vai habilitar todos os logs. Na verdade, se eu colocar com um asterisco, ele vai vir muita coisa. Olha só. Vamos dar uma olhada desde aqui de cima então ele está checando aqui a estratégia de host essa estratégia de host é a forma que você vai integrar o teste container com o dock, a gente vai trabalhar com isso aqui ainda a gente está usando aqui o método padrão, que ele é usando o executável aqui, o client do Docker, para poder fazer essa execução.

**[01:51]** Mas tem também a forma que você integra com o Docker Compose, via arquivo SOC, enfim, tem outras formas também. Está vendo aqui que ele acabou, vendo aqui que a estratégia não foi aplicada, ele está utilizando aqui o Unix Socket, que vai usar o Docker Client, que é o que está rodando na máquina. Aí depois ele vai verificar algumas informações, está vendo aqui que ele pegou as informações do Docker, aí ele vai começar a rodar aqui o Ryuk. Aquela história, ele rodou um Docker Run, como a imagem já existe na máquina, ele só vai criar o container. O Ryuk é um container muito pequeno, bem rápido.

**[02:39]** Aí ele começa a fazer algumas outras verificações, vamos adiantando aqui, ele vai criar a imagem do Elasticsearch na versão que foi colocada inclusive ele acrescenta algumas coisas ali no container, por exemplo nós temos um label, isso aqui é muito legal e depois se eu quiser fazer uma estratégia para poder parar os meus containers, ou para poder mostrar alguns logs, algumas coisas assim, o label aqui que é uma informação que eu posso colocar nos containers. O Doc acrescenta, ele fala assim, esse container aqui vai ter esse org.tashcontainer, sessionid e tal. Aí ele acabou de criar o container e a gente tem que lembrar de uma coisa.

**[03:23]** ele acabou de criar o container, a gente tem que lembrar de uma coisa. Criar o container é diferente dele estar preparado para a gente poder começar a utilizar, principalmente o Elasticsearch que demora um pouquinho. Ele criou o container, vai demorar até que esse container esteja disponível. Então, dentro aqui desse Elasticsearch container, nós temos uma estratégia de verificar se ele já está disponível para poder ser utilizado. Então, no momento que eu tenho aqui o container started, na verdade, ele não foi só iniciado nesse caso. Ele já está preparado para a gente poder utilizar. Porque é uma dor que a gente sempre tem com container. Eu iniciei ele ali, como que eu verifico, como que eu garanto que ele está devidamente preparado para ser utilizado.

**[04:13]** Aí ele faz ali o bind da porta, a porta que ele está usando dessa vez aqui é essa 32783. Tem as categorizações dos debugs, agora ele começa a fazer o debug exatamente do container. Se eu utilizar somente debug test container sem o asterisco, só vai começar a mostrar daqui para baixo, porque muitas vezes a gente não precisa ver essas informações aqui, elas só servem mesmo para você poder ver se o test container está rodando com algum erro. Você quer só ver os logs do container propriamente dito. Então aqui são os logs do Elasticsearcher. Já mostrando os logs, logs, logs. Descendo aqui. Aí, ó, tá vendo? E que ele falou, tá beleza, né?

**[05:00]** Ele tá verificando que a porta 9200 tá ok. Aí tem mais logs, ele mostrou ali. Aí no final das contas, eu acho que depois ele parou ali o... provavelmente o Ryuky aqui também morrido aqui, mas o Ryuky fica rodando. Se eu rodar, então, muitas vezes roda só dessa forma aqui para ser mais direto, né. Ou melhor, eu vou corrigir a informação que eu falei, porque da forma que eu falei, é o contrário aqui. Se a gente passa dessa forma, ele só vai pegar aquele test containers aqui e habilitar exatamente dessa forma aqui, test containers dois pontos containers, que ele vai pegar somente os logs isso aqui é muito importante, porque muitas vezes a gente está iniciando o container, as coisas não dão certo então não se desespere pode ali ler com os logs, aqui ele só vai mostrar os logs do container, enfim, aí você mantém isso sobre o seu braço, mantém essa página aí nos favoritos, enfim, se você às vezes quiser ver os logs com o compose, logs de build, de pull, de exec,

**[06:46]** porque eu posso também chegar aqui antes de fazer qualquer coisa, depois que o container iniciou, posso chegar e fazer um exec, como se eu estivesse fazendo estou acessando ali o bash, o sh do container, posso executar qualquer coisa lá dentro que eu quiser. Imagina que eu esteja utilizando um banco de dados convencional, eu quero criar o meu SQL, quero criar o meu esquema, você cria a partir do exec, que seria uma das formas. Enfim, então pessoal, essa informação aqui do debug é importante, que vai ajudar vocês na hora que vocês forem brincar aí, e eventualmente a gente vai acabar utilizando, poder ver alguns problemas que acabam acontecendo no meio de aula gravada, né, aula é gravada, mas às vezes alguns erros acontecem, a gente deixa ali, porque é importante pra vocês poderem entender. Então vamos seguir na nossa saga, é isso aí, até a próxima.

---

← [Ryuk container](../m05-testcontainers/f345-m05-a03-ryuk-container.md) · [Criando helper para rodar o Elasticsearch com testcontainers](../m05-testcontainers/f345-m05-a05-criando-helper-para-rodar-o-elasticsearch-com.md) →
