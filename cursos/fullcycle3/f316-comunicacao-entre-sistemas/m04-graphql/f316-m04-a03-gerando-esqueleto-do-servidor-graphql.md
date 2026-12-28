---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 3
titulo: "Gerando esqueleto do servidor GraphQL"
duracao: "10:50"
status: transcrita
conteudo_id: 9883
video_id: "1c93c859-5aaa-4cc0-9357-e5935cf7ae89"
temas: []
---

# Gerando esqueleto do servidor GraphQL

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Introdução ao GraphQL](../m04-graphql/f316-m04-a02-introducao-ao-graphql.md) · [Criando Schema GraphQL](../m04-graphql/f316-m04-a04-criando-schema-graphql.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que eu já dei uma passada geral sobre essa ideia e conforme a gente for passando aqui nos próximos vídeos, eu vou complementando todo esse conteúdo, vamos falar sobre o GraphQL em relação a como a gente pode aplicar isso aqui na linguagem Go. A gente pode fazer isso com qualquer linguagem de programação todas as linguagens elas têm é especificamente bibliotecas para trabalhar com isso nesse caso a gente está fazendo com gol ok então é isso é bom a você se ligar então o que o que pessoal? Olha só que interessante. Existe esse projeto aqui chamado GQL GEM, que é o GraphQL GEM.

**[00:50]** Uma coisa importante logo de cara aí para vocês, pessoal. Não é GraphQL, não é GraphQL, é Q, em inglês é Q, GraphQL. Eu não sou o melhor falador de inglês do mundo, uma dica aí porque você de pronúncia legal uma outra coisa também que eu acho que eu acabei não falando essa tecnologia inclusive ela foi criada pelo facebook tá então é bem interessante saber essa parada assim é é bem bacana o que nós vamos fazer aqui só para que você consiga entender. Aqui existe, vamos dizer, um tutorial inicial de como que ele pode preparar um projeto para a gente e depois a gente customiza esse projeto conforme for fazendo sentido aqui.

**[01:39]** Legal? Então, o que acontece, pessoal? Primeira coisa, em relação a um projeto Go, nós vamos criar o nosso módulo. E o nosso módulo aqui, como que eu vou criar? Eu vou criar o seguinte, Go mod, deixa eu aumentar um pouco a fonte aqui, para ficar melhor para você ver. Então, Gomod init, github.com, barra dev full cycle, barra 13 traço, GraphQL. GraphQL. Legal? Então, aqui, esse é o nome do módulo que eu estou criando e está tudo bem. Beleza? Agora, o que acontece, pessoal? Quando nós estamos trabalhando com a linguagem Gol, a gente tem alguma coisa que é bem interessante você entender a o gol ele gera tudo como um binário quando nós vamos dar um gol build né quando ele vai gerar o arquivo executável agora uma coisa interessante em relação a esse executável é o seguinte olha só que legal esse executável ele o seguinte, olha só que legal. Esse executável, ele utiliza todos os arquivos Go que fazem parte ali daquele projeto.

**[02:51]** Mas, eventualmente, você não quer que todos aqueles arquivos façam parte do build. Por que eu estou dizendo isso? Porque simplesmente eu quero utilizar um arquivo como uma dependência do Go para eu rodar uma aplicação que foi feita em Go. Como assim, Wesley? Eu vou mostrar aqui para vocês, inclusive eles têm um exemplo aqui bem interessante para você. Olha só que interessante. Ele vai pedir aqui para a gente criar um arquivo chamado gol tools tá a o gol todos não todos ponto gol até ele está colocando você pode rodar esse comando aqui que ele já gera automaticamente até vou colocar mas no final do dia olha só o que vai acontecer na você pode fazer isso manualmente não tem nenhum problema ele vai gerar isso aqui ó package tools tá esse tools aqui esse pacote não obrigatoriamente tem que se chamar tools normalmente a gente faz isso por convenção legal a esse comentário aqui ele está falando que eu posso né quando vou rodar o build e dá um build de tudo posso utilizar esse cara, mas o mais importante aqui você entender é o seguinte, eu tenho um underline aqui nos pacotes que eu estou importando.

**[04:12]** Então o que isso significa? Que eu não necessariamente vou precisar desse nosso amigo aqui, desses camaradas na hora de dar o build final da nossa aplicação. A gente só vai usar esse nosso build porque a gente vai executar um comando que vai gerar uma estrutura de pastas pronta para a gente. Isso aí é uma das coisas mais importantes aqui. Então, se você perceber, o Go não vai ficar bravo comigo caso eu não use esses pacotes no meu programa. E por que ele não vai ficar bravo comigo caso eu não use esses pacotes no meu programa. Ok? E por que ele não vai ficar bravo? Porque isso aqui está simplesmente ignorando o caso eu não use. Legal? Então, olha só o que eu vou fazer. Eu vou dar um Go, Mod, Tide, para ele baixar todas as minhas dependências.

**[04:57]** E agora, se você percebeu, o meu Visual Studio Code já deixou desses caras ficarem verde vermelhinhos e se eu olhar aqui ó ele já trouxe as dependências desse pacote agora o Wesley mas por que você está fazendo isso você vai entender o que eu estou querendo dizer essa nossa biblioteca aqui ela nos ajuda a criar uma estrutura pronta de um projeto GraphQL. E isso que é muito interessante para a gente. Como que funciona? A gente vai rodar esse comando aqui, go run. Quando a gente dá um go run, é para executar alguma coisa. E o que a gente vai executar? A gente vai executar esse né essa aplicação aqui ó ele vai baixar do github vai executar esse cara aqui e a gente vai rodar um init agora por que que eu precisei rodar né ter esse tools.go aqui. Porque as dependências desse run que a gente vai colocar já foram baixadas, entendeu?

**[06:10]** Então, quando eu dou um gorun e o nome desse pacote, eu sei que essas dependências já foram baixadas aqui no meu GoMod. O GoMod é onde a gente guarda as nossas dependências, como um package.json. Legal? Então, o que acontece? Esse arquivo só vai me ajudar para eu conseguir baixar as minhas dependências nesse momento. Então, se eu rodar esse comando aqui, o goran, e passar esse cara e dar um init, esse init vai ser o nosso melhor amigo, porque esse comando, GQLGEN, NIT, o que ele faz? Ele cria a nossa estrutura prontinha para a gente. Então vamos fazer isso aqui. Vou rodar e vamos ver o que acontece.

**[07:00]** Gerou. Legal? Então olha só que bacana, pessoal. Com um comando, eu já tenho toda uma estrutura com GraphQL funcionando aqui para mim, legal? Ele está reclamando aqui do meu mod, por quê? Porque provavelmente eu estou usando pacotes, na minha aplicação eu tenho pacotes que eu não baixei, eu vou dar um go mod tide para ver se ele baixa ou ajusta essas dependências, e ele já ficou bonitão aqui para mim. Então, olha só que interessante, a gente criou uma estrutura prontinha para a gente trabalhar com GraphQL.

**[07:47]** Legal? Eu não vou navegar nessas pastas ainda aqui, porque ainda para a gente não faz sentido. Se você perceber aqui, eu tenho aquele meu arquivo tools, que não vai fazer parte nem do meu build, só tenho ele para rodar aquele init que a gente fez, e eu tenho o server.go. Esse server aqui, ele tem aquele nosso amigo, aquele arquivinho, main.go, e esse main, o nosso pacote main, a nossa função main, vai subir o nosso servidor GraphQL. Eu, particularmente, não gosto de deixar o arquivo solto aqui, eu gosto de criar aquela pastinha CMD, mas depois a gente vê isso aqui.

**[08:34]** O que eu vou fazer agora? Eu vou dar um go run server.go e ele vai subir o meu servidor GraphQL aqui. E esse servidor GraphQL, ele tem um playground. Legal? Deixa eu até tirar isso aqui daqui por enquanto. Ele pega no cookie para conseguir te ajudar e tudo mais. E aqui, se você olhar, ele mostra para você uma documentação. Ele mostra as consultas que você pode realizar ele tem uma consulta de um tudo list se você quiser perceber tá vendo ele mostra todas as quais que eu consigo colocar então eu posso colocar uma query aí nessa query aqui que eu quiser chamar eu posso colocar o meu o meu tudo e no meu tudo eu posso colocar o posso colocar o é o título do querem aqui pra mim e no meu tudo eu vou passar as informações que eu preciso aqui pra mim mas eu não quero ficar perdendo tempo aqui no tudo isso porque nós vamos criar a nossa aplicação com o banco de dados e tudo bonitinho utilizando gol aqui mas com o grefg uel trabalhando se você olhar aqui ó ele traz aqui né a o link pra pro git desse nosso pacote legal e aí a gente consegue é somente para você ter como referência legal aqui você pode adicionar novas abas para você conseguir

**[10:15]** trabalhar legal e é isso aí pessoal então agora nós já temos nós já temos aqui uma forma de começar a trabalhar com GraphQL. Perceba, a gente rodou um comando, nós temos o Playground aqui funcionando, depois eu vou até montar a fonte aí para vocês. Tem o Playground aqui funcionando e basicamente eu não fiz absolutamente nada ainda. Obviamente que a partir de agora a gente vai começar as nossas implementações. Beleza? Então, vamos nessa.

---

← [Introdução ao GraphQL](../m04-graphql/f316-m04-a02-introducao-ao-graphql.md) · [Criando Schema GraphQL](../m04-graphql/f316-m04-a04-criando-schema-graphql.md) →
