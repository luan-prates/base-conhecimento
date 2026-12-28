---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 1
titulo: "API Composition parte-1"
duracao: "10:46"
status: transcrita
conteudo_id: 9308
video_id: "9336c4eb-d6b0-421e-9ff5-f1f7ebac6f57"
temas: []
---

# API Composition parte-1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [Estratégias de APIs](../m05-coreografia-vs-orquestracao/f324-m05-a04-estrategias-de-apis.md) · [API Composition parte-2](../m06-patterns/f324-m06-a02-api-composition-parte-2.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora, nesse capítulo, eu quero falar com vocês sobre alguns padrões que normalmente são bem comuns quando nós estamos trabalhando com micro-serviços. Só para você saber, existem muitos, muitos, muitos, muitos, eu acho que se bobear centenas aí de padrões para você trabalhar com micro-serviços, mas sempre tem alguns que a gente utiliza e normalmente esses caras que a gente acaba utilizando, eles são úteis porque são necessidades muito claras que a gente acaba tendo no dia a dia e que provavelmente você já deva ter pensado em alguma coisa desse tipo. Vou dar um exemplo muito claro para você agora.

**[00:48]** Vamos imaginar que você quer gerar um relatório e na hora que você vai gerar esse relatório, você percebe que metade dos dados que você precisa para esse relatório está em um micro-serviço e a outra metade dos dados estão em um outro micro-serviço. Então como que eu gero esse tal desse relatório? Você consegue perceber que quando a gente está trabalhando com aplicações distribuídas a gente começa a ter problemas que normalmente a gente não tem quando a gente está trabalhando com sistemas monolíticos e é por conta disso que esses tipos de padrões, eles nos ajudam porque são casos conhecidos para que a gente consiga fazer implementações e sem gastar muito tempo quando a gente tem esses tipos de problema.

**[01:40]** E quando eu falo é gastar muito tempo, é gastar muito tempo para conseguir pensar numa solução. Eu não estou dizendo que a codificação disso é rápida, eventualmente pode dar um bom trabalho também. E aproveitando esse exemplo do relatório, que provavelmente eu devo ter te deixado um pouquinho pensando, qual padrão que a gente poderia trabalhar para resolver esse tipo de problema? Então vamos lá, vamos falar sobre esse cara especificamente agora. A gente tem um padrão, quando a gente está trabalhando com micro-serviços, que ele é chamado de Composition, API Composition basicamente.

**[02:26]** Você pode chamar esse cara aqui, API Composition, deixa eu deixar ele bem grandinho aqui para você conseguir enxergar melhor esse cara. O que o API Composition faz? Já dá para entender que a gente vai conseguir compor informações. Então nesse nosso caso, vamos imaginar aqui que eu tenho o meu relatório. Então eu quero ter um barra, sei lá, relatórios, show de bola, e parte desses relatórios, então eu tenho um serviço A, e eu tenho aqui o meu querido serviço B, olha só que muito louco, metade dos dados estão em cada ponto.

**[03:19]** Como que eu consigo, por exemplo, resolver esse tipo de coisa? Algumas coisas aqui que você pode perceber, elas são um pouco óbvias. Uma parte óbvia desse tipo de coisa é o seguinte, vamos imaginar que esse cara aqui, ele é um front-end. Então se ele é um front-end aqui, o que vai acontecer? Ele vai fazer uma requisição, sei lá, get para cá, outra requisição, get para cá, vai juntar os dados e vai exibir o bendito relatório na tela. Isso é uma possibilidade que eu acabei de colocar aqui para vocês. Então aqui eu vou colocar, vamos dizer, como um client, e eu vou colocar, por exemplo, um front-end que eu acabo tendo.

**[04:12]** Show de bola? Então está resolvido esse meu querido problema, mas a gente pode ter uma outra situação. A gente pode ter uma situação que, às vezes, o serviço que a gente quer prestar, que a gente quer trabalhar, ele não necessariamente vai para um front-end. Eu preciso ter realmente um serviço que gera aquele relatório ali para mim. Então o que eu posso ter aqui no final da história? Eu posso ter um serviço específico de relatórios, e esse cara vai fazer essa minha composição, então ele é um service composer aqui para mim. E o que ele vai fazer?

**[04:58]** Ele vai fazer uma chamada para o microserviço A, microserviço B, vai pegar os dados e daí vão imaginar que eu tenho, sei lá, um front-end, aí o front-end pode chamar esse cara. Então isso aqui é uma outra opção que a gente acaba tendo. Olha só que interessante. Então se você pensar bem, não é algo de você ficar pensando, nossa Wesley, descobrimos a pólvora. Não é. Mas saiba, a gente tem situações que acabam trabalhando dessa forma. Outras formas que a gente tem aqui de resolver esse problema, provavelmente você já ouviu falar em API Gateway, se você nunca viu, dê uma olhada nessa parte de API Gateway.

**[05:47]** Então a gente pode colocar aqui uma API Gateway, aqui na frente, o que a API Gateway acaba fazendo aqui no final das contas, ela faz os redirecionamentos e as junções dessas informações. E a API Gateway pega essas informações e retorna para o usuário. API Gateway, elas são muito boas para fazer isso. Mas o que acontece, galera, a gente tem que pensar que tudo que eu estou falando aqui para vocês, é referente a dados. Vamos lembrar, tudo que eu estou colocando aqui de exemplo para você, é referente a data, dados, ou seja, sem regra de negócio.

**[06:38]** Estou pegando o dado, compondo esses dados e eu estou precisando dessas informações. Então isso pode acontecer. Qual é o problema? Isso dá para a grande vantagem, é muito claro, que a gente acaba tendo. A gente tem, a gente consegue compor dados de diversos serviços e a gente consegue retornar um resultado só diminuindo a complexidade do client ou qualquer coisa desse tipo. Então a gente consegue, vamos colocar aqui, a gente consegue, por exemplo, compor informações de diversas fontes, de diversos serviços e isso aqui para mim é uma bela de uma vantagem.

**[07:33]** Não tem como, a gente vive isso no dia a dia. Por outro lado, a gente tem uma série de desvantagens. Qual que é a primeira série de desvantagem? Você pode ter problema de disponibilidade. Por que que eu tenho problemas de disponibilidade, por que que eu posso ter problema de disponibilidade? Se um microserviço cair, ferrou. Qual outro problema que eu posso ter? Consistência nos dados. Às vezes eu chamo um microserviço, quando eu chamo o outro, eles não estão exatamente no mesmo passo, então pode ser que eu tenha o dado de uma parte, que eu não tenha do outro e a combinação não fique totalmente, vamos dizer ali, perfeita para mim.

**[08:25]** Outros problemas que a gente pode ter aqui. A gente pode ter um aumento na complexidade, porque a gente tem que ficar compondo informações. Muitas vezes a gente tem que, necessidade de criar um serviço para ler outros serviços. É muito estranho a gente acabar falando esse tipo de coisa. Outra coisa, outro tipo de problema que a gente pode ter e tem a ver com disponibilidade também, é alta latência. Por que?

**[09:12]** Porque eu chamo um, chamo outro, até combinar, até retornar, normalmente ali a gente tem um problema claro de dupla, tripla latência ou qualquer coisa desse tipo. Então dá para perceber que esses tipos de solução, você não fica usando, você usa somente quando a gente acaba trabalhando. E uma outra situação nesse tipo de caso aqui que a gente está trabalhando, nesse exemplo que eu estou dando, é que você muitas vezes está trabalhando de forma síncrona. Se você fizer isso de forma síncrona, isso aí acaba sendo um problema realmente.

**[09:59]** Isso pode gerar todos esses problemas. Então a gente tem que pensar bem, mas existem situações que realmente a gente precisa trazer isso. Mas o importante é a gente saber aonde nós estamos pisando. Por outro lado, tudo que eu falei aqui referente a essa parte de API Composition, a gente está falando aqui em dados. Mas no próximo vídeo, só para esse vídeo aqui não ficar tão grande, a gente vai falar sobre quando a gente tem API Compositions referente a parte de serviços mesmo, não só serviços, como regras de negócio. E aí a coisa complica um pouquinho mais ainda.

**[10:45]** Então vamos nessa.

---

← [Estratégias de APIs](../m05-coreografia-vs-orquestracao/f324-m05-a04-estrategias-de-apis.md) · [API Composition parte-2](../m06-patterns/f324-m06-a02-api-composition-parte-2.md) →
