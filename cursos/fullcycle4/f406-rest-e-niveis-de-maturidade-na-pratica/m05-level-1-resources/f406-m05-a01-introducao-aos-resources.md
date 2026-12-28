---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 1 - Resources"
aula: 1
titulo: "Introdução aos resources"
duracao: "07:05"
status: transcrita
conteudo_id: 14790
video_id: "f006f2b9-5a71-4b6b-83ae-63994c29eccd"
temas: []
---

# Introdução aos resources

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 1 - Resources](f406-m05-level-1-resources.md)

← [Level 3 - Hypermedia Controls](../m04-niveis-de-maturidade-de-richardson/f406-m04-a05-level-3-hypermedia-controls.md) · [Redesenhando os resources no api.http](../m05-level-1-resources/f406-m05-a02-redesenhando-os-resources-no-api-http.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuamos a saga aqui no nosso curso de REST. Agora vamos para o nível 1 dos níveis de maturidade do REST, o nível de resources ali do Maturity Model do Richardson. A gente entende resources de uma forma bem tranquila, porque é só criar, entre aspas, um endereço e está pronto. Mas não é somente isso, o conceito é bem mais denso. Vamos conversar sobre isso. Quando eu estou falando de um resource, eu estou querendo representar um conceito, né, resource não é algo físico, estou querendo representar um conceito na minha API, de forma abstrata. Então, eu posso querer representar qualquer coisa.

**[00:47]** Clientes, produtos, pedidos, usuários. Posso querer representar arquivo, imagem. O resource não é somente algo que eu coloco aqui, barra clientes e pronto, não. Eu posso representar um produtos.pdf.xml. Estou querendo aqui ter uma representação em formatos diferentes, não somente o JSON, isso é possível, apesar que eu posso usar o ASEPT e colocar aqui XML ou PDF e manter o meu recurso mais uniforme, que a minha URL acaba se não mudando.

**[01:35]** Nós podemos trabalhar exatamente dessa forma aqui. Então, o resource é esse conceito que eu quero representar. E ele é um conceito atemporal. Isso significa que independente do que está se fazendo nesse recurso, se criando novos aqui, novos produtos, fazendo qualquer transformação, o meu recurso não muda. O acesso a ele continua da forma que é. não muda, o acesso a ele continua da forma que é. E identificar o recurso não é muito difícil, né?

**[02:26]** Porque muitas vezes ele bate ali com uma entidade, com a sua tabela do banco de dados, então você acaba colocando um nome no plural. Esse nome no plural foi criado a partir da experiência da comunidade de tecnologia com esses resources, mas isso não é algo obrigatório. Você vai encontrar APIs que não utilizam algo no plural. Mas a ideia aqui do plural é assim, a gente está ali no universo da nossa API, eu tenho uma coleção de recursos de produtos. Então, esse barra produtos representa uma coleção dos produtos. Aí, quando eu tenho um barra 1 aqui, eu posso representar ele também com um PDF, posso representar como um XML, ele também com o PDF, posso representar como XML, posso usar o ASEPT, que é uma linguagem mais sofisticada.

**[03:35]** Enfim, eu estou pegando o meu universo, a minha coleção de produtos e acessando o recurso número 1. Então, estou pegando a minha coleção e lidando somente com ela. Eu posso fazer coisas aqui com ele, né? Posso pegá-lo, posso atualizá-lo, excluir, ou poderia fazer outras operações também, tá? Às vezes eu estou em um pedido, tá? A gente vai falar sobre isso também, mas eu posso cancelar o pedido. Eu vou colocar, se você está cancelando o pedido dessa forma aqui, ou fazendo um update, você está com a mentalidade do CRUD quebrando o design da sua API. Esse aqui seria o recurso correto. Você tem que representar muito bem o que você quer fazer. Então, daqui do caso de pedidos, eu quero fazer o cancelamento.

**[04:31]** Seria algo mais sofisticado e isso aqui se chama de resource alinhado. Mas o recurso, ele não é representado somente por essa URI. Eu posso ter várias maneiras de acessar essa representação de produtos. Às vezes porque eu quero ter, faz sentido ter outros meios, outros clientes que estão usando a minha API. Posso ter ali um XPTO barra products. Como eu posso ter o admin? a gente tem no nosso caso temos o admin que é um recurso que representa os produtos mas de uma forma mais sofisticada, porque aqui no administrativo eu posso fazer mais coisas mas claro que usuários que não estão autorizados não vão conseguir acessar esse recurso então eu posso ter vários caminhos, a questão é que uma vez que você acessar esse recurso. Então, eu posso ter vários caminhos.

**[05:25]** A questão é que uma vez que você estabeleceu ali, aquele recurso só se refere a produto e não faz outras coisas a não ser lidar com esses produtos. Na nossa API, nós vamos usar essa representação do plural, que eu acho interessante, esse conceito, por exemplo, eu quero expor o universo de produtos, os recursos, a coleção através de products. Se eu quero pegar um só, então é products barra um. Então, da coleção de products, eu pego apenas um produto e vou retornar. Então, nós vamos fazer a nossa refatoração ali. Mas lembre-se, é um conceito que pode representar qualquer coisa que você quiser na sua API. Muitas vezes, vai acabar sendo o substantivo ou algo das suas entidades, etc. Mas muitas vezes ele pode representar um conjunto das suas entidades lá.

**[06:14]** Então encontre um nome que seja bem enfático, transparente, porque as pessoas têm que bater o olho e entender o que que ele é e tem que ser algo que a gente consegue representar através das nossas hyper mídias né então a produtos.pdf né o.xml poderia usar o accept lá mas tem que ser algo que a gente consiga fazer uma referência a ele no nosso universo da API. Lembre-se lá dos hipertextos, né? A gente vai acabar depois tendo esses links aí, então tem que ser algo muito transparente que eu possa representar com vários tipos de mídias diferentes. Show de bola, pessoal.

**[06:59]** Então, na próxima aula, vamos refatorar a nossa API. A gente vai meter a mão na massa. É isso aí. E até a próxima.

---

← [Level 3 - Hypermedia Controls](../m04-niveis-de-maturidade-de-richardson/f406-m04-a05-level-3-hypermedia-controls.md) · [Redesenhando os resources no api.http](../m05-level-1-resources/f406-m05-a02-redesenhando-os-resources-no-api-http.md) →
