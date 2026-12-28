---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Testcontainers Module"
aula: 5
titulo: "Modules com Wiremock"
duracao: "08:34"
status: transcrita
conteudo_id: 16979
video_id: "139a411c-af40-4d0f-a9c2-2c127d989a11"
temas: []
---

# Modules com Wiremock

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Testcontainers Module](f412-m04-testcontainers-module.md)

← [Modules com Playwright](../m04-testcontainers-module/f412-m04-a04-modules-com-playwright.md) · [Security and resources](../m05-gerenciamento-avancado-de-containers/f412-m05-a01-security-and-resources.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos ver outro exemplo com o Test Containers Module, utilizando o iMock, uma ferramenta famosa para fazer mocks de APIs. Nós estamos falando muito durante o curso sobre testes de integração. que nós queremos integrar de fato e ver funcionando com o banco de dados, com a ferramenta que a nossa aplicação se comunica. Mas muitas vezes isso pode não ser viável. Você tem integração com o gate de pagamento. Pode não ser viável, mesmo você tendo o ambiente de sandbox desse gateway, ficar batendo nele. Então, temos que fazer esses mocks para garantir comportamento, para não quebrar. Tendo uma API mockada, nós conseguimos simular respostas, fazer cenários de delay e uma série de outras coisas. Então, esse wiremocker é especialista nisso. Ele vai até mais além que muitas bibliotecas que normalmente você teria para a sua stack, provavelmente o seu framework ou a sua stack tem bibliotecas para fazer esses mocks.

**[01:09]** mas ela não vai especializar quanto esse WireMock. Eu vou deixar o site como referência. Inclusive esse projeto aqui já tem bastante tempo que ele está no mercado e também o GitHub. Você pode ver mais dos benefícios, tem a documentação também que é muito bem escrita e a título de curiosidade é uma ferramenta feita com Java. Ela é muito famosa no ecossistema Java e tem só aqui 7 mil stars no GitHub. Dentro do TestContainersMod, nós a temos como uma ferramenta certificada. Então, a equipe que mantém o Arimok certificou as bibliotecas que vão organizar com o TestContainers. Nós temos, por padrão, suporte para Java, Node.js, Go e Python. Para Node.js, temos essa biblioteca aqui.

**[02:04]** Aqui também é um caso interessante de avaliarmos a disponibilidade da biblioteca e ver o quanto ela é viável para o contexto. Essa biblioteca para o Node, por exemplo, ela já tem um tempo que não é mantida. mas ela não estraga a experiência de você iniciar um novo container e passar um mapping, que é uma forma de você simular a API. Ele vai levantar o servidor aqui na porta 8080, obviamente, expondo outra porta para a máquina. Porque uma vez que nós temos a imagem do iremoc, e uma das formas também é usar no volume que nós não vimos ainda, mas você pode criar uma série de JSONs simulando como que tem que ser a API, ele vai subir e já vai incorporar todo esse comportamento. Nós poderíamos também usar generic container. Às vezes você vê que a biblioteca não está te ajudando, como foi o caso lá do PlayWrite, ela não atende às suas necessidades você pode usar o generic container criando uma classe personalizada também para poder fazer a ajuda vou deixar aqui como referência a biblioteca do java desde quando estou gravando aqui essa aula tem três semanas que ela foi mantida. Ela também faz parte do próprio ecossistema do AirMock. A biblioteca do Node é mantida por terceiro. Vamos fazer um teste com essa ferramenta? Eu criei esse outro exemplo, que é o 08-airmock-mod-test.ts Então, aqui nós temos um container que vai subir com o AirMock. Então, ele já está pegando uma imagem por padrão.

**[03:51]** E ele tem a opção de passar já o mapeamento que já vai ser inserido diretamente no container. Então, isso aqui é um método personalizado que já organiza esse mock. Dentro do projeto, eu acrescentei esse wiremock mappings que vai ter um JSON que vai programar a API. Então, eu vou ter um API barra users que vai retornar um 200 com content-type de application JSON. e na resposta vai ter um users com esses usuários aqui de Alice e Bob. Pronto, então ele está sendo exposto na 8080, que é o que ele roda por padrão. Então nós podemos criar o client HTTP para brincar e bater nessa API e verificar como que ela está respondendo.

**[04:45]** E ela disponibiliza um endpoint barra underscore underscore admin que nós podemos atualizar ou criar novos mocks. Podemos mudar qualquer comportamento da API em tempo de execução se for necessário. Então, nós poderíamos até abstrair essa linha e criar diretamente com esse Admin Client. A título de curiosidade, essas chamadas HTTP são feitas com esse Axios. Então, do que precisa ser instalado? A lib do Node, que é esse arroba wiremock barro wiremock test.js node, e o Axios, são as únicas duas bibliotecas que precisam ser instaladas. Então aqui nós temos um before all, ele vai subir um container só e depois vai parar, que nós possamos fazer esse teste simples. Então eu posso fazer uma chamada usando o client HTTP para barra API e barra users. Então vou oferir o status code, o ar, enfim... Aí aqui tem um exemplo de fazendo uma nova inclusão no...

**[05:52]** mapa da API, então agora eu tenho o endereço REST passando o ID de um usuário, ele vai retornar os dados da Alice, então vou acabar ferindo Isso também. Posso falar que se eu passar um barra 999, vai retornar um 404. E aqui nós temos... Poderíamos já ter toda essa programação ali e já validar como a nossa aplicação está se comportando quando acontecem erros ou quando temos algum retorno inesperado. Conseguimos até fazer simulação de latência. Com essa linha, podemos colocar a latência de um segundo nessa API e fazer validações de retries, como que... O nosso client HTTP está se comportando se ficar lento ou algo assim. Isso aqui é muito legal. Enfim, tem outros testes aqui também que vocês podem dar uma olhada. Vamos só validar todo esse comportamento. Eu já tinha rodado antes.

**[06:51]** Os testes vão rodar muito rapidamente porque a imagem do AirMock não é grande e tudo é muito simples. Então o máximo que ele vai demorar aqui é um segundo justamente pelo teste de latência. Então nesse caso imagine Eu tenho uma ferramenta Java que pode ser executada juntamente com o meu Node.js Posso subir ela como eu quiser, programo o meu servidor, posso ter vários mocks para as várias APIs que a minha aplicação se comunica e fazer testes muito mais próximos do real, que é o que nós de fato não queremos bater na API pra valer, mas nós temos que ter algo que não seja apenas um mock local. Muitas vezes fazer os mocks com o seu próprio test framework não vai ser suficiente. E esses mocks são interessantes porque à medida que você vai melhorando os seus testes, você também vai melhorando esses mocks, eles vão crescendo incorporando o comportamento mais próximo do real da API que você está testando de fato. Mas aqui, volto mais uma vez àquela questão do generic container. Ah, não quero trabalhar com a lib, não temos um grande benefício em cima disso. Então, você usa um generic container, passando aqui o airmoc, o airmoc mais uma versão da imagem. Seria muito bom colocar latest.

**[08:20]** e aí você faz a configuração do volume que é um conceito que nós não vimos ainda mas já iria suprir ou você não faz isso também e usa o barra admin para poder fazer os seus mods em tempo de execução enfim

---

← [Modules com Playwright](../m04-testcontainers-module/f412-m04-a04-modules-com-playwright.md) · [Security and resources](../m05-gerenciamento-avancado-de-containers/f412-m05-a01-security-and-resources.md) →
