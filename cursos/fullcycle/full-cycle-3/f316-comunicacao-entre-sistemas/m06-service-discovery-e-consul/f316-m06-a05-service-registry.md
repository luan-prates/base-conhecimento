---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "Service Discovery e Consul"
aula: 5
titulo: "Service registry"
duracao: "03:31"
status: transcrita
conteudo_id: 7256
video_id: "ac237778-1c70-4204-aea4-9f81c4e1b82f"
temas: []
---

# Service registry

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [Service Discovery e Consul](f316-m06-service-discovery-e-consul.md)

← [Visão geral do Consul](../m06-service-discovery-e-consul/f316-m06-a04-visao-geral-do-consul.md) · [Health check e Multicloud](../m06-service-discovery-e-consul/f316-m06-a06-health-check-e-multicloud.md) →

## Transcrição

**[00:00]** Agora que a gente já teve uma visão geral sobre o console em si, a gente vai entender como funciona a dinâmica, o funcionamento, inclusive para esse processo de Service Discovery. Então vamos lá. Seguinte, quando a gente está falando em console, você vai perceber que ele tem algo que a gente chama de Service Registry. O que isso significa? É um registro onde a gente tem todos os serviços registrados. Por quê? Uma vez que ele tem todos esses serviços registrados, ele vai saber o que está funcionando, o que não está, vai ter todo aquele processo de health check, e por conta disso, ele precisa ter, no final das contas, esse registry.

**[00:48]** Agora, tem algumas coisas bem interessantes, tá? Se você olhar, inclusive, aqui nessa imagem, eu tirei, inclusive, do próprio site do Consul, você vai ver que eu tenho três aplicações B. Lembra que a gente falou aplicação A, aplicação B, aplicação C? Nesse caso, a gente tem três aplicações B, obviamente cada um com o seu IP diferente, e essas três aplicações possuem também o console. tudo mais mas o mais interessante de tudo é que a todo momento tá esse a gente que tá rodando nesses serviços fica enviando informações para o console server e o console server tem um registro consolidado de todos os serviços que estão rodando uma coisa interessante também é que o real cheque que acaba acontecendo ali no console, ele é feito local.

**[01:47]** E se tiver algum probleminha rodando ali com aquela máquina, um servidor cair do ar ou qualquer coisa assim, o próprio console ali que está local fala, opa, server, aquela máquina está com probleminha, tira aí do seu registro. Então é mais ou menos isso que acontece. Essa comunicação, inclusive, entre o console, entre o server, você vai ver que a gente pode ter mais servers rodando, né? A gente tem sempre um servidor líder e tudo mais. Normalmente eles utilizam algo que a gente chama de Gossip Protocol, né? É como se fosse fofoca, né? Todo mundo fica falando ali pra todo mundo o que está de pé, o que não está de pé e tudo mais. Uma coisa interessante também, que se você reparar aqui, nessa imagem está ali escrito console DNS server.

**[02:33]** Como assim? Toda vez que eu precisar pegar e querer saber, sei lá, o IP do serviço B, eu quero chamar o serviço B, eu vou bater lá no console server e eu vou poder fazer consulta. Como que vai ser esse tipo de consulta? Eu posso fazer uma consulta através de DNS, então o console tem um servidor de DNS próprio e ali ele vai trazer para mim as máquinas que estão disponíveis para eu chamar aquele serviço. Então é um servidor bem bacana que você consegue trabalhar com o DNS para ele resolver todos os seus serviços. Por outro lado, ele também tem uma API que você pode consultar e também pegar as informações do registry conforme você precisa.

**[03:19]** Legal? Então essa é a ideia de quando a gente está falando do console e a parte aqui do Service Register. Maravilha? Então vamos lá para o nosso próximo vídeo.

---

← [Visão geral do Consul](../m06-service-discovery-e-consul/f316-m06-a04-visao-geral-do-consul.md) · [Health check e Multicloud](../m06-service-discovery-e-consul/f316-m06-a06-health-check-e-multicloud.md) →
