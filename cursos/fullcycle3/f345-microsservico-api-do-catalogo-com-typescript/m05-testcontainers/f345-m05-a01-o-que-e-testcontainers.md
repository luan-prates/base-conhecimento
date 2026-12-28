---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Testcontainers"
aula: 1
titulo: "O que é testcontainers"
duracao: "07:38"
status: transcrita
conteudo_id: 13786
video_id: "0540b9e5-6a2d-40b5-9b5f-62e166ca1e07"
temas: []
---

# O que é testcontainers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Testcontainers](f345-m05-testcontainers.md)

← [Criando operação de atualização e exclusão de categorias](../m04-entidade-e-repositorio-de-categoria/f345-m04-a15-criando-operacao-de-atualizacao-e-exclusao-de.md) · [Primeiro exemplo testcontainers e elasticsearch.](../m05-testcontainers/f345-m05-a02-primeiro-exemplo-testcontainers-e-elasticsearch.md) →

## Transcrição

**[00:00]** Salve, 10, beleza? Continua a nossa saga aqui no nosso API do catálogo. Esse capítulo que vai começar agora vai ser muito legal. Ele vai mudar completamente a sua forma de lidar com os testes de integração. Esses testes que a gente já viu, principalmente no último curso, e a gente está fazendo aqui agora com o Elasticsearch. São esses testes que a gente sempre tem que testar uma integração externa, com banco de dados, qualquer outra ferramenta, e a gente vai tender a configurar essas ferramentas com o Docker, que a gente já tem esse conhecimento aqui no curso. E aí tem que subir Elasticsearch, tem que subir ferramenta de log, tem que subir outro banco de dados, tem que subir N ferramentas. Então, imagine organizar tudo isso para que você possa executar esses testes de uma forma mais eficiente, utilizando o mínimo de recursos. Eu já quero apontar aqui uma coisa que talvez vocês não tenham percebido.

**[00:49]** Se eu preciso de muitas coisas para poder rodar a minha aplicação, preciso de uma ferramenta de cache, banco de dados e outras ferramentas, se a gente estiver em Dev, você vai ter que configurar elas com Docker Compose e deixar elas totalmente configuradas você já parou para pensar o quanto de recursos necessários que estão sendo usados ali na máquina o quanto você vai desenvolvendo que esses containers vão ficar rodando ali a não ser que você rode somente quando você está rodando os testes mas muitas vezes a gente tem um trabalho diverso eu estou testando agora durante muito tempo eu estou desenvolvendo alguma coisa e depois eu vou testar. E alguns testes dependem de umas ferramentas, outros de outras. Mas a gente acaba tendo que ter que rodar tudo de uma vez só.

**[01:37]** Então, essa ferramenta teste containers vai organizar tudo isso para a gente. Vai ser uma outra dinâmica para poder lidar com esses testes de integração. Então, nessa aula eu quero apresentar ela para vocês. Ela é mantida por uma empresa chamada de Atomic Jar, e até legal ter esse banheirinho aqui em cima, porque no momento que eu estou gravando, Atomic Jar foi comprada pela Docker. Então, significa que o Test Containers hoje é uma ferramenta também do ecossistema do Docker. Então, significa que o Test Containers, hoje, é uma ferramenta também do ecossistema do Docker. E a ideia da empresa é que eles tunem ainda mais essa ferramenta que já é fantástica, façam integrações com o Docker Desktop e várias outras coisas. Então, aguardem. Então, é uma ferramenta que a gente tem que ficar de olho, ferramenta que vai crescer e vai dar cada vez mais funcionalidades para a gente poder usá-la em desenvolvimento e em outros ambientes também, porque a gente pode usar esses test containers ali no processo de CI, em outros lugares, uma ferramenta que é multiuso. Mas o que é esse test containers no final das contas?

**[02:42]** Estão imaginando essa ideia que a gente tem essas várias ferramentas que a nossa aplicação depende, que nós temos que rodar ferramentas para poder rodar os testes da nossa aplicação? Então, o teste containers vai disponibilizar uma forma via código que a gente consiga levantar esses containers sob demanda da forma que a gente quiser e quando a gente quiser. É isso. Se a gente fosse fazer uma definição de forma vulgar, você vai pegar o seu JavaScript, o Java, o .NET, vai ter lá uma biblioteca que você controla esses containers a partir do seu próprio código. Mas além disso, a Atomic já disponibiliza uma parte de Cloud. Mas além disso, a Atomic já disponibiliza uma parte de cloud. Ela está aqui para baixo.

**[03:31]** Está aqui em cima. Então, às vezes tem situações que a gente tem a nossa... Eu tenho que rodar vários containers para poder rodar os meus testes. Então, eles disponibilizam uma cloud em que você cria esse ambiente para poder rodar esses containers de uma forma mais otimizada. Então, é focado que você tenha mais performance e um ambiente mais eficiente para poder rodar esses containers. Aqui nós conseguimos ver algumas coisas sobre arquitetura, que não é tão complexo assim, a gente vai aprender durante a aula, mas eu queria mostrar justamente isso aqui. Hoje, as linguagens que são suportadas, que a gente possa usar o Tastic Containers, são essas daqui, Java, Golang, .NET, Node.js, Cloud, Elixir, Haskell, Python, Ruby e Rust.

**[04:21]** Obviamente tem algumas linguagens que não estão aqui. e Rust. Obviamente tem algumas linguagens que não estão aqui. Linguagens que não estão aqui tem suporte de terceiros que acabam permitindo que a gente use alguma coisa de teste de containers, mas oficialmente são essas linguagens. E aí no momento que você escolhe uma linguagem, vamos pegar aqui obviamente o caso do Node, né? A gente está trabalhando o Node nesse capítulo. Então, ele vai abrir uma documentação para a parte do Node, e aqui, em Modules, nós conseguimos ver tudo que o Test Containers vai nos dar já de ferramentas para poder rodar. Então, imagine que você usa o Docker para poder pegar imagens de banco de dados, qualquer coisa, a gente encontra tudo no Docker Hub. Então, o que o Test Containers está fazendo é disponibilizando containers, ferramentas para que a gente possa rodar ali com os nossos testes.

**[05:10]** Então, a gente vai encontrar vários bancos de dados aqui. Inclusive, tem uma parte que ele... Como que ele faz categorização em modules? Então, vou colocar Node.js, então aqui eu consigo ver os containers que ele disponibiliza. Ele disponibiliza um Elasticsearch, a parte cáfrica que a gente vai usar aqui no curso, o MongoDB, SQL Server, MySQL, essas principais ferramentas já têm suporte. Então, quando a gente está usando, quando a gente encontra isso aqui, exemplo caso eu acho que certe o que significa que eu vou ter já uma biblioteca oficial mantida pela tome que já vai disponibilizar com que eu rodo esse elástico certe ali e a código a gente vai justamente fazer esse código aqui faz um livro e faz o estático container vai iniciar mas Mas caso às vezes a sua ferramenta não esteja disponível aqui, vamos supor que a gente está usando, acho que o keycloak, o keycloak eles têm aqui. Keycloak por caso do Node não tem, mas por caso do Java tem, porque keycloak é uma ferramenta em Java também.

**[06:25]** Mas vamos supor que não tem o Keycloak e você consegue usar o fundamento da lib, a parte genérica de rodar containers, você passa qualquer imagem e você consegue fazer a execução dela livre e acódica também. Então, mesmo que não tenha aquele container já previamente pronto, você pode criar o seu tranquilamente. Então, não é muito complicado de entender essa ferramenta, mas a gente vai ver que na prática existem alguns desafios e algumas ciladas para que a gente faça o bom uso dela no nosso projeto. Então, a principal questão aqui dessa aula é fique de olho nessa ferramenta, já comece a usar nos seus projetos se você você começar a usar essa ferramenta aqui, você vai ver que você não vai querer mais rodar testes de integração sem teste de contenhos.

**[07:33]** Então, preparados para a nossa nova jornada? Vamos seguir a nossa saga. É isso aí. E até a próxima.

---

← [Criando operação de atualização e exclusão de categorias](../m04-entidade-e-repositorio-de-categoria/f345-m04-a15-criando-operacao-de-atualizacao-e-exclusao-de.md) · [Primeiro exemplo testcontainers e elasticsearch.](../m05-testcontainers/f345-m05-a02-primeiro-exemplo-testcontainers-e-elasticsearch.md) →
