---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Ingress"
aula: 1
titulo: "Visao geral"
duracao: "05:14"
status: transcrita
conteudo_id: 6942
video_id: "b39cc6fa-19df-479b-8278-77b559774105"
temas: []
---

# Visao geral

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Ingress](f305-m09-ingress.md)

← [Devo usar meu banco de dados no kubernetes](../m08-statefulsets-e-volumes-persistentes/f305-m08-a07-devo-usar-meu-banco-de-dados-no-kubernetes.md) · [Configurando aplicação no GKE](../m09-ingress/f305-m09-a02-configurando-aplicacao-no-gke.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai entrar num capítulo aqui mega importante e eu não tenho dúvidas que é um dos mais divertidos inclusive quando a gente tá trabalhando com o Kubernetes. Por que que eu tô dizendo isso? Eu acredito que você tenha entendido o espírito da coisa quando a gente acabou falando sobre serviços, né? Então, a gente tem um tipo de serviço que a gente acabou falando, que é aquele nosso famoso serviço Load Balancer, né? Como eu falei para vocês, o serviço de Load Balancer, o que acontece? Esse camarada ele especificamente gera um IP externo quando a gente está rodando, inclusive, serviços gerenciados do Kubernetes, como o GKE, o EKS e o AKS, ou seja, o Google Kubernetes Engine, o Amazon, que está rodando lá na Amazon e também lá no Azure.

**[01:03]** O grande ponto é o seguinte, vamos imaginar que a gente está ali numa arquitetura rodando micro-serviços e aí naquela arquitetura eu tenho ali, sei lá, 10 micro-serviços. E você precisa botar aqueles 10 micro-serviços ali pra funcionar, todos ali com acesso à web. intuitivamente passa na nossa cabeça. Olha só, eu vou botar esses caras aqui como load balancer, eu vou pegar o IP de cada um, vou configurar o DNS e sou feliz. Mas só que não. Normalmente quando você faz isso, ele vai criar lá na nuvem um load balancer pra você e vai gerar um IP. Isso tem custo. E é aquela história, não faz tanto sentido você ter um monte de load balancer por serviço.

**[01:49]** E é por conta disso que o Kubernetes ele tem um serviço muito interessante que é chamado de ingress. O que o ingress faz? O ingress basicamente ele acaba sendo como o ponto único de entrada na sua aplicação. Então basicamente você configura o ingress, esse ingress vai ser um service load balancer que ele vai ter um IP, legal? Vamos lá, estou seguindo aqui as ideias aqui com você. E aí o que acontece com esse ingresso? Vamos imaginar que eu tenha 10 serviços ali. Então todas as vezes que eu quiser acessar qualquer um desses serviços, eu vou bater no IP do ingresso. E aí baseado no hostname, baseado no path que a pessoa está acessando, a gente configura pra, opa, o cara acessou dessa URL, então vai pro serviço X. Ah não, o cara acessou barra admin, manda o cara pro serviço do admin. O cara acessou barra catálogo, manda pro serviço do catálogo. O cara acessou, sei lá, busca.seudomínio, manda pro microserviço de busca.

**[02:54]** Então, se você perceber, o que acontece? O ingresso, no final das contas, ele acaba sendo um ponto único de entrada e ele faz o roteamento pra gente nos serviços que a gente quer. Ele acaba lembrando, nesse caso, uma API Gateway que faz o o roteamento das coisas também. Na realidade toda API Gateway tem esse tipo de recurso. Ele também lembra muito que no final das contas acaba fazendo o papel de um proxy reverso ali como um endnex da vida que pega a requisição e roteia essa requisição pra onde você quiser. Mas a grande sacada de tudo isso é que na maioria das vezes, quando você for trabalhar com ingresso no Kubernetes, existe um controlador. O Kubernetes é cheio de controladores. O controlador dos pods, a gente tem diversos controladores. E um dos controladores que a gente tem é o ingresso controller do Nginx. Então você pode, vamos dizer, ter um Nginx por baixo dos panos e o Nginx vai receber a requisição, o Kubernetes configura tudo isso de forma transparente pra gente, esse controlador, e ele vai fazendo essas requisições. Então, nesse capítulo, o que a gente vai aprender? Como que a gente instala esse camarada do Kubernetes, como que a gente vai fazer pra configurar, e o mais legal de tudo, tá?

**[04:19]** O que eu vou fazer aqui com a gente? Eu vou mostrar ali do zero a gente fazendo esse processo até configurarmos o DNS ali ao vivo. Então eu vou subir um cluster aqui no Google Cloud Platform. Poderia estar fazendo isso em qualquer cloud provider para que a gente consiga botar essas paradas no ar. Fechado? Então esse é um vídeo introdutório e aí no nosso próximo vídeo a gente vai começar a mandar ver aí com todas com todos esses recursos para você ver que no final das contas é bem simples mas é útil pra caramba tá hoje em dia a coisa mais comum do mundo é você trabalhar com políticas regras de ingresso no kubernetes para você não sair criando um monte de pé e load balancer por aí abração te vejo aí no próximo vídeo

---

← [Devo usar meu banco de dados no kubernetes](../m08-statefulsets-e-volumes-persistentes/f305-m08-a07-devo-usar-meu-banco-de-dados-no-kubernetes.md) · [Configurando aplicação no GKE](../m09-ingress/f305-m09-a02-configurando-aplicacao-no-gke.md) →
