---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 3
titulo: "Criando os testes da entidade de genre"
duracao: "07:08"
status: transcrita
conteudo_id: 11419
video_id: "7f781200-c29e-49f7-8b46-4b1dd06e5090"
temas: []
---

# Criando os testes da entidade de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criando a entidade de genre](../m15-genre/f339-m15-a02-criando-a-entidade-de-genre.md) · [Criar validação do tipo dos itens do array](../m15-genre/f339-m15-a04-criar-validacao-do-tipo-dos-itens-do-array.md) →

## Transcrição

**[00:00]** Então, agora que a nossa entidade está pronta, o que a gente vai fazer? A gente vai trabalhar nossos testes agora e deixar ele redondinho. Então, a primeira coisa que a gente vai fazer aqui, a gente já tem aqui o nosso BeforeEach, ou seja, a gente vai rodar cada teste que a gente tem aqui. A gente pode deixar com teste, com each, tanto faz, é a mesma coisa. Mas eu vou deixar com each para ficar diferente. Quando a gente rodar cada teste, ele cria uma nova entidade, passando a única informação que é realmente obrigatória, que é no caso o name. Com isso, é uma base desse objeto aqui para a gente testar. Então, o primeiro que a gente vai fazer é testar aqui os nossos getters e setters e todas as propriedades do nosso construtor. Então, a gente espera que ele tenha um id, o name, no caso não tem description, a gente tem nesse caso as nossas categorias de id.

**[00:47]** Então, eu vou corrigir isso, beleza? Então, a gente tem isso aqui. Verifica aqui que o nome não pode ser null, ele precisa ser string, o valor precisa ser teste, que é o valor de fogo que a gente inseriu aqui, beleza? Para verificar se a gente está tornando o valor correto. No padrão correto, se eu retorno com QML case, eu mudo o tipo dele, ele vai dar erro. Nosso description não posso ter, no caso a gente vai validar agora as categorias id. Então, se eu tenho que acessar as categorias id, eu devia ter até um getter para acessar as categorias. Aqui não pode ser null, e eu ainda poderia, por exemplo, verificar só o array. Beleza? Eu ativo a mesma coisa, que é o valor default, tem que ser ativo por default, o createAt e o date. Perfeito.

**[01:37]** Então, esse aqui é o nosso primeiro teste, nossas primeiras instruções. Nesse segundo teste aqui, a gente está criando uma data, não precisa passar description. Eu vou passar, então, o nosso categoria id. Assim é bom. Nunca precisa ser um array de uuids. Então, eu posso passar aqui um array, e nesse array, um dos valores dele pode ser um nil, uuid, que eu posso gerar pelo nosso objeto de valor. Como é que a gente gera aqui mesmo? Então, uuid random, ele vai gerar um novo uuid para a gente. Então, eu posso copiar aqui, só para ter alguma coisa. Perfeito? Então, estou passando um único uuid, eu posso ter mais ou menos esse valor aqui, que eu posso comparar depois.

**[02:23]** Então, aqui, uuid, recebe, aí eu passo esse uuid aqui, sendo um uuid da categoria. Beleza? Aqui, a gente não vai validar o description, na realidade, agora a gente valida o nosso categoria id. Ele não pode ser nul, ele precisa ser um array. Aqui, na realidade, eu vou validar esse array, não precisa validar esse array, eu posso sim, porque eu estou validando a propriedade, o atributo. Então, eu vou validar esse array. Não precisa validar esse array, eu posso sim, porque eu estou validando a propriedade, o atributo. Agora, aqui, eu estou validando esse array, e não precisa validar de novo esse array, porque eu, em cima, já validei. O que eu posso validar?

**[03:09]** Posso validar se o array não é vazio, posso validificar, por exemplo, a quantidade de itens, tem várias validações que a gente pode fazer. Então, por exemplo, eu posso pegar aqui o nosso id no categoria id, fazer um count, por exemplo. Quanto que tem que ser? Tem que ser um. O bi, vamos passar aqui, simplesmente, eu vou verificar se a quantidade de itens do nosso array é igual a um. Se eu tivesse passado dois id ali, teria que ser dois. Description não precisa validar, porque não existe propriedade, categoria, beleza. Proibitoria está certa. E, ok, vamos rodar esse teste daqui, depois a gente roda os outros. Então, eu vou dar um alt j aqui, vou rodar só esse, e passou. Perfeito. Então, vamos para o nosso próximo.

**[03:54]** As propriedades da nossa entidade estão perfeitas, está validando tudo bonitinho, exatamente como tem que ser. Aqui está validando o id, id field, verificando que ele tem que ser string, não pode ser null, verificando se ele é uma instância do nosso objeto de valor, beleza. Acho que esse teste aqui também está certo. Ele já tem que passar também, vou dar um alt j aqui, passou também, perfeito. Vamos para o próximo. Aqui ele tem que relacionar exception to true, exception if name is invalid, minimum characters. Então, a gente está passando aqui a quantidade de dois caracteres, tem que relacionar exception. Então, aqui eu espero que passe também. Passou. No segundo caso, a gente está, a gente utilizou uma factor, a gente tem esse carinha aqui, isso é factor, a gente tem um faker, factor create, ele cria 400 caracteres, e a gente está passando muitos caracteres, então a gente tem que dar um exception também.

**[04:51]** Perfeito. Então, está validando. O que mais? Esse aqui tem que dar um exception. No caso, aqui a gente está passando para o nosso categoria. Então, esse teste aqui não precisa, para description. Description não precisa validar. Aqui a gente está validando a questão do ativar o general, o activate, passou também. O deactivate, esse cara aqui não é disable, ele é deactivate. Aqui deactivate. Perfeito. Então, se eu rodo, passou também. Aqui é o de update, o update a gente não precisa passar description, a gente cria um nome. Beleza?

**[05:37]** Eu nem preciso passar esse nome aqui, porque eu posso utilizar o próprio general que a gente tem lá em cima. Porque o nome default dele é teste. Então, eu posso aqui, um, disgenera, update, vou passar um novo nome. Aí aqui agora eu pego o nosso disgenera name, vamos ter que criar uma nova instância. O novo nome tem que ser updated. Aí o segundo teste que eu nem preciso mais. Eu poderia até fazer aqui um expect, que antes, que eu terá, eu pego o nome, seja teste, que é o valor default. Depois que eu altero, tem que ser update name.

**[06:22]** Update, passou também. Então aqui, eu passo o nome de teste, não preciso novamente fazer isso aqui, porque posso pegar o outro de cima. Posso aqui um disgenera, update, e eu vou passar o nome em válido. A quantidade de características em válido, então ele já vai dar um except. Perfeito. Então, se eu rodo agora todos os nossos testes, então está passando com sucesso. Demorou um pouquinho aqui para eu rodar todos, mas, enfim, passou todos os nossos testes, e é exatamente isso que a gente precisa. Então, um grande abraço, e até a nossa próxima aula.

---

← [Criando a entidade de genre](../m15-genre/f339-m15-a02-criando-a-entidade-de-genre.md) · [Criar validação do tipo dos itens do array](../m15-genre/f339-m15-a04-criar-validacao-do-tipo-dos-itens-do-array.md) →
