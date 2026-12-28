---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de genre"
aula: 2
titulo: "Criando dsl para os mocks e2e"
duracao: "07:46"
status: transcrita
conteudo_id: 8947
video_id: "e2d9980e-efab-4c2e-a9c7-f8b24696bcbf"
temas: []
---

# Criando dsl para os mocks e2e

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de genre](f330-m15-testes-e2e-de-genre.md)

← [Testes e2e da criação de gênero](../m15-testes-e2e-de-genre/f330-m15-a01-testes-e2e-da-criacao-de-genero.md) · [Utilizando a dsl para os testes e2e de categoria](../m15-testes-e2e-de-genre/f330-m15-a03-utilizando-a-dsl-para-os-testes-e2e-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai criar uma, abre aspas, DSL pra conter em um único lugar todos os testes que vão nos ajudar a criar mocs pros nossos testes end-to-end. Então, bora lá. O que a gente vai fazer? Eu vou expandir aqui a área de projeto, tá vendo que a gente tem duas pastinhas aqui dentro de end-to-end, a de categoria e a de gênero. Eu vou criar uma interface fora dessas duas, dentro de end-to-end. Então, vamos lá. Vamos comand-n aqui, Java Class, eu vou selecionar interface e a gente vai criar um novo cara que vai se chamar MocDSL. Legal. Beleza. Aqui, o que a gente vai colocar? A gente vai colocar um métodozinho helper pra gente recuperar uma instância do MocMVC. Então, get MocMVC. Beleza. Ou então, apenas pra simplificar, pode ser MVC, não tem problema. É mais fluente. Então, essa interface, quem vai implementar ela, vai ser todos os caras end-to-end teste. Então, gênero e categoria. Porque daí, através dessa interface, eles vão poder utilizar os métodos helpers que ela expõe, que vai ser aqueles métodos BDD que a gente já andou criando.

**[01:33]** Então, vamos lá. Vamos começar trazendo os given primeiro. Então, eu vou copiar aqui o given, vou colar aqui, tá vendo? E a gente vai começar a ajustá-lo junto. Então, vamos lá. Given e category. Primeiro de tudo, eu vou fazer o seguinte, eu vou mudar o nome pra apenas given, porque esse vai ser um método genérico pra gente reutilizar e por isso ele vai ser privado. Então, ele não recebe a name, ele recebe apenas o URL, que é o que vai ser utilizado aqui. E ele não recebe descrição, ele recebe um object, que vai ser o body, que vai ser enviado aqui pela requisição.

**[02:20]** E a gente também não vai instanciar. Aqui, diz MDC, mas não como acessando uma propriedade, sim um método, que foi aquele que a gente criou aqui em cima. E esse cara, ele vai fazer o replace de %s.formatted passando a URL. Vai basicamente ficar categories barra, e a gente vai fazer o replace desse cara aqui. E a gente vai retornar apenas uma string. Então, vai ser retornada a string genérica capturada aqui. Beleza, então temos o método genérico. Agora eu vou passar o category. Então, eu vou passar ele pra cá. Ele vai ser default, um modificador default, pra ser acessado de fora. Given a category, ele vai receber essas propriedades, a qual ele já funciona assim hoje. E aí a diferença é que ao invés de fazer tudo isso aqui na mão, a gente vai basicamente chamar diz.given, passando a URL aqui. Então, essa URL. Passando também esse aRequestBody. E aí esse cara vai ter este valor aqui, actualID, que a gente vai passar para o categoria id ali. Tá vendo? Então, a gente começa a reutilizar mais as coisas. Então, a gente está gerando o RequestBody aqui e passando pra lá. Eu vou até colocar aqui, só pra ficar... Não, na

**[04:00]** verdade, vamos deixar separadinho mesmo. Você pode colocar junto, mas eu vou deixar separado mais por conta da clareza pros alunos. Então, beleza. Agora, o que a gente pode fazer? A gente pode fazer o do... Aqui, o do gênero também. Afinal de contas, vai ser a mesma ideia. A gente tem o given aCategory e agora vai ter o given aGenera. Então, daqui ele vai ter os parâmetros que ele já recebe hoje. Beleza. O mapTo ficou aqui, então eu vou passar pra lá também. Vou passar pra cá. Vou deixar ele aqui em cima, porque esse aqui eu vou deixar como default, pra ele poder ser utilizado. Não tem problema. Given aGeneral. Então, instanciou o RequestBody. Eu vou copiar esse cara aqui pra cá. Então, vai ser barra General com RequestBody e depois o resto eu só vou apagar, que vai retornar o GeneralId aqui. Bacana? Então, agora, como que a gente usa essa DSL lá? Vamos copiar aqui o nome dela, né? Simplesmente. A gente vai vir aqui na classe e vai utilizar. E como se fosse uma interface normal, a gente vai falar, ó, ImplementsMockDSL.

**[05:12]** Ele vai reclamar porque, lembra, a gente tem um método aqui que precisa ser sobrescrito, né? Então, vamos sobrescrever, né? Implementar esse MVC. Eu vou mover ele lá pra cima, tá? Vou mover aqui pra antes do primeiro teste. Ele vai retornar quem? Dis.mvc, né? Obviamente, o MVC é injetado pelo Spring aqui. E aí, pronto. A gente já consegue usar qualquer método aqui da nossa interface, porque quando esse método chamar Dis.mvc, vai ser essa implementação aqui que vai retornar o cara injetado pelo Spring. Genial, não? Bacana. Então, agora, a gente não precisa mais desse cara, nem desse cara e nem desse cara. A gente simplesmente apaga e o nosso código continua funcionando, porque agora esses métodos estão vindo deste MockDSL que a gente criou aqui em cima.

**[06:07]** E aí, curtiu? Show de bola, né? Então, vamos fazer a mesma coisa aqui pro categoria. Vamos lá em cima, fala que ele implementa MockDSL. A gente vai implementar da mesma forma que fizemos pro gênero, né? Então, esse cara eu vou copiar e vou levar lá pra cima. Beleza. E a gente vai retornar .mvc aqui. E aí, agora, lá embaixo, no given, cadê? Aqui, a gente não precisa mais desse cara. A gente simplesmente apaga ele e é isso. Agora eu vou rodar, então, aqui os nossos testes. Vou rodar todos os testes dentro de end-to-end, né? Então, tanto de categoria quanto de gênero, pra garantir que está funcionando como o esperado. Então, bora lá.

**[07:04]** Esses testes de end-to-end, eles demoram bastante, né? Enquanto isso, vamos ver aqui. MockDSL, a gente já passou o given. E aí, conforme a gente vai fazendo os próximos testes, né? Que foi precisando dos outros, a gente vai passando um por um em cada aula, né? Então, todos os testes de categoria já passaram, o que é um excelente sinal, né? Porque a gente também passou o given de categoria. Então, agora, esperando terminar o do gênero, mas que também vai passar. Excelente. Então, os nossos dois métodos também passaram. Bom, espero que vocês tenham gostado mais dessa aula. Vejo vocês na próxima aula.

---

← [Testes e2e da criação de gênero](../m15-testes-e2e-de-genre/f330-m15-a01-testes-e2e-da-criacao-de-genero.md) · [Utilizando a dsl para os testes e2e de categoria](../m15-testes-e2e-de-genre/f330-m15-a03-utilizando-a-dsl-para-os-testes-e2e-de-categoria.md) →
