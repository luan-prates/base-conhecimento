---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Cache"
aula: 3
titulo: "Tipos de cache"
duracao: "09:25"
status: transcrita
conteudo_id: 14863
video_id: "414e0674-90f2-4158-9266-223fbb063f5b"
temas: []
---

# Tipos de cache

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Cache](f406-m08-cache.md)

← [Razões para nao cachear ou tomar cuidado com o cache](../m08-cache/f406-m08-a02-razoes-para-nao-cachear-ou-tomar-cuidado-com-o.md) · [Primeiro exemplo com Cache-Control](../m08-cache/f406-m08-a04-primeiro-exemplo-com-cache-control.md) →

## Transcrição

**[00:00]** Salve Deus, beleza? Continuando essa saga aqui no nosso curso de REST, nós vamos falar agora sobre os tipos de cache, antes que a gente comece a trabalhar com o cache propriamente dito, que nós vamos implementar isso na nossa API. Então vamos imaginar o seguinte cenário que nós vamos ter na maioria dos casos, que é um servidor de origem, que estaria a nossa aplicação Node.js, nossa API, que agora nós podemos chamar ela de uma API RESTful, e um browser qualquer que vai fazer as suas devidas chamadas. Então, a gente vai ter uma troca aqui de informações, requisição e resposta. Então, quando esses dois estão trocando informações, todos os dois podem ter um cache.

**[00:51]** Vamos considerar o cache como um storage qualquer. Então, aqui o meu servidor pode ter o storage de cache dele, não é o banco de dados, pode ser às vezes o banco de dados, e o browser também tem o seu storage local, ele está armazenando no seu disco, aí de alguma forma não importa. Então, também aqui na nossa API, eu não quero expor alguma ferramenta específica, tanto faz qualquer ferramenta que você esteja utilizando para poder fazer o cache. Então nós temos aqui o cache. alguns headers que nós vamos ver aqui durante esse capítulo.

**[01:48]** E esses headers, eles mudam, podem mudar o comportamento de como o servidor vai devolver essa resposta aqui pra gente. Então nós vamos ter headers de cache. E aqui headers de cache também. O uso de um cache no servidor de origem não é algo obrigatório. Inclusive a nossa API no momento ali não tem um... a gente vai trabalhar inclusive sem um servidor de cache. Mas obviamente quando eu receber aqui uma solicitação eu posso estar cacheando ali a listagem de produtos, né? A listagem de produtos. E devolver essa listagem já aqui para o browser, sem que eu tenha que acessar o meu banco de dados e fazer uma série de solicitações.

**[02:42]** uma série de solicitações. Mas a vantagem de usar o cache através do idioma do protocolo HTTP é que nós podemos, ao invés de ficar fazendo as chamadas sempre para o servidor de origem, nós podemos manter esse cache local. Então essa listagem aqui que já está cacheada, para que eu não tenha que reprocessar ela para os milhares de solicitações que eu possa receber, ela vai ser cacheada aqui também durante um intervalo de tempo que eu determine, tem várias configurações que podem ser feitas, então toda vez que eu precisar dos produtos, o browser vai pegar local e não vai acessar mais o meu servidor. Então tudo isso através desses headers. Principalmente os headers da resposta, que eles vão determinar como que o browser vai armazenar, por quanto tempo, de que forma vai armazenar esse cache.

**[03:38]** Mas a web, como nós já vimos aqui durante o curso, é algo bem mais complexo do que isso. A gente não tem somente o browser e o servidor Node.js acessível diretamente ou a sua aplicação. Normalmente nós podemos ter aqui uma série de outros componentes intermediários, justamente o que a gente estava falando lá na nossa arquitetura. Eu posso ter aqui uma infraestrutura de servidores que estão na frente, que esses servidores vão interceptar essas requisições que são passadas aqui pelo browser e aí cada servidor pode passar por outro servidor que vai passar por outro servidor e que vai chegar aqui no meu Node.js.

**[04:27]** Então, na hora de devolver a resposta, ele devolve aqui e aí vai devolvendo de volta até que se tenha a resposta aqui novamente. Às vezes nem tem noção dessa infraestrutura dependendo da infra que está sendo utilizada. Então quando nós temos esses servidores aqui, nós podemos, aqui a gente chama de intermediário esses caras são os intermediários. Eles estão ali entre o cliente e o servidor de origem. Dentro desses intermediários, nós podemos, para a questão do cache, fazer uma categorização deles em duas categorias. proxys-reversos e proxy-cache.

**[05:28]** O proxy-reverso nós vamos utilizar, inclusive, com o Nginx. Eu poderia ter aqui o Nginx. O proxy-reverso serve justamente para poder ajudar a... Aqui a minha ferramenta vai me trollar aqui, mas eu tenho que arrumar alguma forma de... Mandar ela para cá, olha só o que ela fez aqui comigo, né? Pronto. Dei uma consertada nela aqui. O proxy reverso vai ficar na frente do nosso servidor para que nós possamos organizar melhor essas requisições que estão chegando. No caso, por exemplo, do Node.js vai ser muito importante, a gente não expõe o Node para a internet. Então pode ser o Nginx, pode ser simples para poder fazer as configurações, ele só pega e repassa.

**[06:26]** Então, nesse servidor aqui de proxy, eu posso ter o cache dele também. Esses outros servidores aqui, eu posso às vezes ter um servidor intermediário, que é um servidor de ingresso, para que ele possa ingressar aqui na minha infraestrutura e ele não só passa por esse proxy reverso, mas pode passar por um outro proxy que está na frente de uma outra aplicação. E aqui nós podemos ter o proxy cache. O proxy cache, ele fica o mais perto possível o mais perto possível do cliente. Just justamente para poder evitar que o cliente passe por todo esse caminho para poder acessar a solicitação.

**[07:12]** Então, esse carinha aqui também pode ser inclusive um próprio Nginx, como podem ser outros. Eu bato aqui, se o cache estiver tudo ok, eu já devolvo. Então, às vezes esse proxy cache pode ser algo do seu próprio provedor de internet ou algum outro serviço que você contratou. Vai ser muito mais rápido eu pegar a resposta daqui, enfim. Então, por isso que nós temos que ter essa arquitetura que é independente, apesar de todo mundo estar se comunicando aqui, eu não tenho uma dependência de estado, se eu tiver um stateful dificulta demais para poder trabalhar com cache principalmente. Então eu tenho que ter uma infraestrutura em que eu consiga tirar esse proxy cache, ela continua funcionando, ou adiciono mais uma camada e ela continua funcionando.

**[08:04]** cache ela continua funcionando ou adiciono mais uma camada e ela continua funcionando. Então é igual ao computador, você pode trocar sua memória ou seu HD por qualquer outro você tem que trocar a máquina inteira. Então nós podemos ter toda essa infraestrutura aqui para que nós tenhamos mais otimização nessa comunicação. O que nós vamos fazer aqui durante a aula? Nós vamos configurar, na verdade, dois em um. A gente vai fazer o NGINX com o Proxy Reverso ser também um Proxy Cache. Nós podemos trabalhar com o servidor fazendo as duas coisas ao mesmo tempo, até mesmo para poder simplificar o nosso exemplo. Mas no momento que o Node determina que os headers, ele determina ali a resposta com os headers de cache, esses headers informam todos esses servidores aqui, se eles podem cachear e da forma que eles podem cachear, e vai chegar lá no browser também e vai informar se ele pode fazer o cache ou se não pode fazer o cache. Então a web foi pensada em toda essa arquitetura aqui pra que a gente tenha essa comunicação eficiente, tá? Então show de bola, pessoal. Já tivemos esse panorama aí, agora vamos meter a mão na massa pra entender como que isso funciona. Então é isso aí e até a próxima.

---

← [Razões para nao cachear ou tomar cuidado com o cache](../m08-cache/f406-m08-a02-razoes-para-nao-cachear-ou-tomar-cuidado-com-o.md) · [Primeiro exemplo com Cache-Control](../m08-cache/f406-m08-a04-primeiro-exemplo-com-cache-control.md) →
