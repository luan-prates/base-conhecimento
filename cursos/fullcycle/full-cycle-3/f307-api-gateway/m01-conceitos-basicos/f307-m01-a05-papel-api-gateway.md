---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Conceitos Básicos"
aula: 5
titulo: "Papel API Gateway"
duracao: "07:10"
status: transcrita
conteudo_id: 8255
video_id: "a8453ab8-8862-4404-8da0-15e20e9c3309"
temas: []
---

# Papel API Gateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Conceitos Básicos](f307-m01-conceitos-basicos.md)

← [Tipos API Gateway](../m01-conceitos-basicos/f307-m01-a04-tipos-api-gateway.md) · [Vantagens e desvantagens API Gateway](../m01-conceitos-basicos/f307-m01-a06-vantagens-e-desvantagens-api-gateway.md) →

## Transcrição

**[00:00]** Bom pessoal, na aula anterior a gente viu um pouco sobre API Gateway e tipos de API Gateway. Agora a gente vai ver um pouquinho do papel de uma API Gateway na arquitetura de microserviços. É importante entender qual é o propósito dele e como você pode utilizar ele. Primeiro só uma breve recapitulada sobre o que é arquitetura de microserviços. Em geral você tem esse tipo de desenho, que é uma arquitetura padrão de microserviços. Você tem aqui o Mobile, o Web, o Chat, que são os seus clientes. Você tem o API Gateway aqui no meio, e você tem esse mix de linguagens e soluções.

**[00:46]** Você tem aqui, por exemplo, o serviço de Shipment, escrito em REST, em Java. Você tem vários serviços com características diferentes, linguagens diferentes, talvez com seu bloco de dados. Então, se você perceber, há muitas conexões entre os serviços. Então, quando você vai para uma arquitetura de microserviços, você começa a utilizá-la para ganhar, por exemplo, velocidade no desenvolvimento. Então, você parajuiza os trabalhos. Você vai criar essa grande quantidade de serviços com características diferentes. Isso é uma característica da arquitetura de microserviços. E o que ocasiona esse tipo de arquitetura?

**[01:32]** Um problema chamado Hyper-Connected Mass. Significa que você vai explodir em termos de chamadas de serviços, em termos de caminho de rede. Você vai ter o serviço A que chama B, o B que chama C, o D que chama A, o F que chama B. E você vai chegando em um grafo muito parecido com isso. E, na verdade, a gente não quer muito chegar nesse modelo. Não é o mais adequado. Você imagina em monitorar. Então, esse tipo de situação não é tão simples assim. Algumas vezes, você pode encontrar na literatura, algumas referências que são chamadas de Estrela da Morte. São aqueles gráficos de serviços de algumas grandes empresas que mostram a interdependência dos serviços.

**[02:20]** E de serviços chamando outros de maneira um pouco desordenada. O Gateway tem um papel importante. O API Gateway tem um papel importante nesse tipo de arquitetura. Você pode usar ele dessas duas maneiras aqui. São duas maneiras sugeridas. Claro que não significa que isso é um padrão. Mas isso vai te ajudar muito quando você tem um número maior de serviços. Isso vai te ajudar muito a encontrar serviços na rede e criar caminhos para chegar naquele grupamento de serviços. Então, vamos lá. A primeira utilização do API Gateway, ele atua aqui no Edge da sua rede, sendo um Policy Enforcement Point. Isso é um nome relacionado à segurança, PEP.

**[03:14]** Vale a pena vocês se aprofundarem um pouco nesse conceito. Mas o acrônimo PEP significa Policy Enforcement Point. Significa que aqui a gente vai aplicar alguma política de segurança. Nessa camada aqui, considerando os nossos usuários internos, aquela rede que a gente não conhece. A gente pode aplicar aqui algumas regras como, por exemplo, OpenID Connect. A gente vai ver muito breve como fazer isso. Aplicar políticas de Red Limit. Por exemplo, eu quero que os usuários possam chamar, no máximo, 50 vezes aquela aplicação por minuto. Então, perceba que o meu Gateway trabalha nessa camada externa, aplicando políticas de segurança.

**[04:03]** Por outro lado, uma outra maneira também bastante adequada para você utilizar o API Gateway internamente na sua infraestrutura é separando os contextos de produtos da sua empresa. Por exemplo, aqui eu tenho um produto de apostas. Então, existe uma API exposta aqui. Perceba que eu tenho um outro produto aqui de apostas andômicas. Um produto que eu fiz aqui para, por exemplo, trabalhar com pessoas que gostariam de usar... Que o sistema crie as apostas para elas. Para elas, por exemplo, sem que ela obrigatoriamente informe a aposta. Eu quero um número andômico aí, uma aposta andômica. Eu tenho um outro produto.

**[04:49]** Perceba que a gente tem dois corpos de produto aqui. Produto Batch e Random Batch. Mas, no meio entre eles, para o Random Batch chamar o Batch, ele precisa passar por um API Gateway para eu identificar, até fazer algumas identificações, que é um produto externo ao meu contexto, ao contexto do produto Batch. Então, eu vou aplicar algumas políticas aqui também. Isso é bem legal porque, você percebeu, você vai criar caminhos. Então, por exemplo, esse API Gateway protege esse produto. E toda vez que alguém quiser chamar esse produto de Batch, vai ter que passar por esse API Gateway para a gente fazer algumas políticas e checagens aqui.

**[05:37]** Isso é muito útil porque vai prevenir esse tipo de comportamento. Porque esse grupo, por exemplo, de serviços aqui, seria protegido por um API Gateway. E todo mundo que chamar teria que passar por aqui. Esse tipo de chamada não seria permitido. Perceba que eu vou minimizando o gráfico e fazendo com que seja mais fácil de eu gerenciar essa minha infraestrutura que é um pouco grande. Outra parte importante é que isso vai te ajudar um pouco na governança dos seus endpoints porque, como vai ter um contexto específico, fica bem mais fácil você lidar. Aqui não tem APIs de uso geral, não teria. Ela teria somente APIs do produto Batch.

**[06:24]** Então, a utilização desse tipo, usando esses padrões, vai facilitar muito você trabalhar na estrutura de serviços e vai fazer com que você não tenha aquele grafo gigantesco de aplicações, chamando aplicações. Porque todo mundo que quiser chamar o API Product Batch, teria que chegar no API Gateway antes para chegar no serviço e utilizar aquela API. Isso é um passo bem importante para a governança de APIs dentro da sua empresa também. Bom pessoal, eu acho que é isso que a gente poderia discutir nesse vídeo e no próximo vídeo a gente vai falar um pouquinho sobre vantagens e desvantagens da utilização de um API Gateway.

**[07:09]** Pessoal, até lá!

---

← [Tipos API Gateway](../m01-conceitos-basicos/f307-m01-a04-tipos-api-gateway.md) · [Vantagens e desvantagens API Gateway](../m01-conceitos-basicos/f307-m01-a06-vantagens-e-desvantagens-api-gateway.md) →
