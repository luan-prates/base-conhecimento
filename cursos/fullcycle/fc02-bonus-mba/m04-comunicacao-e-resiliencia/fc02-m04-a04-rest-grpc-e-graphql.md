---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Comunicação e resiliência"
aula: 4
titulo: "REST, gRPC e GraphQL"
duracao: "08:52"
status: transcrita
conteudo_id: 15395
video_id: "23442fed-e0f7-42e8-b274-58a7f0357681"
temas: []
---

# REST, gRPC e GraphQL

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Comunicação e resiliência](fc02-m04-comunicacao-e-resiliencia.md)

← [Comunicação assíncrona](../m04-comunicacao-e-resiliencia/fc02-m04-a03-comunicacao-assincrona.md) · [Tópicos, Filas, Kafka e RabbitMQ](../m04-comunicacao-e-resiliencia/fc02-m04-a05-topicos-filas-kafka-e-rabbitmq.md) →

## Resumo da plataforma

### REST como escolha conveniente
REST continua sendo a interface síncrona mais conveniente quando o consumidor é amplo, o payload precisa ser legível e a operação se beneficia do ecossistema HTTP. JSON facilita inspeção manual, debugging e integração com ferramentas como OpenAPI, o que reduz atrito em APIs expostas para front-end e integrações externas. Retomando o fluxo síncrono já discutido, essa conveniência faz sentido quando a resposta imediata é necessária e o custo operacional da legibilidade é aceitável. O problema começa quando essa escolha vira padrão automático para qualquer contexto.

### Limites do REST em comunicação interna de larga escala
Em comunicação interna entre muitos serviços, REST pode funcionar, mas isso não significa que seja a opção mais eficiente. Quando milhares de chamadas acontecem por trás dos panos, payload textual, serialização mais custosa e menor aproveitamento de recursos do protocolo aumentam latência, consumo de CPU e uso de banda. O ponto arquitetural não é “REST está errado”, mas sim que a conveniência para humanos pode sair cara para sistemas distribuídos de alta escala. Nesses cenários, a matriz de decisão muda do critério “facilidade de uso” para “eficiência operacional”.

### gRPC sobre HTTP/2
gRPC é uma tecnologia de comunicação síncrona voltada principalmente para integração entre backends, com foco em eficiência, throughput e menor custo computacional. Ele usa HTTP/2 como transporte, então a diferença para REST não está em abandonar HTTP, mas em explorar melhor um protocolo mais moderno com um contrato mais rígido e payload binário. Isso o torna especialmente adequado quando o consumidor não é um usuário humano, e sim outro serviço que precisa trocar dados com alta frequência. Em ambientes grandes, essa escolha reduz overhead sem exigir semântica textual em cada chamada.

### Protocol Buffers como formato binário
Protocol Buffers é o formato de serialização normalmente usado com gRPC para representar mensagens em binário. A principal vantagem não é apenas tamanho menor de payload, mas também menor custo de serialização e desserialização quando comparado a JSON, que é human readable e, por isso, mais pesado para a máquina processar em volume alto. Essa diferença parece pequena em baixa escala, mas se acumula rapidamente em sistemas com muita concorrência e tráfego intenso. O ganho aparece em latência, uso de CPU e custo de infraestrutura.

### Streaming bidirecional no gRPC
gRPC não se limita ao padrão requisição-resposta tradicional; ele também suporta streams, inclusive bidirecionais. Isso permite que cliente e servidor enviem dados progressivamente no mesmo fluxo, sem esperar o processamento completo para começar a transmitir ou responder. O efeito prático é reduzir espera desnecessária e melhorar a eficiência de cenários em que os dados podem ser consumidos em partes. Essa capacidade amplia o uso de comunicação síncrona para casos em que o modelo HTTP clássico seria mais rígido.

### Maturidade operacional do gRPC
gRPC já atingiu maturidade operacional suficiente para uso corporativo amplo, com suporte consistente em várias linguagens e adoção forte em plataformas de backend e observabilidade. A relevância prática aparece em ecossistemas como o Google e em ferramentas como OpenTelemetry, onde eficiência de transporte importa diretamente. Isso reduz o risco de tratá-lo como tecnologia exótica ou experimental. A barreira de adoção costuma ser mais cultural do que técnica.

### GraphQL como resposta ao overfetching
GraphQL surgiu para dar ao consumidor mais controle sobre a forma da resposta, permitindo pedir exatamente os campos necessários. Esse modelo responde ao problema de overfetching, que ocorre quando a API devolve mais dados do que o cliente realmente precisa, desperdiçando banda, processamento e acoplamento de contrato. Retomando o mesmo cenário síncrono do capítulo, GraphQL faz mais sentido quando diferentes consumidores precisam montar visões distintas sobre o mesmo domínio sem multiplicar endpoints específicos. A flexibilidade, porém, vem acompanhada de maior complexidade de operação e governança.

### Adoção prática e limites do GraphQL
GraphQL tem uma proposta forte, mas sua adoção prática não se tornou dominante como muitos esperavam. A razão não é falta de valor, e sim o fato de que a flexibilidade adicional nem sempre compensa o custo operacional, a complexidade de modelagem e os desafios de observabilidade, caching e controle de consultas. Por isso, ele tende a ser uma escolha contextual, não um substituto universal de REST. Quando o problema central não é personalização fina da resposta, REST ou gRPC costumam oferecer uma relação custo-benefício melhor.

### Matriz de decisão: consumidor amplo, backend interno ou resposta sob medida
Quando o consumidor é amplo, a legibilidade e o ecossistema pesam a favor de REST. Quando a comunicação é interna, frequente e sensível a latência e custo computacional, gRPC tende a ser mais adequado. Quando o consumidor precisa compor a resposta sob medida e evitar overfetching entre múltiplas visões de dados, GraphQL ganha força. A escolha correta depende menos de preferência tecnológica e mais do tipo de consumidor e do custo operacional aceitável.

## Transcrição

**[00:00]** Agora que a gente entendeu um pouco melhor sobre comunicação síncrona e assíncrona, a gente tem que começar a pensar que a gente tem várias formas de se comunicar nessas duas categorias. A gente tem a possibilidade e às vezes a gente só acaba utilizando uma. Então, eu vou colocar aqui como protocolos, de forma geral. O que normalmente a gente fala quando a gente vai trabalhar com uma comunicação síncrona? O que é mais antigo do que andar para frente quando a gente está trabalhando hoje em dia?

**[00:46]** A gente está falando em REST, em HTTP. É o que 99% dos sistemas, de forma geral, que são populares, a gente sabe que a gente acaba expondo APIs via HTTP, trabalhando ali com REST, de forma geral. O grande ponto é que o REST, dependendo da situação, ele pode ser uma grande vantagem, porque é um protocolo e é uma forma de comunicação muito comum. É fácil de você debugar, de você olhar um JSON, de você entender como as coisas funcionam. A gente tem ali o OpenAPI, que vai conseguir nos ajudar para bastante coisa, as documentações, ou seja, isso é amplamente utilizado na internet. Então, a gente tem uma tentação muito grande de sempre disponibilizar uma conexão HTTP, principalmente quando a gente está falando de client-server, inclusive o usuário final, eu estou acessando aquele sistema, o meu front-end está batendo naquela minha aplicação.

**[01:48]** Isso aí é super, ultra aceitável, muito recomendado em muitos momentos. Mas a gente tem que pensar que não é só o REST que existe e que em muitas situações o REST acaba sendo até mais inadequado, tá? Mesmo para comunicação síncrona. Por quê? Porque o REST, de forma geral, ele trabalha sobre o protocolo HTTP e normalmente como a gente está enviando informações apenas com JSON e etc., ele não utiliza ali as grandes vantagens do HTTP2, ok? E a gente está falando em JSON. JSON tem uma vantagem muito grande.

**[02:35]** A gente olha, a gente entende. É fácil de debugar. Você coloca em qualquer VS Code, você coloca em qualquer lugar, você consegue olhar, você consegue criar suas requisições, de tudo quanto é forma. Então, isso é uma tentação muito grande, porque é fácil, é simples, todo mundo usa e a gente fica ali sempre confortável em trabalhar. Mas, quando a gente está falando em sistemas muito grandes, grande parte da comunicação desses sistemas não acontece do usuário do front-end pra bater primeiramente num back-end. Acontece por trás dos panos. Essa que é a grande questão. A gente tem no mundo hoje de computação distribuída, que são ali milhares e milhares, sei lá, Mercado Livre tem 30 mil microserviços, Uber tem ali também um trocentos.

**[03:25]** Agora, imagina o seguinte, se todos os microserviços que esses caras se comunicam, mesmo de forma assíncrona, fossem utilizar apenas HTTP para se comunicar. O que isso ia acontecer no final das contas? Ia conseguir se comunicar? Ia. Agora, qual que é a performance disso? Né? Essa aí é uma questão que não quer calar. Existem empresas que não utilizam necessariamente HTTP pra fazer comunicação ali entre os seus backends. Porque existem outros protocolos que dependendo do contexto, eles são mais recomendados. Eu vou falar um muito claro aqui pra você, que é o famoso GRPC, tá?

**[04:12]** O GRPC, só pra você ter uma ideia, virou uma forma padrão de comunicação em grandes empresas pra parte de backend. Foi criado no Google, o Google por trás dos panos, basicamente tudo que é de comunicação que eles trabalham, eles usam massivamente gRPC, mas a questão não é só Google, tá, se você olhar hoje em dia até sistemas de observabilidade você pegar Open Telemetry grande parte de como que as informações de telemetria são passadas são via gRPC, então é claro aqui nesse caso que o gRPC ele é uma forma super adequada de você conseguir trafegar dados de uma forma muito mais rápida, usando muito menos banda, gastando menos recurso computacional.

**[04:58]** Então, nesse caso, nem sempre o HTTP vai ser o melhor protocolo. Deixa eu até melhorar, porque o gRPC o melhor protocolo. Deixa eu até melhorar, né? Porque o gRPC usa o protocolo HTTP2, né? Mas o payload que ele é passado, ele é passado via binário utilizando protocol buffers que a gente vai falar daqui a pouco, tá? Grande sacada também do gRPC aqui é que ele consegue trabalhar de forma, no formato de streams. Então, o que acontece? Eu consigo fazer de forma, inclusive, bidirecional, com que conforme eu vou mandando os dados para você, você já vai conseguindo ler esses dados, e às vezes, conforme você vai recebendo esses dados, você já consegue ir me retornando esses dados sem todo o processamento ter acabado de acontecer. Ou seja, eu consigo otimizar muito a parte de comunicação.

**[05:54]** Além do buffer, além do payload ser um binário que acaba sendo muito menor do que um JSON, o tempo de serialização desse JSON, do JSON é muito maior do que você serial, o tempo de serialização desse JSON, do JSON, é muito maior do que você serializar um binário. Tudo que é human readable, basicamente como um JSON, que normalmente é texto, a gente sempre vai usar muito mais CPU pra gente conseguir fazer essa serialização. No caso, quando você trabalha com protocol buffers, a gente tá falando de um binário, é muito mais rápido você fazer a serialização de um binário para um objeto do que de um texto fazer um uso intensivo de CPU para colocar, nossa Wesley, mas isso é detalhe, não é pega um sistema que tem muita concorrência que tem muito acesso isso faz uma diferença muito grande na velocidade, na latência e no bolso da empresa com a economia de recurso computacional.

**[06:48]** Então, isso que eu tô falando aqui não é questão de nem ser utopia, é só em que eles... Cara, isso já é realidade e ponto, tá? Pra gente é mais cômodo ficar a vida inteira ali com REST, mas acredite, existem outros formatos de trabalho muito interessantes que não são difíceis de utilizar, inclusive o gRPC é muito maduro, tem para tudo quanto é linguagem e é bem simples de utilizar de forma geral. O nível de dificuldade de trabalhar com gRPC, pelo menos para quem está acostumado, é algo muito tranquilo. Tem outro cara aqui, de forma assíncrona, que cada dia a gente vê menos pessoas falando, né, que é o GraphQL. A grande sacada desse cara é você conseguir ter muito mais flexibilidade para receber dados e para enviar dados, né?

**[07:38]** O seu front-end, quem consome, consegue escolher como os dados eles vão ser trazidos e isso aí muda muito o jogo. Mas, honestamente, galera, apesar da ideia ser muito boa, tem, obviamente, empresas que ainda utilizam e tudo mais, eu vejo que esse cara aqui, ele não tem um uso, uma aderência, uma adesão tão grande. Eu lembro que quando lançou, eu pensei que isso ia mudar o jogo, e que, que inclusive REST ia até ter uma boa queda nessa utilização. Muita gente nessa época cogitou que o GraphQL ia ser a forma padrão de comunicação exatamente por conta de todas essas facilidades, mas isso foi coisa que não aconteceu e cada dia mais eu vejo isso caindo em desuso, tá? Próximo vídeo a gente ainda vai falar sobre outros caras, mas a gente vai começar a entrar um pouco na parte de assincronismo e depois a gente também vai falar um pouco sobre os payloads, né?

**[08:42]** No caso, o protocol buffer, a gente vai falar sobre um cara que é o flat buffers, a gente vai falar sobre o JSON e etc. Vamos seguindo aí nos próximos vídeos.

---

← [Comunicação assíncrona](../m04-comunicacao-e-resiliencia/fc02-m04-a03-comunicacao-assincrona.md) · [Tópicos, Filas, Kafka e RabbitMQ](../m04-comunicacao-e-resiliencia/fc02-m04-a05-topicos-filas-kafka-e-rabbitmq.md) →
