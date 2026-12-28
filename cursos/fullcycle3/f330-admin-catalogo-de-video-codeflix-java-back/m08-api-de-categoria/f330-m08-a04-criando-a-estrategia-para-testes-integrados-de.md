---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 4
titulo: "Criando a estrategia para testes integrados de controller"
duracao: "08:23"
status: transcrita
conteudo_id: 8517
video_id: "5d78ab33-abe4-488d-a6d9-871daf0b31f7"
temas: []
---

# Criando a estrategia para testes integrados de controller

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Incluindo a biblioteca springdocs openapi](../m08-api-de-categoria/f330-m08-a03-incluindo-a-biblioteca-springdocs-openapi.md) · [Testes integrados do endpoint de criação de categoria](../m08-api-de-categoria/f330-m08-a05-testes-integrados-do-endpoint-de-criacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai começar com os testes, fazendo um TDD do nosso controller. A gente vai testar apenas a API, então não é um teste completo, integrado, end-to-end. A gente vai testar primeiro só a API. E esse teste é importante porque a gente consegue verificar se o nosso controller recebeu devidamente os parâmetros e se o que o controller devolveu está devidamente feito o parse, o marshal correto da formação do dado. Então a gente vai começar aqui dentro de Search, Infrastructure, Search, Testes, Java. Aqui a gente tem duas estratégias. Então a gente tem o Integration Test, que sobe o contexto inteiro do Spring.

**[00:51]** E a gente tem o MySQL Test, que sobe apenas o contexto pertinente à persistência. Então, além desses dois, a gente vai criar o terceiro agora. O terceiro cara, que é uma annotation também, que ele chama Controller Test. Então vai ser um cara focado em testar apenas o controller. Então o que a gente vai colocar aqui? O mesmo que os outros. Então vamos até copiar aqui o Target Retention Inherit. A gente vai colocar, esses caras são padrão para uma anotação, principalmente aqui do Spring. E o que a gente vai colocar de diferente aqui? Até o Active também, ele pode vir. Acabei deixando ele de fora aqui, coitado. Beleza. E agora o que a gente vai colocar de diferente? A gente vai colocar o Web MVC Test.

**[01:41]** Então, esse cara, essa anotação, ela é semanticamente equivalente a essa daqui, Data JPA Test. Semanticamente, mas ela não tem o mesmo comportamento. Assim como essa está para configuração apenas do que é pertinente à persistência. Então, inclusive, já deixa eu até arrumar aqui, galera, prestem atenção. Está vendo aqui no Pattern do Component aqui? Tira esse asterisco aqui, por favor. Deixa só ponto e aí depois o MySQL Gate. Isso aqui é importante para não conflitar os bins depois. Mas voltando ao raciocínio, o Data JPA Test está para configurações de camada de persistência, para só configurar isso e deixar o teste mais rápido.

**[02:31]** Assim como o Web MVC Test aqui, ele está para apenas configurar o que é controller e caras relacionados à serialização e deserialização de objeto. Então, é um teste integrado, mas um teste mais rápido. Por isso que a gente vai colocar ele aqui. E o que a gente vai fazer, então, é o seguinte. Aqui dentro, a gente vai definir uma propriedade dentro da nossa interface. É uma propriedade que a gente até pode pegá-la aqui de dentro. Essa aqui. Vamos copiá-la aqui e colá-la aqui. Então, esse cara, a gente vai colocar aqui, Annotation igual a WebMVCTest.class e Attribute igual a Value ou Controllers mesmo.

**[03:20]** Então, o que eu estou fazendo aqui? Esse nosso ArrobaControllerTest vai receber nele, como parâmetro, um Controller, que é o que a gente está focado em configurar e testar. E aí, esse nosso parâmetro vai passar, o Spring vai fazer o bind dessa anotação e passar para essa propriedade chamada Controllers aqui dessa anotação. Então, ele vai fazer um merge da informação. Bacana? Bom, vamos lá. Então, agora a gente pode partir aqui. Vamos criar o pacotezinho API para ficar compliance com o outro. E aí, aqui a gente vai fazer o seguinte. A gente vai criar o CategoryApiTest.

**[04:06]** E aqui a gente vai colocar, obviamente, a nossa anotação que a gente acabou de criar, ControllersTest, passando os Controllers como o CategoryApi.class. Bacana? Então, o que é importante você saber desse nosso método, dessa anotação ControllersTest, e deste cara principalmente? Ele só faz o scan do que está configurado como Controller ou REST Controller. Então, ele não vai fazer um scan dos queridos components e services. Então, esses caras, a gente vai precisar fazer um mock deles, porque senão ele vai dar um problema de que não encontrou o certo bin. Então, eu vou demonstrar aqui para vocês.

**[04:52]** Vamos lá. Aqui a gente vai injetar o MockMvc. Então, todo o nosso teste de Controllers a gente vai utilizar o MockMvc. Então, vamos lá. Private MockMvc. A gente pode até chamar ele só de Mvc mesmo. E a gente vai fazer um autoirig dele. Esse cara, deixa eu colapsar aqui para vocês enxergarem melhor. Esse cara é um cara helper que vai nos ajudar a configurar, a fazer chamadas REST para os Controllers que a gente está passando aqui. Então, é através desse cara que a gente vai fazer isso. E quem faz a configuração dele é essa anotação aqui. Vamos entrar nela para vocês verem. Ele tem um autoconfigureWebMvc e o autoconfigureMockMvc é justamente esse cara que a gente está usando aqui.

**[05:41]** E aí a gente poderia... vamos fazer um teste aqui. Vamos colocar um métodozinho teste. Com arroba teste para vocês verem, dando um problema se eu não mocar o Bean. Então, para vocês entenderem o que eu estou falando. Eu vou tentar rodar o teste assim por ele estar. Então, vamos simular esse erro. Porque é importante vocês verem para vocês não se assustarem. Porque é comum esquecer de mocar algum tipo de Bean na hora que você está apenas fazendo um teste de um Controller. Então, para você não se assustar. E beleza, ele acabou passando porque a gente não injetou. Vamos lá, vamos no nosso Controller e vamos injetar aqui um Beanzinho. Vamos injetar o nosso querido CreateUseCase.

**[06:30]** CreateCategoryUseCase E aí, como uma boa prática, a injeção via Controller. Então, vamos criar aqui o nosso Constructor. ObjectsRequiresNonNull. Ok, então beleza, agora a gente tem uma dependência. Então, agora vamos executar novamente o teste. Porque agora tem uma dependência. E agora sim, ele vai falhar. Porque ele não vai escanear automaticamente aquela dependência. Então, por isso a gente precisa criar um mockBean. Perfeito, como eu falei, então falhou, tá vendo? E o que ele falou aqui de erro? Deixa eu colapsar aqui para vocês enxergarem melhor. Vamos até o final, que é normalmente a parte mais rica da STACK3. Então, noSuchBeanDefinition.

**[07:16]** Ou seja, não encontrou tal definição de Bean. Ele fala, noQualifyingBeanOfType. Então, não encontrou um Bean qualificado do tipo CategoryUseCase. E ele espera um e ele não encontrou. Por quê? Porque esse ArrobaControllerTest e esse ArrobaWebMvctest só injeta Controllers e REST Controllers. Então, o que a gente tem que fazer aqui? private createCategoryUseCase ArrobaMockBean Com o ArrobaMockBean, a gente está falando para o Spring que eu quero que ele crie uma versão deste Bean totalmente mockada, totalmente dummy. E agora sim, se eu rodar de novo o meu teste, ele vai passar, porque agora sim tem um Bean totalmente mockado, para o Spring injetar, tá vendo?

**[08:09]** Passou para o Spring injetar no meu Controller. Então, é isso. Estamos preparados para começar a fazer o nosso primeiro teste, de criação de categoria. Vejo vocês na próxima aula.

---

← [Incluindo a biblioteca springdocs openapi](../m08-api-de-categoria/f330-m08-a03-incluindo-a-biblioteca-springdocs-openapi.md) · [Testes integrados do endpoint de criação de categoria](../m08-api-de-categoria/f330-m08-a05-testes-integrados-do-endpoint-de-criacao-de.md) →
