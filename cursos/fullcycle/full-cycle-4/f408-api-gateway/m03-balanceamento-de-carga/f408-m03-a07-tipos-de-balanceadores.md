---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Balanceamento de carga"
aula: 7
titulo: "Tipos de balanceadores"
duracao: "08:00"
status: transcrita
conteudo_id: 16242
video_id: "be308f41-cfff-4f62-b42b-fd15f5fdb17e"
temas: []
---

# Tipos de balanceadores

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Balanceamento de carga](f408-m03-balanceamento-de-carga.md)

← [Demonstração](../m03-balanceamento-de-carga/f408-m03-a06-demonstracao.md) · [Hands-on de tipos de balanceadores Pt.1](../m03-balanceamento-de-carga/f408-m03-a08-hands-on-de-tipos-de-balanceadores-pt-1.md) →

## Transcrição

**[00:00]** Agora vamos falar sobre os diferentes tipos de balançadores de carga. No caso, só temos somente dois, que é o L4 e o L7. No caso dos balançadores L4, eles operam na camada 4, que é a camada de transporte do modelo OZI, fazendo uma referência a Tenembaul. Eles realizam um roteamento do tráfego com base IP de origem, destino e porta. E eles são considerados eficientes porque eles adicionam pouca latência na comunicação, devido a eles não terem lógicas de roteamento complexas. Alguns exemplos são o H-Proxy, o AWS Network Load Balancer, o MetalLP eP, e o keep-lived virtual IP. O keep-lived é interessante porque a gente utiliza eles em algumas soluções quando a gente está criando soluções que lidam com failover, ou seja, aquele modelo arquitetural ativo-passivo.

**[01:02]** Aqui são alguns exemplos de topologia, como eu tenho um pouco mais de experiência em ambiente Amazon então os exemplos vão ser mais voltados aqui para a estrutura da Amazon balanceadores L4 a gente usa em todo momento que a gente precisa fazer uma conexão principalmente que exige conexão em camada 4 de rede então quando a gente faz uma integração do API Gateway da Amazon, que esteja configurado como REST API, ele exige esse tipo de conexão. Então, a gente faz isso através de VPC Link, e o VPC Link faz com que esse ambiente onde está o Gateway da Amazon, ele consiga chegar até o nosso Network Load Bounce, que vai fazer essa comunicação a nível de camada 4.

**[01:49]** E aqui nesse exemplo a gente poderia ter o network load balancer configurado junto ao EKS como balanceador de carga e a partir daqui a gente teria ele integrado ao Ingress Controller, à camada de serviço ou à camada de pod. integrado ao Ingress Controller, à camada de serviço ou à camada de pod. Um outro padrão de implementação que daria para ser utilizado é o CloudFront com VPC Origin, e isso permitiria, através da VPC Origin, chegar no network load balancer, ter a mesma topologia de configuração dentro do EKS usando Ingress Controller, Service e Pod, e a gente conseguir expor, por exemplo, uma aplicação Next, uma aplicação React a partir desse cluster. E caso você não utilize o próprio EKS, ou o próprio Kubernetes no contexto da Amazon, e acabe utilizando o orquestrador que é disponibilizado pela Amazon, que é o Last Container Service, que é o ECS, um jeito de você ter habilitado o mesmo comportamento do Ingress Controller, mas para o ECS que não possui essa possibilidade, seria você fazer uma integração direta aqui do Network Load Balancer com o Application Load Balancer, onde nesse contexto de exposição de API, uma integração direta aqui do network load balancer com o application load balancer, onde nesse contexto de exposição de API, o NLB fecha a conexão camada 4 que a gente precisa e ele já pode fazer uma integração direta com o ALB para você ter o comportamento do Ingress Controller.

**[03:21]** Agora falando dos balançadores L7, acho que diferentemente do L4, eles operam já numa camada de aplicação, utilizando ali os protocolos HTTP e HTTPS, e pelo fato de ele estar em camada de aplicação, ele tem muito mais possibilidade para realizar roteamentos, como roteamentos com base em URL, cookies, headers, hostnames. Eles são ideais para exposição de APIs, aplicações web e fazer configurações de Ingress Controllers. E alguns exemplos aqui que a gente pode aplicar esse tipo de balanceador de carga é o próprio NGX, o HAProxy, o ALB da Amazon, o Kubernetes Ingress Controller, o Trafic, o Istio Gateway e o Kong, tanto na modalidade Ingress Controller quanto Gateway.

**[04:12]** Falando de topologias, mesma coisa que quase parecida ali com o Network Load Bounce, onde a gente tem CloudFront, o VPCO a gente consegue chegar aqui no ALB privado ou interno. E aquela topologia que eu mostrei por último, quando a gente estava falando dos load balancers ou balanceadores L4, que é a integração direta ali entre network load balancer e application load balancer. Falando de tipos de roteamento, os roteadores que, melhor dizendo, os balanceadores que são L7, eles possuem alguns tipos de roteamento. O primeiro deles é o path-based routing, que utiliza o caminho ali da URL como critério de roteamento, que pode ser URLs estritas ou com wildcards.

**[05:09]** Ele tem um host-based routing, que é com base no DNS. Então, a gente pode rotear, por exemplo, o www para ser uma aplicação React a responder, o .api como subdomínio, um backend Node.js, uma cdnx direcional para alguns arquivos estáticos. Tem o header-based routing, onde a gente lê os headers HTTP, e aqui a gente pode utilizar tanto headers customizados como esse xregion ou XTenant aí, nesse caso sua aplicação é Multitenant, ou usar os headers padrões como UserAgent. Um tipo não tão comum, acho que eu não me recordo de ter implementado em alguma solução o CarriedBased, utilizado em alguma solução o CarriedBased, mas é uma das possibilidades que você pode usar os atributos de CarryString para compor as regras de roteamento. O CookieBased, que talvez ele seja mais comum quando a gente fala de Stick Sessions, quando a gente fala de Applications Load Balancers da Amazon, se eu não me engano, ele faz isso através de cookie para fazer a parte de stick session.

**[06:28]** Então, você pode ler um atributo do cookie e talvez fazer uma definição de um roteamento com base nesses valores. E um outro que eu entendo que não é muito comum é você fazer uma estratégia de roteamento com base em verbos HTTP, que é o get, POST, DELETE e PUT. Então você poderia direcionar, por exemplo, nesse exemplo aqui, verbos do tipo GET para APIs cacheáveis e verbos do tipo POST para APIs de escrita com maior nível de isolamento. E falando aqui de stick sessions, então eles são uma técnica para a gente fazer afinidade de servidores através dos applications load balancers e um método mais comum, até mesmo como eu comentei agora há pouco, é utilizando cookies para poder fazer isso.

**[07:22]** E acho que casos comuns que eu vejo de implementação de stick sessions, geralmente são aplicações legadas que utilizavam aqueles J session IDs que a gente utilizava antigamente em aplicações de natureza stateful. Mas falando de aplicações modernas, talvez soluções que usem WebSocket, talvez seja uma abordagem para isso. Mas geralmente eu vejo mais em contextos de aplicações legadas.

---

← [Demonstração](../m03-balanceamento-de-carga/f408-m03-a06-demonstracao.md) · [Hands-on de tipos de balanceadores Pt.1](../m03-balanceamento-de-carga/f408-m03-a08-hands-on-de-tipos-de-balanceadores-pt-1.md) →
