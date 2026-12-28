---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Conceito do REST"
aula: 3
titulo: "O que é REST e quais são seus princípios"
duracao: "10:48"
status: transcrita
conteudo_id: 14736
video_id: "55b10c17-a4eb-45e4-a92f-f93331b3c8f7"
temas: []
---

# O que é REST e quais são seus princípios

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Conceito do REST](f406-m02-conceito-do-rest.md)

← [Historia do REST](../m02-conceito-do-rest/f406-m02-a02-historia-do-rest.md) · [REST vs outros](../m02-conceito-do-rest/f406-m02-a04-rest-vs-outros.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Agora nós vamos definir o que é REST e quais são os seus princípios. Você vai sair dessa aula com um pensamento totalmente diferente se você sabe o que é REST. Quando o Ray Fielden estava criando os conceitos do REST, na verdade, se tinha outro nome. Isso é bem curioso. O nome era HTTP Object Model, ou modelo de objeto HTTP, mas ele resolveu mudar o nome para REST porque ele queria que o nome refletisse o que ele estava tentando fazer, que no fim era espelhar o objetivo da web, que a web no final das contas é uma máquina de estado onde permite você fazer isso. Os componentes irão se comunicar através do protocolo HTTP para transferir o estado de um recurso de um componente para outro componente.

**[00:54]** Então vamos definir aqui o que é REST. Essa definição é a definição tirada direto da fonte da dissertação do próprio Roy Fielding. REST é um acrônimo para Representational State Transfer, ou transferência do estado representacional. Lembra lá da máquina de estado? Mas REST, logo de cara, para poder ficar bem claro, REST é um estilo arquitetural. REST não é uma lib, um framework, uma linguagem. Ele é apenas uma filosofia que entra em arquitetura. E essa filosofia vai guiar a interação entre sistemas distribuídos de hypermedia, ou seja, na própria web.

**[01:44]** entre sistemas distribuídos de HyperMedia, ou seja, na própria web. REST organiza os componentes de uma aplicação para operar como uma máquina de estados, onde cada interação com a web muda o estado da aplicação, transferindo representações dos recursos, ou seja, dados e metadados sobre o estado do recurso naquele momento. Nós ainda vamos definir o que é um recurso, mais algumas informações aqui. Mas a ideia é justamente essa que a gente já tem na web, que eu imagino que você já deva saber de antemão. saber de antemão. Nós vamos ter um cliente e um servidor que vão acabar transferindo estados. O cliente manifesta a mudança desse estado, eu vou ter ali uma API REST que vai fazer essa mudança. Essa mudança é feita através dos verbos HTTPs e também normalmente trocando JSON.

**[02:45]** Isso aqui é importante porque o JSON foi ganhando espaço depois, no início, quando se utilizava o REST. Na verdade, o formato de dados mais utilizado é XML, mas não importa. Não importa o formato de dados que você está utilizando. Esse também é outro detalhe importante. Não é porque você está utilizando XML que deixou de ser REST, não. O REST, inclusive, não define esse formato de dados. Beleza. Então, agora vamos para os princípios do REST. Preste muita atenção nisso aqui. Você vai ver aqui que a gente está conversando, até o momento, nada de API. Então, o REST se baseia em cinco princípios fundamentais. Vamos começar aqui pelo cliente-servidor, que é a própria arquitetura cliente-servidor.

**[03:35]** A separação de preocupações para que o cliente e o servidor possam ser independentes é fundamental, porque o cliente não precisa saber como o servidor funciona e o servidor não precisa saber como o cliente funciona. Eles vão trocar informações através do protocolo HTTP. Isso vai permitir que o cliente seja portável e o servidor escalável. Eu posso trocar o cliente, qualquer tipo de cliente pode fazer requisição para o servidor e o servidor vai poder escalar para poder atender essas solicitações. Enquanto o servidor se preocupa com a lógica de negócio e armazenamento, o cliente se preocupa com a interface de usuário e a interação desse usuário com o servidor.

**[04:46]** com o servidor. E aí nós temos um outro princípio que esse aqui ele acaba sendo embutido pela própria natureza do protocolo HTTP cliente e o servidor. Ou seja, quando você está comunicando ali, não é guardado nada sobre aquela conexão que está sendo feita. Se você quer guardar algum tipo de estado, você vai usar a exceção e cookie como já se usou tradicionalmente. Então, sendo dessa forma, o REST também incorpora esse comportamento por incorporar o HTTP. Cada requisição do cliente para o servidor deve conter todas as informações necessárias para o servidor responder a requisição. O servidor não deve manter o estado da sessão do cliente entre as requisições. não deve manter o estado da sessão do cliente entre as requisições. Isso permite que o servidor seja escalável e tolerante a falhas. Inclusive, na dissertação do Roy Fielding, isso é definido como CSS, que não tem nada a ver com CSS lá do HTML.

**[05:37]** Na verdade, é um acrônimo para Client Stateless Server. Uma vez que o servidor não mantém o estado do cliente, isso permite que tenhamos balanceamento de carga, cache, proxies, qualquer agente intermediário entre o cliente e na sua API, você está quebrando aqui um princípio fundamental. Não que você não possa usar, às vezes, esse recurso por algum motivo, algum requisito. A gente não está julgando, mas se você está usando, você não está trabalhando com o princípio do REST.

**[06:23]** A ideia é sempre ser status. Quando você é status, você tem uma série de benefícios. Imagina só, se o meu servidor não guarda estado, o que vai acontecer? Eu posso escalar, criar réplicas dele o tempo inteiro para poder atender as solicitações do cliente, porque sempre ele já recebe as informações com tudo que ele necessita. E, obviamente, nesse caso, se eu precisar estar autenticado, nós vamos trabalhar com tokens e não precisa ser necessariamente um token JWT, qualquer coisa sempre o cliente vai ser responsável por mandar tudo para o servidor analisar, eu posso criar quantas réplicas, quantos intermediários criar uma malha que for necessária para poder fornecer todo o meu serviço então o status muda todo o cenário. A gente pode colocar ele aqui como um dos agentes principais dentro desses cinco princípios.

**[07:14]** O cache também é importante. O servidor deve definir se a resposta pode ser cacheada pelo cliente ou por um intermediário, pelo próprio servidor. Isso permite que a resposta seja reutilizada e que a rede seja mais eficiente. E cache também é algo muito importante, porque eu não preciso necessariamente ficar processando sempre todas as solicitações. E aí nós vamos ter vários tipos de caches que podem ser feitos, mas só desse nível que a gente é stateless, eu posso ter proxies, reversos, intermediários ali no meio, esses caras podem trabalhar com cache porque ninguém está guardando estado, isso me permite que eu tenha uma comunicação muito mais eficiente. No caso da interface uniforme, a interface entre o cliente e o servidor deve ser uniforme, significando que o cliente deve saber como interagir com o servidor, sem precisar saber como o servidor funciona.

**[08:13]** Aqui podemos ter um cliente acessando um servidor que devolve a ele um cache. Já outro cliente pode acessar o mesmo servidor com retorno sem cache ou até com cache local, enfim. Nós podemos ter aqui uma série de combinações para que eu obtenha a minha resposta, mas a minha interface não muda por conta de ter um componente de cache no meio dessa comunicação. Entende como que a arquitetura é pensada para que ela seja extensível? E além disso, nós vamos ter os padrões de uso das URIs, os verbos HTTP, os status codes e media types. A interface uniforme permite que toda a comunicação entre os componentes seja padronizada e independente de implementação.

**[09:03]** Além de fazer com que a API, no caso, seja autodescritiva ao ter contato com uma outra API REST, o usuário já sabe mais ou menos como funciona o padrão dela porque ela está usando essa mesma interface uniforme. Então, todas as APIs REST vão seguir esse mesmo padrão. E por último, nós temos aqui o arquitetura em camadas. O cliente não precisa saber se está se comunicando com o servidor final, com o intermediário, com o PROX ou com o Cache. Isso permite que a arquitetura seja escalável e segura. Qualquer componente pode ser substituído sem impactar o cliente ou o servidor. Vejamos que interessante, né?

**[09:49]** Ao conhecer os princípios do REST, ainda nem falamos de API, de JSON, de JWT. Ver como é importante entender os princípios do REST, agora você verá o REST com outros olhos. E é esse pensamento que o Ray Fielding tinha feito lá atrás implementando muitas coisas em cima do próprio HTTP 1.1, que rege grande parte da web até hoje. Então, isso é REST. Agora, essa questão de URIs e outras coisas, aí é como a gente vai implementar essa filosofia, as recomendações, e a gente vai vendo isso aqui durante o curso. Mas lembre-se daqueles cinco pilares, como que é flexível para permitir escalabilidade, interface uniforme, e obviamente para resolver problemas que se tinha lá no começo da web também.

**[10:43]** Então, show de bola, pessoal. É isso aí e até a próxima.

---

← [Historia do REST](../m02-conceito-do-rest/f406-m02-a02-historia-do-rest.md) · [REST vs outros](../m02-conceito-do-rest/f406-m02-a04-rest-vs-outros.md) →
