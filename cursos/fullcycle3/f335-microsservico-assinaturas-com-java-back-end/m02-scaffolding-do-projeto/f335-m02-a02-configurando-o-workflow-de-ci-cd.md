---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Scaffolding do projeto"
aula: 2
titulo: "Configurando o workflow de CI/CD"
duracao: "11:50"
status: transcrita
conteudo_id: 12831
video_id: "1b249729-887e-461f-973f-ca547d35d921"
temas: []
---

# Configurando o workflow de CI/CD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Scaffolding do projeto](f335-m02-scaffolding-do-projeto.md)

← [Clonando projeto do catálogo e atualizando](../m02-scaffolding-do-projeto/f335-m02-a01-clonando-projeto-do-catalogo-e-atualizando.md) · [Revisitando conceitos do DDD](../m03-agregado-account/f335-m03-a01-revisitando-conceitos-do-ddd.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na última aula a gente fez o copy-paste, o clone do projeto do catálogo pra subscription e fizemos já uma revisão geral e removemos tudo que é coisa que praticamente a gente não vai usar ou coisa que a gente vai usar depois e que a gente adiciona novamente. E agora, diferente dos outros projetos, eu já quero começar com a parte de CI. CI e CD, na verdade, as duas partes, justamente pra que a gente possa utilizar o CI como ele deveria ser utilizado. Depois de codificar, depois de assistir cada uma das aulas, codificando, comitando e enviando o seu código pro repositório, o CI já vai funcionar como esperado.

**[00:45]** Então, vamos lá, o que eu fiz até agora? Na verdade eu peguei todo o projeto, coloquei dentro de um repositório e estou trabalhando dentro de uma branch chamada Feature01Scaffolding do projeto, que é basicamente cada seção aqui das nossas aulas. E eu já comitei esse cara, então ele já está até sendo executado aqui, mas claro que ele falhou justamente porque a gente precisa ajustar algumas coisas aqui. Então, uma delas é a versão do Java. Vamos lá, vamos ver como é que está aqui o GitHub. CI, CD, Feature, ele vai rodar na CI. E aqui, setup do Java 21, e a gente vai utilizar o Java 21 aqui.

**[01:33]** E aí deixa eu só ver esse setup Java versão 3. Tem até uma versão mais recente, v1 e v2. Já tem até a versão 4 desse cara. E esse aqui também, a versão 4 e versão 4. E já tem aqui o 21 e ele é temurinho, que é o codename dele. Beleza, então é isso que a gente precisa basicamente. Deixa eu até copiar esse cara e já vamos ajustar aqui no CD. Então aqui é o 21, aqui é 4, 4, 21, temurinho.

**[02:23]** Esse aqui é logo o básico. Ah, esse aqui também a gente pode mexer. Então, a versão 4, 4, 21, 21, temurinho. Show de bola. Esse aqui por enquanto a gente ainda não vai mexer. Ah tá, já vamos modificar esse cara aqui. Depois de c3, agora é subscription service java. E esse cara a gente até já pode criar. Então, antes disso, vamos já... Deixa eu comentar aqui no meu terminal. git status... Corrigindo...

**[03:15]** O github-addons para java 21. E já vou dar um push desse cara pra ele já ir buildando aqui no nosso addons. Deixa ele aberto aqui. E enquanto isso a gente pode entrar lá no hub.docker. E já criar o teu repositório. Deixa eu fazer o sign in aqui. Show de bola, então vou criar um novo repositório. Chamar o subscription service. Ele vai ser público, não tem problema. Então, já tá criado aqui o nosso subscription service. E é o que a gente precisa vir aqui e configurar dentro do nosso projeto.

**[04:01]** A parte de... cadê? Security? Não, cadê? Será que eu não tô com o permissionamento? Acho que talvez eu não esteja com o permissionamento correto aqui. Beleza, troquei de conta agora, eu tô vendo aqui a aba de settings. Então, dentro de secrets, actions, a gente vai adicionar os repositories secrets. E a gente precisa adicionar, vamos lá, lembrar que eu já esqueci. A gente precisa adicionar docker-hub-username. Então, docker-hub-username. Configurem o seu aqui. Beleza, cadastrei o meu.

**[04:49]** E a segunda secret é docker-hub-password. Então, docker-hub-password, coloquem a sua secrets docker-hub aqui. Boa, feito. Então, vamos voltar lá pro nosso actions. E ó, nossa pipeline de CI, inclusive, já está funcionando. Temos todos os nossos testes completos aqui, todos passaram corretamente. É muito bom. Se a gente for ver aqui, cadê testes? Todos os testes passaram e a gente já está com a nossa pipeline de CI e CD funcionando. Inclusive, pra gente testar, já vou até abrir um pull request aqui.

**[05:37]** Para o main. Deixa eu ver. Do nosso feature pro main. Acho que eu preciso só corrigir. É, eu vou precisar ajustar só a versão aqui da branch main pra minha branch. E vou mergear e a gente já vai ver funcionando o CD também. Pronto. Fui e voltei rapidinho só pra corrigir um problema com a branch main. Na verdade, tanto a branch main quanto a branch feature estavam com uma árvore de comandos totalmente diferentes.

**[06:23]** Como se as duas branches fossem as iniciais. E eu só tive que corrigir isso agora sim. Então, scaffolding do projeto, módulo 01, scaffolding do projeto. E aí vai ter aqui basicamente todos os arquivos que a gente tem. Então, a nossa pipeline vai passar, mas eu já vou mergear pra já jogar esse código aqui lá na nossa main. Então, a gente está aqui começando já o scaffolding. A gente tem que ajustar o readme inclusive, ajustar algumas coisas aqui. Mas fizemos isso pra poder testar já o GitHub Actions. Então, ele está executando tanto a pipeline de CI, porque foi a branch que eu acabei de fazer um push fazendo merge com a main.

**[07:15]** Quanto a de CD, que foi justamente o merge em si pra lá. E o objetivo é ver esse build runner passando pra gente já ver uma versão aqui. E já garantir que integração contínua e deployment contínuo já está funcionando. Então, vamos aguardar o build e o deploy. Boa, então o teste já passou. Foi bem rapidinho, a gente não tem muito teste. E nos outros projetos demora, principalmente por conta do teste container, que você precisa subir um Kafka, um Elasticsearch. Acabava demorando bastante. Nesse aqui, como a gente não tem praticamente nada, é mais rapidinho. Então, vamos ver o build. E se eu não errei nenhuma configuração das variáveis de ambiente, principalmente as do acesso ao Docker Hub, deveria funcionar perfeitamente e ter a nossa primeira versão lá.

**[08:16]** Bom, já estamos montando o JAR, JAR feito. Ah, fez o login, então vai conseguir puxar certinho. Deixa eu só ver se está puxando pro repo certo. Login. Beleza. Estamos buildando. Buildou. E enviou. Beleza, já passou. Se a gente vir aqui, a gente já consegue ver a nossa primeira tag funcionando bonito. Mas, acabei de me lembrar que faltou um detalhe. Não adianta ser assim, porque a gente não mexeu no Dockerfile ainda. Temos os dois Dockerfiles e a gente está buildando na versão 21. Então, a gente tem que usar aqui.

**[09:01]** Vamos lá no Docker Hub. A gente quer a 21 da Temorim também. Deixa eu ver se já tem aqui fácil o 21. Até tem ali o 21, mas... Vamos buscar por 21. JRE Alpine. Então vamos buscar só por 21. 21 JRE Alpine. A gente vai pegar essa aqui mesmo. E aí substitui aqui. Aqui também. JRE Alpine.

**[09:47]** Beleza. E a versão do Gradle, só que a gente tem que pegar uma mais recente, que é justamente para o 21. Então, Gradle. Pela imagem oficial aqui, de uma tag mais recente. Aqui ó, 87JK21 Alpine. Deixa eu só ver qual é a versão que a gente está usando. Eu acho que é essa mesma, né? 87, essa mesma. Então, deixa eu copiar esse carinha aqui. E substituir aqui. Subscription, Copy Gradle Bootjar, pá pá pá. Beleza.

**[10:33]** Agora, vou comentar de novo. E deixa a buildar, mas tenho certeza que vai passar. Vamos ver rapidinho aqui. Vou cortar para já ver o build final. Bom, abri um novo pull request, mergei, fiz o teste e o build e ele já buildou com sucesso. E dessa vez, já utilizando a versão correta na hora de construir e de puxar o nosso querido Dockerfile. Então, se a gente vier aqui por tags, a gente já tem o main2.

**[11:18]** Até mudou um pouco o tamanho dele, mas mudou pouca coisa. E ele já está disponível para uso. Já conseguimos executar esse cara. Se eu não me engano, a gente tem a dependência do keycode quando ele está na aplicação. Então, dá para... já 21 certinho. Se a gente fosse no outro, acho que ele estaria 17. 17. Então, já temos 21 funcionando bonitinho, pronto para executar essa nossa aplicação. Então é isso, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Clonando projeto do catálogo e atualizando](../m02-scaffolding-do-projeto/f335-m02-a01-clonando-projeto-do-catalogo-e-atualizando.md) · [Revisitando conceitos do DDD](../m03-agregado-account/f335-m03-a01-revisitando-conceitos-do-ddd.md) →
