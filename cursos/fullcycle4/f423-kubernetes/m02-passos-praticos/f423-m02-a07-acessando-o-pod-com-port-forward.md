---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Passos práticos"
aula: 7
titulo: "Acessando o pod com port-forward"
duracao: "05:00"
status: transcrita
conteudo_id: 17809
video_id: "5be4e43a-3798-49bb-a88b-0a56f3809eff"
temas: []
---

# Acessando o pod com port-forward

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Passos práticos](f423-m02-passos-praticos.md)

← [Criando o primeiro deployment](../m02-passos-praticos/f423-m02-a06-criando-o-primeiro-deployment.md) · [Criando um service](../m02-passos-praticos/f423-m02-a08-criando-um-service.md) →

## Transcrição

**[00:00]** E agora, como que eu posso acessar o nosso Nginx aqui, a nossa aplicação? No caso, eu estou pegando o Nginx, mas poderia ser uma aplicação sua, rodando ali dentro de um container. Como que eu posso acessar ela? Uma das formas, eu vou fazer um port forward e acessar esse carinha aqui. É uma das formas, não é a forma correta, mas eu vou mostrar aqui só para você entender o problema. Então, eu vou fazer aqui um kubectl, vou fazer um port forward, port forward, e aqui... Eu passo o que eu quero usar, um port forward, no caso, vai ser um pod. Então, você coloca especificamente um pod. E eu pego aqui o nome do nosso pod. Então, eu pego aqui esse pod aqui, ó. E eu vou usar um port forward dele. Ou seja, a gente sabe que esse pod, ele está expondo a porta 80. Então aqui, ó, está até especificado aqui.

**[00:46]** E ele tem uma aplicação rodando dentro dele que expõe a porta 80. Roda justamente na porta 80. Então, eu vou acessar aqui através da porta 8080. Escutando a porta 80. Se ele estiver rodando na porta 91, eu vou colocar 91. No caso, 80. Isso aqui. Escrevi port forward errado. Port forward. Agora sim. Se eu acesso agora localhost 8080. Aqui. Localhost 8080. Ctrl Shift R. Aqui. Está aqui o meu Nginx rodando bonitão. Beleza? Ele é porque eu tinha um cache de outra aplicação que eu rodo ali. Um PWA que ele guarda muito cache.

**[01:32]** Mas enfim. Veja que eu estou acessando aquele pod. Qual que é o problema aqui nesse caso? O problema é que, se eu vir aqui agora e matar esse pod, deixa eu ver aqui, kubectl, delete pod, a gente sabe que o Kubernetes vai criar um novo pod aqui, mas se eu vir aqui e deletar esse pod, a minha aplicação cai. Ela deletou, se eu vir aqui, veja que já não está respondendo mais, veja que parou de responder. Inclusive aqui até matou a exposição dessa porta. Então, perceba que não é uma forma legal. Como que é a forma correta? É criando um Service. Por quê? Eu posso vir aqui, ó. Deixa eu declarar aqui como a gente tem hoje na estrutura. A gente tem o nosso pod.

**[02:22]** Pod com endpoints na porta 80. Lembrando que eu podia ter mais de uma porta. E a gente tem quatro. Tenho quatro. Beleza. O ponto é, se eu fiz um port forward diretamente de um pod aqui qualquer, esse pode consultar uma porta 80 dele, só para eu conseguir acessar esse cara. Eu só fiz esse port forward porque eu não tenho o IP dele aqui. Eu até tenho o IP dele, mas eu não tenho como acessá-lo. Enfim, aí, se esse pod aqui morre, eu simplesmente não tenho acesso. Mas perceba que eu tenho essa cópia da aplicação rodando em outros três pods. E o próprio Kubernetes garante que outro pod vai ser criado quando esse aqui morrer. Então, qual que é o grande ponto, qual que é o grande problema aqui? É acessar diretamente um pod. Então, para isso, o que a gente faz?

**[03:10]** Aí eu venho aqui, eu crio um Service. Vou criar aqui um service. E esse cara, ele pode ser do tipo load balancer ou um Cluster IP. Eu já especifico um pouco sobre o que é isso. O load balancer, ele cria um IP público, onde eu consigo acessá-lo pela internet. E um Cluster IP, ele é interno. Para o nosso caso, que é uma aplicação local, tanto faz se ele é um Cluster IP ou load balancer, porque ele não vai conseguir criar um IP público que eu consiga acessar de qualquer lugar. Então, para me acessar aqui, eu preciso fazer algumas estratégias. Mas o ponto é... Se você criou, por exemplo, no GKE, no EKS, ele vai criar um IP público ali na tua cloud e você consegue acessar através dele.

**[03:56]** E, uma vez que eu fiz isso, ele vai fazer o roteamento automático para esses carinhas aqui. Ele vai rotear para você. Ele roteia o tráfego para cá. Então, se eventualmente um pod aqui cair, ele vai conseguir... Então, por exemplo, se esse pod aqui, esse aqui, por qualquer motivo, ele caiu, até subir um outro pod, no caso aqui está bem rápido porque é um pod simples, mas até subir um novo pod, ele direciona o tráfego para os outros. Então, se eu tinha tráfego para cá, ele verifica, esse pod aqui não está disponível mais, então eu vou mandar o tráfego para os outros até o novo ficar disponível.

**[04:47]** Então, o service serve justamente para resolver este caso aqui. E como que um service funciona? Eu vou deixar para mostrar isso na nossa próxima aula, parece que não vai ficar tão longa.

---

← [Criando o primeiro deployment](../m02-passos-praticos/f423-m02-a06-criando-o-primeiro-deployment.md) · [Criando um service](../m02-passos-praticos/f423-m02-a08-criando-um-service.md) →
