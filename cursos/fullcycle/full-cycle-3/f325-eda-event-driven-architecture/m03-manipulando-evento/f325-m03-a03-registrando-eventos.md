---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 3
titulo: "Registrando eventos"
duracao: "04:53"
status: transcrita
conteudo_id: 10341
video_id: "041a464e-f20d-4a54-bf61-831cfc438a19"
temas: []
---

# Registrando eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Criando Interfaces da solução](../m03-manipulando-evento/f325-m03-a02-criando-interfaces-da-solucao.md) · [Criando suite de testes](../m03-manipulando-evento/f325-m03-a04-criando-suite-de-testes.md) →

## Transcrição

**[00:00]** Agora a gente vai começar a implementar o nosso Event Dispatcher, então já até criei um arquivo aqui chamado Event Dispatcher, para que a gente comece a implementar. Primeiro ponto do nosso Event Dispatcher, vamos lá, eu vou criar um type chamado de Event Dispatcher, e esse meu Event Dispatcher, ele vai precisar ter os nossos handlers registrados, ou seja, ele vai ter que ter o nome do evento e ele vai ter que ter os nossos handlers, então um evento pode ter diversos handlers registrados. Então por conta disso a gente precisa ter um map, mas o nosso map vai conter uma string, como chamada, como key, que é o nome do evento, e a gente pode ter vários handlers registrados como o resultado. Como que a gente faz isso? Eu vou criar aqui um handlers e eu vou fazer um map aqui, nesse formato mesmo, olha só que interessante. Isso significa o que? Que eu vou ter o nome do evento como string e eu posso ter vários event handlers registrados aqui dentro. Então agora eu vou criar um novo Event Dispatcher aqui, em branco, para a gente começar a trabalhar. Nosso primeiro método que eu quero fazer aqui é o nosso register, ou seja, eu vou registrar o meu evento e vou colocar um handler aqui pra mim. Agora a nossa grande sacada vai ser o seguinte, caso a gente coloque um evento com um handler que já exista, eu vou retornar o erro. Então vamos pensar o seguinte, vamos criar esse negócio então, vou

**[01:41]** colocar assim, funk ed como Event Dispatcher, esse cara aqui está querendo me ajudar, mas não é bem isso, ele pode misguidas o nosso copilot, deixa ele tentar nos ajudar, mas a gente vai fazer um ajuste aqui. Então a ideia dele aqui é o seguinte, a gente vai pegar o evento pelo nome e vai dar um append do nome com o handler que foi passado aqui. Então a gente vai ter vários eventos com, quer dizer, um evento com vários handlers e eu posso ter vários eventos com vários handlers, obviamente. O grande problema aqui é que eu quero fazer uma verificação, por quê? Porque se eu registrar mais do que uma vez ou ficar tentando registrar alguma coisa assim, a gente pode dar ruim. Então o que eu vou fazer? Eu quero retornar um erro pro cara avisando quando já tenho esse evento com esse handler registrado. Então eu vou fazer um if bem bonito aqui, olha que legal que o Gol nos permite. Eu vou fazer um if assim, if underline ok. Por que eu tô dizendo isso? Porque esse if ele vai nos retornar, legal, se existe um evento dentro desse nosso map com esse nome. Então nesse caso aqui, eu vou colocar assim, vamos lá, ed.handlers e vou passar o event name aqui pra mim, ponto.

**[03:12]** Caso exista, ou seja, caso ok seja true, eu vou querer percorrer todos os handlers desse evento. Então vou fazer um for, underline h, percorrendo todos os eventos desse meu, quer dizer, todos os handlers desse meu evento. E eu vou perguntar, se o meu handler for igual ao handler que eu estou percorrendo, o que vai acontecer? Eu vou retornar um erro, errors.new, falando que o evento já, que o handler já foi registrado. Então eu vou colocar o nosso erro aqui em cima, inclusive, para ficar melhor, var error handler already registered, e vou colocar esse resultado aqui pra gente, olha só, assim, legal?

**[04:11]** Agora, caso o nosso handler nunca tenha sido registrado, a gente vai adicionar esse handler no nosso map aqui, e eu vou estar feliz e contente retornando um erro igual a new aqui pra gente. No final das contas, eu não vou retornar nenhum erro, né? Então eu vou ter esse tipo de resultado. Wesley, como que eu sei que isso aqui está funcionando? A gente vai ter que testar. Então vamos andando devagarzinho, a gente vai testando, a gente vai desenvolvendo e vamos nessa, vamos nessa pegada aí.

---

← [Criando Interfaces da solução](../m03-manipulando-evento/f325-m03-a02-criando-interfaces-da-solucao.md) · [Criando suite de testes](../m03-manipulando-evento/f325-m03-a04-criando-suite-de-testes.md) →
