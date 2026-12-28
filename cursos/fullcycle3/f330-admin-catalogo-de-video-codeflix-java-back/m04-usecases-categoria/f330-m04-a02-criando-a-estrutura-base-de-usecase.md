---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 2
titulo: "Criando a estrutura base de Usecase"
duracao: "04:35"
status: transcrita
conteudo_id: 8336
video_id: "eb2e27e5-6c5d-4614-97f7-9846c0ff13f5"
temas: []
---

# Criando a estrutura base de Usecase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [A camada de aplicação na arquitetura limpa](../m04-usecases-categoria/f330-m04-a01-a-camada-de-aplicacao-na-arquitetura-limpa.md) · [Importando o mockito para mockar comportamento](../m04-usecases-categoria/f330-m04-a03-importando-o-mockito-para-mockar-comportamento.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam todos muito bem-vindos ao nossa aula de criação da estrutura base para a gente começar a criar os nossos casos de uso, tá? Essa é uma aula rápida e é uma aula onde a gente vai criar a interface use case e a interface unit use case, que no caso a gente não vai utilizar, mas eu vou deixar criado para que a gente possa avançar e começar a criar de fato os casos de uso, certo? Assim como a gente criou a estrutura do DDD aqui no domain, essa estrutura que eu vou criar é uma estrutura base de Kinearchitecture, tá? Precisaria necessariamente ter? Talvez não, mas eu gosto e fica mais semântico, ok? Então vamos lá, eu vou abrir aqui, vou até fechar aqui o módulo de domain, a gente não vai usar ele agora, eu vou expandir o nosso módulo, o Gradle Módulo Application, dentro de source, dentro de main, java, e a gente tem aqui o nosso full package com uma classe dummy aqui, use case.

**[00:59]** O que eu vou fazer? Eu vou converter essa classe para uma classe abstrata, então public abstract class, e eu vou colocar dois parâmetros aqui, o primeiro que é o do in e o segundo que é o do out, com genéricos. Por quê? Porque o nosso caso de uso, por padrão, ele vai entrar alguma coisa e vai sair alguma coisa, né? É sempre que vai ser assim? Não necessariamente, por isso a gente vai criar um outro que não receber os parâmetros, mas na maioria dos casos, sim, a gente recebe alguma coisa e retorna alguma coisa. Então que método o nosso caso de uso vai ter? Ele vai ter um out, porque ele vai retornar aquela saída, e não podemos esquecer dos modificadores de acesso, então public abstract out execute in, e apenas isso, tá?

**[01:58]** E por que que é o execute? Porque por padrão, os casos de uso, na literatura, eles implementam o pattern command, e o pattern command carrega a semântica no nome da classe, o que a classe faz, é um comando, e ele tem um único método público chamado execute, tá? Então é por isso que a gente nomeou execute e a gente criou aqui como use case, e as implementações vão ser createCategoryUseCase, findAllCategoriesUseCase, deleteByIdCategoryUseCase, e assim por diante. Então essa é uma das classes que a gente vai ter, a segunda é essa daqui, UnitUseCase. Então essa UnitUseCase, ela também vai ser uma classe abstrata, e ela não vai receber nada, ela só vai ter um out, então ela vai ter um public abstract out execute, execute, ok.

**[02:58]** Por quê? Porque justamente, porque na verdade ela não vai ter nada, ela vai receber algo, e não vai retornar nada, por isso que é unit, então ela basicamente não tem um retorno algum, tá? Então acontece de a gente ter algum caso de uso que de repente não retorna nada, o correto, o normal é um método sempre retornar algo, porque senão indica que ele é um método que faz algum tipo de side effect, mas como pode acontecer, vamos deixar aqui também pra que a gente tenha esse nosso caso de uso. E o último caso de uso é o seguinte, ele vai se chamar UnaryUseCase, é o melhor, NullaryUseCase, o que esse NullaryUseCase faz?

**[03:53]** Esse é o que eu estava falando que só tem o out, então ele não recebe nada e ele só retorna alguma coisa, tá? Então a gente tem agora as três possibilidades macro aqui, então o caso de uso padrão, que é o que a gente mais vai utilizar, ele recebe alguma coisa e retorna alguma coisa, o caso de uso unit, que ele é um caso de uso void, então ele recebe alguma coisa e não retorna nada, e o caso de uso Nullary, que recebe nada e retorna alguma coisa, tá? Então com essas três classes bases a gente já começa a conseguir construir os nossos casos de uso. Então, te vejo na próxima aula.

---

← [A camada de aplicação na arquitetura limpa](../m04-usecases-categoria/f330-m04-a01-a-camada-de-aplicacao-na-arquitetura-limpa.md) · [Importando o mockito para mockar comportamento](../m04-usecases-categoria/f330-m04-a03-importando-o-mockito-para-mockar-comportamento.md) →
