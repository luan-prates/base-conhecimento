---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 9
titulo: "Implementando método Dispatch"
duracao: "08:08"
status: transcrita
conteudo_id: 10347
video_id: "460fcc70-944e-4069-8cec-20dbec8d23af"
temas: []
---

# Implementando método Dispatch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Implementando e testando metodo Has](../m03-manipulando-evento/f325-m03-a08-implementando-e-testando-metodo-has.md) · [Revisitando slices](../m03-manipulando-evento/f325-m03-a10-revisitando-slices.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora a gente chegou num momento mega especial, que a gente vai testar o nosso método dispatch, que é um método que realmente faz todos os eventos, quer dizer, todos os handlers que estão atrelados a um evento serem executados, ou seja, executar esse método handle para cada evento que foi disparado. Legal? Então o que vai acontecer aqui pra gente? Pra que a gente consiga fazer esse teste, nós precisamos, de uma forma ou de outra, trabalhar com mocks. Não tem muito como escapar, porque a gente tem que realmente conseguir verificar se aquele handle que a gente coloca ali, ele realmente foi chamado.

**[00:47]** Como que eu vou fazer aqui então? Eu vou dar um func switch eventDispatcherTestSwitch e agora eu vou testar testEventDispatchDispatch. Como que eu vou fazer agora aqui? Eu preciso de alguma forma verificar se esse método internamente foi chamado, uma espécie de um spy. Pra isso eu vou trabalhar com o nosso handler e com o nosso mock. Como que eu vou fazer? Olha só que interessante. A gente tem o nosso evento número 1 aqui, a gente criou o nosso evento, no nosso setup a gente falou que ele tem o nome do evento é teste e teste, teste 2 e teste 2.

**[01:49]** Então a gente tem esse nosso amigo aqui. O que eu vou fazer? Eu vou criar um event handler mockeado. Então eu vou fazer o seguinte, eu vou colocar um event handler, dois pontos igual, A1, testEventHandler. Mas esse testEventHandler vai ser um mock aqui pra mim. Então eu vou colocar ele aqui em cima, olha só, type mock handler aqui pra mim e como eu sei que ele é um mock, eu vou ter que colocar aqui, mock.mock aqui pra mim. E agora, para que esse cara tenha a interface que a gente está querendo, qual método que a gente tem que implementar?

**[02:34]** O método handle, correto? Então eu vou fazer o seguinte, eu vou chegar aqui e vou implementar o método handle dessa forma aqui. Legal? Ou seja, eu estou simplesmente criando um handle e aqui o meu mock sabe que ele vai ser chamado ou não. Com isso, eu vou mudar aqui para o mock event handler que eu estava querendo. O que eu vou fazer? Esse mock event handler, quando chamar o método handle com o evento que a gente vai passar, o que vai acontecer simplesmente? Nada. Ele não retorna nada aqui pra gente. Legal? Então agora o que eu vou fazer?

**[03:19]** Eu vou registrar esse nosso mock handler. Eu vou fazer o seguinte, event, quer dizer, switch.eventDispatcher.register o nome do meu evento e eu vou passar o nosso mock aqui pra gente. Agora a gente vai executar aquele nosso método querido que a gente tem que implementar, que é o dispatch. Então eu vou colocar switchEventDispatcher e o nosso dispatch que a gente não implementou. Quando eu rodar esse dispatch, eu tenho que garantir que esse método handle, ele foi executado para a gente. Eu preciso garantir isso. Como que eu consigo garantir?

**[04:06]** Simplesmente da seguinte forma, eu dou um assertExpectations aqui pra mim, pra garantir que isso que a gente fez funcionou e eu tenho que garantir que o nosso event handler, assertNumberOfCalls foi chamado no método handle uma vez. É isso que eu preciso saber aqui pra mim. Legal? Eu posso também criar outro event handler, por exemplo, pra fazer exatamente a mesma coisa, mas a gente não precisa disso agora. Então isso pra mim é o mais importante. Eu quero garantir que foi chamado o nosso método handle quando a gente deu um dispatch. Como que a gente implementa esse cara? Na realidade ele é bem, bem, bem simples. Pode parecer complicado, mas são apenas algumas linhas.

**[04:53]** Vai funcionar da seguinte forma. Vou colocar aqui o dispatch, deixa eu ver aqui, o que que ele fez aqui, meu Deus, func, aí eu vou colocar aqui o nosso eventDispatch, que é o nosso eventDispatcher e eu vou colocar aqui o nosso método dispatch, que a gente precisa. E o nosso dispatch, ele recebe um evento, aí ele vai fazer o seguinte, ele vai verificar se esse evento tem algum handler registrado. Mesma coisa que a gente fez aqui, mas a única coisa que a gente estava ignorando, esse underline, porque a gente não precisava saber quantos. Então aqui no nosso caso eu tenho os handlers que eu quero.

**[05:41]** Então eu vou fazer o seguinte, olha, existe handler com esse nome aqui, desse evento? Opa, existe. Então se existe, anda por cada um desses handlers e executa o método handle com o evento aqui dentro. Legal? Então olha só que interessante, eu vou pegar o meu handler, que foi registrado e executar o método handle passando o evento que foi chamado. Então essa que é a grande pegada aqui, legal? Se tiver algum erro, a gente retorna new ou depois a gente poderia até fazer com que esse handler pudesse retornar algum erro, alguma coisa desse tipo, mas de forma geral é essa pegada aqui.

**[06:30]** Então olha só que interessante, eu verifico, existe handlers com esse nome registrado? Existe. Então ande por todos eles e execute o método handle deles, porque eu sei que ele tem o método handle, porque ele implementa essa interface. Então por isso pra gente que conseguir trabalhar com as interfaces são muito importantes aqui pra gente. Legal? Então vamos ver se isso aqui vai nos ajudar agora aqui. Então vou rodar isso aqui, vamos lá, e não passou, tá falando que tá faltando alguma coisa, muito louco aqui. Ah, porque eu não importei o nosso mock, go mod tidy, vamos ver se vai agora, passou.

**[07:26]** Show de bola meu povo, olha só que legal. A gente tem aqui os nossos testes funcionando, os nossos exemplos aqui funcionando, a gente consegue garantir, e tá muito legal porque agora eu tenho um pouco mais de tranquilidade na hora de rodar os meus eventos. Então de um dispatch os eventos vão começar a rodar ali um atrás do outro e depois nós conseguimos trabalhar com uma facilidade um pouco maior. Já já a gente vai fazer isso de uma forma prática pra ver se tudo isso realmente aconteceu. Fechadíssimo? Então um grande abraço e até o nosso próximo vídeo.

---

← [Implementando e testando metodo Has](../m03-manipulando-evento/f325-m03-a08-implementando-e-testando-metodo-has.md) · [Revisitando slices](../m03-manipulando-evento/f325-m03-a10-revisitando-slices.md) →
