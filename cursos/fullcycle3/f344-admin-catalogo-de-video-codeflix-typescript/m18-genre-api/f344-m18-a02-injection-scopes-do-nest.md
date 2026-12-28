---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - API"
aula: 2
titulo: "Injection scopes do Nest"
duracao: "13:59"
status: transcrita
conteudo_id: 11944
video_id: "ab868028-4c3a-49e1-946e-b3b822b66f97"
temas: []
---

# Injection scopes do Nest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - API](f344-m18-genre-api.md)

← [Sobre a integração de genre com Nest](../m18-genre-api/f344-m18-a01-sobre-a-integracao-de-genre-com-nest.md) · [Registro do servico do unit of work](../m18-genre-api/f344-m18-a03-registro-do-servico-do-unit-of-work.md) →

## Transcrição

**[00:00]** O primeiro assunto que eu quero tratar aqui nessa integração agora com o NEST vai ser sobre o Engineering of Work. Ele vai acabar sendo um serviço registrado ali no NEST. Mas, quando a gente vai registrar um serviço no NEST, existem três formas de a gente fazer isso. Na verdade, vamos colocar assim, não é a forma de registrar, mas colocar o escopo desse serviço. Então, a gente vai colocar o serviço que a gente quer registrar, mas colocar o escopo desse serviço. E o escopo vai mudar a forma como ele vai ser compartilhado entre todo o projeto que está usando aquele serviço ali. E isso vai fazer a total diferença no Unit of Work. Por quê? Vamos pensar o seguinte. Quando eu utilizo o Unit of Work e faço aquele do ou start com o commit depois do rollback, ele vai acabar tendo que gerar uma instância ali do SQLite, que vai ter o transaction dele lá.

**[01:01]** E aquilo ali vai ter que ser isolado de outras requisições que estão sendo recebidas pela aplicação. Essa é a questão. Você já imaginou isso? Então, para poder manter esse isolamento, nós não vamos poder registrar o Unit of Work lá no NEST da forma convencional, que a gente chama de shared. Uma vez que os serviços padrões que a gente registra no NEST, uma vez que ele está registrado ali, o NEST gera uma instânciazinha dele, e ela é compartilhada por todo mundo que está usando. Todo mundo que chegar no container de serviços e pedir a instância do serviço XPTO, vai se retornar o mesmo objeto que foi criado antes. Mas existem outras formas de trabalhar. Então, é isso que eu queria alertar a vocês, porque esse conhecimento é muito importante quando acho que ele muda totalmente a forma que o seu serviço vai ser usado.

**[01:56]** Então, aqui eu deixo como referência essa parte da documentação do Injection Scope. Nós temos três tipos de scopes para poder registrar os nossos serviços. O default, que é esse que eu estou falando, que ele é uma espécie de um singleton, o conceito de um singleton é apenas uma instância só. Não é preciso fazer nada, o NEST já trabalha com ele, mas existem os outros dois, que é o request e o transient. O request significa que a cada request recebida, o NEST vai gerar uma instância nova para aquele contexto da requisição. Enquanto estiver naquele contexto, ele vai devolver aquele serviço para aquela request.

**[02:44]** Imagina que eu estou recebendo 100 mil requests. Então, ele vai gerar esses 100 mil objetos para o EOW, e ele é compartilhado ali naquele contexto, eles estão isolados, cada controller ou serviço que puxarem, por exemplo, o EOW, vão puxar exatamente aquilo que já está... Ele não recria de novo. Para o caso do transient, que não é muito comum, mas ele existe, cada vez que você puxar o serviço, o container de serviços devolve sempre uma instância nova. Então, não tem compartilhamento nenhum. Quando a gente acaba fazendo isso, vamos pegar aqui... A gente tem aquele...

**[03:31]** Naquele app, eu tinha matado ele. Vamos criar aqui... um xptosservice.ts. Então, eu tenho esse serviço aqui, que a gente faria normalmente é colocar um injectable em cima. Então, esse modo aqui é o default. Você registrou ele, ele já está sempre compartilhado. E ainda se ele for um serviço global, ele vai ser facilmente acessado por qualquer um. Facilmente acessado por qualquer módulo. Vamos brincar com um testezinho nesse cara, para a gente poder entender como funciona isso aqui. Vou fazer o spec. Aí, nós podemos criar aqui um teste.

**[04:23]** xptosservice. E aí, eu vou pegar aqui... Eu tenho algum teste que cria... Vou pegar isso aqui. Aí, a gente vai ter que criar... esse módulo de teste aqui, colocando... Deixa eu importar isso aqui. Colocar async. Importo ali. Vai ter providers. A gente coloca o xptosservice. Vamos colocar até uma variávelzinha aqui.

**[05:10]** public key. É isso, igual a string. Aí, eu posso fazer o seguinte aqui. Uma vez que eu tenho esse módulo compilado, eu consigo fazer um módulo e tal. O Coalpilot já sacou aqui o que eu preciso. Vamos colocar um let. Não, um const. Um service1, que eu acabei de pegar. E a gente vai fazer um console. Service1 aqui, beleza. Aí, vamos brincar com os testes aqui. Posso colocar source. xpto-spec.es E dá para brincar com o hot aqui, bonitinho.

**[06:03]** Então, eu tenho ali aqui com o valor undefined, porque eu não defini nenhum valor. Então, se eu chegar e fazer um service key igual a value, vamos tentar pegar um novo serviço. Então, estou pegando aqui o serviço 2. Vamos dar uma olhada no que tem nesse serviço 2. Então, olha só. O serviço 2 mostrou key value. Então, significa que essa alteração que eu fiz aqui persistiu nesse mesmo... É o mesmo objeto, no final das contas. Então, é um serviço totalmente compartilhado. Agora, isso tem que ficar bem claro, porque, às vezes, eu tenho um serviço compartilhado que é um serviço local. Porque, com os módulos do Nest, a gente consegue restringir que um serviço só fica no escopo daquele módulo.

**[06:55]** Então, ele é compartilhado, mas ele pode estar restrito a acesso de outros lugares. Se eu colocar um global, depois a gente vai falar disso aqui, ele pode ficar acessível, mas isso já é outra história. Isso aqui não muda o escopo. Agora, se eu quiser trabalhar com o escopo request, que é aquele que eu falei para vocês. Então, a gente passa aqui um scope. Request importado ali do Nest. Agora, olha que interessante o que vai acontecer aqui. No teste, ele vai falar o seguinte, olha, o xptoService está marcado com um scopeProvider, que ele não vai combinar com esse get aqui, porque esse get, que é o mesmo get, se eu tivesse a instância do app aqui, eu posso fazer um getService, um getService, ele não é compatível.

**[07:52]** Por causa de quê? Porque quando eu tenho um scopeRequest, eu preciso de um contexto da requisição. Ou seja, eu preciso de uma requisição sendo recebida por essa aplicação para que a gente possa capturar esse serviço. Não tem como eu fazer isso. Nós temos até o resolve, que é uma outra alternativa aqui que eu poderia fazer. O resolve, acho que ele retorna uma promise. Então, eu colocaria aqui a promise. Vamos só avaliar aqui o nosso teste. E agora a gente tem o key undefined. Vamos fazer a mudança aqui e a mesma captura.

**[08:43]** Então, aqui vem o resolve. Vamos ver o que ele vai mostrar aqui para a gente. Na verdade, aqui tem o await. Essa alteração aqui foi para a gente poder ver e está aqui a diferença, porque o resolve, na verdade, ele lida com esses dois tipos de scope, tanto com o transient quanto com o scoped. Mas como a gente não tem um scope de request aqui, ao tentar capturar esse serviço, ele vai sempre devolver um novo. Se eu tivesse um scope de request, se eu tivesse uma request envolvida, aí eu poderia fazer a captura desse serviço, ele retornaria o mesmo naquele contexto daquela requisição isolada de outras requisições.

**[09:41]** Inclusive, isso aqui nos testes é até um desafio, porque quando a gente tem um teste desse aqui, que seria um teste mais de integração, eu não estou colocando end-to-end, levantando tudo, fazendo requisições, vocês já viram ali que o get não rola. E às vezes você precisa gerar uma instânciazinha só para aquele contexto daquele teste seu e é um scope de request ou um... O transient até que você não precisa se preocupar, porque sempre vai ter que ser um novo. Mas o request, para ele poder sempre manter um, então tem maneiras de a gente lidar com isso aqui. Mas é isso que precisa ficar entendido. Para que a gente possa, de fato, fazer essa análise do request, eu teria que gerar aqui um server e gerar uma request de fato.

**[10:35]** Não dá para a gente poder fazer esse request sem uma request que esteja envolvida. Isso aqui vai ter diferença lá no Unit of Work, justamente por quê? Vamos abrir o Unit of Work, para ficar bem claro essa questão. Essa transação vai lidar com a camada de aplicação daquela regra de negócio que a gente está executando ali com aquela requisição que chegou na nossa aplicação, que ela tem que ser isolada do outro. Então, eu vou ter que gerar esse serviço com o scope request. Eu não posso gerar shared e transient até que poderia ser, mas por que eu não poderia transient? A gente vai ter, então...

**[11:21]** Vou explicar isso na aula de novo, na aula seguinte de novo, mas a gente vai ter a request chegando. Aí eu posso ter aqui um use case. O use case desencadeia eventos que vão desencadear listeners e eles estão executando aqui antes do use case terminar. Esses listeners aqui podem fazer alterações no banco de dados, então, eu tenho que ter o meu Unit of Work sendo o protetor da consistência dessas transações. Então, toda vez que eu requisitar esse cara, enquanto eu tiver a minha requisição ali, eu tenho que manter aquela instância que foi gerada inicialmente, isolada das outras requisições, mas tem que ser um shared por grupo.

**[12:11]** Então, esse conhecimento aqui é muito importante. O conhecimento também faz com que a gente entenda o impacto na nossa aplicação, porque o cenário perfeito, o mais perfeito que a gente tem, é sempre tentar ter os serviços shared, porque como ele gera uma instância só, então, eu tenho um ganho maior de performance, obviamente, porque eu não preciso ficar regerando, mas existem esses cenários que a gente tem. O request vai gerar uma instância por request, então, ele precisa de um certo processamento para poder gerar essa nova instância. Então, o transient mais ainda, para poder gerar essa nova instância.

**[12:56]** Então, o transient mais ainda, porque cada vez que eu for requisitando ali, ele precisa gerar uma nova instância. Em cenários muito agressivos, a gente tem estratégias... Deixa eu ver se ela está... Tem uma parte na documentação que são os contextos. Eu acho que essa parte... É isso aqui. A gente consegue, por exemplo, trabalhar com o Tenant e outras coisas assim. Consigo criar um contexto ali para ele... Não que isso vai ajudar diretamente o Nunchuk Work, mas eu consigo evitar que serviços requests que estão tendo muito impacto na minha aplicação, que eles sejam regerados, eu posso manter a instância deles baseada em um serviço de contexto aqui, enfim.

**[13:48]** Então, dê uma olhada nesse link aqui dos scopes para você poder dar uma especializada ainda mais nesse conhecimento. Então, pessoal, vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Sobre a integração de genre com Nest](../m18-genre-api/f344-m18-a01-sobre-a-integracao-de-genre-com-nest.md) · [Registro do servico do unit of work](../m18-genre-api/f344-m18-a03-registro-do-servico-do-unit-of-work.md) →
