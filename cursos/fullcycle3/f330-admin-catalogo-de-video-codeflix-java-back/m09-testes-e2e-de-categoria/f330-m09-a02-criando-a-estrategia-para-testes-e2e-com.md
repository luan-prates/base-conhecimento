---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de categoria"
aula: 2
titulo: "Criando a estrategia para testes e2e com testcontainers"
duracao: "10:58"
status: transcrita
conteudo_id: 8590
video_id: "70e2a214-ee49-4d41-ba10-bf4b9f709986"
temas: []
---

# Criando a estrategia para testes e2e com testcontainers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de categoria](f330-m09-testes-e2e-de-categoria.md)

← [Boas-vindas ao módulo](../m09-testes-e2e-de-categoria/f330-m09-a01-boas-vindas-ao-modulo.md) · [Testes e2e da criação de categoria](../m09-testes-e2e-de-categoria/f330-m09-a03-testes-e2e-da-criacao-de-categoria.md) →

## Transcrição

**[00:00]** Olá, seja bem-vindo a mais uma aula. E na aula de hoje a gente vai criar, vou te ensinar a criar a estrutura de como vai ser os testes end-to-end da nossa aplicação. Então, aperte o simples porque tem bastante conteúdo legal aqui nessa estrutura, depois a gente fazer de mais fácil os testes end-to-end. Primeiro de tudo, a gente vai refatorar os testes atuais que estão como apenas testes, o perfil teste do Spring e a gente vai mudar para teste integrado. Então, eu vou renomear esse arquivo Application-Teste para Application-Teste-Integration. Esses caras, eles vão ser os testes integration da aplicação. E aí, todo lugar que tem esse ActiveProfiles com teste vai ser teste integration.

**[00:57]** Eu quero subir com esse profile do teste integration, que é o que estava antes, como teste apenas. Então, vamos cambiar aqui em todos os lugares. Vamos ver se tem algum outro lugar que está apenas teste. Não tem. Beleza. Por que eu fiz isso? Porque o teste end-to-end vai ter um perfil próprio, um perfil específico para o teste end-to-end. Então, como é que ele vai ser? Eu vou criar até aqui, vou copiar esse cara aqui, apesar de a gente não usar. Na verdade, eu vou copiar o do development, que ele vai ser mais parecido com o do development. E eu vou chamar de teste, só que agora traço end-to-end. Então, agora a gente vai ter dois, o teste end-to-end e o teste integration.

**[01:45]** Aqui no end-to-end, a gente vai cancelar isso aqui, não precisa. E a gente vai ter uma parada específica aqui, que é um placeholder chamado mySQL.port. A gente vai ter que setar essa variável de ambiente depois que a gente ler do container ativo do teste container. Então, vamos deixar ele aqui por hora. Legal. Então, o que mais que a gente vai fazer? Agora a gente vai vir no build.gradle e a gente vai adicionar as dependências novas do teste container. Então, quais dependências são essas? Então, vamos lá, vou colar aqui. Deixa eu colar pra explicar pra vocês. Então, a primeira delas é a do teste container em si, que é a principal, os core components do teste container.

**[02:35]** A segunda delas é a do teste container mySQL, pra trazer o container do mySQL que a gente possa instanciar aqui. E a terceira delas é a do JUnit Jupyter, pra fazer com que o JUnit Jupyter orquestre os containers com base em umas anotações. Então, eu vou dar um sync aqui no nosso Gradle. Então, você pode vir aqui também e dar um sync aqui em cima. Beleza, syncado. Então, o que a gente vai fazer agora? Vamos vir aqui no search test java e a gente vai criar uma anotação nova. É claro, end to end test. Beleza, e aí aqui a gente vai fazer algumas configurações.

**[03:21]** Então, vamos no integration e vamos copiar essas primeiras aqui. Na verdade, eu vou copiar quase tudo. E aqui a gente vai colocar a única diferença, a principal diferença é que a gente vai utilizar aqui o end to end, o perfil que a gente acabou de criar. Bacana? Beleza, então o que a gente vai fazer aqui agora? A gente vai simplesmente criar um package novo aqui na raiz, chamado end to end. Está vendo? Tem o application, tem o infrastructure. O end to end poderia ficar dentro de infrastructure? Até poderia, mas ele não é bem focado nisso. Ele é um teste a parte focado em integração.

**[04:09]** Então, vamos deixar ele fora, vamos criar um package novo chamado category. E aí a gente vai criar o category end to end test. Perfeito? E aqui a gente vai anotar com end to end test. A gente vai anotar com arroba test containers. Está super importante essa anotação. E aqui a gente vai inicializar o container do MySQL, que é o container que a gente vai subir para usar como um teste. Então vamos lá, private static final mysqlcontainer, e aí o nome é mysqlcontainer, igual a new mysqlcontainer.

**[04:57]** A gente vai passar a versão aqui sendo a latest, a versão mais recente. Mas eu recomendo que você coloque a versão do MySQL que você de fato está usando em prod. E a gente vai customizar aqui algumas propriedades. Então o password é 123456, o username é o root e o database name é adm-videos. Show de bola. Deixa eu dar um tabzinho aqui. E aí nesse cara a gente precisa anotar ele com arroba container. Para falar para o Jupyter que esse cara é um test container que ele precisa gerenciar. Super importante. Legal, o que mais que a gente precisa fazer aqui?

**[05:44]** A gente precisa declarar, além desse cara, um outro cara, static void, que vai se chamar setDataSearchProperties. Esse cara é super importante para a gente sobrescrever algumas propriedades do Spring dinamicamente com base no que o container expôs. Então a gente vai anotar esse cara com dynamicPropertySearch. A gente vai injetar o dynamicPropertyRegistry. E aí aqui, duas coisas. A gente pode colocar um sout e colocar container is running on port %s.

**[06:31]** E aqui a gente vai pegar essa porta. Então get port, mapped port, 3306. Então qual porta foi mapeada 3606 para alguma porta public exposta pelo container. Então eu quero essa porta. E a gente até pode colocar aqui e mudar esse cara para um printf. E aí depois colocar um //n aqui. E aí agora a gente vai utilizar o registry.add. E lembra aquela placeholder que a gente colocou no end-to-end? Lembra? Vamos lá ver. maisSqlPort, a gente vai setar ele agora.

**[07:19]** maisSqlPort. E aí o registry espera um supplier, então precisa colocar como uma lambda aqui. MappedPort. Pronto. Agora que vocês já viram isso aqui eu vou voltar para a linha de cima, beleza? Só isso. Assim a gente está customizando as properties do Spring em run-time com base no que o container vai gerar. Bacana? Vamos fazer um testezinho padrão aqui? Só para ver se está funcionando. Então eu vou criar um void. Test void testworks. Arroba test. E aí aqui eu vou colocar assertions. Assert true. maisSqlGate.isRunning.

**[08:06]** E aí eu vou executar esse teste. E vamos ver o que vai acontecer. Em tese, é para que o teste, ao começar a executar, ele bata aqui no container, suba o container docker maisSql, depois que terminou de subir o container inteiro, ele vai começar a subir o Spring inteiro. Depois de subir o Spring inteiro, ele vai começar a rodar os testes que são a nossa clássica. Na verdade é um teste que não faz muita coisa. Então vamos dar uma olhada aqui nos logs. Inclusive a gente até deixou um log que o teste passou já. Vamos ver o que aconteceu aqui. Então tem bastante coisa, está vendo? O testcontainer no modo debug gera muito log. Está vendo?

**[08:51]** Ele começa a gerar um log de muita coisa aqui. Log, log, log do testcontainer. Ele falando que está subindo, está alugando as propriedades, está alugando a parada inteira. Vamos descer um pouco mais rápido aqui para ver se tem até loginfo. Se tiver loginfo, até a gente pode mandar para o loginfo. Será que tem muito log mesmo? Até tem um loginfo aqui. Depois a gente pode até customizar. Mas no fim o loginfo, o container started, está vendo? Demorou tanto tempo, 18 segundos. Depois ele começou a subir o spring. E olha o nosso log aqui. Container is running on port. Está vendo? Ele começou a subir o spring e depois rodou o nosso teste. Então o nosso teste está praticamente pronto.

**[09:36]** A gente até pode tirar esse log, ele é meio inútil. A gente também não precisa dessa variável, a gente pode passar direto aqui. Só para facilitar. Mas já está tudo funcionando bonitinho. E a gente até aqui, deixa eu ver se a gente já customizou. Não customizamos, aqui também não. Então vamos customizar aqui o primeiro log. Vou quebrar o menu aqui. Login. Level. Put. E a gente põe info. E agora vamos executar o nosso teste de novo para ver se ele vai diminuir o log. Logar apenas info. E ficar um pouco mais claro, o teste container pronto. E o resultado do teste, que a gente ainda não tem nada. A gente vai começar a fazer na próxima aula.

**[10:21]** Então vamos ver se o login funcionou bonito aqui. Ele é um teste mais demorado. Como ele é um teste que está lá no topo, no topo da pirâmide. É um teste que tende a demorar mais mesmo. Então vamos ver aqui o login inteiro. Beleza. Teste. Login. Login inteiro. Beleza. Teste worker. Ele ainda pegou como debug. Mas depois a gente arruma isso então. Então é isso, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Boas-vindas ao módulo](../m09-testes-e2e-de-categoria/f330-m09-a01-boas-vindas-ao-modulo.md) · [Testes e2e da criação de categoria](../m09-testes-e2e-de-categoria/f330-m09-a03-testes-e2e-da-criacao-de-categoria.md) →
