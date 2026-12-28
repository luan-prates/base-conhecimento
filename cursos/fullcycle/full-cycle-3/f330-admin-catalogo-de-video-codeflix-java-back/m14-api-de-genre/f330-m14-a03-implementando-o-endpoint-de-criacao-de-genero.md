---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 3
titulo: "Implementando o endpoint de criação de gênero"
duracao: "04:39"
status: transcrita
conteudo_id: 8867
video_id: "d676e280-21ef-4bda-adf4-b1cf20200b66"
temas: []
---

# Implementando o endpoint de criação de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Testes integrados do endpoint de criação de gênero](../m14-api-de-genre/f330-m14-a02-testes-integrados-do-endpoint-de-criacao-de-genero.md) · [Testes integrados do endpoint de get de gênero por id](../m14-api-de-genre/f330-m14-a04-testes-integrados-do-endpoint-de-get-de-genero.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai implementar o handler de criar um gênero lá no nosso gênero controller. Então a gente tem os nossos dois métodos falhando, a gente vai abrir aqui então o nosso GeneraController e vamos começar a implementá-lo aqui. Bom, primeiro de tudo o que a gente tem que fazer? Injetar o caso de uso. Então private final createGeneralUserCase. Legal, vou usar aqui o EdgeConstructorParameter Então a ideia é ao meu favor, ele já fez aqui pra mim tudo o que eu precisava, então vamos começar agora a implementar. Primeiro, igual a gente fez no categoria, vamos fazer aqui também. Então createGeneralCommand with input.name, input.categories, input.active Tá invertido, legal. Então final var a command. Agora a gente tem que tratar isso aqui, então o categories ele pode vir nulo, pode não ser enviado e a gente pode tratar. Então vamos tratar aqui, dessa vez a gente vai sobrescrever o método que retorna ele. Então, lista de string categories, opa, dis.categories, return. Diferente de nulo, dis.categories

**[01:52]** dois pontos, empty list. E a mesma coisa pro active, então vamos fazer aqui, ele vai retornar, ele pode ser um boolean primitivo mesmo, active, na verdade é isActive return active, diferente de nulo, então disActive, dois pontos, true. E aí pro true por padrão. Ou seja, aqui a gente, na hora de chamar esse cara a gente já vai cair no handler e ele já vai trazer bonitinho pra não retornar nulo, a mesma coisa pro categories, então ele já vai retornar aqui uma lista vazia ao invés de algo como o nulo. Então a gente trata o nullable logo na raiz do problema. Então depois a gente vai chamar o createUseCase com o comando, beleza, ele vai retornar um output, e dessa vez a gente simplesmente vai retornar um responseEnt.created passando a URI, então, //generals mais output.id e vamos retornar o body sendo o próprio output. Então tá vendo que aqui ficou mais fácil, abre aspas tá, mais fácil? É porque a gente não está lidando com o either, se a gente abriu o do categoria vocês vão poder ver o que eu estou dizendo. Então aqui é o de categoria, aqui a gente teve que lidar com o either, e usar o fold, tá vendo ele? O useCase

**[03:35]** retorna um either, que pode ser ou esquerdo ou direito, e a gente usa o fold pra passar o onError ou o onSuccess. Como no do gênero a gente não tá tratando com either e sim com NotificationException, não precisamos nos preocupar com isso, ele vai retornar uma exceção se der algum problema e ele vai sair daqui e cair direto no nosso GlobalExceptionHandler, aonde a gente não tem aqui uma exception específica, mas a gente tem o DomainException e o NotificationException extended, cara. Então é basicamente isso, por isso que é mais fácil. Vamos lá no nosso teste então, pra ver se agora eles estão passando corretamente, vamos deixar até aqui em primeiro mesmo, a gente executa a classe inteira, já temos a nossa implementação, o create é bastante simples, vamos ver, e excelente. Então os dois métodos passaram, o cenário feliz e o cenário triste.

**[04:35]** Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de criação de gênero](../m14-api-de-genre/f330-m14-a02-testes-integrados-do-endpoint-de-criacao-de-genero.md) · [Testes integrados do endpoint de get de gênero por id](../m14-api-de-genre/f330-m14-a04-testes-integrados-do-endpoint-de-get-de-genero.md) →
