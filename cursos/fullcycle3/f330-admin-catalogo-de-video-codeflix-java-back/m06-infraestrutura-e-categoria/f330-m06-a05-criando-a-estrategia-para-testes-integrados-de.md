---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 5
titulo: "Criando a estrategia para testes integrados de banco de dados"
duracao: "12:46"
status: transcrita
conteudo_id: 8420
video_id: "25f8bc11-199b-40c6-8e45-f70cd1cbba8b"
temas: []
---

# Criando a estrategia para testes integrados de banco de dados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Criando a implementação do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a04-criando-a-implementacao-do-gateway-de-categoria.md) · [Testes integrados do método create do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a06-testes-integrados-do-metodo-create-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E antes da gente começar a implementar de fato o nosso MySQL Gateway de categoria, a gente vai configurar os testes, porque a gente vai começar fazendo os TDDs e depois criando a implementação, igual a gente fez com os casos de uso. Então, primeiro vamos lá, vamos montar a estrutura de teste que a gente vai utilizar e depois eu vou ensinar um macete pra vocês muito bacana que poucas pessoas usam. E vamos começar aqui o nosso package infrastructure, vamos criar uma pasta nova chamada Category. Dentro de Category, a gente vai criar a nossa CategoryMySQLGatewayTest.

**[00:45]** Essa classe vai ser a classe que a gente vai utilizar pra colocar todos os testes do nosso Gateway. E a gente vai fazer isso aqui de maneira incremental, que eu vou mostrar pra vocês. Como que a gente vai fazer o teste aqui do nosso Gateway? Então, o nosso Gateway, CategoryMySQLGateway, ele vai ser injetado aqui. A gente vai testar o Gateway, e pra testar o Gateway a gente também vai precisar do CategoryRepository, porque através do Repository a gente consegue manipular as informações no banco sem ter toda hora que passar pelo Gateway.

**[01:30]** A gente já faz um mockup antes, previamente, a gente usa o Repository pra isso. E aí o Gateway aqui a gente vai testar. O que eu posso dizer aqui pra vocês? Existem várias formas, mas vamos dividir em duas formas de testar isso aqui. A primeira forma que algumas pessoas fazem é testar esse Gateway como se fosse um teste unitário e mockar tudo que vem e tudo que vai do Repository. A segunda forma, que é a que eu gosto de testar, é testar o Repository com o Gateway uma única vez de maneira integrada. Por quê? Porque se você for pensar na prática mesmo, a gente não vai usar o Repository sozinho.

**[02:15]** A gente só vai utilizar o Gateway. O Repository é um detalhe interno que a gente não usa, não é exposto. Então a gente sempre usa através de Gateways. E é por isso que eu gosto de fazer um teste direto integrado do Gateway, testando juntos os métodos do Repository ao invés de ter essa redundância de testar unitariamente, mockando o Gateway e depois o Repository que é uma implementação do Spring e nem faz tanto sentido a gente testar a implementação do Spring. Isso é uma oportunidade minha. Então vamos lá. O que a gente pode fazer aqui? Quais são as maneiras que o Spring dá pra gente criar um teste integrado, principalmente aqui do nosso Gateway? Maneira número 1. Eu vou criar até um testezinho aqui.

**[03:13]** Pra gente testar que as dependências foram injetadas corretamente. Então, Category Gateway, Category Repository. Versão número 1 que a gente pode usar pra testar. A gente pode anotar o nosso cara com Spring Boot Test. Na hora de executar o nosso teste, o que acontece? O problema com essa anotação, Spring Boot Test, Opa, esqueci de colocar aqui o arroba Active Profiles Test pra ele configurar o H2. Então qual o problema? O problema é que com essa anotação, Spring Boot Test, o Spring vai subir o contexto inteiro, o contexto absoluto do Spring a todo momento.

**[04:02]** Tá vendo? Ele inicia tudo a todo momento. E não é o objetivo do nosso teste aqui. A gente não quer fazer esse teste agora. Esse teste com Spring Boot Test é bom pra testes integrados, de end-to-end, que a gente vai fazer nos módulos seguintes. Aqui a gente pode usar o Data JPA Test. O Data JPA Test é um teste que só configura algumas coisas que são realmente necessárias para a gente testar o repository. Então vamos rodar aqui a nossa classe pra gente testar. O problema de usar o Data JPA Test sozinho é que ele não enxerga o nosso Gateway que está anotado com o arroba Service.

**[04:49]** Mas ele é um teste muito mais rápido. Muito mais rápido do que o Spring Boot Test. Então a gente vai utilizar o Data JPA Test. E pra fazer ele funcionar, a gente precisa de alguns outros caras, um outro macetinho. É o seguinte, a gente vai ter que importar o ComponentScan. Então a gente vai falar pro Spring quem que é pra ele escanear, além do que o Data JPA Test configurou. A gente vai utilizar o esquema de IncludeFilter. A gente vai configurar com base em filters. E que filters é esse? Esse tipo de filtro é uma malandragem. Ele vai ser um filtro através de rejects.

**[05:34]** Então eu quero buscar todas as classes que terminam com o nome MySQLGateway. Apenas elas. Se eu tentar rodar aqui agora, você vai ver que vai funcionar. Por quê? Porque eu estou falando aqui pro Spring... Tá vendo? Passou. Por quê? Porque eu falei pra ele, além de tudo que você quer configurar e das coisas que você quer configurar, configura pra mim também as classes que terminam com esse nome. Que é justamente aquilo que a gente quer testar. Legal? Ficou de bola isso aqui, né? Agora, um outro truque que a gente vai fazer é o seguinte. Normalmente, nesses testes integrados de banco de dados, a gente quer sempre deletar todas as informações que foram previamente manipuladas pelo teste anterior.

**[06:24]** Pra que a gente garante isolamento. Um teste não vai impactar o outro. E aí como é que a gente pode fazer aqui? A maneira que a galera mais faz é criar um método chamado Cleanup. Aqui. Com arroba beforeEach. Chamando o repository, né? DeleteAll. E esse cara, ele funciona. O problema é que muita gente esquece de fazer isso. Como que eu gosto de fazer? Eu gosto de fazer isso aqui com base em uma extension. Eu vou criar uma classe aqui chamada CleanupExtension.

**[07:10]** E ele implementa beforeEachCallback. E aí o métodozinho aqui. Deixa eu colapsar pra vocês enxergarem melhor. Eu vou colocar aqui dentro Spring.GetApplicationContext através do contexto dessa extensão. Daí eu vou chamar GetBeansOfType e vou passar o CRUDRepository. Que é a interface mais alto nível que a gente tem. Se você for ver aqui a gente extend lá hoje. É a JPARepository. JPARepository.ExtendDePageAndSort.ExtendDeCRUDRepository.

**[07:58]** E depois disso só tem a Repository, mas a Repository não tem método algum. A gente vai precisar do método DeleteAll aqui embaixo. Então, por isso que a gente vai pegar CRUDRepository. E a gente vai pegar o Valid, né? Porque ele devolve um mapa. A gente quer só os repositórios. E aí eu vou criar um método aquizinho privado, só Helper mesmo. Cleanup. E ele recebe uma coleção de CRUDRepository. E aí a gente vai chamar ForEach passando o DeleteAll como método reference. Ou seja, a gente vai executar o DeleteAll aqui pra todos os repositórios que foram encontrados. Bacana, como é que a gente usa só a nossa extensão?

**[08:43]** Básico. Arroba.ExtendWidth do Jupyter passando aqui a nossa classe. E aí ele vai estender esse cara. Deixa eu ordenar aqui. E se a gente rodar o nosso teste, né? Acredito que o nosso teste vai falhar porque a gente ainda não mexeu com o banco de dados. Init. Tá, beleza. É porque tem que colocar static class. E agora sim, né? Ele vai falhar porque a gente não criou as migrations do banco de dados. Que é um cara que a gente vai ter que pôr aqui, né? Ele vai falar que tabela não existe. Vamos configurar aqui então. A gente vai configurar as migrations do Flyway. Só que apenas aqui no nosso querido teste.

**[09:33]** Org.FlywayDB.FlywayCore. Só de importar a dependência aqui no teste. Vou dar o Gradle aqui. O Spring já vai auto-configurar pra gente o Flyway. A gente já vai até ver no log aqui de quando o contexto da aplicação subir. Opa. Error. Create Bean with Name. Particular Dependency. Peraí, deixa eu só ver o seguinte. Vamos aqui. Como é que tá os resources. Esse cara, Deferred Data Source Initialization, a gente vai tirar. A gente não vai utilizar mais. Agora ele vai sempre subir. Active Profile Test.

**[10:22]** Ah tá. Vamos rodar só pra ver se tá funcionando. Mas uma coisa que eu quero mostrar pra vocês, que é o objetivo final. É a gente isolar. Mas agora foi. O problema era o Defer lá. Então agora ele vai passar. Ele vai fazer o Delete All. E até no log ele vai falar aqui pra gente. Migration Schema. Então agora a gente tá usando o Flyway pra testes também. O que é muito interessante porque a gente já testa os nossos migrations. E já temos o setup de teste. Falta só mais uma coisinha aqui que é o seguinte. Esse cara a gente não vai ficar passando ele pra todas as classes de teste. Então a gente já pode criar uma abstração pra facilitar. A gente vai criar aqui uma annotation. Tá chamada MySQL Gateway Test.

**[11:17]** E esse MySQL Gateway Test. A gente vai mover tudo isso aqui. Pra cá. Beleza. Inclusive o Cleanup também. Vamos mover pra cá. Aqui não precisa ser mais estático. E ele vai importar o Cleanup aqui dessa classe. Ok. E aí a gente só precisa. Como agora é uma anotação. A gente precisa anotar essa anotação com o arroba Target. Type. Esse cara aqui é só pra falar pro JVM como e quando utilizar as anotações. A gente vai utilizar também o Retention. Que vai ser Runtime. E o Inherited.

**[12:03]** Pra caso alguém precise estender o comportamento dessa anotação. E aí aqui no nosso método a gente vai utilizar simplesmente MySQL Gateway Test. Tá. E aí vamos rodar aqui o nosso teste. Pra ver se ele continua funcionando. E continua funcionando. Perfeito. Agora a gente tem a estrutura de teste. E aí toda vez nos próximos agregados que a gente for fazer um teste do tipo MySQL Gateway. É só anotar com o arroba MySQL Gateway Test. E ele já vai estar auto configurado pra gente. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Criando a implementação do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a04-criando-a-implementacao-do-gateway-de-categoria.md) · [Testes integrados do método create do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a06-testes-integrados-do-metodo-create-do-gateway-de.md) →
