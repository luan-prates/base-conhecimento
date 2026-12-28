---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração usecases categorias"
aula: 2
titulo: "Testes integrados do caso de uso de criação de categoria"
duracao: "15:54"
status: transcrita
conteudo_id: 8473
video_id: "5a0b2b56-2556-4aa7-a40f-d1f67037674b"
temas: []
---

# Testes integrados do caso de uso de criação de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração usecases categorias](f330-m07-testes-integracao-usecases-categorias.md)

← [Criando a estrategia para testes integrados de caso de uso](../m07-testes-integracao-usecases-categorias/f330-m07-a01-criando-a-estrategia-para-testes-integrados-de.md) · [Testes integrados do caso de uso de get de categoria por id](../m07-testes-integracao-usecases-categorias/f330-m07-a03-testes-integrados-do-caso-de-uso-de-get-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje a gente vai começar a criar o teste integrado do caso de uso de criar categoria. Bom, então, vamos lá. Na aula passada a gente fez a configuração base para fazer os testes integrados e a gente criou essa classezinha SampleIT, né, esse I-T, I-T, é de integration test, né, apenas pra reforçar. É um padrão, eu não diria que é tão comum, mas você encontra por aí. E é interessante porque ele acaba diferenciando esse teste dos outros, né, então a gente vai usar assim, mas poderia ser teste normal. Mas como a gente já tem uma classe de teste por os casos de uso, então esse I-T vai separar bem eles, pra não ficar muito confuso.

**[00:48]** Então, vamos lá. O que eu vou fazer? Eu vou primeiro criar um pacote aqui chamado Category, e aí como a gente só vai ter a categoria no momento, eu vou mover esse cara pra dentro de categoria. Por que eu fiz isso? Para que eu possa criar os pacotes aqui, tem que haja o Collapse, a junção aqui das folders. Então, eu já vou criar o Create, Update, Delete, opa, Update, aí o pacote Package, Delete, e aí o Package, Retrieve. E eu vou mover o Sample I-T pra dentro de Retrieve, e aí aqui dentro eu vou criar os dois packages, que é o Get e o List. Beleza, agora eu posso deletar o Sample I-T, que ele não vai fazer diferença mais pra gente. Já criamos os pacotes.

**[01:46]** A gente vai começar com o Create. Então, como é que eu vou fazer isso? Pra facilitar, pra mostrar pra vocês de uma maneira muito útil, simplesmente vamos até o caso de uso de Create, Category Use Case Test, vamos até esse teste aqui, e vou copiar o nome aqui dele, vou vir aqui no pacote do Create, comand-N, Java Class, Create, Category Use Case I-T. Beleza. Então, vamos anotar aqui com Integration Test, que foi o que a gente criou. Ele tá dentro de Infrastructure, tá galera? Reparem bem aqui na estrutura de passos, pra vocês não se perderem. Então, Infrastructure, Source, S-R-C, Test, Java, o pacote principal até o catálogo, aí depois vem a estrutura que a gente criou, dentro de Application.Category, que a gente criou agora, tem o Create, que é onde a gente tá manipulando esse cara.

**[02:45]** Beleza? Bom, vamos lá então. O que eu vou fazer? A gente tem duas maneiras, a gente pode copiar tudo isso aqui e ajustar, ou copiar apenas alguns testes pertinentes. Como eu estou fazendo a aula aqui com vocês, eu vou copiar tudo e ajustar todos os testes que a gente fez. Ele vai ficar bem redundante, na vida real mesmo, na sua empresa. Você não precisa fazer isso, você poderia fazer um único teste, caminho feliz, pra testar que tá tudo integrado. Mas aqui eu vou fazer todos, vou copiar todos esses testes e passar pra lá. Então, primeiro de tudo, vamos trabalhar pra tardar em gestão de dependência. Aqui a gente tem o caso de uso e o gate, e ambos são, esse cara não é mocado e esse cara é mocado.

**[03:31]** Também vamos precisar deles aqui. Então, Create, Category, Use Case. E a diferença é que a gente vai usar o auto-iris agora pro Sping injetar, a gente tá fazendo um teste integrado. E o Category Repository. Repository a gente também vai precisar pra poder mexer com o banco, fazer uns Assets pra informação que foi persistida. Beleza. Então, esse before a gente não vai precisar porque a gente já tem no extension, o extension já vai até o banco e deleta. Então eu vou copiar o primeiro teste aqui. Deixa eu colapsar pra gente focar no centro da tela aqui. Beleza, copiei o primeiro teste. E aí ele tem bastante coisa aqui, principalmente coisa de moc. Essa coisa de moc, mocando o Create, não vai precisar mais. Simplesmente você pode deletar.

**[04:25]** Esse cara aqui verificando a chamada também não vai precisar mais, você pode deletar. O que a gente vai colocar verificando aqui? A gente vai colocar uma ida até o banco, então findById, passando, deixa eu ver se a gente tem aqui, passando esse cara, actualOutputId.getValue. E aí a gente vai usar o get aqui. Por quê? Porque o findById retorna um opcional. Só que a gente deveria de fato ter no banco persistido, então não me importa se o get pode lançar uma excepção de noSearchValue. Se ele lançar, que quebre o meu teste, sabe? Tudo bem. Na vida real a gente não usa esse método do get.

**[05:11]** Até o Brian Gotts, que é o cara do Java que criou a especificação do opcional, fala que nunca deveria ter colocado. Mas pra esse cenário de teste ele é bastante útil. Então, findByActualCategory, que é basicamente isso que a gente... Vou quebrar uma linha aqui pra vocês poderem ver. E aí o que a gente vai fazer? Eu vou basicamente copiar os asserts, vou copiar os asserts na carula lá do getCategoryUseCaseTest. Esses asserts aqui são muito úteis e a gente vai utilizar. Vou pô-los aqui. E a diferença é que o getId não faz sentido a gente deixar, getName, getDescription, getCreatedAt, getUpdatedAt e getDeletedAt.

**[06:04]** Aqui a gente não vai comparar, é simplesmente um assertNull. A mesma coisa pro updatedAt, porque a gente não tem o que comparar. E o deletedAt a gente vai colocar aqui assertNull, que deveria voltar nulo. Bom, vamos rodar esse testezinho aqui agora. E mais uns asserts que são importantes de fazer é o seguinte. Vamos colocar um assert aqui. Assert="0", categoryRepositoryCount. Então ele deveria ter 0 cara persistido no banco. E depois que voltou do caso de uso, ele deveria ter 1 cara persistido no banco.

**[06:51]** Beleza, então vamos rodar aqui o nosso teste. Vamos ver se ele está funcionando de maneira integrada. Ah, perfeito. O header não foi encontrado. Por quê? Porque o header só foi importado aqui no application. Então a gente tem que trazer ele pra dentro de infrastructure também. Então o que eu vou fazer? Vou vir aqui dentro do pacote application, dentro de build.gradle, vou copiar a declaração do Vavr, e vou vir até aqui, infrastructure, build.gradle, e vou deixá-lo aqui. Para que a gente tenha também o Vavr na camada de infraestrutura. Beleza, então vou expandir o gradle aqui agora, vou clicar no raiz e vou dar um refresh.

**[07:42]** Enquanto ele refresca, beleza. Vamos rodar o teste de novo aqui agora. E vamos ver se ele vai passar. Enquanto ele está executando, a gente já pode dar uma olhada. Beleza, esse teste passou. Foi rápido demais dela. Vamos lá. Ele subiu aqui o contexto do Spring. Sobe todo o contexto. Profile test, banco de dados, flyer, migrations. Sem novidade. É que ele fez um select all pra poder deletar todos os caras persistidos no banco. O count pro assert. Um outro select, depois um insert.

**[08:27]** Um count novamente e um outro select por id. Beleza. Então está tudo aqui bonito e bacana. Agora o que a gente vai fazer? Vamos fazer os outros testes. Vamos passar pra cá. Então vamos copiar esse segundo. Temos quatro aqui, vamos fazer um por um, copiar o segundo. Vou trazer aqui pra baixo. Beleza, colei. Esse cara, beleza. Vamos deixar aqui e eu vou mostrar pra vocês uma outra coisa que a gente pode fazer.

**[09:13]** Aqui, category repository. Save. Melhor, esse cara eu vou deixar aqui sem nada. Esse é um teste onde dá problema. Então o que a gente vai fazer? A gente vai trazer pra cá. Esse cara. Ele não deveria ter nada persistido. E antes, no caso de user, ele também não deveria ter nada persistido. Vamos rodar esse teste. E eu já vou ensinar uma outra estratégia pra vocês que é o seguinte. A gente também consegue usar o moquito com o spring. Tá vendo? O teste passou dessa forma. Então garantiu que não persistiu nada no banco.

**[09:59]** E que retornou a mensagem de erro. Ok, lembra que ele tinha um outro verify aqui? Esse verify, se você quiser usar, também pode. Como é que a gente consegue misturar o moquito com o spring? A gente pode vir aqui em cima. Aqui tá vendo que a gente tem duas dependências injetadas. A gente pode injetar uma terceira. Que é o category gateway. Só que ele a gente vai usar spybin. O que o moquito vai fazer com esse cara? Ele vai pegar o bin do spring. Colocar uma capa nele, que é a capa do próprio moquito. Como se fosse uma capa de espião. E ele fica vendo todas as chamadas que passam pra esse bin. E aí com isso a gente consegue usar o moquito aqui igual eu tava fazendo antes.

**[10:47]** Então a gente também consegue dar um verify nos bins do spring. Vou deixar aqui pra vocês entenderem. Pra vocês verem que também funciona. Não é apenas testes unitários que se usa moquito. Aqui também é muito comum. Beleza, então vamos passar o terceiro teste aqui. Quebrar uma linha, vamos colar ele. Esse cara é pra inativar. Então vamos tirar esse moque aqui. Vamos trazer o assert. Sempre trazendo o assert. Importante. Beleza. Vamos colocar o assert aqui já de 1. E aí a gente vai trazer esses carinhas aqui.

**[11:38]** E remover essa parte do moquito. Esse cara do moquito já é meio inútil deixar, tá galera? Esse moquito com esse verify aqui. O moquito verificando de que não foi chamado é útil. Agora verify já não é útil porque a gente já vai fazer a verificação aqui do que foi persistido no banco. Então por isso que a gente não precisa deixar ele. Só tem um detalhe que é isso aqui. Então a gente vai inativar uma categoria ativa. Beleza. Então a gente tem que ver aqui. Assert Not Null. E aqui Assert Not Null também. Beleza. Porque ele vai criar uma categoria inativa.

**[12:24]** Vamos rodar o nosso teste. E... Beleza. Passou. Então vamos agora passar o último teste aqui. Então vamos ver aqui. Beleza. Esse aqui é o gateway no create lançando uma exceção. Ok. Então vamos apagar esse verify aqui. E o que a gente vai fazer é simplesmente deixar o resto. Por quê? Porque como esse cara tá com o spybin, ele vai funcionar isso da mesma maneira. Então a gente só não precisa do verify porque o verify vai ser inútil aqui no caso.

**[13:15]** Opa. Cannot invoke getID because a category is null. Beleza. Vamos só verificar. N dentro. Vamos ver onde que ele tá chamando. Chamando esse cara. Save, save, save, create. Ah tá. Ele chegou. Ah. Ok. Foi de bola. O que que acontece aqui? Como a gente tá usando um spybin e não mais um arroba mock, esse cara que a gente injetou ele existe.

**[14:01]** Então eu não posso chamar o create dele aqui. Não posso fazer o mock desta maneira. Como que eu tenho que fazer? A gente usa agora a outra maneira que é do throw fazer invertido. Eu vou primeiro declarar o que que eu vou lançar. E aí eu vou chamar o when. Passando este cara e passando a chamada pro método. Tá vendo? Vou até deixar as duas maneiras aqui pra vocês verem. São duas maneiras diferentes de usar o mockito. Esse when passando a chamada do método é quando você usa com arroba mock ou spy ou mockbin. Quando você usa um spy, quando existe de fato uma implementação daquele cara, você tem que usar desta maneira aqui.

**[14:52]** Que é usando do throw antes. Ou do throw, do return, do answer. É do antes e aí você passa o when, aí passa o bin, o cara que você tá espionando e depois o .create aqui. Desta maneira você não vai chamar de fato o método. Vamos executar aqui o nosso teste. Foi de bola, passou. Então vamos executar agora todos os testes da aplicação. Dentro aqui no raiz, tasks. Lá embaixo tem verification e test. Deixa eu expandir aqui. E ele tá rodando tudo. Test main. Acabou?

**[15:38]** 50 de 50. Beleza, então ele rodou aqui os 50 testes. Levou cerca de 2 segundos. Então tá rodando bem rápido, tá muito eficiente. E no vídeo de hoje é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Criando a estrategia para testes integrados de caso de uso](../m07-testes-integracao-usecases-categorias/f330-m07-a01-criando-a-estrategia-para-testes-integrados-de.md) · [Testes integrados do caso de uso de get de categoria por id](../m07-testes-integracao-usecases-categorias/f330-m07-a03-testes-integrados-do-caso-de-uso-de-get-de.md) →
