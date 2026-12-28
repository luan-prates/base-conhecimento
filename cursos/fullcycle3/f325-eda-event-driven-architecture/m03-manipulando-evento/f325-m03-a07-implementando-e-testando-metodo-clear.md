---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 7
titulo: "Implementando e testando metodo Clear"
duracao: "03:45"
status: transcrita
conteudo_id: 10345
video_id: "39314257-5440-42a5-aab4-fc06154fd0a7"
temas: []
---

# Implementando e testando metodo Clear

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Testando Registro de Handlers Repetidos](../m03-manipulando-evento/f325-m03-a06-testando-registro-de-handlers-repetidos.md) · [Implementando e testando metodo Has](../m03-manipulando-evento/f325-m03-a08-implementando-e-testando-metodo-has.md) →

## Transcrição

**[00:00]** Bom pessoal, agora eu quero fazer a implementação do método clear, ou seja, quando a gente limpa todos os nossos eventos. Vamos fazer o contrário agora, eu vou primeiro implementar o teste, vamos fazer dar erro e daí a gente implementa a solução lá em cima. Então vamos lá. Eu vou criar aqui, não é o dispatch, é o clear que eu quero testar. E o clear, como que vai funcionar? Basicamente, eu vou pegar um evento e registrar no dispatcher, então vou colocar assim, error dois pontos igual, switch.eventDispatcher e eu vou dar um handler aqui pra mim. Não pode dar erro na hora que eu fizer isso.

**[00:45]** Agora o que eu vou fazer? Eu vou registrar mais um handler. Então vamos lá. Tem que ter um, beleza. E eu quero registrar mais um handler aqui pra mim, então eu tenho dois handlers registrados com o meu evento número um. Não pode ter esse cara aqui. Então vou até colocar um comentário aqui que é event1. Agora eu vou adicionar mais um evento que vai ser o nosso evento2. Então eu vou colocar aqui, perceba que eu estou colocando o handler3 no evento2. Então o handler1 tem dois eventos com handlers registrados, e o event2 tem apenas um handler registrado.

**[01:33]** Então vou verificar, não tem erro, vou verificar que só tem realmente um evento registrado aqui dentro. Então por enquanto isso aqui tem que passar. Legal? Agora o nosso objetivo aqui vai ser o seguinte, eu vou rodar um clear e quando eu rodar esse clear, eu vou simplesmente fazer um switch.equal e os nossos handlers, eles têm que estar em branco. Simples assim, tem que estar zerado. É isso que tem que acontecer. Fechou? E agora obviamente não vou nem clicar para rodar que vai dar erro. Já está até acusando, a gente nem implementou esse método aqui. Então vamos implementar rapidão porque esse é mel na chupeta. O clear é mel na chupeta pra gente.

**[02:28]** Vamos lá, como que funciona o nosso clear? Eu vou chegar aqui, vou colocar aqui eventDispatcher, aí eu vou colocar clear e o clear simplesmente ele vai zerar os nossos handlers. Uma linha e está resolvido. Ele basicamente faz a criação novamente da struct com nada. Basicamente é isso que ele acaba fazendo e aí eu fico feliz e contente. Vamos ver se vai funcionar agora aqui. Vou dar um runTest e passou. Então registramos todos os caras, tudo funcionando e depois eu já tenho essa solução. E pessoal, se vocês perceberem tudo fica muito mais decente a gente trabalhar com switch de testes porque senão toda hora eu ia ter que estar reinicializando todas essas minhas variáveis. E agora eu não preciso porque eu estou trabalhando com as minhas switches de testes. Então isso aí é uma baita, vamos dizer, uma baita agilidade aí pra gente. Fechado? Então vamos nessa para o nosso próximo vídeo.

---

← [Testando Registro de Handlers Repetidos](../m03-manipulando-evento/f325-m03-a06-testando-registro-de-handlers-repetidos.md) · [Implementando e testando metodo Has](../m03-manipulando-evento/f325-m03-a08-implementando-e-testando-metodo-has.md) →
