---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Casos de uso"
aula: 6
titulo: "Consolidando testes da validação de ids da categoria e do use case de criação de genre"
duracao: "14:40"
status: transcrita
conteudo_id: 11899
video_id: "301a01ce-2694-440a-8b5c-d7e16b669e90"
temas: []
---

# Consolidando testes da validação de ids da categoria e do use case de criação de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Casos de uso](f344-m17-genre-casos-de-uso.md)

← [Criando validação da existência de categoria no banco de dados](../m17-genre-casos-de-uso/f344-m17-a05-criando-validacao-da-existencia-de-categoria-no.md) · [Criando caso de uso de atualização de genre](../m17-genre-casos-de-uso/f344-m17-a07-criando-caso-de-uso-de-atualizacao-de-genre.md) →

## Transcrição

**[00:00]** Talvez, beleza? Continuamos essa taga aqui no nosso CodeFlix, nós adivinhamos o catálogo. Na última aula, nós criamos a validação dos IDs de categoria, se eles existem no banco de dados. E a gente vai terminar essa lógica toda testando ali, verificando se os testes estão ok e tudo mais. E eu quero ponderar uma coisa em relação ao Unit of Work também, que várias coisas que estavam acontecendo na última aula, eu reservei essa aula para a gente poder fazer essa finalização, tá? Então, bora lá. Primeira coisa que, inclusive, eu copiei na última aula, do que eu já tenho aqui, é a questão da validação desse novo validator, que aqui eu estou fazendo uma validação, eu não estou preocupado com o método lá do repositório, eu fiz o teste de unidade, porque o repositório está validado.

**[00:54]** Então, o teste unitário já é o essencial aqui, eu posso colocar um teste de integração com repositório de integração, mas aí eu já tenho o repositório em memória, já serve para a gente poder testar. Depois, a gente vai acabar criando o Unit of Work em memória, mas não agora, a gente não precisa dele agora, na verdade. Mas, por causa que nós vamos ter os testes de unidade nos casos de uso, eles não vão começar a receber Unit of Work, então, a gente precisa de ter um Unit of Work em memória para testar ele de forma unitária. Mas está aqui a validação sem a dependência, não tem mais nenhum erro, então, aqui, ao longo dos métodos, nós vamos criar um repositório em memória, passo para o validador, aí eu quero ver se ele vai, na verdade, isso aqui não vai nem ser um Throw Error, se ele precisa retornar, o que eu fiz aqui?

**[01:58]** Eu não estou avaliando o erro. Aqui, no final das contas, quando a gente faz o Validate, eu estou só avaliando se tem o Not Found, o bonitinho ali, se ele retorna, não o Ant Validation Error, se ele retorna... Many Not Found Error quando a categoria Not Exists. Deveria ser Storage, né?

**[02:44]** Agora que eu estou olhando esse nome, eu vou mudar esse nome, pessoal, justamente porque eu estava querendo pensar na hora que você vai fazendo coisas, né? Acho que vou chamar de Storage, porque eu estou olhando, na verdade, o erro que eu fiz aqui, que é o Validate Error. Então, aqui, no final das contas, eu vou fazer o Validate Error, acho que vou chamar de Storage, porque eu estou olhando, na verdade, o repositório é apenas um e-mail. Então, vou chamar aqui de Storage. Aqui também.

**[03:37]** Beleza. Deixa eu fechar todos os arquivos aqui. Aí eu abro de volta. E aqui a gente muda. E aí tem o caso de uso, que eu tenho que fazer o ajuste aqui, né? Então, pronto. Aqui é o que o Bob fala, né? Nomes, eles são transitórios. Se você encontrar um nome melhor, fácil. Então, aqui eu tenho já o teste, que inclusive já passou, porque a minha extensão do VS Code já está mostrando ali.

**[04:22]** Então, sempre a gente vai passando. Então, eu quero, inclusive, no teste de unidade, fazer o To Have Been Called Times, para saber o número de vezes que ele foi chamado, lá o Existence. Só para poder consolidar, mas sempre é passando ali os IDs. Ah, eu quero verificar aqui os erros, e o que eu tenho. E aqui ver se ele retorna a listinha correta. Porque os erros aqui tem que ser nu. E aqui o Categories ID tem que ser nu. Que é a questão do ID. Então, ótimo. Isso aqui já está feito. Então, vou fechar aqui, vou fechar aqui. Então, temos o nosso caso de uso agora.

**[05:08]** Vamos dar uma olhadinha no teste. Eu tenho o teste de unidade, que eu tenho que é o fake aqui. Por enquanto, a gente não vai precisar de... Ah, se bem que eu vou precisar do fake sim, por causa dos testes. Porque a gente vai precisar de um detalhe mais à frente, mas de qualquer forma, eu vou precisar desse fake. Aqui no repositório em memória, por enquanto, não. Aqui também não, mas eu vou precisar desse fake na hora de passar a dependência aqui, né? Porque eu tenho IonTfork, repositório de gênero, repositório de categoria, e o nosso validator aqui, né?

**[05:54]** Que inclusive eu tenho que reimportar ele. Categories, id, exists in storage. E aí? Tá. Então, aqui tem que ser a classe e aqui vem o nosso fake. Esse fake aqui também, eu não estou preocupado com nada sofisticado. A gente poderia até ficar fazendo aqui algoritmos e mais algoritmos pra poder brincar com essa implementação do IonTfork em memória.

**[06:45]** Deixa eu pegar aqui a parte de infra. Tenho aqui em memória. Tá. Nós já temos aqui o repositório de memória, vou criar o fake unit of work em memory ponto test. Aí vai ser aqui apenas a classe que vai implementar a interface. Eu não estou fazendo nenhuma implementação, mas isso aqui depois que vai ser o extremamente necessário, mas eu vou retirar normalmente depois a gente volta acrescentar. Aí aqui vai exigir que eu trabalhe com a promessa, aqui a promessa também.

**[07:41]** Tá. E aqui eu vou tirar isso aqui por enquanto e isso aqui também. Então eu tenho apenas a implementação aqui fake, que dá até pra gente poder fazer o mock ali, fazer o spy e verificar o que está sendo chamado e o que não está sendo. Então aqui eu passo ele, estou fazendo o teste de unidade, vamos salvar aqui novamente. Ele passou todos os testes, exceto esse aqui. Aqui ele está fazendo a validação, vai ter que passar um UUID aqui, vamos passar dois UUIDs.

**[08:29]** Valid UUID. Eu pego um UUID qualquer e passo pra cá. Então a gente vai acabar tendo aqui, esse primeiro vai ser chamado, ser passado lá pro nosso validador, aqui também a gente está fazendo essa avaliação, que é aquela ideia do teste de unidade, de avaliar o comportamento primordial ali. Então aqui passou, então ele só tem que passar pra cá também e passar pra cá.

**[09:23]** Então passou, porque aqui a gente está avaliando ali se o nosso validador quer algo novo, se está sendo chamado corretamente. Esse aqui é o primeiro teste que quando as categorias vou na verdade colocar aqui o quando not exists. Aquela é inválida, mas isso aqui deixa mais claro. Aqui vai ser acho que a gente está passando parecendo que a gente está fazendo somente com os objetos de valores e depois está avaliando. No final das contas esse teste aqui é a mesma coisa do de cima, então esse aqui não tem necessidade.

**[10:21]** Aqui é a criação da categoria, ou melhor a criação do gênero, aí no caso como a gente tem o fake lá do outro, ele está chamando do, na hora que eu chamo o execute, ele está chamando do, faz o spy também do como a gente já estava fazendo antes, aí depois se eu fizer um outro execute, só estou avaliando se ele está sendo chamado duas vezes, beleza. E aqui no caso do teste de integração, deixa eu ver o que eu tenho que ajustar aqui, vou tirar isso aqui, isso aqui também os importes é diferente, aqui também. Então, importa-repositório, repositório, e aqui vem o validador.

**[11:07]** Categories, IDs, exists in storage, e aqui vem os models, então general model, general category model e category model. A linha aqui tudo bonitinho. Então agora o teste de integração é um pouco mais duro, porque eu tenho que iniciar todas as dependências, o unit of work e o repositório de gênero, repositório de categoria, o validador, inicio o caso de uso, então vou fazer a criação ali. Tenho duas categorias, passei essas duas categorias aqui como uma coleção de IDs, aí depois eu vou fazer a consulta e avaliação.

**[11:57]** Então estou avaliando aqui o output, para ver se a gente tem lá a coleção de categorias tudo bonitinho, e aqui por causa do find by ID, usa-se o assertion null, então aqui também assertion null e assertion null, então a única diferença é que o teste é mais elaborado. E tem o caso do rollback, estou fazendo só para poder garantir que a gente está com rollback. Aqui nesse caso, eu fiz uma lógica aqui para o rollback, que é olha só o que vai acontecer, quando eu fizer o create, na verdade eu estou pegando essa instância que eu já tenho pronta, então eu estou mexendo no create do genre, vai acontecer a mudança aqui, para poder interferir, forçar com que a gente cadastre um nome com 256 caracteres.

**[13:01]** Então quando eu fizer a chamada para lá, isso aqui é para poder desvirtuar a validação, ele não vai executar exatamente o create, ele só vai pegar a instância, quando executar, o banco de dados vai dar zika aqui, e aí ele vai não ter criado consulta, pode consultar todos os gêneros, e qual que é a quantidade de gêneros que eu tenho? Eu tenho que ter, na verdade, zero. E aqui eu estou fazendo um mock restore, isso aqui é importante, porque eu estou pegando esse método estático. Cuidado, porque se eu fosse criar outro teste aqui, se eu não fizesse isso, o create iria continuar com o mock. Porque nem todos os mocks são resetados automaticamente. Então pronto, temos aqui também o sucesso, garantido ali com aquela extensãozinha. Inclusive eu acho que eu tenho todos os, se eu rodar todos os testes aqui, não, vai dar erro, porque tem alguns importes que estão errados. E tem que dar erro.

**[14:05]** Engraçado, né? A pessoa, não, tem que dar erro, eu estou confiante que tem que dar erro. Tá, show de bola, deu erro ali nos importes, e a gente vai fazendo isso ao decorrer das aulas. Mas agora que a gente já viu essa situação de ter que fazer ali o unit of work em memória, para poder fazer o teste de unidade, caso de uso, e a validação das categorias já estão ok, o restante é só ver e fazer pequenos ajustezinhos ali nos importes, já está igual de categoria. Então pessoal, vamos seguir nossa saga, é isso aí, e até a próxima.

---

← [Criando validação da existência de categoria no banco de dados](../m17-genre-casos-de-uso/f344-m17-a05-criando-validacao-da-existencia-de-categoria-no.md) · [Criando caso de uso de atualização de genre](../m17-genre-casos-de-uso/f344-m17-a07-criando-caso-de-uso-de-atualizacao-de-genre.md) →
