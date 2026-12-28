---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 6
titulo: "API-Gateway"
duracao: "10:02"
status: transcrita
conteudo_id: 9312
video_id: "7007bc16-a689-4b32-a547-9060e9209d92"
temas: []
---

# API-Gateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [ACL](../m06-patterns/f324-m06-a05-acl.md) · [BFF](../m06-patterns/f324-m06-a07-bff.md) →

## Transcrição

**[00:00]** Bom, pessoal, o negócio é o seguinte, no Full Cycle nós temos, inclusive, módulos específicos sobre API Gateways, mas API Gateways não deixa de também ser uma espécie de um padrão para trabalharmos com microservices. Então, o que eu vou fazer? Eu vou dar uma geral aqui em API Gateways, mas para você ir mais a fundo nesse aspecto, recomendo que você vá na parte de API Gateways mesmo, no módulo específico, mas eu quero, pelo menos, que conste aqui nessa aula que a gente está falando, legal? Então, vamos lá, meu povo, API Gateway, tá? Então, vamos lá, API Gateway.

**[00:48]** O que é uma API Gateway? API Gateway é o ponto único de entrada para a sua malha de microservices, tá? Então, o que isso significa? Significa que, dentro da sua rede, eu posso ter o microserviço 1, o 2, o 3, o 4, posso ter vários microserviços. Vou colocar aqui 2, 3, microserviço 4, legal? Mas o que acontece? Cada um desses microserviços, eles têm o quê? Eles têm um IP, ou eles têm um DNS para eles serem encontrados, tá? Outra coisa também que acontece é que esses microserviços escalam com diversas máquinas, ou com diversos pods, ou qualquer coisa desse tipo. Então, já pensou você navegando na internet, vai cair numa loja de varejo, e cada hora você está num DNS diferente, num IP diferente, somente porque você tem que acessar esses microserviços?

**[02:02]** Ou seja, a gente não quer expor isso aqui para o mundo direto, tá? Então, o que a gente faz? A gente cria algo que a gente chama de API Gateway. A API Gateway, ela é uma barreira de entrada, tá? Ou seja, todo mundo que quiser acessar os microserviços, primeiro, vai bater na API Gateway, e de acordo com o endereço que a pessoa está acessando, a API Gateway vai redirecionar ela para o microserviço correspondente, legal? Então, esse é o conceito mais básico aqui em relação à parte de API Gateway. O grande ponto é que quando a gente está falando de API Gateway, a gente está falando também de muitas e muitas outras possibilidades, tá? Quais são essas possibilidades?

**[02:59]** Vamos imaginar que nós não tivéssemos uma API Gateway, e alguém começasse a fludar aqui o nosso microserviço 1, mandando um monte de requisição, um monte, para tentar fazer esse cara cair, tá? O que que aconteceria aqui? A gente teria um problema, e para evitar esse monte de requisição, a gente ia ter que fazer o que? Implementar algumas medidas como rate limiting, né? Para evitar com que esses caras batam aqui. E daí, eu ia ter que implementar isso no código, tanto aqui, em todos os microserviços. Então, o que que acontece? Quando a gente está trabalhando com API Gateway, a gente coloca essa responsabilidade na API Gateway, tá?

**[03:53]** E eu falo, o microserviço 1 pode ter 50 acessos por minuto. Já o microserviço 2, ele pode ter 100. Agora, o microserviço 1 pode ter 100 acessos por minuto, desde que quem estiver acessando seja o cliente ouro. Então, isso a gente consegue fazer também com API Gateway, legal? API Gateway também, elas conseguem fazer modificação na mensagem. Então, vamos imaginar que quem está acessando aqui, manda um XML.

**[04:41]** Quando cai no API Gateway, o API Gateway transforma essa parada para JSON e manda para cá. Isso é possível também, tá? Uma outra coisa que você pode fazer, por exemplo, numa API Gateway, é trabalhar com a parte de autenticação, tá? Então, o que que acontece? Ao invés de nós criarmos sistemas de login e senha para cada um dos nossos microserviços, a gente coloca a autenticação na API Gateway. E quando o cara tentar acessar esse sistema de autenticação, valida, e se tiver tudo válido, ele encaminha isso para o microserviço também, correspondente.

**[05:39]** Inclusive, quando você está trabalhando com autenticação, eu posso até trabalhar com um agente externo de autenticação. Vou colocar aqui, por exemplo, um Key Cloak da vida, tá? Então, quando o cara bate aqui, esse sistema de autenticação do API Gateway, ele faz a introspecção no Key Cloak e vê se o cara está autenticado e deixa o cara entrar. Então, quando você está aqui dentro da rede, você não se preocupa mais, entre aspas, com segurança. Você só vai ter o token, o ID token, o ID do usuário para você identificar que é ele. Mas, se alguém já chegou na sua rede interna, é porque ela passou na sua API Gateway também. Legal? Então, assim, dá para fazer inúmeras coisas com a API Gateway. Modificar headers de mensagens, fazer autenticação, rate limiting, você consegue até mesmo fazer gerenciamento de serviços, adicionar mais máquinas quando você está trabalhando ali com Service Discovery. Então, dá para fazer muita coisa mesmo com API Gateway. Uma API Gateway muito conhecida é chamada de Kong, que é, inclusive, o que a gente utiliza no curso. Chama Kong, que nem o King Kong. Porém, todas as Cloud Providers, elas possuem também serviços de API Gateway. Então, o que eu estou querendo dizer é que

**[07:24]** existe uma API Gateway da Amazon, Google e todos esses tipos de coisas. Eu vou acessar aqui a página do Kong API Gateway, somente para você dar uma olhada em relação a recursos que o próprio Kong pode ter. Então, ele consegue centralizar todas as entradas de serviços. E outra coisa, no caso do Kong, você pode trabalhar com essa API Gateway, inclusive em cima do Kubernetes. Então, isso aí fica muito bacana mesmo. Então, assim, dá para criar plugins e, por baixo das contas, no caso do Kong, ele utiliza o Nginx. Então, assim galera, API Gateway é um padrão extremamente importante e, utilizando esse padrão, você consegue garantir muito mais tranquilidade. Quando você também trabalha com API Gateway, essa API Gateway pode ser stateless ou stateful. O que isso significa? Stateful é quando você guarda o estado das coisas, ou seja, você tem até um banco de dados que guarda todas as informações para você conseguir aplicar os comportamentos. Quando é stateless, você sobe apenas, por exemplo, configurações básicas e ela já está funcionando. É muito comum, por exemplo, quando você trabalha com Kubernetes, você subir uma API Gateway stateless. Basicamente é isso. Eu não quero

**[09:13]** me aprofundar aqui sobre API Gateway porque, sim, nós temos módulos específicos. Um somente de Kong e um de Kong com Kubernetes e que vai falar muito mais coisas aqui do que para a gente. Inclusive, a gente acabou falando um pouco de API Gateway aqui em cima quando a gente falou da Estrela da Morte. Por quê? Porque você tem API Gateways que ajudam a fazer essas separações dos contextos. Então, eu não podia deixar de falar, mas de uma forma ou de outra, você tem mais acessos, tem módulos específicos do Full Cycle somente de API Gateway. Beleza? Então, um grande abraço e é isso aí.

---

← [ACL](../m06-patterns/f324-m06-a05-acl.md) · [BFF](../m06-patterns/f324-m06-a07-bff.md) →
