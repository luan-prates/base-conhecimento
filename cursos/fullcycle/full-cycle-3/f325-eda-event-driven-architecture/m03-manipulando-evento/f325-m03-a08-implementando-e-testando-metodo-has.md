---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 8
titulo: "Implementando e testando metodo Has"
duracao: "04:11"
status: transcrita
conteudo_id: 10346
video_id: "30a96bf9-68aa-49f5-949f-fb1103bec100"
temas: []
---

# Implementando e testando metodo Has

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Implementando e testando metodo Clear](../m03-manipulando-evento/f325-m03-a07-implementando-e-testando-metodo-clear.md) · [Implementando método Dispatch](../m03-manipulando-evento/f325-m03-a09-implementando-metodo-dispatch.md) →

## Transcrição

**[00:00]** Pessoal, no vídeo anterior a gente implementou o nosso método clear e agora a gente vai implementar o método res, legal? O método res ele vai verificar se um evento com o handler estão registrados. Como que eu consigo fazer isso? Muito simples. Primeiro eu vou criar o teste aqui pra gente, vamos ver se ele vai, ele tá louco pra implementar o dispatch, né? Mas eu não quero implementar o dispatch com o pilot, nesse momento, eu quero implementar o res. Como é que vai funcionar a ideia do res? Eu vou registrar alguns eventos, vou registrar um evento, vou copiar daqui mesmo, e vai tá tudo bem, tem um evento registrado com dois handlers, perfeito.

**[00:47]** Agora o que eu quero fazer? Eu quero verificar se tanto esse handler quanto esse handler realmente estão registrados, se eles existem lá. Então a gente vai usar o método res. Como que eu vou fazer? Eu vou colocar assim ó, assert.true, e eu vou pegar o event dispatcher com esse nome, com esse handler, e vou verificar se ele existe. Se ele existir, ele é um booleano, vai tá true. E aqui a mesma coisa, basicamente, mas com o handler 2. Tem que existir, nem vou clicar em rodar porque já dá pra ver se a gente colocou. Agora o que que eu vou fazer?

**[01:32]** Eu vou chegar aqui em cima e vou implementar esse método res, que de forma geral ele tem que ser bem simples. Vamos lá. ed, event dispatcher, o Copilot tá louco pra implementar o método dispatch, mas agora é o res, e o res vamos ver se o Copilot nos ajuda. A gente vai fazer um loop dentro do nosso nome do evento, se existir a gente vai fazer um loop. Se o evento que ele tá passando no loop for igual mesmo, significa que é true, se não é falso. É basicamente a mesma coisa que a gente fez no register, mas a diferença é que se o evento existir, se o handler for o mesmo, no final a gente retorna true.

**[02:27]** Essa que é a ideia básica aqui do res. Então o primeiro if que a gente tem aqui é um if de segurança, pra ver se o evento está registrado, porque as vezes o evento nem existe, e daí você não vai conseguir dar esse range, porque o evento nem existe. Então aqui ele tá fazendo um if e tá verificando lá no map, existe, se existir ele vai retornar um ok, não vai dar erro aqui pra gente. Então já que ele não vai dar erro, a gente vai fazer um for em torno desse mapa aqui, ou seja, dessa aqui que tá acontecendo. E daí conforme ele vai passar por todos os handlers que estão registrados, o que vai acontecer, nós vamos verificar se o handler que ele tá passando é igual ao handler que a gente passou pra ser comparado aqui no nosso res.

**[03:26]** Ou seja, se esse handler que a gente passou for igual ao handler que tá registrado, significa que ele já existe. Essa que é a ideia. Então caso ele não ache, é porque tá falso. Essa que é a nossa ideia aqui. Então o que que a gente vai fazer, a gente vai rodar aqui e vamos ver se vai funcionar. Maravilha, até agora funcionou. Agora eu quero fazer mais um teste, eu quero ver caso ele não encontre. Então aqui eu vou dar um acerte falso no handler 3, o que que isso significa? Que o handler 3 tem que voltar falso porque eu sei que ele não tá registrado. E voltou falso, significa então que funcionou o nosso teste pra verificar se o evento tá registrado ou não. Tô feliz e contente aqui. É isso aí.

---

← [Implementando e testando metodo Clear](../m03-manipulando-evento/f325-m03-a07-implementando-e-testando-metodo-clear.md) · [Implementando método Dispatch](../m03-manipulando-evento/f325-m03-a09-implementando-metodo-dispatch.md) →
