---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Conceito do REST"
aula: 4
titulo: "REST vs outros"
duracao: "06:01"
status: transcrita
conteudo_id: 14737
video_id: "5a57a9ca-f449-4bb7-9549-2a2450002f93"
temas: []
---

# REST vs outros

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Conceito do REST](f406-m02-conceito-do-rest.md)

← [O que é REST e quais são seus princípios](../m02-conceito-do-rest/f406-m02-a03-o-que-e-rest-e-quais-sao-seus-principios.md) · [O que é uma API Restful](../m02-conceito-do-rest/f406-m02-a05-o-que-e-uma-api-restful.md) →

## Transcrição

**[00:00]** Salve 10, beleza? Agora que você já conhece o que é REST e quais são os seus princípios, vamos comparar REST com outros estilos arquiteturais, protocolos, enfim. Existe uma confusão do REST com outras coisas e esse esclarecimento é muito importante. Esse esclarecimento é muito importante. Então, quando estamos falando de REST, estamos falando de uma arquitetura de software. A gente já estabeleceu isso na última aula. Então, quando olhamos para ele, ele usará o protocolo HTTP, mais uma série de princípios que vimos no vídeo anterior e outros conceitos para que se implemente um sistema.

**[00:53]** E a gente vai definir depois também o que é uma API RESTful. Então, não tem como comparar REST com o HTTP. REST é uma filosofia. Ele está usando o protocolo HTTP. Também nós podemos pensar numa comparação do REST com o SOAP, mas eles são totalmente diferentes, porque na verdade o SOAP é um protocolo de comunicação, enquanto o REST é um estilo arquitetural, está usando o HTTP. Essa já é a primeira diferença. Ou seja, faria mais sentido fazer uma comparação do SOAP com o HTTP, que é protocolo de comunicação também.

**[01:44]** Mas o SOAP pode usar o HTTP, que é o protocolo de comunicação também. Mas o SOAP pode usar o HTTP para se comunicar, não necessariamente somente o HTTP, mas a ideia é bem diferente. No SOAP teremos um contrato de serviço, aquele velho WSDL, que é um XML, que vai ter um monte de coisas, expondo as chamadas do servidor, e o cliente é altamente acoplado ao servidor, porque ele precisa obedecer esse contrato, precisa ter esse contrato na mão, muitas vezes isso é cacheado. Então isso dificulta a evolução do sistema, além de todas as burocracias envolvidas, além de não ser tão performático assim. E nessa questão aqui do SOAP, SOAP poderia ter sido uma tecnologia que fosse evoluindo para poder atender as demandas, não evoluiu.

**[02:33]** Foi por isso que REST e HTTP ganharam espaço, porque são muito mais simples e flexíveis, além de ser escalável também. Toda aquela ideia ali do REST permitir que a gente seja stateless, mais cliente e servidor, poxa, isso aí tudo, mais a arquitetura em camadas, então permite ela ser de mais flexível e aí vai impactar na escalabilidade. Nós podemos também fazer uma comparação do REST com GraphQL. Inclusive, essa comparação ela é bem mais comum hoje em dia. Mas o GraphQL é uma linguagem de consulta para a sua API. Ele permite que o cliente solicite apenas os dados que ele precisa, o que é muito bom, porque o cliente não precisa fazer várias chamadas para obter os dados que ele precisa.

**[03:31]** E com o REST ele acabaria fazendo isso em determinadas situações. Ele também acaba utilizando o HTTP, mas ele só tem um endereço disponível. Enquanto o REST você vai ter um endereço lá por recurso para poder realizar as chamadas. Então, é bem diferente do REST. O GraphQL resolve problemas como overfitting, overrequesting, que é essa overfitting de você ficar carregando às vezes uma carga maior de dados ou fazer muitas requisições, mas ele não é uma arquitetura de software. Ele é uma linguagem de consulta. Inclusive, pode ser usado em conjunto com o REST. Houve um tempo que se falava que o GraphQL iria substituir o REST, que ele era o futuro e etc, etc, etc.

**[04:20]** Mas isso não aconteceu. O mercado caiu em sobriedade. Inclusive, muitas empresas que adotaram o REST voltaram, ou melhor, que adotaram o GraphQL, voltaram a adotar o REST novamente por quê? o GraphQL apesar de resolver esses problemas, por ele ter um endpoint só dificulta o debug e traz outras consequências, mas eu não estou aqui para poder falar também de vantagens ou desvantagens, mas é porque vem isso à tona e vem o GraphQL como a solução, a bala de prata, ele acaba não sendo. Ele pode ser uma boa arquitetura, ou melhor, uma boa escolha para aplicações maiores, onde se tem muitos devs ou times trabalhando no projeto, você vai melhorar as refatorações ali entre o front e o back-end, porque você cria o seu design de consulta e aí não precisa ficar fazendo refatorações toda hora, a gente consegue colocar ele para poder trabalhar como um gateway ou como um BFF, no back-end e far front-end.

**[05:20]** Então tem casos muito bons de GraphQL, mas normalmente o movimento que se veio já de um bom tempo é as empresas que adotaram regredindo ou dando mais importância a REST e deixando ali o GraphQL como opção. E uma empresa que fez esse movimento, por exemplo, é o próprio GitHub. Então, show de bola, fizemos essas comparações. Sabemos que REST é uma arquitetura. HTTP é o protocolo. Fizemos a comparação com Super GraphQL. Agora já podemos definir o que é uma API. REST nós vamos definir isso na próxima aula. Então é isso aí, pessoal. Até a próxima.

---

← [O que é REST e quais são seus princípios](../m02-conceito-do-rest/f406-m02-a03-o-que-e-rest-e-quais-sao-seus-principios.md) · [O que é uma API Restful](../m02-conceito-do-rest/f406-m02-a05-o-que-e-uma-api-restful.md) →
