---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Tracing com Jaeger"
modulo: "Introdução"
aula: 1
titulo: "Introdução a Tracing"
duracao: "08:29"
status: transcrita
conteudo_id: 229
video_id: "f753d379-22ec-43b1-b8bb-6e991f9879ea"
temas: []
---

# Introdução a Tracing

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Tracing com Jaeger](../dp11-tracing-com-jaeger.md) › [Introdução](dp11-m01-introducao.md)

[Introdução ao Jaeger](../m01-introducao/dp11-m01-a02-introducao-ao-jaeger.md) →

## Transcrição

**[00:00]** Fala aí, Cubidev! Beleza? Bom dia, boa tarde, boa noite. Cara, é um prazer ter você aqui nesse módulo. Nós já falamos aí sobre observabilidade, falamos sobre métrica e sobre log, mas faltou aí o último pilar da observabilidade, faltou falar sobre tracing. Então, esse módulo aqui é dedicado para você entender os fundamentos de tracing e implementar ele com ferramentas amplamente utilizadas no mercado que é o Open Tracing e o Jager mas antes de começar a falar sobre o uso de implementação do Trace vamos entender aqui o que é Trace porque ele é fundamental quando se pensa em trabalhar com microserviços com sistemas distribuídos quem cuida justamente do fluxo de eventos quando se tá transitando em vários microserviços e você cubedev profissional de elite que tá aí querendo se diferenciar no mercado sem dúvida, esse conhecimento vai te colocar mais um passo rumo à elite.

**[01:06]** Então vamos lá. O que é o tracing? O tracing é o rastreamento do fluxo de eventos de uma requisição entre os processos transitados. Enquanto o log foca no fluxo de eventos de um determinado processo, o tracing analisa todo o percurso para uma análise mais detalhada do comportamento do fluxo em si. Ficou meio complexo, né? Mas vamos voltar um pouquinho no log e entender aqui como o Tracing complementa o log. Quando nós falamos lá sobre log, eu falei sobre fluxo de eventos, que o log é o registro de vários eventos que acontecem ali na minha aplicação, no meu serviço, no meu microserviço. Quando o desenvolvedor está ali desenvolvendo o microserviço, desenvolvendo uma aplicação, quando acontece um problema, ele vai lá no arquivo log, utilizando um mecanismo de log centralizado como o lock que a gente viu vai lá consulta os logs e entende o que aconteceu na aplicação verificando todos os eventos que foram registrados certo beleza mas quando a gente fala em microserviços eu não tenho ali apenas a minha aplicação sendo executado o meu microserviço eu desenvolvo o meu microserviço mas a minha aplicação sendo executada o meu microserviço desenvolvo o meu microserviço mas a minha aplicação é muito mais complexa porque ela é formada por um conjunto de microserviços certo e quando eu tenho um problema em um determinado microserviço microserviço D aqui por exemplo e eu registro o log pode estar tudo certo com a minha aplicação aplicação pode estar toda correta mas o problema pode vir de outro micro serviço que chamou ele que faz parte ali da requisição

**[02:53]** e do fluxo certo transitando por vários microserviços então só o log ele não vai me ajudar a verificar o meu problema porque o meu log não tem ali todos os insumos necessários para que eu saiba o que realmente aconteceu, já que o problema pode ter vindo do microserviço B aqui nessa ilustração, algum dado que veio errado, que deveria ter vindo de outra forma e veio de uma maneira errada. E para isso vem justamente o tracing, errada e para isso vem justamente o tracing para eu poder verificar todo o fluxo que aconteceu até chegar ao meu microserviços então o tracing ele é o conjunto de eventos que acontece em um fluxo de requisição em um fluxo de chamada de, onde os meus eventos vão ser registrados para todos os microserviços que essa requisição passou, esse determinado fluxo passou.

**[03:54]** Então, por isso que o Trace é tão importante quando se trata de microserviços, porque no Trace eu vou ter o registro não só do fluxo de eventos de um processo mas eu vou ter o registro de todos os eventos de todos os microserviços que o fluxo de requisição passou então ele é muito mais completo quando se trata de depurar um fluxo certo o log ele cuida apenas da aplicação do processo e o tracing ele cuida do fluxo essa é a diferença e eu tenho a forma aqui de visualização do trace olha aqui ó onde eu tenho o trace e eu tenho justamente aqui ó a chamada do microserviço A passando pelo microserviço B que o microserviço B chama o microserviço D e depois dessa chamada ao microserviço B que o micro serviço B chama o micro serviço D e depois dessa chamada ao micro serviço B eu tenho aqui a chamada do micro serviço C aqui ó no final certo então aqui ó eu tenho todo o fluxo que foi feito a partir do meu micro serviço A que vai cuidar de todo o fluxo de negócio, certo? E no Trace, eu tenho alguns componentes aqui importantíssimos para formar o meu Trace.

**[05:10]** Eu tenho o Trace, que é justamente o conjunto de todo o fluxo, todos os microserviços que ele passa e todos os eventos registrados. Eu tenho o Spam, que é um bloco de operação que acontece dentro de um microserviço. E dentro do Spam, eu tenho a tag e tem o log. A tag são elementos chave de valor que eu posso registrar naquele determinado spam e o log são fluxos, são eventos que acontecem em um determinado momento naquele spam. Nós vamos falar mais sobre eles lá na frente. E eu tenho o spam context Context, que tem o Trace ID e o Spam ID para que com isso eu consiga registrar e cadastrar e ter a visibilidade de todos os dados do meu Trace, certo? A gente vai falar mais sobre esses elementos depois, mas o importante agora é entender o que é o Trace e como implementar esse cara. Para implementar o Trace, eu tenho a implementação a nível de aplicação e a nível de ferramenta.

**[06:09]** A nível de aplicação, eu vou utilizar ferramentas e bibliotecas no meu código para inserir o Tracing. Tem como fazer isso sem modificar minha aplicação, Fabrício? Tem. Você pode utilizar serviços como Service Mesh ferramentas como Issue que vão te dar um nível de tracing das suas aplicações e do seu microserviço, mas para você implementar a nível de código, você vai ter que ter alteração na sua aplicação e podem ter casos que mesmo você utilizando o Issue, você vai ter que ter também implementações de código para ir num detalhe maior ali no fluxo de evento maior do seu Tracing certo e eu tenho também o uso de alguma ferramenta porque o Tracing além de ser coletado pela aplicação ele precisa ser enviado para algum lugar e aí vai entrar essas ferramentas aqui para aplicação eu tenho bibliotecas do OpenTelemetry e o OpenTracing certo o OpenTracing ele é uma um conjunto de especificações de API e de bibliotecas e o OpenTelemetry é a união do OpenTracing junto com outro projeto que formou o OpenTelemetry Fabrício se eu for implementar algo do zero, o que eu vou utilizar?

**[07:26]** Você pode utilizar qualquer um dos dois. Eu recomendo que você utilize o OpenTelemetry. Nós vamos falar sobre ele futuramente nesse módulo. Eu vou incluir o conteúdo também do OpenTelemetry em uma nova versão, em breve. E o OpenTracing ainda é muito muito utilizado então vale a pena a gente ver aqui também certo e a nível de ferramenta eu tenho o Zipkin certo e eu tenho também o Jager e o Grafana tempo essas são as principais ferramentas existem outras também muito utilizadas no mercado mas eu tenho como fazer isso com o Elasticsearch também tem como ter o Tracing também no Elasticsearch mas esses três aqui são amplamente utilizados e o Jager é um projeto criado pelo Uber Cloud Native que vale muito a pena você entender como ele funciona porque ele é um dos mais utilizados aí no mercado hoje nós vamos ver aqui o Open Tracing e o Jager

---

[Introdução ao Jaeger](../m01-introducao/dp11-m01-a02-introducao-ao-jaeger.md) →
