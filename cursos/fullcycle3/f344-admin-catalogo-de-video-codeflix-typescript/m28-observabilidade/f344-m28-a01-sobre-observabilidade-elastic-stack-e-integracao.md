---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Observabilidade"
aula: 1
titulo: "Sobre observabilidade, elastic stack e integração com o Nest.js"
duracao: "07:22"
status: transcrita
conteudo_id: 12215
video_id: "b281f2e8-b396-4438-9d59-ee8a3251e33a"
temas: []
---

# Sobre observabilidade, elastic stack e integração com o Nest.js

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Observabilidade](f344-m28-observabilidade.md)

← [Implementando testes com a autenticação nos endpoints](../m27-autenticacao/f344-m27-a10-implementando-testes-com-a-autenticacao-nos.md) · [Como o Docker captura logs dos containers](../m28-observabilidade/f344-m28-a02-como-o-docker-captura-logs-dos-containers.md) →

## Transcrição

**[00:00]** Salve deus, beleza? Continua a nossa saga aqui no nosso CodeFlix, nosso time do catálogo. Vamos agora para o nosso módulo de observabilidade. É um módulo muito importante aqui no curso, porque ele vai te esclarecer que você pode fazer isso de uma forma muito mais simplificada do que você imagina, e também sempre vai poder lembrar que isso é essencial para os nossos projetos. Se você não tem observabilidade no seu projeto, você está dando um tiro no escuro. Você não sabe para onde a sua aplicação vai. Você está pilotando um avião com os olhos fechados. Se você não tem métricas, se você não tem logs, se você não tem tracing, ainda mais no ambiente de micro-serviços.

**[00:47]** Não tem como, gente. Isso aqui não tem o que negociar. A gente tem que ter isso, mesmo que a sua aplicação seja mais simples. E aqui vem o segundo puxãozinho de orelha. Nós temos o módulo de observabilidade no Full Cycle, que define todos os fundamentos básicos, logs, métricas, tracing, mostra ali a Elastic Stack. Então, eu estou partindo do princípio que você viu. Se você não viu, vai lá e vê. Não vai demorar muito. Pelo menos vê o módulo e volta aqui que a gente vai fazer a integração com o Nest ES. Então, a ideia é que a gente consiga capturar não só logs, mas qualquer outra coisa que a gente queira ali do Nest ES e jogar isso lá para a stack da Elastic.

**[01:36]** Então, nessa aula, eu quero apresentar a ideia refrescando do que vocês viram lá no módulo do Wesley e entendendo como a gente vai fazer isso na nossa aplicação. Então, bora aqui para o browser. Peguei uma imagem do próprio site lá da Elastic. Então, vai ser basicamente essa arquitetura que nós vamos ver. Imagina situações que você tenha a sua aplicação gerando dados. Ela pode gerar informações importantes, logs e tudo mais, e a gente queira jogar isso para algum lugar. Isso é um trabalho muito grande, porque não é somente jogar. Às vezes, você quer tratar essa informação, fazer filtros, melhorar o formato desses dados.

**[02:22]** Então, isso dá muito trabalho. Então, para isso que nós temos dentro da stack da Elastic, o Filebit, que é um cara que vai capturar dados e jogar para outro lugar. Então, imagina que eu tenho ali logs na minha aplicação, posso ter logs do Indynex, logs do Nest, logs do Apache, qualquer coisa que você quer gerar, qualquer arquivo. Você consegue pegar até SD-out também, enfim, você consegue pegar qualquer coisa e jogar para... Outras aplicações, que não é só da Elastic. Eu posso jogar para o Apache Kafka, posso para o Redis. Então, a gente consegue jogar. Essas duas aqui são, claro, ferramentas da própria stack da Elastic. Então, nós temos ali o Elasticsearch como banco de dados NoSQL, que guarda essas informações, e o Logstash, que é a ferramenta de logs da Elastic, que ela usa o Elasticsearch para poder recuperar essas informações, mas ela é um painel que vai nos ajudar a entender o que está sendo logado.

**[03:24]** Então, o Filebit que está fazendo esse trabalho aqui no meio de jogar. Mas o Filebit é uma ferramenta muito versátil. Ela permite que você trabalhe com ela de... Vou colocar três maneiras aqui. A primeira delas é você colocando esse Filebit como um processo dentro do seu próprio container, junto com a sua aplicação, por exemplo. Eu conseguiria baixá-lo, jogando aqui junto com o Node, e com determinada configuração, ele vai pegando logs, vai pegando as informações pertinentes, e aí ele joga para onde eu quero. Então, ele pode rodar junto com o processo no seu container. Mas também como ele se roda como um serviço, eu posso fazer requisições HTTP.

**[04:14]** Então, aqui no meio do Nest, eu posso criar um logger aí da vida, que eu passo uma informação para ele, ele vai pegar e vai enviar como HTTP para o Filebit, e o Filebit se vira lá para poder jogar para onde ele quiser. Então, tem essas duas alternativas. Essa alternativa de rodar como um processo ali dentro do container é quando você quer algo bem mais específico. Acaba dando um pouco de trabalho, você tem que rodar com o processo dentro do container, saber se essa ferramenta continua rodando, que ela pode parar de capturar as informações, mas aí você, com ela rodando ali, você pode fazer outras coisas mais específicas. HTTP já permite que a gente tenha uma comunicação mais restrita, envia somente o que a gente quiser, você cria um serviço HTTP ali no seu projeto, e vai enviando as informações conforme for adequado.

**[05:05]** E tem um outro modo. Esse modo que a gente vai usar, que é o terceiro, que é rodando ele totalmente de forma independente. E ele vai conseguir pegar as informações dos nossos containers, eu posso ter múltiplos containers do Nest rodando ali, e ele vai acabar jogando ali para o Logstash, que vai armazenar no Elasticsearch. Mas como que isso funciona? Pensando aqui no ambiente de containers, a gente levanta um container ali com o Docker, na parte de infraestrutura do Docker, ele tem acesso às informações que o container está gerando lá dentro dele mesmo, os logs e tudo mais. Então, eu consigo gerar esse serviço do Filebit sendo externo, esse é um container totalmente diferente.

**[05:57]** E eu falo para ele, você vai ler uma pastinha aqui do Docker, que vai acessar determinados containers aqui capturando os logs e joga lá para o outro lugar. Então, veja, os containers nem vão saber que as informações estão sendo capturadas. E dessa forma, a gente consegue também fazer com o Kubernetes da vida. Imagina lá que você tem centenas de containers, você configura o seu Filebit como um serviço e o Kubernetes tem acesso aos logs de todos os containers. Então, você vai pegando as informações ali e vai jogando. Isso acaba, de certa forma, simplificando essa infraestrutura porque você não precisa ficar mexendo em nada nos seus containers para poder fazer essa captura de logs.

**[06:43]** Você vai desenvolvendo da forma que você quiser e você vai pegando as informações e jogando. Então, de uma forma geral, nós temos várias formas de trabalhar. O importante é que a gente tenha ciência disso e tenha ciência também dessa terceira forma que é bem libertadora para quem está desenvolvendo que você não precisa ficar se preocupando em rodar o Filebit dentro do container, ficar fazendo requisições HTTP. Maravilha, pessoal. Então, esse é o nosso desafio aqui. A gente vai fazendo isso com o Kubernetes. Vamos lá. E até a próxima.

---

← [Implementando testes com a autenticação nos endpoints](../m27-autenticacao/f344-m27-a10-implementando-testes-com-a-autenticacao-nos.md) · [Como o Docker captura logs dos containers](../m28-observabilidade/f344-m28-a02-como-o-docker-captura-logs-dos-containers.md) →
