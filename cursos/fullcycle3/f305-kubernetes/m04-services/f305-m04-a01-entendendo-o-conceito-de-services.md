---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Services"
aula: 1
titulo: "Entendendo o conceito de services"
duracao: "03:27"
status: transcrita
conteudo_id: 6854
video_id: "e8735262-4c9b-4d5f-b7ae-dcb5a3e7f903"
temas: []
---

# Entendendo o conceito de services

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Services](f305-m04-services.md)

← [Rollout e Revisões](../m03-primeiros-passos-na-pratica/f305-m03-a06-rollout-e-revisoes.md) · [Utilizando ClusterIP](../m04-services/f305-m04-a02-utilizando-clusterip.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a parada é a seguinte, nós já temos a nossa aplicação rodando, nós temos aqui 10 pods funcionando exatamente iguais, rodando a nossa aplicação. Mas nós chegamos num ponto um pouquinho diferente agora. Por que? Como que eu faço para alguém acessar essa nossa aplicação? E o mais importante de tudo, qual desses pods a pessoa vai acessar? Por exemplo, se eu falar Wesley, acessa essa minha aplicação, eu tenho 10 pods, para qual pod eu devo ser encaminhado? Então se você pensar bem, nós temos algumas coisas um pouquinho diferentes quando a gente trabalha no Kubernetes. Primeiro ponto é o seguinte, a nossa aplicação. A nossa aplicação rodando não significa que ela pode ser acessada. Como que a gente faz para acessar? Nós criamos algo que nós chamamos de services. O service, na realidade, o que ele faz? Ele é a porta de entrada para a nossa aplicação.

**[01:03]** Então vamos imaginar que eu vou criar um service x, vou escrever aqui, service x por exemplo, só estou escrevendo, não estou dizendo para você digitar isso aqui não. E toda vez que alguém acessar esse service x, o que vai acontecer? Esse service x vai falar, eu tenho 10 pods desse cara, qual que eu mando? Nessa requisição eu vou mandar nesse. Daí vem outra pessoa, acessou o service x, ele vai falar, da última vez eu mandei nesse, então agora vou mandar nesse, depois eu mando nesse, depois eu mando nesse. Então se você perceber, o próprio service ele atua aqui como um load balancer. Isso que é o mais interessante do Kubernetes. Você não precisa se preocupar com esses tipos de coisa inicialmente. Basicamente você atribui o seu service ao seu deployment, você vai entender como que a gente faz isso, para fazer os nossos selectors e tudo mais, mas a grande sacada é que o Kubernetes depois ele gerencia tudo para você. A única coisa que você precisa no final das contas é acessar o service e automaticamente o Kubernetes vai fazer o processo de service discovery, ele vai selecionar para você qual o melhor pod para você acessar naquele momento e ele vai dar esse acesso para você. Ah Wesley, mas você fez agora há pouco a história de port forward ou qualquer coisa desse tipo.

**[02:28]** Sim, esse é um recurso que nós usamos para acessar um pod ou até mesmo um service, quando a gente não tem um IP direto para acessar essa máquina, mas obviamente no dia a dia, quando a sua aplicação estiver no ar, sua aplicação estiver em produção, ninguém vai conseguir dar um port forward, você vai ter que passar ali um domínio, um IP pelo menos e esse IP no final das contas ele vai sempre ser apontado para um determinado service. Maravilha? Então o que a gente vai fazer? Nosso próximo vídeo nós vamos criar o nosso primeiro service e eu quero que você entenda algumas nuances nesse momento para fazer mais sentido pra você e você perceber que no final das contas tudo não passa de associação.

**[03:17]** Fechou? Um grande abraço pra você e vamos lá no nosso próximo vídeo.

---

← [Rollout e Revisões](../m03-primeiros-passos-na-pratica/f305-m03-a06-rollout-e-revisoes.md) · [Utilizando ClusterIP](../m04-services/f305-m04-a02-utilizando-clusterip.md) →
