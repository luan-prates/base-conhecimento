---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Fluxos de Chamada"
aula: 6
titulo: "Exemplificando com streaming"
duracao: "05:29"
status: transcrita
conteudo_id: 18317
video_id: "cc7f1fca-48d4-4d04-8841-b0703231691b"
temas: []
---

# Exemplificando com streaming

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Fluxos de Chamada](fc11-m04-fluxos-de-chamada.md)

← [Trabalhando de forma síncrona na prática](../m04-fluxos-de-chamada/fc11-m04-a05-trabalhando-de-forma-sincrona-na-pratica.md) · [Trabalhando de forma assíncrona](../m04-fluxos-de-chamada/fc11-m04-a07-trabalhando-de-forma-assincrona.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior eu mostrei aqui para vocês como que a gente faz para trabalhar de forma síncrona, ou seja, o feijão com arroz, que é o que a gente sempre fez e não tem segredo nenhum. Agora a gente vai para a segunda etapa, que é a parte de streaming, e isso aí muda bastante aquilo que eu falei em relação à percepção do usuário, e assim, não é nem um pouco difícil de forma geral você implementar, é algo que vem como padrão, mas isso muda. Inclusive como que o seu back-end responde e como que o seu front-end vai responder também. Nesse nosso caso aqui, eu tenho só a implementação do back-end e a parte do front-end barra client, eu vou fazer via curl, onde a gente consegue ver essa chamada ali para a gente, tá? Então, somente para a gente ficar atualizado.

**[00:47]** Se eu for aqui no meu AI client, deixa eu fechar aqui, né? Eu tenho antes aqui, né? Eu tenho aqui o meu analyze ticket. Que retorna para a gente aquilo que a gente fez. Mas agora eu tenho um outro endpoint que é um explain ticket. Ou seja, diferente do fluxo síncrono, aqui a gente não espera mais a resposta completa. A gente vai trabalhar de forma em streaming, onde a gente vai receber os pedaços das mensagens de forma geral. E se tiver algum problema, a gente vai receber ali um erro 500. Então, de forma geral, o que acontece aqui? Eu tenho um stream, ou seja, eu faço uma chamada normal aqui para mim, ou seja, faço a chamada e se você olhar, eu tenho um parâmetro que eu coloco o stream é igual a true.

**[01:34]** Uma vez que eu coloco o stream é igual a true, você vai perceber que eu tenho um loop que eu fico aqui, chunk in stream, ou seja, eu vou recebendo os pedaços da informação e vou colocando dentro ali de um delta. O que é o delta no final das contas ali para mim? É a diferença entre o que eu já mandei... e do que eu estou mandando agora. Senão ele vai mandar toda a mensagem inteira, toda hora. Então o delta só manda a diferença do conteúdo que eu tenho. E o que vai acontecer? Ele vai mandar isso aqui para esse nosso delta o tempo inteiro. O ponto principal disso é que quando eu estou no meu main agora aqui e eu tenho esse meu endpoint explain, como é que funciona? Eu recebo esses meus chunks. Aqui, Explain Ticket, e eu tenho aqueles chunks que vão fazendo atualização para mim.

**[02:23]** E aqui, o que acontece? Eu tenho um try, então eu verifico se eu tenho o first chunk, basicamente, e daí eu vou para o next. E aí ele fica, basicamente, fazendo essa tentativa para ver se eu recebi. E no final das contas, eu retorno aqui para ele sempre o primeiro que eu recebi, para garantir, e depois ele vai... trazendo o resultado. E lembrando que aí nesse caso, eu tenho aqui o meu return, que é streaming response. Aqui para mim, onde eu tenho o body, que é essa função aqui onde eu tenho o first chunk e o resultado deles, e eu estou retornando nesse caso aqui como text/plain. Então basicamente eu tenho um loop. E esse loop vai pegar a primeira chamada e depois vai ficar iterando sobre o segundo resultado e os próximos resultados que eu tenho aqui no meio da história, tá? Ou seja, é um outro endpoint que eu acabei colocando.

**[03:21]** Então, o que eu vou fazer aqui? Basicamente, eu vou chamar a aplicação normalmente, tá? Mas agora, ao invés de eu usar aquele HTTP client, sabe o que eu vou fazer? Eu tenho, acho que, um curl pronto aqui. Abri um outro terminal aqui para mim. E eu acho que eu tenho aqui, curl. E o que esse cara vai fazer aqui se você olhar? Isso. Parece que é uma bobeira, mas isso muda completamente o resultado. Então eu estou dando um curl menos N, que faz com que ele consiga trazer as respostas, inclusive de forma parcial. Aqui tem o fui cobrado e estou fazendo a chamada, um POST no /explain. Quando eu dou enter aqui, o que dá para perceber é que o resultado que eu vou recebendo, ele vai funcionando que nem o chat que a gente está acostumado. Então, eu dou um enter aqui e ele está retornando o tempo.

**[04:14]** E eu coloquei aqui o tempo total também, que ele demorou para retornar. Então, eu coloquei um tempo total, time_total, aqui no curl para me ajudar, somente para a gente ter uma ideia. Mas o ponto importante aqui é que a gente viu que eu não precisei... Na realidade, esperar tudo para receber o resultado. Eu já fui recebendo o resultado conforme a resposta veio chegando ali para mim, que foi um pouco mais devagar. Ou seja, ele demorou seis segundos agora para responder, aquela hora ele demorou um segundo. Então, a gente consegue ver que as informações vão chegando ali de forma diferente. Fechou? Então, esse é um exemplo básico de streaming e, obviamente, independente do SDK... Se você for trabalhar com uma blockchain, qualquer coisa desse tipo, é o conceito básico.

**[05:03]** Você recebe chunks e vai retornando o resultado desses chunks ali. E aí vai depender muito do protocolo que você está trabalhando. Nesse caso, eu coloquei aqui que a gente está trabalhando com HTTP mesmo e a gente teve esse resultado. Então, aqui é o segundo exemplo quando a gente trabalha com streaming. O próximo que a gente vai falar é em relação a jobs, ou seja, quando a gente vai trabalhar em background. Então, vamos nessa.

---

← [Trabalhando de forma síncrona na prática](../m04-fluxos-de-chamada/fc11-m04-a05-trabalhando-de-forma-sincrona-na-pratica.md) · [Trabalhando de forma assíncrona](../m04-fluxos-de-chamada/fc11-m04-a07-trabalhando-de-forma-assincrona.md) →
