---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 5
titulo: "Testes do caso de uso de persistência categoria"
duracao: "08:04"
status: transcrita
conteudo_id: 10892
video_id: "eb1d4bb0-c5b3-4c39-83e8-1e7451cb34ba"
temas: []
---

# Testes do caso de uso de persistência categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Criando a interface do gateway de categoria](../m04-agregado-de-categoria/f334-m04-a04-criando-a-interface-do-gateway-de-categoria.md) · [Criando o caso de uso de persistência categoria](../m04-agregado-de-categoria/f334-m04-a06-criando-o-caso-de-uso-de-persistencia-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai começar os use cases de categoria, como eu havia falado. Então vamos lá, vamos abrir aqui a parte de use cases, ou melhor, vamos começar com o TBD. A gente estava fazendo isso, vamos continuar com essa prática, então, Application Category, vamos inserir aqui, vamos inserir na verdade um dummy class, só pra ele não mergear os pacotes depois, depois a gente corrige aqui. Package Save, Package List e Package Delete, a gente vai trabalhar com esses três principais pacotes aqui.

**[00:55]** Save, vamos lá, Save Category Use Case Test, Extend, Use Case Test, ah tá, só um detalhe, é o seguinte, o Moquito, ele já tem implementação de BeforeEach, que ele já faz a limpeza dos mocs pra gente, então a gente não precisa mais fazer isso aqui na mão, tá vendo, vamos deixar para o Moquito fazer isso automaticamente.

**[01:42]** Então quem que a gente vai injetar aqui, Save Category Use Case, ele vai ter o InjectMocs, beleza, Private, quem que a gente vai mocar, Category Gateway, vai trabalhar com o mocs aqui. Então vamos começar, Given Valid Category, when calls Save should persisted, então, teste super feliz, nada de muito segredo aqui, o que seria esse teste aqui, Given, When, Then, então a gente vai ter basicamente uma categoria, a gente vai passar essa categoria para ser persistida e a gente espera que ela seja persistida, porque a gente passou uma categoria válida, então vamos lá, fixture.categories.aulas, final var a category, when diz .useCase.execute, passando a Category, a gente deveria esperar que, ah tá, tem uma outra coisa aqui que a gente pode mocar, então Moquito.doNothing, ou melhor, como a gente está trabalhando

**[03:28]** aqui com o Gateway, o Save, ele retorna a categoria, a gente vai precisar Moquito, vamos usar o when mesmo, que a gente está usando o arroba moc, Category Gateway.save.n, then answer returns first arg, aí garoto, então é o seguinte, quando ele executar essa chamada Save, ele vai retornar o primeiro argumento passado, independente de call for, vamos chamar execute aqui, e a gente vai verificar, verify do Moquito, tá vendo, Category Gateway, times 1, Save, EQ, a Category, então a gente vai verificar aqui o que foi passado, de fato foi essa categoria aqui, beleza, testizão super simples, vamos fazer um cenário infeliz agora, só pra garantir, então given invalid name when call save should return error, então é o seguinte, a gente vai usar esse cara aqui direto, vamos copiar só esse carinha aqui ó, beleza, vamos trazer pra cá, e aí aqui a parte do nome, a gente vai colocar o nome vazio, como se tivesse vindo algum erro, aí Category, ele nem deveria chegar

**[05:13]** no Save, então nem vamos colocar isso aqui, execute, beleza, aqui a gente vai esperar o que, assertions, assert throws, domain exception, e isso aqui, static import, beleza, então Ctrl Alt O pra organizar os imports, Ctrl Alt L pra formatar as linhas, a gente vai esperar que ele não tenha nenhuma interação com o Save, e a gente vai esperar que seja lançado essa exceção aqui, actual error, e a gente também pode aqui no Dem colocar mais algumas coisas, então por exemplo, assert equals, expected message, actual errors.get 0.message, final var, expected error, error, vamos copiar o erro aqui da categoria, cadê ela? Name, e expected error count, e aqui vamos Shift F6, error message, error count de 1. Reparem que muitas vezes, assim como no último módulo que a gente fez junto,

**[06:56]** eu sempre vou falando os comandinhos que eu estou executando pra vocês irem pegando, né, é super importante vocês dominarem a IDE a qual estão trabalhando, pra um ganho de produtividade imenso, né, e eu tô falando os comandinhos porque a gente começou com o Mac e eu falava os comandos do Mac, depois a gente foi pro Windows, agora a gente tá no Linux, né, o Linux é bem parecido com o do Windows no real, mas é importante ressaltar. Fizemos um testezinho aqui, bobo de nome, vamos fazer também um testezinho de IDE, vou usar o de cima aqui mesmo, a gente vai passar aqui um empty ID, um nome, vamos passar aqui aulas, e aí ele vai dar o ID aqui, beleza. Então, já temos os três testes, obviamente ele vai quebrar porque a gente ainda não tem as implementações, começamos com o TDD, e aí na próxima aula a gente traz a implementação. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a interface do gateway de categoria](../m04-agregado-de-categoria/f334-m04-a04-criando-a-interface-do-gateway-de-categoria.md) · [Criando o caso de uso de persistência categoria](../m04-agregado-de-categoria/f334-m04-a06-criando-o-caso-de-uso-de-persistencia-categoria.md) →
