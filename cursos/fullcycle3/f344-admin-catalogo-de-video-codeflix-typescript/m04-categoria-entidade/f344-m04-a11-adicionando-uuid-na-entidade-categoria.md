---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 11
titulo: "Adicionando uuid na entidade Categoria"
duracao: "08:45"
status: transcrita
conteudo_id: 11485
video_id: "e04465a3-cb77-43df-8957-ca867662ae4c"
temas: []
---

# Adicionando uuid na entidade Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Criando objeto de valor para uuid](../m04-categoria-entidade/f344-m04-a10-criando-objeto-de-valor-para-uuid.md) · [Sobre validação de entidades](../m04-categoria-entidade/f344-m04-a12-sobre-validacao-de-entidades.md) →

## Transcrição

**[00:00]** Continuando essa saga aqui no nosso CodeFlix, nós estamos vindo do catálogo, agora nós temos o nosso objeto de valor UID, ele vai servir como o UID para as nossas entidades, o nosso candidato para todas elas é esse UID, e a gente vai usar ali na categoria e também concluir aquele teste da categoria ali em relação à categoria UID, porque a gente deixou sempre ele como indefinido, então bora lá fazer essa questão, então o nosso, nossa categoria aqui, eu vou abrir ela, a gente vai receber aqui no nosso construtor o UUID, então aqui também é um objeto de valor, agora faz mais sentido nessa categoria UID ter toda essa estrutura, então aqui nós temos o comportamento, como ele não é obrigatório, justamente para que a gente possa fazer a criação de um novo, então posso fazer um new, se você quiser criar um UUID create também, um método estático aqui para poder fazer a criação também pode, é uma outra abordagem que torna também aqui inclusive a legibilidade interessante, então ele vai criar ou vai aceitar, aí está vendo a diferença da criação?

**[01:25]** Na criação de uma categoria eu não tenho o usuário informando o UUID, eu não tenho esse ID, então a criação ela é diferente de construir esse objeto, aqui embaixo agora, na hora que a gente vai fazer o toJSON, eu quero sempre pegar as informações de forma pura, então eu não quero que o objeto de valor venha para cá, eu quero somente o valor deles, se fosse algo composto, pegaria ali um objeto mais simples, a gente está querendo converter ali para o toJSON para ter o mínimo de interferência da modelagem, as vezes só serve para poder serializar, para poder fazer outras coisas, agora vamos fazer aqui a mudança nos nossos testes, que já quebrou aqui, isso que é o legal, que agora vamos rodar aqui menos menos watch, ele vai mostrar uma série de erros, então aqui a gente está colocando sempre undefined, ele está falando ali que a gente tem esse objeto, que no final das contas o objeto de valor, se você for ver, é um objeto com ID, ele vai sempre quebrar dessa forma, sempre quebrando, então vamos consertar, na hora que eu gero essa categoria aqui dessa forma, eu não sei exatamente qual o UUID foi gerado, então o que me interessa é se gerou um UUID, então a gente pode ver se a instância é um UUID, beleza, aonde mais

**[03:11]** quebrou aqui, aqui também vai ser a mesma história, a gente coloca a mesma coisa, aonde mais que ele quebrou, aqui também a mesma coisa, aqui na hora da criação do comando também a mesma história, vou criar com a descrição, a gente coloca repete mais uma vez, aqui também deu erro, daqui para baixo a gente não tem que mexer, lembra do comentário que eu deixei aqui na aula, justamente para que a gente possa fazer aqui esse teste com o categoria ID, então vamos fazer aqui, vou criar, vamos fazer aqui com o teste it, colocar assim, switch de categoria ID field, aí eu posso criar aqui um arrange, uma coleção de dados que eu quero testar, vai ser um array, aí sempre vou passar isso aqui para o construtor da minha categoria, para a gente poder fazer um teste desse categoria ID, então quero passar o ID como NULL, para ver se ele cria, eu quero passar o ID como undefined, para ver se ele cria também, e quero passar o ID como 1.000, e o UID, imagina que a gente está reidratando essa entidade, então poderia fazer aqui um arrange for it e tal, isso aqui

**[04:56]** geraria os testes, fazer um expect aqui, geraria as aferções de forma sequencial, lembra que o teste it a gente consegue fazer de forma paralela, ou seja, se eu tiver 10, eles vão ser executados ao mesmo tempo, então posso fazer um teste .it passando o meu arrange, aí eu falo assim, should be, se eu passar, aí que está aqui a questão, ID igual, porcentagem J, isso aqui vai ficar interessante, então recebo aqui o ID, isso aqui vai ser a minha error function, a gente vai criar a nossa categoria, o intuito é sempre que a gente passe o nome, aqui pelo menos, e vou passar o ID também, vamos colocar até aqui de category ID, para evitar de ficar trabalhando com o ID, e aqui também a gente coloca, beleza,

**[06:43]** então na hora que ele fizer essa criação aqui, eu vou colocar um N, porque ele tem tipos aqui que ele não vai aceitar, ele não é facultativo ali, justamente vai permitir que a gente passe o N undefined, então a gente vai fazer um expect, categoria ID, precisa ser a instância de UUID, passou, a gente conseguiu reverter tudo, e aquele J, ele vai ser realizar um objeto complexo, então olha que interessante que a gente está passando aqui né, a descrição fica bem legal do que está sendo realmente passado, show de bola, o legal desse tipo de teste é justamente aquilo que eu já mostrei, que a gente consegue aquela separação, eu executo somente um arrange específico, e se eu executar todos, ele executa sempre de modo paralelo, já é um comportamento inerente do Jest, que inclusive tem um oscilado aqui, depois a gente vai ver, mas aqui tem uma coisa que eu não fiquei satisfeito, eu quero ver aqui se o meu categoria ID, ou uma instância, só para condensar um comportamento aqui, eu quero ver se os dois são iguais, só para poder consolidar, porque aqui a gente está testando de fato, se esse valor está armazenado na variável,

**[08:24]** apenas para poder concluir essa parte aqui, então fechamos essa parte, agora nós temos um ID, se a gente quiser salvar essa entidade aqui no banco de dados, já está plenamente preparada, maravilha pessoal, então vamos continuar na nossa saga, é isso aí, e até a próxima.

---

← [Criando objeto de valor para uuid](../m04-categoria-entidade/f344-m04-a10-criando-objeto-de-valor-para-uuid.md) · [Sobre validação de entidades](../m04-categoria-entidade/f344-m04-a12-sobre-validacao-de-entidades.md) →
