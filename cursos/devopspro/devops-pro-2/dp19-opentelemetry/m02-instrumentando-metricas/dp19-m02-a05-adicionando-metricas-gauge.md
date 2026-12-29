---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Métricas"
aula: 5
titulo: "Adicionando métricas Gauge"
duracao: "13:30"
status: transcrita
conteudo_id: 1234
video_id: "9d400b61-333d-4991-8bec-0679a4b466e6"
temas: []
---

# Adicionando métricas Gauge

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Métricas](dp19-m02-instrumentando-metricas.md)

← [Adicionando métricas Counter](../m02-instrumentando-metricas/dp19-m02-a04-adicionando-metricas-counter.md) · [Adicionando métricas Histogram](../m02-instrumentando-metricas/dp19-m02-a06-adicionando-metricas-histogram.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Bom, então agora você já viu aqui como utilizar e instrumentar a sua métrica do tipo Calc. Sempre adicionando ali o número, vai sempre ali incrementando. E você viu de forma síncrona e assíncrona. Onde eu adiciono ali no meu código, no caso ali da requisição. E também com valores que você vai pegar dinamicamente. Certo? Agora vamos trabalhar com o tipo Gauge. O onde eu vou incrementar e decrementar. Eu vou ter sempre valores que vão variar mais ou menos, certo? Então vamos lá. E aqui o gauge, ele também tem tipo síncrono e ele também tem uma chamada assíncrono. A gente vai ver aqui os dois cenários.

**[00:47]** As duas formas de fazer. Fechado? Então vamos lá. Vamos voltar aqui para a minha tela. E aí eu vou fazer aqui a implementação. Da mesma forma que eu fiz com o counter. Eu vou criar aqui o gauge. Aqui no meu arquivo matrix.py. De novo. Poderia colocar aqui o app.py. Mas a gente ia ter aquele código macarrônico, aquele código cebola que você vai descascando ele e chorando. Então, para não ficar assim, vamos deixar aqui bonitinho, vamos deixar aqui organizadinho, né? Fazer bonito, fazer família. Então, vamos lá. Eu vou pegar aqui o meu matrix.py e eu vou criar aqui a minha métrica. Da mesma forma que eu fiz antes, eu tenho aqui criado a minha variável com a métrica counter, eu vou fazer a mesma coisa aqui com o gauge.

**[01:50]** aqui com o gaúcho então eu vou criar aqui um active request underscore gaúcho certo vou botar aqui simulando sei lá usuários ativos aqui na minha aplicação que eu vou ter ali é usuários em tempo real certo então aqui ó eu vou colocar active request gaúuss e eu vou botar aqui meter.create underscore gauss né E aí eu coloco aqui certo de novo pode ser a conexões ativas pode ser só que ativos também é legal também é um bom exemplo também e aí eu vou colocar aqui ó cliente da hoje e aí de novo vou botar aqui o meu name certo vou botar aqui aí eu vou botar aqui é p underscore active e quais seja até me completou aqui para mim. Vou botar aqui o nome da minha métrica. E aí eu vou botar aqui a descrição.

**[02:47]** Description. Número de requisições ativas. Ou em processamento. Enfim. E aí eu boto aqui o unit igual a 1. Beleza? Então aqui eu adicionei a minha métrica. Criei aqui a minha métrica do tipo gauge. E aí, agora eu vou implementar esse cara. E aí, eu posso fazer o seguinte. Eu vou deixa eu ver aqui. Eu vou fazer o seguinte, tá? É porque desse jeito aqui, vai acabar ficando sempre zero. Mas a gente vai dar uma, depois a gente dá uma burrada aqui, vai. A gente vai dar uma burrada. Mas, a gente dá uma burrada, mas vamos lá, eu vou fazer o seguinte, eu vou pegar aqui e eu vou botar só aqui no barra, tá, vou botar aqui só no barra e aí eu vou adicionar aqui e vou, tem que importar né, faz certo dá certo, criei aqui a variável um gauja e aí eu vou botar aqui em cima a aqui vou adicionar aqui ó o active request gauja certo e aí aí, eu vou definir aqui o set, e aí eu posso botar 1 ou menos 1.

**[04:11]** Eu posso botar aqui qual vai ser o valor. Eu posso botar aqui qual vai ser o valor que ele vai trabalhar. Eu vou botar aqui o valor que ele vai ter aqui, certo? Então, sei lá, eu vou botar aqui o valor que ele vai ter aqui certo então sei lá vou botar aqui 71 Oi e aí eu coloco aqui ó é p endpoints barra aqui no caso não faz sentido botar o endpoint barra mas aqui eu tô acertando o valor que ele vai ter nesse momento naquele vai ter aqui nesse momento beleza ah eu vou fazer o seguinte vou botar aqui ative 71 e aí aqui eu vou botar o active 72 o botaque 10 vai e aí o que que vai acontecer deixa eu voltar aqui cad Cadê? Aqui.

**[05:07]** Aqui no caso já está rodando. Está rodando. Então, aqui, vamos lá. Vou fazer a requisição. Aí, se eu vir aqui agora e chamar, o active, cadê? Cadê o active? Aqui, o active requests aqui, ele está 1. Por quê? Porque eu fiz esse set aqui, 1, quando bate no endpoint raiz. Agora, eu vou fazer uma chamada aqui no endpoint do process. Aqui, quando eu bato no endpoint do process, ele vai estar aqui com 10 então agora se eu vir aqui ó a lá ele agora tá a cadeia cadê ó tá como 10 tá então no galge na no galge que que eu vou fazer eu vou sempre trabalhar aqui com o set aí eu defino o valor você vê que que aqui eu tenho o set com o gauge, e eu tenho aqui o edge com o counter.

**[06:09]** Então, aqui eu vou setar o valor, e aqui eu vou setar o valor, e aqui eu vou sempre incrementar o valor. Com o gauge eu seto, com o counter eu adiciono. Tão simples quanto isso, ok? Legal. Com o gauge eu seto, com o counter eu adiciono. Tão simples quanto isso, ok? Legal. Essa forma que eu fiz aqui agora com vocês é a forma estática. Que a gente fez da mesma forma, codificando, colocando lá no endpoint e setando o valor. Eu quero trabalhar agora com a forma assíncrona, onde eu pego esse valor, eu pego esse dado em real time, em tempo real. E aí, ele é muito parecido também com o counter em relação a isso.

**[06:58]** Então, vamos fazer isso aqui agora. Vamos lá, vamos para a tela aqui. E vamos criar agora a minha métrica assíncrona com o GAUGE. E aí, para isso, eu vou fazer o seguinte. Eu vou colocar aqui, eu vou importar aqui uma outra biblioteca, que vai ser a PS útil. Beleza? Eu vou pegar aqui o PS útil. E aí, eu vou fazer o seguinte. Eu vou criar aqui uma funcionalidade que eu vou botar o uso de memória da minha aplicação. Então, eu vou botar aqui, ó, process. E aí, eu vou utilizar aqui o PS útil process para pegar aqui o meu processo beleza e aí eu vou colocar aqui o método vou botar ou melhor uma função aqui ó função para obter o uso de memória do processo, certo?

**[08:07]** E aí ele vai criar aqui para mim. No caso, ele já até criou, né? Eu tenho aqui, ó, getMemoryUsage. E aí ele cria aqui, ó, callbackOptions, certo? Eu vou ter aqui a mesma estrutura, né? Aqui utilizando o callbackOptions, certo? E aqui, no caso, eu posso até tirar esse carinha aqui, certo? Esse cara aqui, beleza? Na verdade, eu vou deixar, vai, vamos deixar ele aqui. E aí, aqui, eu vou ter a memória utilizada, certo? Vou pegar aqui a porcentagem de memória utilizada certo vou pegar aqui a porcentagem de memória utilizada e aí aqui eu vou retornar na aqui a memória que eu tô utilizando essa função ela faz exatamente isso ela simplesmente pega a quantidade de memória que eu tô utilizando certo caso, eu não quero esse cara ainda. E aí, com agora, para eu poder criar esse meu gauge, eu vou utilizar aqui o memory gauge.

**[09:15]** E aí eu vou botar aqui o meter. .create observable gauge. Certo? De novo, galera, acompanhem aqui com o código. código seja que eu não tô preocupado do curso tá criando aqui esse código porque eu quero que vocês peguem a ideia eu quero que vocês peguem o que que eu tô fazendo aqui como é que eu faço para criar essa métrica como implemento isso aqui cara isso aqui o arevo isso aqui para você não vai fazer diferença agora tá eu quero que você foque na criação da métrica então aqui ó observa o gaúcho vou botar aqui ó nem me e aí eu vou botar aqui ó app memory users certo dessa forma aqui beleza aí, vou botar a descrição.

**[10:06]** Cadê? Opa! Não botei a vírgula aqui, né? Não botei a vírgula. Description, uso de memória do processo, certo? Aí, aqui agora, eu vou botar o callbacks. Você vê que é da mesma forma. Do mesmo jeito que eu fiz antes, é aqui com o gauge também e aí eu vou fechar aqui vou fechar aqui o parênteses e aí agora eu já tenho aqui a minha métrica criada, e aí agora vamos lá, vamos rodar esse candango opa, deixa eu ver aqui no module name psutil, vamos pera aí, vamos executar aqui o pip install psutil vamos lá, aqui adicionei vou executar aqui, e aí beleza agora, vamos ver aqui olha lá, uso de memória ele mostra aqui o uso de memória olha lá memory usage, certo?

**[11:16]** e aí eu tenho aqui cadê? deixa eu fazer aqui a chamada deixa eu ver aqui olha lá eu tenho o active request, certo, que daqui no caso está 1, eu tenho aqui o request total, e aí, se eu vir aqui, né, vou mandar esse send aqui, ele vai funcionar aqui também, tá. Eu não sei se eu falei com vocês aqui até agora, mas essa chamada aqui, eu tô fazendo via REST Client, né? Esse arquivo aqui .http, é só deixar aqui o endereço, clicar aqui no send request, mas você precisa ter, ó, essa extensão aqui, ó. Caso você utilize aí também.

**[12:04]** Aqui, ó, REST Client. Esse car também aqui, ó REST Client, esse carinha aqui tá? Eu vou colocar aí disponível pra vocês na plataforma, pra vocês instalarem esse carinha aqui, vou colocar lá no início pra vocês terem esse cara aqui, mas aí é só pegar aqui o arquivo, ele vai tá aí disponível pra vocês, só vir aqui e utilizar sem problema aqui. Mas aí é só pegar aqui o arquivo. Ele vai estar aí disponível para vocês. Só vir aqui e utilizar sem problema nenhum. Beleza? Então aqui você viu comigo como criar a sua métrica do tipo gauge. Onde você vai setar o valor. E de novo, você pode ter isso de forma síncrona e pode ter de forma assíncrona também. Então, você vai ver ali qual a forma que você precisa.

**[12:50]** Se você precisa de um dado que vai ser coletado em tempo real, como Connection Pool, como consumo ali de CPU, de memória, você vai utilizar ali de forma assíncrona. Agora, se você quer trabalhar de forma síncrona. Agora, se você quer trabalhar de forma assíncrona, quantidade de requisições e por aí vai, aí você vai utilizar ali a forma assíncrona, implementando ali no código. Assíncrono, você vai criar a função e ele vai coletar ali em tempo real, conforme o Prometheus vai coletando ali a métrica. Fechou? Então, agora, vamos ver como trabalhar com o histograma, que é o último tipo que a gente vai ver aqui com o OpenTelemetry.

---

← [Adicionando métricas Counter](../m02-instrumentando-metricas/dp19-m02-a04-adicionando-metricas-counter.md) · [Adicionando métricas Histogram](../m02-instrumentando-metricas/dp19-m02-a06-adicionando-metricas-histogram.md) →
