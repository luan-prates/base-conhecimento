---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 24
titulo: "Configurando o banco de dados MySQL containarizado"
duracao: "09:28"
status: transcrita
conteudo_id: 8088
video_id: "d86a3121-da3c-435e-80f8-7a9df38d0a7e"
temas: []
---

# Configurando o banco de dados MySQL containarizado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Finalizando testes do endpoint de listagem de categorias](../m06-api-interface-adapters/f336-m06-a23-finalizando-testes-do-endpoint-de-listagem-de.md) · [Configurando testes para usarem banco](../m06-api-interface-adapters/f336-m06-a25-configurando-testes-para-usarem-banco.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Nessa aula aqui a gente vai dar para o segmento, com a nossa camada de API, na verdade até um pouco além da camada de API. API a gente fechou ali, os testes que estão rodando aqui, todos bonitinhos. Agora a gente vai criar ali um pouco do nosso ambiente, né? A gente por enquanto está usando um banco de memória, a gente vai ter que passar para utilizar um banco containerizado. Então é o que a gente vai estar fazendo nessa aula, pelo menos vai estar destartando ali a base do nosso ambiente, para qualquer dev que clonar o projeto, consegue subir ali facilmente um banco de dados, vai usar um banco de dados mais simples, já bem semelhante ao que a gente vai usar em produção. Claro, em produção não vai ser containerizado, vai ser um serviço ali que a gente vai estar utilizando. Mas para a gente trabalhar, o banco containerizado resolve muito a vida.

**[00:45]** É bem melhor trabalhar nele do que em um banco de memória, porque vai ser bem mais próximo do ambiente de produção, de fato do ambiente real. Então vamos lá, aqui a gente tem o service, tem o testes, aí você vê o que fica melhor para você. Eu normalmente, eu crio aqui também uma outra pastinha chamada environment, ou só env, que é onde eu coloco as coisas referentes ao meu ambiente. Tem algumas pessoas que deixam na raiz, tem algumas pessoas que, enfim, criam talvez aqui junto com o API, enfim, aí fica como você achar melhor. Eu gosto de colocar no env aqui para ficar separadinho. Aqui a gente não tem o YAML para criar um arquivo YAML, então a gente usa o texto mesmo por enquanto. E aqui eu vou chamar ele docker file, docker-compose, que vai ser um docker-compose que a gente vai criar, e YAML, ok?

**[01:43]** Então, bom, aqui temos aí o nosso arquivo, e vamos lá. Vamos começar pela versão, aqui eu coloco assim 3.4, beleza. Services, né, vamos colocar os nossos serviços aí. O primeiro serviço que a gente vai ter, bom, não vou usar o tab, vou usar os dois espaços aqui, que é a maneira como o YAML faz, então melhor. O primeiro serviço vai ser o meu FC, o Cycle, com o Netflix, que é o nome do nosso produto ou serviço. Catalogy, que é o nome do nosso microserviço, né, DB, Database, que é o nome do nosso carinha aqui, ok? Então vou colocar os dois pontos aqui, um, dois. Então vamos lá, a primeira propriedade desse cara vai ser o containerName.

**[02:34]** ContainerName, né, como que vai se chamar o nosso container? Bom, vou chamar ele de CatalogyDB, CatalogyDB, né. Depois, a gente tem também o HostName. HostName, como vai ser, CatalogyDB também, CatalogyDB, ok. Bom, até aí tudo bem, a gente também vai ter a imagem, né, de onde que ele vai vir, Image, né. Vai ser a imagem do MySQL mesmo, pode deixar sem a tag, porque ele precisa de a última, ok. Bom, é isso, é o containerName, CatalogyName e uma imagem do MySQL, né. A gente vai colocar aqui as portas que a gente vai expor, deixa eu só. Um, dois, ok. Aqui a gente coloca a 3.000, a porta do MySQL é 3.000, na verdade, 3306.

**[03:28]** E aí a gente vai expor na 3306 mesmo, ok então. Bom, expus a porta, tá tudo certinho, vai ter o environment também, né, environment. E no environment eu, um, dois, ok, environment eu vou ter o MySQLUserPassword, MySQLRootPassword. Esse cara vai ser, eu posso colocar aqui uma senha que eu quero, né. MySQLRootPassword vai ser codeflips.arroba.

**[04:13]** Esse aqui é a nossa senha. Ok, então até aqui tudo bem, é isso aqui que a gente precisa, é isso aqui que a gente fez, né. Eu vou puxar aqui o Docker, né, vamos lá. Vou acessar, deixa eu só. Ah, na verdade na minha máquina aqui é o OneDrive. Aí do OneDrive agora você sabe o trabalho. Vamos lá para o codeflips, né, FC, ok. Bom, vai estar aqui na raiz, nosso Docker Compose, né. Aqui eu vou dar um docker ps, docker ps. Não tenho nada, ah, na verdade eu tenho um catálogo API rodando aqui, né, que provavelmente foi há 4 minutos. Provavelmente foi quando eu rodei usando o Docker aqui. O nosso catálogo API, né, que está usando o Docker, está rodando aqui.

**[05:01]** Mas vamos derrubar isso, cara. Docker m-f. Ok, agora vou dar um docker ps aqui. Ok, não tem nada rodando, está tudo belezinha, né. Vamos ver se deu certinho o nosso Docker, Docker Compose. Vamos tentar subir o nosso banco. Ok, FC codeflips catálogo database, né, não encontrou mais ciclo aí, está baixando. Bom, beleza.

**[05:49]** Aparentemente, né, ele está iniciando aqui. Vamos ver só o Docker Compose up, né, sem o "-d", para ele desatachar o processo. Para a gente ver os logs mesmo e ver que está tudo rodando. Bom, aparentemente está tudo ok aqui. Vamos então, vamos só ver se eu estou conseguindo conectar esse cara, né. Eu expus aqui a porta 5306, né, e a nossa senha é essa aqui. Vamos lá então. Bom, aconselho você a utilizar o Workbench também. Eu acho ele bem legal para trabalhar com mais ciclo. Bom, vou vir aqui o file. Opa, cadê a conexão? Criar uma nova conexão aqui. Eu vou chamar esse carinha, né, codeflips catálogo database.

**[06:39]** Beleza. Local. Ok, standard mesmo. Aqui é o local mesmo. 3306, continua. Boot. Vou colocar aquele password ali que a gente pegou. E depois o esquema eu não coloco, né. Vamos ver se conecta. Ah, belezinha, conectou. Estamos conectando aí no nosso banco. Ok, ainda não tem nada. Mas estamos conectando, né. Está rodando aí. Nosso Docker está rodando aí, fazendo o dever dele certinho. Ok. Bom, eu vou dar um Ctrl C só para parar aqui. Se eu der um docker ps aqui. Opa, docker ps não, né. Docker ps. Ele derrubou, né. Vou dar um docker compose up. Para ele subir para o background.

**[07:27]** Container catálogo status. Aí agora se eu der um docker ps. Está aí rodando o nosso MySQL. Rodando aí a nossa porta 3306. A porta de full do MySQL. E belezinha, está rodando aí 100%. Bom, nessa aula aqui foi mais a gente criar o projeto. E bom, sempre que a gente for trabalhar aqui no projeto. A gente pode vir por aqui mesmo para subir esse cara, né. Ou também aqui no próprio Visual Studio. A gente vem aqui no Views. Other Windows. Tem containers aqui. Containers, né. E aqui a gente tem o catálogo DB. Que é o nosso banco de dados aí do catálogo. Que está rodando aqui. A gente consegue ver, trabalhar, startar e pausar ele aqui. Nossa API está aqui também.

**[08:13]** Portaflix catálogo API. Que é o que eu dei o stop ali agora há pouco. Está parado realmente. Então enfim, dá para a gente administrar por aqui. Dá para a gente vir por linha de comando. E aí sempre que a gente for começar a trabalhar. A gente tem que vir aqui e ligar o banco de MySQL, né. Ligar aí o banco que a gente está trabalhando. Mas por enquanto a gente só mesmo criou aí. O banco subiu o container. Nas próximas aulas a gente vai de fato configurar o nosso projeto. Para bater nesse carinha aqui. Beleza? Na última aula foi mais a criação do banco containerizado. Para a gente estar trabalhando. E é muito bom. Eu gosto bastante. Eu prefiro usar sempre banco em container. Até, mas o Visual Studio traz um banco embedado ali. Um SQL Server Express. Mas eu prefiro usar em container. Que fica mais prático. Fica mais fácil de eu rodar.

**[08:58]** Fica mais fácil de eu subir o banco ali em qualquer lugar. Então eu gosto bastante de utilizar containers. Para estar transportando o meu ambiente para onde eu precisar. Porque aqui, bom. Outra pessoa em outro lugar que colar teu projeto. Vai conseguir subir aqui a dependência. Que é um banco de dados. Enfim, bem fácil. Beleza? Bom, espero que você tenha gostado. Na próxima aula a gente vai configurar o projeto. Para estar conectando nesse banco. E vai ser bem massa. Beleza? Obrigado por estar comigo em mais uma aula. E valeu mesmo. Até a próxima aula. Abraço.

---

← [Finalizando testes do endpoint de listagem de categorias](../m06-api-interface-adapters/f336-m06-a23-finalizando-testes-do-endpoint-de-listagem-de.md) · [Configurando testes para usarem banco](../m06-api-interface-adapters/f336-m06-a25-configurando-testes-para-usarem-banco.md) →
