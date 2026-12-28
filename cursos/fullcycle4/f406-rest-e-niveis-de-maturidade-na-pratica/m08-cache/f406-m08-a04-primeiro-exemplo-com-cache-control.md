---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Cache"
aula: 4
titulo: "Primeiro exemplo com Cache-Control"
duracao: "09:16"
status: transcrita
conteudo_id: 14864
video_id: "f3f81392-f38f-4c5e-928c-5c68dbeee3d3"
temas: []
---

# Primeiro exemplo com Cache-Control

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Cache](f406-m08-cache.md)

← [Tipos de cache](../m08-cache/f406-m08-a03-tipos-de-cache.md) · [Criando configuração do Nginx como proxy reverso e proxy cache](../m08-cache/f406-m08-a05-criando-configuracao-do-nginx-como-proxy-reverso.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Conte na nossa saga aqui no nosso curso de REST. Vamos brincar pela primeira vez agora com o cache utilizando a própria linguagem da web. Como eu falei, nós não vamos ter um cache configurado no nosso servidor. Você poderia usar um Redis, o próprio banco de dados, para poder armazenar os dados de uma solicitação já feita anteriormente, para que você não tenha que fazer isso anteriormente. Isso aí não tem nenhuma relação direta com o REST. O que a gente vai concentrar aqui é justamente usar os headers ali para poder criar essa linguagem para que os intermediários e os browsers façam esse cache. Então, vamos aqui para a nossa aplicação. A gente tem a parte da API que está aberta. e os browsers façam esse cache. Então, vamos aqui para a nossa aplicação.

**[00:47]** A gente tem a parte da API que está aberta, por exemplo, a consulta de categorias. Categorias no nosso e-commerce não seria algo com uma mudança frequente. Claro que poderia ter aí, às vezes, algumas vezes na semana que as categorias fossem adicionadas, mas talvez modificação poucas, depende disso de como o e-commerce se trata, mas nós podemos concordar aqui, por exemplo, que essa chamada de pegar todas as categorias, ela não precisa ser processada sempre, toda hora. Então, nós podemos usar aqui antes de retornar esse JSON, nós vamos fazer um set cache control que é a principal header do protocolo HTTP que define cache.

**[01:51]** Mas, eu já quero apontar aqui que às vezes você está ali lidando com uma API ou qualquer coisa do browser e tal, você acaba vendo o header pragma que ele também lida com cache, tá? E ele é específico do protocolo HTTP versão 1.0. Aí o cache control veio para poder substituir ele, mas assim, a web é um cenário muito incerto, então a gente não sabe o que ainda está definido, então o pragma também é usado mesmo em 2024. Então, aqui nós vamos definir o max-age. Max-age é o tempo que esse cache vai acabar ficando sendo armazenado.

**[02:38]** Ele não vai ser armazenado aqui no Node.js, ele vai ser armazenado em quem pegar essa resposta. Nós vamos testar com o próprio browser então eu vou colocar aqui, ele é definido em segundos, então eu posso colocar vai ser aqui, eu tenho 1 segundo vezes 60 aí ele vai durar aqui, acho que talvez seria um tempo grande, só para ficar um teste melhor, vamos colocar 20 segundos, que eu acho que vai ser interessante para a gente poder trabalhar. Pronto, então eu defini aqui, agora eu vou rodar a minha API, ela já está rodando ali bonitinha, E a primeira coisa que eu vou fazer É criar Aqui algumas Categorias, né Aí eu tenho a minha consulta Que tá aqui aberta Que inclusive tá passando esse name Mas acho que ela vai conseguir retornar tudo Aqui eu não refatorei Por aquela questão toda Do nível 3, né A gente tá usando o estilo antigo, mas isso não importa agora para a questão do cache.

**[03:51]** A gente já vai ver aqui que o cache control max age igual a 20 está definido. Essa extensão REST client que eu estou usando no VS Code, ela não vai interpretar esse, porque é a ferramenta cliente ali, ou quem está recebendo a requisição, que interpreta se ela quiser. Então, esse REST Client não interpreta o Postman, que é muito famoso para poder fazer essas chamadas, não interpreta logo de cara, dá para implementar algumas coisas ali, ele tem parte de script lá, você pode armazenar esse cache local, fazer algumas coisas, enfim nós vamos usar o browser porque o browser já interpreta e faz o armazenamento no seu cache local e evita que a gente faça a chamada lá para a nossa API, mas lembrar que, para poder fazer esse teste, tem que ter algum endereço aqui rodando para usar o FAT senão ele não funcionaria. E tem já a questão do CORS que está chiando, né?

**[04:48]** Ele já está apitando aqui pra gente. Nós já sabemos configurar CORS aqui o default course options, eu importo a minha libzinha do course, então eu tenho o course para o item aqui que é o que pega ali pela slug e o do collection que é essa listagem aqui. E tenho que também colocar as duas rotas de options. Então deixa eu pegar um exemplo aqui para poder ficar fácil. Então quando eu faço um options para barra categories eu tenho o verbo get e as opções padrões e quando eu faço aqui é só get também não tem esses outros dois. Beleza. Out outro detalhe que eu preciso me preocupar agora com o cores eu não quero tirar o cores para sempre a gente testar com ele porque você vai conviver com esse cores no momento dos seus testes também é aqui no orange que a gente tinha colocado o endereço né eu posso ter aqui a lista de endereços posso ter muitos endereços e ali através dos headers o que interessa é que o access control allow orange é que ele retorne o próprio endereço que está chamando para o browser poder autorizar mas aí já seria outra história, a gente já conversou sobre isso na questão lá do cores aqui eu vou deixar o orange como asterisco apenas para que a gente não tenha nenhum problema para poder fazer a chamada

**[06:36]** então vamos fazer aqui a nossa chamada e pronto na verdade, deixa eu tirar, eu desconsidero essas duas que deram um erro aqui, mas vamos ver o que ele retornou de resultado. Então eu tenho o meu cache control 20, né, e ele tem armazenamento local. Se eu fizer a chamada várias vezes, como que eu sei que ele está pegando do cache ao invés de estar fazendo a chamada? Justamente porque ele está falando aqui, diz que cache então demorou 0 milissegundos, está local então a gente sempre pegaria fazendo fat várias vezes estaria pegando do cache local, então veja que às vezes você usa várias libs aí para poder fazer cache das suas coisas, né?

**[07:28]** Usa local storage lá, né? Chega no local storage e coloca um monte de coisas lá. O próprio browser já faz cache. Às vezes você não tem controle da API, mas normalmente você vai ter um controle da sua API que você está fazendo essas solicitações, você pode usar a própria web. Eu vejo muitas vezes as pessoas não usando o próprio básico das coisas para poder fazer um cache, sempre delegando para uma lib e não entendendo o que está acontecendo por debaixo dos panos. Tá, já passou aqui os 20 segundos, eu vou limpar tudo aqui. Então, vou fazer a chamada novamente. Olha só o que vai acontecer. Ele vai bater lá na minha API.

**[08:17]** Ele vai bater lá. Agora, as chamadas, quantas eu estiver fazendo dentro desse intervalo de 20 segundos, elas sempre vão bater do próprio cache então assim, nós já temos o primeiro exemplo a questão agora para ter um cache bem configurado vai ser utilizar o cache control juntamente, porque nós temos outros headers não é só o cache control para fazer, porque nós temos outros headers, não é só o cache control para fazer isso, nós temos outros headers e diretivas no próprio cache control que, combinadas, vão fazer com que a gente revalide esse cache, a forma que ele tem que ser criado, aonde ele pode ser armazenado, enfim. Então, o segredo, basicamente, é entender essas diretivas e esses outros headers e organizá-los na API para que a gente possa usufruir desse cache pessoal.

**[09:12]** Então, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Tipos de cache](../m08-cache/f406-m08-a03-tipos-de-cache.md) · [Criando configuração do Nginx como proxy reverso e proxy cache](../m08-cache/f406-m08-a05-criando-configuracao-do-nginx-como-proxy-reverso.md) →
