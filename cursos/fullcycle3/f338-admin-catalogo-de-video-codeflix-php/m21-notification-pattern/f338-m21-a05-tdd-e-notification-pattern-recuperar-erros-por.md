---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Notification Pattern"
aula: 5
titulo: "TDD e notification pattern recuperar erros por contexto"
duracao: "04:55"
status: transcrita
conteudo_id: 8360
video_id: "128f73e8-3027-4619-a705-ada273613804"
temas: []
---

# TDD e notification pattern recuperar erros por contexto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Notification Pattern](f338-m21-notification-pattern.md)

← [TDD e notification pattern get messages](../m21-notification-pattern/f338-m21-a04-tdd-e-notification-pattern-get-messages.md) · [Utilizando notification pattern na entidade de vídeos](../m21-notification-pattern/f338-m21-a06-utilizando-notification-pattern-na-entidade-de.md) →

## Transcrição

**[00:00]** Algo que a gente precisa fazer aqui também, nesse nosso getTestMessage, ou seja, retornar as mensagens de erro de notificações acumuladas, é também separar pelo contexto, porque lembra que eu falei, nesse caso aqui tá bem fácil, porque a gente tem o único contexto que eu tô trabalhando, testando e etc. É o contexto de vídeo, beleza. Mas percebam que esse mesmo Notification posso utilizar ele pra outro contexto. Lembra que lá na categoria, no Genre, no Cast Member, a gente já fez aquelas validações, eu posso utilizar esse mesmo Notification Pattern pra isso também, então eu preciso ter uma opção pra me filtrar as mensagens de acordo com o contexto, seria a categoria de Genre, Vídeo etc. Então o que é que eu vou mudar? Eu vou criar um novo teste, eu clico esse cara aqui, TestMessage, e eu tenho Context, ou seja, a gente vai filtrar por contextos, então eu vou tornar aqui uma mensagem pra Vídeo e outra pra Categoria, Name is required, por exemplo.

**[01:05]** Então vejam, eu tenho um, agora pra dois contextos diferentes. Aí quando eu fizer um getMessage nesse caso daqui, ou seja, retornar as mensagens, não precisa verificar se é string, porque já tem essa verificação ali em cima, já tá garantindo isso, mas eu tenho duas notificações empilhadas, concorda comigo? Então até que se eu fizer aqui um count, pra pegar os erros lá, vai ver que tem dois. Então eu faço aqui, notification, getErrors, então retorna 2.

**[01:50]** Beleza. Se eu rodar isso aqui já vai passar. Falhou, falhou. Ah, porque eu mudei a mensagem, obviamente, porque eu mudei pra title is required, e aqui é um outro contexto, que fica até agora, com name is required. Roda aqui de novo, passou, beleza. Então veja que nossa mensagem ainda está certinha. E o que eu quero verificar agora? Nesse message aqui eu vou passar um contexto, então o que eu vou fazer é que lá nesse nosso message tem um parâmetro chamado context, onde eu passo o contexto que eu quero que seja apenas o nosso contexto de vídeo. Então nesse caso aqui agora, posso usar um assertCount também, ou pegar apenas a mensagem mesma, aí a mensagem aqui não tem que retornar isso tudo, tem que retornar apenas, no caso do de vídeo, que seria só isso aqui.

**[02:47]** Mesmo eu tendo duas notificações, vai retornar apenas uma, aí eu poderia novamente pegar elas aqui de novo, igual eu fiz aqui, pegar as notificações acumuladas lá, vai ter dois mas no nosso message tem que trazer apenas um. Então se eu rodo aqui agora, vai falhar, falhou, justamente porque não tem o parâmetro contexto, vou fazer passar pelo nosso contexto, como é que é o nosso message, o parâmetro é um string, nada do contexto, com o valor de food vazio, beleza. Roda aqui de novo, veja que está ok, mas está dando erro aqui justamente porque eu quero que quando eu passo vídeo, eu traze apenas de vídeo, mas está trazendo de vídeo e está trazendo de categoria também, então veja que tem o filtro que está faltando. Como resolver isso? Bem simples, então aqui veja que a gente já tem um contexto, então está fácil de fazer esse filtro.

**[03:38]** Se o contexto for informado, ou seja, se o valor aqui for diferente de vazio ou o contexto, ou seja, este contexto for igual ao contexto informado, retorna contexto, ou seja, está fazendo o filtro. Só isso e nada mais. Vamos fazer um teste para ver se está ok. Volto aqui, rodei, posso salvar ele, se for um erro de lógica, deixa eu ver aqui. Se o contexto for diferente de vazio, ou o contexto for igual ao contexto informado.

**[04:26]** Na realidade é igual a vazio, é o valor de food. Então se for igual a vazio, você pode retornar, ou seja, passa pelo if, ou se for igual ao contexto informado, apenas questão de lógica mesmo. Rodei de novo e passou, porque agora realmente está retornando a mensagem do contexto correto. Então agora a gente tem o nosso filtro de mensagens pelo contexto que a gente precisa. Então o nosso Notification Pattern está certinho, exatamente como eu tenho que ser.

---

← [TDD e notification pattern get messages](../m21-notification-pattern/f338-m21-a04-tdd-e-notification-pattern-get-messages.md) · [Utilizando notification pattern na entidade de vídeos](../m21-notification-pattern/f338-m21-a06-utilizando-notification-pattern-na-entidade-de.md) →
