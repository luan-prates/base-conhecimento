---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Elastic Stack"
aula: 13
titulo: "Logs no APM"
duracao: "09:57"
status: transcrita
conteudo_id: 7146
video_id: "49dfcf88-9a27-4436-bda6-44c5dbe947d9"
temas: []
---

# Logs no APM

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Elastic Stack](f309-m02-elastic-stack.md)

← [APM na prática](../m02-elastic-stack/f309-m02-a12-apm-na-pratica.md) · [Configurando nginx](../m02-elastic-stack/f309-m02-a14-configurando-nginx.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? E agora a gente vai começar a falar de um ponto também que é super importante e que faz parte de todo esse ponto quando a gente está falando sobre observabilidade, que é em relação aos logs. Mas aqui é o seguinte, eu quero fazer uma grande separação aqui pra você em relação a essa parte de logs. Por que que eu estou dizendo isso? Porque eu posso fazer com que a minha aplicação, ela gere logs específicos para que o APM possa fazer a, vamos dizer, checkpoints ou marcar pontos específicos ali do que está acontecendo. Então eu consigo capturar esse log de forma mais precisa. Resumindo a história, basicamente eu escolho aonde no meu software eu quero emitir um log e na hora que eu faço isso o APM é capaz de fazer esse reconhecimento. Então esse vídeo aqui que a gente está gravando é pra falar especificamente sobre esse tipo de log que vai nos ajudar. E depois no próximo vídeo a gente vai falar sobre filebit e como que a gente consegue fazer essa coleta de logs também. Maravilha?

**[01:28]** Então vamos nessa aí pra gente conseguir entender melhor como que a gente faz isso e no final das contas é até que é bem simples. Então vamos lá aqui na tela do meu computador. Bom, como você pode ver eu tô aqui no meu APM, tudo normal até aqui e agora eu vou abrir meu Visual Studio Code. Aqui no Visual Studio Code eu vou abrir aqui a nossa aplicação em Python pra te mostrar duas alterações que foram feitas aqui somente pra você se ligar. Uma alteração é no arquivo settings aqui no django, porque nesse arquivo settings a gente adicionou a camada de login e nessa camada de login aqui você vai perceber que um dos handlers que a gente está utilizando aqui pra log é o Elastic APM onde ele vai usar essa classe do login handler que foi fornecida pela própria Elastic quando a gente instalou o Elastic APM aqui no Python. Legal? Então eu tenho aqui os tipos de loggers que eu posso trabalhar. Então aqui somente pra você entender, se eu colocar um logger pra capturar django.db.backends e falar que esse logger é do tipo error ele vai usar o Elastic APM como handler e vai gerar esse log. Tem um outro logger aqui que é o MySite. Esse MySite é do tipo warning. Então se eu utilizar esse log chamado MySite do tipo warning ele também vai mandar aqui pra mim pro APM.

**[03:10]** Legal? Então essa que é a nossa ideia principal aqui que a gente fez a alteração aqui no django. Agora aqui na nossa aplicação, se você der uma olhada aqui na nossa aplicação exemplo e eu for aqui na parte da views, olha só a alteração aqui que eu fiz no sistema. Eu importei aqui basicamente a parte de login, criei aqui uma variável chamada o logger e o getlogger do MySite. Quando eu pego do MySite ele sabe que se eu emitir um log warning ele vai usar o Elastic APM aqui como handler. Legal? Então nesse nosso caso o que vai acontecer? Eu utilizei aqui o logger.warning e eu coloquei aqui dinizis a warning. Legal? E quando eu faço isso o que acontece?

**[04:05]** Quando eu rodar meu programa e se ele cair ali ele vai ser marcado automaticamente pra mim pelo APM. Então sabe aqueles debugs que a gente adora fazer na nossa aplicação? A gente consegue fazer isso em produção de uma forma muito mais decente agora utilizando o APM e utilizando o nosso processo de log. Legal? Então isso vai nos ajudar bastante. Então eu já salvei isso aqui e eu quero mostrar agora aqui pra você como que isso aqui vai funcionar na prática. Então o que acontece? Eu estou aqui na nossa nosso exemplo, vou dar um atualizar aqui pra gente. Legal? Até então tudo bem. E agora quando a gente voltar aqui pro APM e dar um refresh vamos aguardar a parada chegar aqui. A nossa transação, vamos ver aqui já chegou aqui a nossa transação. Aí a nossa transação chegou, mas se você for aqui em Errors, olha só que maneiro galera.

**[05:15]** This is a warning. Então se você voltar aqui no Visual Studio Code é o código que está aparecendo aqui. Então nesse nosso caso eu posso clicar aqui, eu vejo todas as ocorrências que apareceu e eu consigo chegar aqui no código aonde isso foi emitido pra mim. Então agora eu consigo colocar todos aqueles checkpoints na hora que eu quero fazer um debug em produção, mas de uma forma agora muito mais profissional e totalmente amarrada com o meu APM. Então isso muda completamente e você é desenvolvedor você já deve saber disso, o nosso nível de debugging, o nosso nível de entender o que está acontecendo na nossa aplicação. Se eu for aqui na minha transação, ele vai mostrar as transações e agora olha só que maneiro, na hora que eu caio aqui eu consigo ver o que está vindo do CodeProgress, eu consigo ter todos os acessos do que está acontecendo aqui, mas ao mesmo tempo que eu começar a cair na parte de metadata, não é no metadata, é na parte de Errors, a gente consegue pegar todas as informações que a gente acaba precisando. E aqui a gente vai longe, a gente consegue pegar todos os traces que aconteceram aqui, conseguem fazer toda a consulta do banco de dados e tudo mais, mas lembrando sempre que eu tenho agora a opção de eu conseguir trabalhar aqui com tudo o que

**[06:56]** está acontecendo. Deixa eu ver se eu consigo colocar aqui trace logs, aqui ele vai cair na parte de logs, mas essa parte de logs é diferente, porque ela é fora do APM, depois a gente vai cair nela inclusive aqui, mas lembrando galera, quando a gente está no APM, a gente consegue cair para cá, a gente consegue cair aqui, esse aqui é outro teste que eu estava fazendo, onde ele está comparando com o dia anterior, os meus acessos e agora eu consigo cair aqui, para conseguir fazer todas essas ocorrências de erro que ele consegue trabalhar aqui para mim. Maravilha, agora uma coisa importante aqui para você, esse é um recurso da biblioteca do Elastic APM ProDjango, o que você tem que fazer é buscar as bibliotecas oficiais do Elastic APM, para que? Para a sua linguagem principal que você trabalha, então isso é um ponto importante, porque a gente consegue fazer isso com diversas outras linguagens de programação, então se eu chegar aqui e colocar elastic-apm-languages-supported-languages, aqui, acho que essa parte aqui que ele vai mostrar, features, components in documentation, aqui, aqui são os agentes oficiais que ele tem, então ele tem para Go, para Java, .NET, Node, PHP, Python, Ruby e o

**[08:44]** JavaScript para a parte do front-end, então se por exemplo chegar aqui para Node.js, ele vai mostrar como é que funciona essa parada aqui para o Node e como que eu faço o setup, então ele tem exemplo aqui, por exemplo, para eu trabalhar com o Express, então eu vou instalar aqui esse camarada, vou passar o service name, token, API ou URL para fazer a configuração e a partir de aí ele vai começar a pegar toda essa parte do APM, como que eu seto o erro com o log? Coloco aqui, e daí eu coloco aqui, APM capture error e ele vai capturar e vai aparecer o erro lá na APM, maravilha galera, então espero que você tenha gostado aqui dessa parte, porque pra mim é realmente absurdo, ajuda pra caramba a gente conseguir pegar essas informações que são importantes, jogar para o APM e a gente conseguir saber tudo o que está acontecendo.

**[09:43]** Maravilha? Então um grande abraço e no nosso próximo vídeo agora a gente vai falar sobre o que? Sobre logs, mas num nível um pouco diferente, utilizando o que? O Filebit, então vamos lá!

---

← [APM na prática](../m02-elastic-stack/f309-m02-a12-apm-na-pratica.md) · [Configurando nginx](../m02-elastic-stack/f309-m02-a14-configurando-nginx.md) →
