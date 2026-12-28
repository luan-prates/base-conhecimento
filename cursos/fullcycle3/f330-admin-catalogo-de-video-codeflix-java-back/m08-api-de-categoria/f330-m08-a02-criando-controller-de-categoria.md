---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 2
titulo: "Criando controller de categoria"
duracao: "10:05"
status: transcrita
conteudo_id: 8515
video_id: "06d3f23e-2e13-485b-a88a-bbd683510c06"
temas: []
---

# Criando controller de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Boas-vindas ao módulo](../m08-api-de-categoria/f330-m08-a01-boas-vindas-ao-modulo.md) · [Incluindo a biblioteca springdocs openapi](../m08-api-de-categoria/f330-m08-a03-incluindo-a-biblioteca-springdocs-openapi.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai começar a criar a camadinha da nossa API. Então, vamos aqui abrir a parte de infrastructure, o nosso package, abrir o source, main, java, e a gente vai ter aqui os nossos pacotes dentro do principal. Aqui, deixa eu expandir um pouquinho pra gente ver melhor. Então, aqui a gente tem o package category, que é tudo pertinente à categoria. Configuration, que é tudo pertinente ao framework. E umas classes úteis que a gente usa de suporte. O main, que é onde está a configuração principal. Dentro do infrastructure, a gente vai criar um cara novo chamado API. Esse cara, ele vai conter a declaração das rotas da nossa aplicação.

**[00:49]** Principalmente, como a gente declara rotas individuais, ele vai ter aqui as definições de cada uma das APIs que a gente vai expor. E aí, esse cara vai usar a categoria que vai estar aqui dentro. Show de bola. Então, vamos lá. Vamos criar o primeiro cara. A gente vai criar primeiro uma interface, a chamada category API. Tudo maiúsculo. Show de bola. Dentro de API, tá vendo? Depois, eu vou criar aqui no package API, comand N, eu vou criar um novo package chamado controllers. Bacana. Aqui dentro, dentro de controllers, a gente vai criar um cara chamado category controller. E esse cara, tá vendo como é que ficou aqui a estrutura? Eu vou colapsar pra gente focar no centro da tela.

**[01:36]** Esse cara, ele vai implementar a nossa interface category API. Show de bola? Esse cara aqui, a gente já pode até colocar anotações nele. Então, ele vai ser um REST controller. A gente pode colocar... Agora, a gente vai ter a categoria API, a interface. Vamos definir aqui quais os métodos a nossa API vai expor. E a gente vai colocar aqui também a parte de documentação, com SpringDocs, que vocês vão ver, que a gente vai configurar junto na próxima aula. Vamos fazendo pouco a pouco. Então, o que a gente vai colocar aqui na API? A gente vai colocar aqui, então, request mapping. E aí, a gente vai colocar declarativo. Tanto faz se você começa com barra ou sem barra.

**[02:26]** O Spring entende e vai tratar isso. Então, vamos colocar aqui categories. E aí, a gente começa a definir aqui quais os métodos a gente vai expor. Então, o primeiro deles, ele vai retornar um response entity de interrogação, que é um response entity genérico. Pode ser um response entity com uma resposta de sucesso ou com uma exception, um data model de erro. Então, o primeiro método vai ser o createCategory. E aí, ele vai receber um body aqui, o qual a gente ainda não definiu. Então, a gente vai definir já já. Não se preocupe. Então, qual vai ser a característica, o verbo? Ele vai ser um POST. Então, criação dentro de uma API REST é POST. Ele vai ser um POST.

**[03:14]** Qual vai ser a URL? Não vai ter URL. Então, eu poderia colocar aqui barra, poderia. Mas é a mesma coisa do que eu não colocar nada. E a gente fala aqui que ele consome Application MediaType, Application JSON Value. Ele consome JSON e ele produz MediaType JSON também. Se você entrar aqui, você vai ver esses caras. Eles estão declarados aqui, consumes e produz. Então, é justamente um alias aqui para o RequestMapping. É um shortcut. Essa anotação do PostMapping é apenas um shortcut para o RequestMapping.

**[04:03]** Então, a gente está declarado aqui já que vamos ter o método create. Beleza? Quais outros métodos a gente também vai ter? Então, vamos aqui mostrar o próximo exemplo, que é um método que vai retornar um pagination. E um pagination de um DTO que também ainda não existe. Por enquanto, eu vou deixar Interrogação e vai se chamar ListCategories. E esse cara, ele vai ser um GetMapping. Então, se você também não conhece esse cara, o GetMapping, apenas para ilustrar, ele é a mesma coisa que fazer um RequestMapping com o método que é o método default, Get. Está vendo? Em vez de eu fazer RequestMapping passando o método Get, eu já passo direto o GetMapping.

**[04:50]** Então, é apenas um shortcut. E aqui faltou definir que o nosso responseStatus aqui é que a gente vai retornar um responseEntity. E não precisa, porque a gente vai colocar isso no retorno. Mas, você poderia colocar aqui o responseStatusCreated. Por quê? Porque, por padrão, uma boa prática é quando a gente, ao receber um post, que é um post que cria um recurso, a gente devolveu o statusCreated. Aqui embaixo, por padrão, a gente retorna o quê? Retorna o status OK. Só que, como o OK é o default, a gente não precisa declarar aqui.

**[05:40]** E nesse cara, como a gente está trabalhando com o responseEntity, o status vai lá no responseEntity. Então, a gente também não precisa declarar aqui na nossa API. E o que a gente pode declarar aqui no nosso list? O list vai ter alguns parâmetros, que vai ser o parâmetro que o front-end vai se comunicar com a gente para aplicar a paginação, para aplicar a direção da ordenação e filtrar por algum termo específico. Lembra que a gente disponibilizou essa funcionalidade? Então, como é que a gente vai fazer para receber esses parâmetros? A gente vai fazer o bind dos parâmetros da request aqui para a nossa controller. A gente vai utilizar um cara que é requestParam. Perfeito. E esse requestParam tem algumas propriedades, dentre elas tem o name, qual é o name do parâmetro.

**[06:31]** Então, vamos colocar aqui, por exemplo, search. A gente pode usar o required, por padrão ele é obrigatório, mas a gente pode falar que ele é requiredFalse. Então, o cara não precisa mandar. E se ele é requiredFalse, a gente vai especificar um valor default para ele, caso não venha, porque ele não é obrigatório. E aí a gente vai colocar aqui, então, finalStringSearch. Beleza. O que mais que a gente pode colocar aqui? Então, vou quebrar uma linha, vamos definir outro parâmetro aqui. Então, eu vou duplicar a linha de cima, command-D, para ficar mais fácil. Vou até trazer para cá para vocês enxergarem a linha inteira.

**[07:16]** Então, qual é o próximo parâmetro? O próximo parâmetro seria o page, que ele também não é obrigatório e o defaultValue dele é 0. E aí a gente vai mapear ele aqui como int, int page. Está vendo? Ah, e não tem problema isso aqui ser uma string, e esse cara ser o int, porque depois o próprio string já faz o parse para a gente, não se preocupe. Vamos para o próximo parâmetro, perPage. Então, perPage, mesma coisa. E aí o padrão aqui a gente pode colocar 10. O que mais? Temos o sort. O sort é a propriedade a qual quer ser feita a ordenação. Então, vamos colocar aqui que o padrão seja name, por exemplo. Ele é sort e aqui é uma string. E por último, mas não menos importante, é o direction.

**[08:05]** É o parâmetro de direção. Se é ask, ascendente, ou desk, descendente. E ele vai vir como um dir. Então, beleza. Esses são os parâmetros que a gente precisa aqui. A gente declarou dois caras. Eu declarei esses apenas para mostrar para vocês. Então, agora lá na nossa controller que ele implementa, está vendo? A gente vai ter que colocar esses métodos. E aí aqui a gente vai depois injetar os casos de uso para dar a sequência. Eu fiz isso para mostrar a criação do controller. E aí, por que eu separei entre o controller e a API? Porque colocar essas anotações, somado às anotações da documentação, da SpringDocs, começa a ficar muito poluído. Principalmente se você tem um controller que cresce muito. Então, é interessante a gente separar.

**[08:50]** Deixa as anotações e as definições da API aqui numa interface. E deixa as implementações aqui na controller. Está tudo bem. É bem bacana, é uma boa prática. Aqui a gente não precisa ter barra, recapitulando. Nem aqui nos métodos de dentro, também não precisamos ter por barra. E uma coisa também que é bastante interessante, é que eu particularmente gosto de deixar a String direto aqui. A gente poderia, por exemplo, usar, apenas para vocês verem, a gente poderia usar alguma constante aqui. Então, por exemplo, String rota igual a alguma coisa. A gente poderia usar esse cara aqui e importar, usar a constante.

**[09:38]** Por que que eu particularmente não recomendo? Porque ele fica, por mais que o IntelliJ dê a letra aqui do que é, ele fica difícil de você ver. É melhor você bater o olho na String e saber, ah, é barra, categories, barra não sei o que, barra não sei o que. Vai por mim, a API é muito grande e essas definições com constantes aqui na rota, começam a prejudicar um pouco a legibilidade. Combinado? Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Boas-vindas ao módulo](../m08-api-de-categoria/f330-m08-a01-boas-vindas-ao-modulo.md) · [Incluindo a biblioteca springdocs openapi](../m08-api-de-categoria/f330-m08-a03-incluindo-a-biblioteca-springdocs-openapi.md) →
