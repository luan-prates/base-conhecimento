---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 7
titulo: "Implementando notification pattern como um validation handler"
duracao: "07:27"
status: transcrita
conteudo_id: 8341
video_id: "4b97b2a9-0e45-426f-a17f-f70a6e799f15"
temas: []
---

# Implementando notification pattern como um validation handler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Cobrindo com demais cenários de teste o caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a06-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Incluindo a biblioteca vavr](../m04-usecases-categoria/f330-m04-a08-incluindo-a-biblioteca-vavr.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam todos muito bem vindos a mais uma aula. E na aula passada, né, a gente fez toda a cobertura de testes, né, cobrimos o nosso Create Category Use Case com vários testes diferentes. Só que na aula de hoje a gente vai fazer uma coisa diferente, né. Na aula de hoje, a gente vai cobrir um pouquinho sobre o Validation Render que a gente tá declarando aqui, né. Se você for ver, deixa eu colapsar o menu aqui pra ficar mais fácil. Se você for ver, a gente tá usando o Trolls Validation Render, né. Esse cara, ele basicamente pega o primeiro erro que foi feito, o append, e ele lança como uma exception. Mas, é muito comum nesses cenários de cadastro de informação, a gente, né, o API, não lançar o primeiro erro e sim acumular todos os erros pertinentes à validação e devolver todos os erros de uma única vez, né.

**[00:50]** Então, a gente pode fazer isso aqui também e eu vou mostrar pra vocês como fazer utilizando o Notification Pattern, né. Não sei quem conhece, mas ele é um pattern que foi muito falado e muito vendido pelo Martin Fowler, né, um cara muito referência. E esse pattern, né, basicamente a gente acumular os erros dentro de um objeto chamado Notification e devolver ele inteiro pro nosso cliente, né. Então, bom, vamos começar a fazer, né, vamos por a mão na massa. A gente vai fechar aqui o Application, a gente vai trabalhar no Domain dessa vez pra criar o Notification Pattern lá nos Validation Renders, né. Então, aqui a gente tem o Trolls e agora a gente vai ter mais um carinha aqui que é o Notification, tá.

**[01:42]** O Notification, ele vai implementar o Validation Render, então vamos colocar todos os métodos aqui, ok. E aí a gente vai trabalhar um a um, né. Então, o que a gente vai fazer? Primeiro, a gente vai declarar a lista, né. A gente não falou que ele acumula, então ele de alguma maneira precisa ter uma lista de erros aqui, errors. E aí a gente vai construir um construtor, né, um construtor privado, inclusive, para que a gente inicie esse cara, só que ele não vai receber os erros aqui direto. Ou melhor, ele vai receber os erros aqui direto e a gente vai passar esses erros através de um Factory Method chamado Create, cujo retorno é uma instância nova do new Notification passando um new ArrayList, né.

**[02:40]** Então, instanciando a nossa Notification passando uma lista vazia de erros, né, ele começa zerado. Um outro cara que a gente pode criar aqui também para facilitar, né, é já criar um que recebe, né, um erro. Então, Final Error, Unerror. Esse cara, ele já pode começar, ao invés de ser uma lista, ao invés de ser só uma lista vazia, ele já vai passar o Append para cá, né. E aí aqui, ele está como Validation Render, mas ele na verdade retorna ele mesmo, né, então Notification, OK. E aí ele já retorna o Notification com um erro criado, beleza? Então, é mais um facilitador, beleza?

**[03:28]** Agora aqui, os outros métodos, né, então vamos começar a implementar. Então, basicamente diz errors.addUnerror E aí ele retorna ele mesmo. Aqui embaixo, retorna ele mesmo. E diz.errors.addAll, né, então aValidationRender.getErrors É basicamente pegar os erros desse Validator que passou e a gente vai incluir todos no atual. E o terceiro cara, que ele recebe um Validation, que é basicamente um TryCatch, né, então Try, Validate. E aí a gente vai fazer um Catch aqui, né, então primeiro DomainException, e depois a gente vai fazer um Catch mais genérico, que é o de Trouble.

**[04:18]** Então, ele retorna diz, como sempre. Então, se vier um DomainException, diz.errors.addNewError, ou melhor, addEx.getErrors, né. Porque é addAll, porque o DomainException, ele já contém erros dentro dele. E aqui, a gente vai adicionar um erro simples com a mensagem que veio da Exception. Beleza, então esse cara, e aqui o getErrors, né, ele é diz.errors. Então, beleza. Então, a gente já tem uma implementação básica aqui de um NotificationPattern. Esse cara a gente vai começar a usar aqui, né, no nosso caso de uso de categoria.

**[05:05]** Então, aqui a gente pode, ó, importá-lo. Vamos criar, né, ele vai criar um cara vazio. FinalVarNotification, ó, criou um cara vazio. E a gente vai passar esse Notification aqui pro Validate, tá vendo? A gente tá validando esse cara. E aí, o que a gente tem que fazer depois? A gente precisa, if Notification.hasErrors, né, então se ele tiver algum erro, a gente vai fazer alguma coisa aqui, né. Então, a gente vai ter que retornar esse erro. Se não, ele continua pra criação, beleza? Só que pra gente fazer esse return, a gente precisa de um cara, um terceiro cara, que se chama Either, né, que é um padrão, né, a gente chama de monada, ele vem da linguagem, principalmente de linguagens funcionais, tá.

**[06:01]** Ele é um padrão que ele é como se fosse um Optional, né, mas o Optional ele representa algo com valor e algo sem valor. O Either representa algo com sucesso ou algo com erro, né, ele representa um esquerdo e um direito. Então, é uma maneira da gente devolver aqui no Java dois valores, tá. Só que isso a gente vai ver na próxima aula, né, nessa aula a gente viu como implementar o Notification Pattern, né, e a gente implementou e a gente passou pro Validation. Para que vocês possam ver isso funcionando, a gente vai até os nossos testes, CreateCategoryUseCaseTest, principalmente naquele teste que é um cenário de erro, né, esse aqui que ele espera um DomainException, e vamos ver o que vai acontecer aqui, ó.

**[06:49]** Beleza, ele chegou, né, ele vai criar uma categoria, ó, pum, criou uma categoria. A categoria, ela tá inválida, né, ela tá com o nome nulo, mas ele não lançou um Exception, tá vendo? Pra onde que foi então os erros de validação? Veio pra cá. Ó, no nosso NotificationError ele tem um erro, né, NameShouldNotBeNull. Só que como a gente ainda não está fazendo nada com ele, o nosso teste vai quebrar, né, porque ele esperava algo, mas na verdade ele deu um NullPointer aqui. Então, na próxima aula a gente vai implementar esse retorno, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Cobrindo com demais cenários de teste o caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a06-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Incluindo a biblioteca vavr](../m04-usecases-categoria/f330-m04-a08-incluindo-a-biblioteca-vavr.md) →
