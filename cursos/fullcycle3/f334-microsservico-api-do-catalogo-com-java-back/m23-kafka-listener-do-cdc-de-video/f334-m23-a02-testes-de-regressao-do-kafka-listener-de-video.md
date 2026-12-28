---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Kafka listener do cdc de video"
aula: 2
titulo: "Testes de regressão do kafka listener de video parte 1 correção de bugs pequenos"
duracao: "09:59"
status: transcrita
conteudo_id: 12684
video_id: "e54f5699-cc59-4a2f-af6a-5597b58a3bfb"
temas: []
---

# Testes de regressão do kafka listener de video parte 1 correção de bugs pequenos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Kafka listener do cdc de video](f334-m23-kafka-listener-do-cdc-de-video.md)

← [Criando o kafka listener de video](../m23-kafka-listener-do-cdc-de-video/f334-m23-a01-criando-o-kafka-listener-de-video.md) · [Testes de regressão do kafka listener de video parte 1 correção do get de video](../m23-kafka-listener-do-cdc-de-video/f334-m23-a03-testes-de-regressao-do-kafka-listener-de-video.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula. Nessa aula a gente vai começar os testes integrados, os testes na verdade de regressão manual que são testes muito importantes e já adianto que a gente vai pegar alguns bugs. Esses bugs eles acontecem na vida real também, então é por isso que é muito importante ter esses testes de regressão, onde você sobe a sua aplicação no ambiente de homologação e bate ela contra os outros sistemas, porque você pega casos que realmente o teste falhou, realmente na hora de você codificar o teste por ser humano você falhou, e como aqui a você codificar o teste por ser humano você falhou.

**[00:46]** E como aqui a gente também não está trabalhando com pull request, então ninguém está pegando isso por nós. Mas pelo menos a gente está pegando o problema na hora de fazer um teste de regressão manual. É muito importante pegar antes de ir para a produção. Então sem mais delongas, eu vou... Eu vou... A gente vai fazer... eu vou mostrar os problemas conforme a gente for fazendo as coisas. Então eu já estou com meu ambiente de pé, meu ambiente docker todo de pé, para rodar eu executei o comandinho que a gente tem pra vocês lá do Codeflix Infrastructure up elastic Kafka, cloak, rabbit, admin admin app e fazer um double check pra ver se o Kafka Connect de fato subiu porque eu tive esse problema que o Kafka Connect não subiu e aí eu não tava entendendo porque não tava funcionando o CDC lá feito isso qual é o primeiro problema que eu quero mostrar qual é o primeiro problema que eu quero mostrar para vocês?

**[01:46]** O primeiro problema é justamente na query integrada. Eu vou comentar isso aqui e vou tentar fazer uma busca aqui. A minha aplicação não está de pé, então vou subir a minha aplicação vou até fechar esses arquivos aqui vou subir a minha aplicação, e aí o primeiro teste que a gente vai pegar aqui, o primeiro problema é esse aqui vamos lá para o GraphQL, vou buscar e retornou o problema no categories e retornou o problema no genres e se a gente for ver aqui, o parameter active must not be null E retornou o problema no Categories e retornou o problema no Genres. E se a gente for ver aqui, o Parameter Active must not be null. Então, o que é esse problema? Vamos lá no Genre Document.

**[02:37]** E a gente vai ver aqui esse IsActive. Esse IsActive é um problema. Um Reflector eu acho que eu fiz. Eu até me lembro de alguma das aulas que a gente fez um reflector desse, eu acabei mudando pra isActive e aí mudou aqui também e quando você já tem o dado persistido lá no Elasticsearch o dado persistido ele tá com active e aí quando a gente tenta buscar o isActive não encontra a propriedade aí seta nulo aqui pra esse cara e dá problema, tanto o gênero quanto para o category. Então, category documents. Beleza, problema corrigido. O segundo problema é esse aqui. Quando a gente solicita uma deleção, então, deixa eu pegar aqui, por exemplo, o vídeo que eu tinha um criado aqui já, de um teste anterior, mas eu vou solicitar a deleção desse vídeo aqui.

**[03:31]** Ou melhor, vou solicitar a deleção de uma categoria. Vou deletar, ou então, eu acho até que eu tenho alguns gêneros que não estou usando aqui, vou deletar esse gênero aqui. Mais fácil. Cadê? Gênero, delete gênero. E vou passar esse ID aqui para ele. Talvez eu precise aqui do meu authorization bidder access token. Eu vou refrescar aqui o meu access token. E vou chamar o delete. e vou chamar o delete. Delete feito, ele vai sensibilizar aqui a minha aplicação mas deu um problema aqui listener method could not be invoked, timestamp is exception ai aqui ele fala aqui em cima, cadê, admin my sql generate delet, bababá, aqui ó, could not resolve method parameter index 0 in public, payload value must not be empty ou seja, se a gente for lá no general listener parametre 0 é esse aqui, payload é isso aqui, tá vendo?

**[04:53]** por algum motivo que eu não peguei nos outros testes quando eu solicito uma deleção e faço uma deleção lá no mysql e aí dispara o golden gate que dispara... o goldenate não, a gente tá usando o outro cara do Kafka Connect, né? A gente tá usando o... como é que chama ele mesmo? Esqueci ele agora... deixa eu ver até aqui, eu acho... Kafka Connect, a gente tá usando o Debezium. Então quando a gente diz, por algum motivo, no delete, o Debusion está disparando, sensibilizando o nosso tópico mais de uma vez. E aí, o que a gente vai fazer aqui? A gente vai colocar aqui que o payload não é requerido. E aí, quando vier payload igual a anulo, a gente vai descartar a mensagem.

**[05:42]** Vai dar um return. E aí, a gente até pode mover esse cara, ó. Message received from Kafka without payload. E aí topic, partition e o offset. E aí vamos tirar aqui o payload. Ou então a gente pode fazer o seguinte aqui ó, pra ficar o mesmo padrão ali ó, dois pontos, empty. Beleza, isso aqui pra todos tá então category listener required files e coloca esse cara video listener cadê aqui required files e coloca esse cara e o cast member listener required false e coloca esse cara beleza vou parar a aplicação e vou rodar a aplicação de novo e vou novamente fazer uma deleção sensibilizar o tópico aqui para algum outro para esse aqui é o marketing digital aplicação aplicação já subiu vou limpar o tópico é vou dele tá esse cara começa com f8 a 7 dele tá ouvir aqui a gente recebeu a mensagem de eleição processou e agora já não deu mais eu. Então, se a gente buscar aqui, já não tem mais esse cara.

**[07:28]** Então, esse é o segundo problema. O terceiro problema é esse aqui. Na hora de buscar, se eu tentar buscar um vídeo aqui, por exemplo, ele vai dar problema. Vídeos. Por que ele vai dar problema? ele vai dar aquele erro de all charts have failed e ele tá dando esse problema por que deixa eu ver se ele loga aqui em algum lugar o name, não, ele não loga ele não dá zero erro amigável aqui mas o principal problema é aqui ó o parâmetro default do sort do vídeo é name. E não pode ser name porque essa propriedade não existe. Então a gente vai vir até aqui, ó. Resources, GraphQL, vídeos.

**[08:15]** E ó, muda pra title, que é a propriedade padrão. E aí você deve estar se perguntando, né. Pô, mas como é que a gente não pegou isso no teste, cara? Pois é, no teste se a gente vier lá no teste dele, do vídeo ele tá como name aqui também, ó. Então se eu rodar esse teste agora que eu mudei pra title ele vai quebrar. Por quê? Quer dizer, ele vai quebrar? Não, acho que ele não vai quebrar. É, ele vai quebrar, porque o sort padrão é title, ele vai voltar title e não mais name. Tá vendo? Agora a gente vai mudar aqui pra title. Show de bola. Então agora, novamente, se a gente parar a aplicação e rodar de novo, agora sim vai funcionar.

**[09:04]** Então, esses foram os três primeiros fixos nas três primeiras correções foram as mais rápidas são do exército do do a mensagem sendo sensibilizada com pelo de bando nulo eo do nem me trocar para a parte do vídeo então se agora a gente vai buscar aqui agora a gente já está recebendo também a próxima correção é um pouco maior. Eu já vou até adiantar o que é a próxima correção. Eu vou fazer um get de um vídeo que eu tinha criado, e olha o payload que volta. Banner Thumbnail ThumbnailHalf. Ele volta um objeto. E lá na nossa aplicação, no vídeo DTO que é onde a gente faz o guia do cliente lá do cliente eles estão como string tem que mudar esse cara para receber esse objeto para poder ser o correto poder armazenar corretamente então a gente vai fazer isso na próxima aula

---

← [Criando o kafka listener de video](../m23-kafka-listener-do-cdc-de-video/f334-m23-a01-criando-o-kafka-listener-de-video.md) · [Testes de regressão do kafka listener de video parte 1 correção do get de video](../m23-kafka-listener-do-cdc-de-video/f334-m23-a03-testes-de-regressao-do-kafka-listener-de-video.md) →
