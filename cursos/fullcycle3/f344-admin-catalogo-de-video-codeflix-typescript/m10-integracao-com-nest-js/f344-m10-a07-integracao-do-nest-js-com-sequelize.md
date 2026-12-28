---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 7
titulo: "Integração do Nest.js com Sequelize"
duracao: "09:33"
status: transcrita
conteudo_id: 11618
video_id: "7e5f1050-9baa-47dd-a31c-93d83176c942"
temas: []
---

# Integração do Nest.js com Sequelize

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Criando módulo Nest para Categoria](../m10-integracao-com-nest-js/f344-m10-a06-criando-modulo-nest-para-categoria.md) · [Primeiro teste do controller de Categoria](../m10-integracao-com-nest-js/f344-m10-a08-primeiro-teste-do-controller-de-categoria.md) →

## Transcrição

**[00:00]** Continuamos a nossa saga aqui no nosso CodeFlex, nosso time do catálogo. Agora, vamos fazer a integração do Nest com o SQLite para que a gente possa, de fato, começar a postar ali os serviços dentro do nosso módulo, o CategoriesModule, que é o que a gente criou. Como eu já falei, o NestJS é um framework muito versátil, permite que a gente faça ali integração com vários bancos de dados. Ele não tem URM próprio, foi uma boa decisão de eu não ter tomado de criar um novo URM, porque a gente já tem vários URMs muito bem estabelecidos na comunidade. SQLite, Prisma, TypeURM, por aí vai, enfim. Então, ele se integra com a maioria desses, então, ele usa esses integrados ali com a aplicação Nest e permite que a gente vá usando nos serviços e etc.

**[00:47]** Então, o que a gente tem que fazer é usar o módulo do Nest com SQLite para poder fazer a integração com o nosso modelo. Com o SQLite para poder fazer a integração. Então, bora fazer essa integração aqui. A primeira coisa que a gente vai fazer, inclusive, eu tinha feito aqui uma instalação só para ver se o meu NPM estava funcionando. A gente vai fazer o npm install arroba nestjs barra SQLite. Então, sempre, qualquer coisa que você quiser, tiver o módulo lá do TypeURM, do MicroURM, sempre vai ter uma lib para você poder fazer a instalação. Beleza. Então, aqui, antes do categories módulo, a ordem dos módulos, nesse caso, é importante.

**[01:34]** A gente vai importar o SQLite módulo for root. Nós temos esses três métodos aqui. for root async, para a gente poder criar de forma assíncrona, permitindo usar outros serviços para poder montar a nossa instância. O for root e o for feature, por que o for feature não está aparecendo aqui? Ah, está aqui em cima. O for root e o for feature acabam sendo uma convenção que a comunidade do Nest faz. E, na verdade, essa questão toda modular vem lá do Angular, que serve, às vezes, porque tem um módulo que eu queira colocar, ele tem que ficar no módulo raiz para eu poder criar ali alguma coisa global, fazer alguma configuração global, e o for feature vai entrar nos módulos filhos.

**[02:27]** Nesse caso, a diferença é que vai ser o for root para poder criar a instância do SQLite, e o for feature para que a gente possa habilitar os módulos específicos nos módulos filhos. Então, às vezes, eu tenho aqui, nesse for root, eu tenho dez módulos registrados aqui na minha instância, mas aí eu só vou usar três no meu módulo filho. Então, a gente coloca o for feature ali para aquele módulo, somente esses três carinhas, para eu poder dimensionar melhor. Então, isso aqui é muito comum. Se você não está utilizando nenhum tipo de módulo, a gente poderia colocar um embaixo do outro também, mas sempre são dois registros nesse caso. Vamos tirar aqui o for feature.

**[03:12]** Então, isso aqui vai ser um objeto. A gente pode pegar lá do config, do shared, essas opções aqui. Vai ser exatamente isso. Por enquanto, eu não vou trabalhar com variável de ambiente. Então, aqui em host, a gente vai colocar aquele memory, e o login eu quero como false, por enquanto. Aí nós temos que passar aqui os módulos. Então, o que eu tenho de módulo aqui? Eu tenho o CategoryModule lá do nosso Core. Então, pela primeira vez, aqui nós temos o NestJS utilizando algo do Core. Agora, a gente vai chegar no nosso módulo de categorias.

**[04:01]** Vou passar um import. E aí eu tenho aqui um SQLizingModule. ForFeature. CategoryModule também. Aqui a gente só passa... Só tenho isso e a conexão para poder trabalhar, se quiser trabalhar com múltiplas conexões e etc. Show de bola. Então, feito isso, para ver se está ok, a gente pode fazer aqui um startDev. O startDev já vai nos dar um pano de visualização, um panorama geral ali, porque ele vai mostrar que o SQLizingModule foi iniciado.

**[04:50]** Então, já está ok. Vamos registrar o primeiro serviço, que é justamente o repositório SQLizing. Então, como a gente sempre vai puxar lá do Core, vai ser um registro manual, eu quero prover aqui o CategorySQLizingRepository. E a gente vai ter que passar um módulo para ele, na instância dele. Então, vou fazer uma Factory. E nessa Factory vai ser um nil da própria classe. E aqui a gente passa o CategoryModule, mas cuidado aqui, tá? A gente não vai passar o CategoryModule diretamente aqui. Na verdade, até a instância que a gente vai receber aqui vai ser o CategoryModule, que é aquele mesmo typeof, que a gente está passando a referência da classe.

**[05:43]** Aqui eu passo o CategoryModule. Esqueci do L aqui, provavelmente ele vai jogar para a próxima linha. Aí eu vou passar um inject, que é justamente as dependências que vão ser passadas aqui para a função da Factory. Então, se eu tiver 10 dependências aqui, eu vou ter 10 parâmetros sendo recebidos. Aqui nós vamos passar GetModelToken, CategoryModel. Qual a diferença da gente passar aqui um CategoryModel diretamente? É que esse CategoryModel aqui com GetToken, ele vai acrescentar, a gente até consegue ver aqui, acho que é o código fonte, ExploringView.

**[06:43]** Esse GetModelToken, na verdade, ele vai adicionar aqui o prefixo da conexão, mas o nome do módulo mais repository, não confundir com o repositório de DDB. Os ORMs também utilizam esse conceito. Então, eu teria aqui, se eu não me engano, acho que é DefaultCategoryModel. Ou melhor, só Category, porque teria CategoryModel, que é o que a gente está acrescentando, mais repositório, seria esse nome. Esse nome aqui, que é registrado pelo SQLizingModule, é porque às vezes eu posso ter várias conexões, aí aqui eu posso ter a conexão com dois. Então, passar aquilo ali é muito bom, porque a gente está pegando realmente a referência do módulo que está ligada com a conexão específica.

**[07:38]** Tudo bem que aqui é só a default, mas isso aqui já é uma consolidação, já é uma maneira correta de a gente pegar e depois, se tiver qualquer mudança, não tem que ficar rateando mais, sempre a gente está lidando aqui com essa funçõezinha. Sempre que você vai encontrar essas funçõezinhas para poder pegar alguma coisa, como que está registrado lá dentro do container de serviços do Nest. Então, aqui se eu tivesse uma conexão 2, eu passaria aqui para poder extrair a instância do módulo ligada à conexão, porque está tudo gerenciado ali internamente pelo meu módulo. Beleza. A gente consegue, no momento aqui, só para a gente ver se ele está fazendo a hidratação correta via container de serviços, vamos fazer aqui um private category repo, é do tipo category SQLite Repository.

**[08:36]** Como a gente já registrou com esse nome aqui, com a referência da classe, então, posso passar a referência da classe para poder pegar. Aí eu passo o category repo, porque na hora que ele for iniciar aqui o controller, ele vai injetar a instância aqui e a gente consegue ver esse valor. Só quero ver se ele vai me dar o valor certinho. Vamos dar uma olhada aqui. Olha só. Então, veio certinho, porque ele criou a classe, ele mostrou o nome dela corretamente, o category model é um tipo category model e tem o sortable fields lá, que é a única outra variável que a gente tem. Então, já funcionou aqui o nosso container de serviços. Então, maravilha. Estamos integrados aqui com o SQLite, a gente vai evoluindo essa configuração, nós vamos melhorar bastante essa integração ainda com o NASH, pessoal.

**[09:29]** Então, vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Criando módulo Nest para Categoria](../m10-integracao-com-nest-js/f344-m10-a06-criando-modulo-nest-para-categoria.md) · [Primeiro teste do controller de Categoria](../m10-integracao-com-nest-js/f344-m10-a08-primeiro-teste-do-controller-de-categoria.md) →
