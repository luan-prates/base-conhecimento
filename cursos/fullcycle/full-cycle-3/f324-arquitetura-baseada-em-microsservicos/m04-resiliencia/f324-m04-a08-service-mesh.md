---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 8
titulo: "Service Mesh"
duracao: "06:37"
status: transcrita
conteudo_id: 9078
video_id: "9e46ad57-684f-4b23-aa44-a0aa447df753"
temas: []
---

# Service Mesh

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [API Gateway](../m04-resiliencia/f324-m04-a07-api-gateway.md) · [Trabalhe de forma assíncrona](../m04-resiliencia/f324-m04-a09-trabalhe-de-forma-assincrona.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai falar sobre Service Mesh, um assunto que hoje em dia está muito na moda e muitas empresas estão utilizando, principalmente aquelas que têm bastante microserviços e eles precisam ter uma ideia melhor de como tratar tudo isso. A grande sacada da Service Mesh é que você consegue ter informações de comunicação que está havendo entre todas as aplicações, basicamente você consegue monitorar toda a rede. Então, Service Mesh consegue controlar a rede, ou seja, todas as comunicações que acontecem entre os sistemas. E como ela faz isso, no final das contas, através de proxies.

**[00:47]** Wesley, como assim? Eu tenho um microserviço A que quer falar com o microserviço B, então ele normalmente manda uma requisição direta do A para o B, mas ao invés de a gente fazer isso, a gente coloca um proxy antes do lado do A. Então o A manda uma informação para o B, mas antes de mandar a informação para o B, ele manda a informação para esse proxy, e esse proxy manda a informação para o B. Mas o B também tem o seu próprio proxy, então ele recebe a informação do proxy do A, e aí o proxy do B manda a informação para o B. Wesley, para que isso serve? Como que isso me ajuda? Porque se eu controlo esses proxies, eu consigo controlar também a rede.

**[01:34]** Eu consigo visualizar toda a comunicação que está acontecendo com a rede, e eu também consigo controlar o que está acontecendo. Vamos imaginar que, tendo um proxy na mão, eu consigo trabalhar com proteção do próprio sistema, ou seja, eu consigo evitar que eu tenha que fazer implementações que iam ser muito complexas na mão. Eu vou dizer uma coisa, MTLS, hoje em dia, mesmo que você tenha uma comunicação externa utilizando o TLS, o antigo SSL, internamente, você também tem uma comunicação segura, e hoje em dia a gente trabalha muito com MTLS, ou seja, Mutual TLS, o A para mandar uma informação ele fala, olha, eu quero garantir que o B tenha o certificado, daí o B fala, mas eu quero que você também tenha o certificado para eu garantir que você é o A, e para fazer isso, galera, é muito complexo quando você tem muitos microserviços.

**[02:44]** Imagina rotacionar as chaves de todos esses caras, é um trabalho muito complexo. Então, quando você tem Service Mesh, esses próprios sistemas têm esquemas de fazer rotacionar todas essas chaves nos proxies, e os proxies sempre vão interceptar as mensagens para os próprios microserviços. Então, isso aí muda completamente a forma de como que você trabalha e facilita muito a vida. Eu não estou dizendo que trabalhar com Service Mesh é a coisa mais fácil do mundo, tudo tem seu custo, gera um overhead maior no sistema, mas ajuda demais.

**[03:30]** Esse logo que eu estou colocando aqui para vocês é o logo do Istio, quem quiser aprender mais sobre o Istio, vai lá na devops e tudo mais, mas a grande sacada é isso. Mas além de você garantir mais segurança utilizando MTLS, você vai ter o que com Service Mesh? Você vai poder implementar no Service Mesh Circuit Breaker. Então, ao invés do desenvolvedor ter que fazer rotinas, utilizar bibliotecas para trabalhar com Circuit Breaker, você pode fazer configurações de Circuit Breaker usando Service Mesh.

**[04:19]** Então, o desenvolvedor não precisa fazer nada. Mesma coisa, políticas de retry, o que acontece, eu mando uma requisição, não consigo, mando de novo, não consigo, mando de novo, não consigo. Essas regras de retry, normalmente a gente deixa na mão do desenvolvedor. Como que o desenvolvedor vai saber quantas vezes ele vai tentar o retry? Normalmente o desenvolvedor chuta um valor, bota lá 3, deixa eu tentar 3 vezes aí fazer o retry, mas no final das contas a gente sabe que não é assim. Então com o Service Mesh você consegue também aplicar políticas de retry e você tira novamente isso do desenvolvedor.

**[05:06]** Outra coisa também, a parte de timeout, eu mando uma mensagem qual o tempo máximo que eu vou trabalhar. Outra coisa super interessante, fault injection, para você conseguir fazer testes de resiliência nos seus próprios sistemas. Então tem diversos recursos que você pode utilizar Service Mesh ao invés de fazer com que o desenvolvedor vá implementar internamente isso. E quando a gente está falando em um sistema muito grande, com diversos micro serviços, cada desenvolvedor às vezes implementa de um jeito, a gente tem diversas linguagens de programação implementando essas coisas e sendo que ninguém precisava, ninguém iria precisar perder tempo com isso se tivesse uma Service Mesh.

**[05:57]** O mundo não é estrelado, facinho de a gente trabalhar, Service Mesh é algo relativamente novo para muitos sistemas, não é algo que surgiu e existe há um trilhão de anos, mas hoje em dia aos poucos a gente já vê muitas empresas implementando isso aí. Fechou? Então, Service Mesh é algo que sim ajuda no processo de garantir e mitigar problemas utilizando técnicas de resiliência. Beleza? Então, vamos nessa para o nosso próximo vídeo.

---

← [API Gateway](../m04-resiliencia/f324-m04-a07-api-gateway.md) · [Trabalhe de forma assíncrona](../m04-resiliencia/f324-m04-a09-trabalhe-de-forma-assincrona.md) →
