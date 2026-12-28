---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Criando aplicação Nest"
aula: 3
titulo: "Criando modulo Nest para o ElasticSearch"
duracao: "10:13"
status: transcrita
conteudo_id: 15053
video_id: "a455bf5d-79c1-40b4-a227-3cfc08b8ff19"
temas: []
---

# Criando modulo Nest para o ElasticSearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Criando aplicação Nest](f345-m10-criando-aplicacao-nest.md)

← [Criando ConfigModule](../m10-criando-aplicacao-nest/f345-m10-a02-criando-configmodule.md) · [Configuração dos containers do Kafka](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a01-configuracao-dos-containers-do-kafka.md) →

## Transcrição

**[00:00]** Tá, beleza? Conte a nossa saga aqui no nosso API do catálogo. Agora vamos para a parte de configuração do Elasticsearch como módulo para que a gente possa fazer esse mínimo teste aqui da nossa aplicação e ver se tudo está funcionando. Então, como nós fizemos a nossa configuração do ConfigModuleMaster, a melhor configuração que a gente pode ter dinâmica com o Nest, nós vamos criar um módulo separado para o Elasticsearch, como está aqui. Então, como eu falei, nós vamos precisar das duas variáveis, o do host e do index, exatamente porque, na hora que, vamos pegar aqui um category provider, por exemplo. ... por exemplo porque ele não está me...

**[00:48]** porque é categories na hora que eu for criar lá o repositório de categoria ou qualquer outro repositório nós precisamos passar a instância do Elasticsearch e o índice então a instância ali ela não tem o índice por isso que eu criei esse ES index aqui que é justamente a instância ali, ela não tem o índice. Por isso que eu criei esse ESIndex aqui, que é justamente o nome do provider que eu estou adicionando o índice em específico. Tá? Então, na hora que a gente for criar os testes dinâmicos, usando o Elasticsearch ou algo do tipo, a gente vai definir aqui a configuração, ele vai definir o índice, vai passar lá para o repositório, vai para o repositório, enfim. Então nós temos aqui esse provider e o registro do módulo do Nest, que conecta ali com o Elasticsearch, aqui em importes, ele vai ser um módulo global.

**[01:42]** ele vai ser um módulo global então eu não vou ter várias instâncias dele, então a gente vai chegar aqui vamos até colocar eu não coloquei na última aula, vamos colocar o nosso config module for root e já vai ser global e depois o elasticsearchMod que é o nosso. Tomar cuidado para não importar aqui o do nest lá também. Então ele pega ali as duas variáveis aqui usando a factory. Maravilha. Então vamos fazer um npm run startdev. factory. Maravilha. Então, vamos fazer um npm run start dev e aqui ele deu um errinho, vamos pegar aqui o vamos ver se o nome do meu container está certo, estou expondo a porta... a exposição aqui da porta pouco importa porque eu estou dentro do container, né? Elasticsearch... ah, tem que ser na verdade... isso aqui tá errado, né?

**[02:56]** Tem que ser exatamente assim. É por isso que ele deu o shioli com o protocolo. Aí pronto. ele deu o show ali com o protocolo aí pronto então ele carregou config module elasticsearch E aí a gente fez aqui... Vou até mostrar uma coisa que ele está fazendo aqui.

**[03:51]** Ele iniciou o config, está vendo que ele iniciou o categories? E aí ele está mostrando mais algumas outras vezes, é por causa que a gente está fazendo o import, tá? O que eu quero fazer aqui agora, na verdade, como eu não tenho o HTTP para poder brincar, né? A gente poderia colocar aqui um REPL para poder avaliar no terminal. Vou copiar isso aqui. E a gente poderia fazer um REPL aqui passando... O REPL aqui tem a promessa, o agora a gente consegue fazer assim, ENTER FILE, a Wrapper vai permitir que a gente de pegar aqui através do nome, vou pegar aqui o nome do useCase de listAllCategories, já que ele rodou tudo, né?

**[05:18]** Então, eu estou registrado só assim, na verdade é esse nome aqui que eu tenho que pegar vamos ver se a gente consegue, é, peguei o serviço peguei o serviço, beleza então a gente consegue fazer um execute com await com a weight e aí o index teste não foi encontrado a gente poderia até fazer aqui a criação de um índice tá aqui como aula, eu vou acabar mudando aqui pra aula também aí é só recarregar aqui o repl de novo Tá aqui como aula, eu vou acabar mudando aqui pra aula também.

**[06:09]** Aí é só recarregar aqui o REPL de novo. Aqui já tá como aula, né? E aqui já tá bonitinho ali, então faço um put pra ele criar aula ali, então a gente faz um get list all categories, execute execute ele não deu, enfim eu só estou forçando aqui a barra para ver se ele deu certo, né? Poderia até colar o índice se eu quisesse aqui, né? Cadê o S-index? Problema que, na verdade o mapping, o problema é que o mapping não está no formato JSON.

**[07:01]** ele não tá no formato JSON enfim pessoal, acho que Enfim, pessoal, acho que já está bom. já tá bom já viu que ele tá batendo lá e tal, não tem nenhum a questão é avaliar se o serviço está registrado, né, se ele tá com tudo ok a gente pode pegar aqui também um list Ok. A gente pode pegar aqui também um list. Como é que é o do vídeo? Temos aqui o do vídeo. Inclusive aqui seria melhor usar a classe, nem vi que esse aqui que eu tinha criado do guete até corrigir aproveitar o momento para corrigir aqui a esse aqui vem referência da classe e aqui também referência da classe beleza é list videos use case, porque ele consegue dar aqui o autocomplete vai dar zika porque ele vai exigir que eu passe alguma coisa tá vendo lá o importante é que ele esteja acessando o serviço, ele está registrado, tá bonitinho as dependências foram criadas porque se eu acessar o objeto tá ali o repositório se eu pego por exemplo um save vídeo

**[08:44]** que aí tem muito mais coisa. Aí tem... Esse aqui é grande, né? Tem repositório de gênero, de cast member, de categoria, do próprio vídeo. Então, ó, tá vendo? São todos objetos, né? Então, os serviços estão registrados, estão... Ok, se tiver qualquer outra questão, na hora que a gente estiver criando ali os HTTPS, finalmente nós fazemos o ajuste. Mas o Rapple, que já ajuda bastante, ele já fica registrado. Eu não sei se eu tinha falado dele nesse curso ou no anterior, o REPL que é o acrônimo para read without print loop que é esses CLIs que servem pra gente poder brincar, por exemplo, você está rodando o próprio Node, Python o próprio Node tem o dele, quando eu faço aqui, isso aqui é um REPL, né? Tô de bola.

**[09:45]** Então, com isso agora pronto, nós chegamos na área, pessoal, na área mais importante aqui desse curso, na área mais sensível, por quê? Agora vai começar Kafka, Kafka Connect, Kafka Streams, Elasticsearch, tudo isso correlacionado ali, recebendo esses eventos para poder fazer essa sincronização. Então, vamos que vamos, seguindo a nossa saga, é isso aí, e até a próxima.

---

← [Criando ConfigModule](../m10-criando-aplicacao-nest/f345-m10-a02-criando-configmodule.md) · [Configuração dos containers do Kafka](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a01-configuracao-dos-containers-do-kafka.md) →
