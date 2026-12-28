---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Repositório"
aula: 3
titulo: "Criando abstração para repositórios em memória"
duracao: "12:08"
status: transcrita
conteudo_id: 11500
video_id: "d1cf4b49-8ffd-412e-b8ed-e4bd769d777f"
temas: []
---

# Criando abstração para repositórios em memória

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Repositório](f344-m05-categoria-repositorio.md)

← [Criando interface para repositórios](../m05-categoria-repositorio/f344-m05-a02-criando-interface-para-repositorios.md) · [Criando erro personalizado para quando a entidade não existir](../m05-categoria-repositorio/f344-m05-a04-criando-erro-personalizado-para-quando-a-entidade.md) →

## Transcrição

**[00:00]** Salve, Devs. Beleza? Continuamos essa saga aqui no nosso CodeFlix, nosso diminuindo catálogo. Na última aula, nós criamos a abstração para os repositórios, o contrato que todo repositório do DDD, no mínimo, deve implementar. A gente viu a importância de se preocupar apenas com o storage, não tem regra de negócio nenhuma ali. E agora a gente vai ver um conceito muito importante, principalmente para testes. Porque quando a gente está falando de testes de unidade, a gente vai chegar ali no caso dos casos de uso, que vão usar esses repositórios, e quando a gente quer testar um caso de uso com teste de unidade. A gente não vai usar banco de dados. E aí ficar simulando o comportamento do repositório é bem complicado, você vai ter que estar fazendo um mock ali.

**[00:46]** Se a gente criar um repositório em memória, que vai ser muito simples, o armazenamento fica todo em memória, a gente pode usar nesses testes de unidade, tanto para os casos de uso, quanto para controllers. Sempre que a gente tiver um teste de unidade, não precisa ficar fazendo um monte de isolamento, já tem uma instância para testes. E às vezes, dependendo do quão específico você for com esses repositórios em memória, você pode até rodar a sua API inteira em memória, para poder fazer algumas avaliações ali. Então, é um recurso bem legal. Vamos criá-lo aqui, então. A gente vai fazer essa criação também de forma genérica, justamente porque vai atender ao repositório em memória, vai atender a todas as entidades aqui também. Então, nesse caso, como é uma implementação de repositório, em questão de organização, ela ficaria aqui na nossa camada de infraestrutura.

**[01:37]** Então, a gente vai chegar aqui e criar uma pasta... Como que eu vou organizar isso aqui? Eu poderia colocar... um DB. E aí, um inMemory. Eu estou só pensando em uma coisa aqui. A gente poderia colocar esse... E aí, um inMemory. Eu estou só pensando em uma coisa aqui. A gente poderia colocar esse inMemory também. Como ele não tem nenhuma dependência de libs também, não estaria errado se a gente colocasse em domêm, tá?

**[02:27]** Vamos criar aqui, então, o nosso inMemory.repository.ts. Então, vai ser uma classe que a gente vai chamar de... inMemoryRepository. E ele vai implementar o IRepository. E o que o IRepository vai exigir que a gente faça aqui? A gente tem dois generics para poder passar ali. A gente não sabe, então, a gente vai replicar os dois generics para cá, para permitir que quem use essa implementação em memória decida quais são os dois generics da entidade e também do objeto de valor. Tá.

**[03:13]** Aí, aqui, o que eu fiz de errado aqui? Vou implementar todos os métodos. Eu implementei tudo certo aqui. O que ele está cheando comigo? Ah, porque eu preciso passar, na verdade, isso aqui para cá também. Isso aqui, na verdade, fica aqui e aqui eu passo somente o E. A interface e o Anti-ID. Que eu uso o alinhado de generic. Eu defino aqui como são os tipos do generic e passo para a minha interface, como é compatível.

**[04:01]** Se eu colocar aqui um string, ele vai falar que não é compatível, que o E precisa ser uma entidade. Tá. A gente vai fazer aqui o armazenamento numa variável comum, que vai ser uma coleção de E, de entidades, que começa com um array vazio e a implementação é muito simples. Então, a gente vai chegar na hora de fazer a inserção aqui. Vamos colocar, a gente recebe aqui um E e eu faço apenas um push. Então, aqui vai ser itens.push. Não tem segredo aqui. Só que aqui vai ter que ser um async para que ele tenha uma promessa. Ah, eu vou fazer um book insert. Vamos ver se o co-pilot.

**[04:47]** O co-pilot está preguiçoso. Então, eu faço um push aqui, passando o rest operator também eu passo todos. Ah, eu quero fazer... Vamos fazer o find-out, que é bem simples. Retorno todos os itens. Aqui também promessa. Aqui a minha entidade. A minha entidade, eu não sei exatamente qual é a entidade. Então, aqui eu continuo mantendo o abstract. Que, na verdade, não é abstract que eu vou continuar mantendo abstract, mas colocando o abstract faz com que eu não seja exigido que eu faça a implementação. Que isso vá lá para quem for herdar de mim.

**[05:35]** Inclusive, isso aqui pode ser até abstract também. Nossa classe não vai ser usada por ninguém. Então, maravilha. Então, aqui está ok. Esses métodos aqui de update, exclusão e findById, eles vão precisar, no final das contas, de sempre consultar uma posição aqui para fazer a operação. Para poder atualizar, excluir ou consultar. Então, nesse caso, eu vou abstrair aqui um método que eu vou chamar de protegido, porque todo mundo quer dar, pode usar. Vou usar um get que eu passo aqui o meu EntityId.

**[06:21]** Que vai ser do tipo EntityId. Vamos sempre usar o generic. E aqui o Vascode não usou. Então, vamos pegar aqui. Esse cara é E, esse aqui é EntityId, e esse aqui também é EntityId. Então, na hora que eu estiver consultando aqui, eu quero pegar um item, fazendo a busca. Aí, aqui que o nosso equals lá do value object vai entrar. Então, aqui eu vou pegar o EntityId. Lembra que a gente criou um EntityId aqui para ter uma forma padrão de pegar o ID da entidade, porque a entidade pode nomear o ID dela como quiser, mas isso aqui vai obrigar sempre ela a expor a entidade dessa forma.

**[07:10]** Então, eu quero pegar a entidade e verificar se o ID da entidade é igual ao que eu estou passando aqui. Então, isso aqui pode retornar um undefined. Então, eu vou fazer assim, se o tipo de item for undefined, então, eu vou retornar NULL se não item, para não retornar undefined aqui. E aqui também é a promessa. Se bem que aqui não precisava nem de ter promessa. Esse método pode ser... Cadê essa forma aqui? Porque os outros, como eles vão ser usados lá para o banco de dados, então, a gente precisaria. Aí, no caso de um findById, bastaria que a gente retornasse o get passando o EntityId.

**[08:02]** Aí, aqui tem que ser o async e o retorno que o e. E aqui eu posso retornar... Até vou colocar uma mudança aqui, que eu posso retornar um NULL. Isso aqui é importante também, porque às vezes eu posso não achar e aqui eu vou retornar um NULL. Antes, eu até gostava de lançar uma exceção, mas eu vou deixar a exceção, não encontrei, tem que lançar uma exceção, essa decisão ser lá dos casos de uso de uma camada mais superior. O repositório não vai interferir nisso, tá? Então, aqui eu só retorno. Para o caso da exclusão, a gente pode ver se a gente tem. Eu poderia, na verdade, precisariamente consultar aqui, né? Se eu fizesse assim, um thisItem.findIndex, onde o id da minha entidade é igual ao que eu estou passando, eu tenho aqui o meu indexFound.

**[09:03]** Se ele for igual a 1, que é o que retorna esse findIndex quando ele não achar, se ele for igual a 1, então, aqui a gente pode retornar um erro. Aqui eu tenho que adequar com NULL. Ou melhor, não é aqui, né? Aqui eu tenho que adequar com NULL. Então, aqui eu tenho que adequar com NULL. Ou melhor, não é aqui, né? Aqui eu estava fazendo o meu delete e fez um erro. Eu nem percebi. Então, deixa eu voltar. Esse carinha aqui como ele estava. Aqui vem o nosso delete. E, caso contrário, a gente faz o splice passando aqui a posição que a gente achou.

**[09:51]** E isso aqui também tem que ser uma promessa. O que ele está chiando aqui com a gente? Será que eu fiz alguma coisa errada aqui? Não, o delete está aqui. Estou passando... Aqui é o endID, ó. Tinha colocado errado na última aula. Agora, sim, está correto. Então, na verdade, esse get... Eu vou deixar ele aqui embaixo para deixar mais organizado. Aqui, a primeira coisa que eu quero ver é se eu consigo achar o meu get. Então, eu vou deixar aqui em baixo. Se eu consigo achar também. Se bem que eu não precisaria do get aqui também, né? Esse get eu coloquei ele aqui de forma separada.

**[10:37]** Eu até imaginei deixar a gente precisar no update também, mas não precisa. Então, eu vou tirar ele daqui. E aqui também a gente pode achar a posição. Então, eu vou usar essa mesma lógica aqui. Só que aqui eu vou passar o endID para a gente poder fazer a comparação. E caso a gente não consiga encontrar, então também a gente faz aqui um item not found, porque aqui é uma operação que eu estou tentando atualizar, não existe, beleza, né? Então, tem que fazer isso. Update. Aí agora, se eu não encontrei, eu vou lançar isso. Caso contrário, a gente atualiza.

**[11:25]** Aqui a atualização direta, eu estou pegando a posição e jogando a nova entidade, né? Maravilha. Então, está aqui a nossa implementação em memória. É mexer apenas com o array que está aqui. E agora, a gente fica pronto aí. Você vai acrescentando outras coisas. Quanto mais você sofisticar esse repositório em memória, mais você vai conseguir abranger os seus testes de unidade que não vão usar o repositório lá do seu banco de dados. Maravilha, pessoal. Então, vamos seguir na nossa saga. É isso aí. E até a próxima.

---

← [Criando interface para repositórios](../m05-categoria-repositorio/f344-m05-a02-criando-interface-para-repositorios.md) · [Criando erro personalizado para quando a entidade não existir](../m05-categoria-repositorio/f344-m05-a04-criando-erro-personalizado-para-quando-a-entidade.md) →
