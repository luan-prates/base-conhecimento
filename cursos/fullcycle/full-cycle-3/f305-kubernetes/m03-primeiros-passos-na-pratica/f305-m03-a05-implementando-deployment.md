---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Primeiros passos na prática"
aula: 5
titulo: "Implementando Deployment"
duracao: "09:01"
status: transcrita
conteudo_id: 6850
video_id: "b52be4f1-0eaa-4620-b25b-c131439e9813"
temas: []
---

# Implementando Deployment

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Primeiros passos na prática](f305-m03-primeiros-passos-na-pratica.md)

← [O problema do ReplicaSet](../m03-primeiros-passos-na-pratica/f305-m03-a04-o-problema-do-replicaset.md) · [Rollout e Revisões](../m03-primeiros-passos-na-pratica/f305-m03-a06-rollout-e-revisoes.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior, eu falei o problemão que a gente acaba tendo em relação aos replica sets. Esse cara funciona muito bem, mas se a gente mudar alguma configuração, essa configuração só vai ser aplicada quando um novo pode for criado. Os antigos ficam lá da mesma forma. Mas aquela parada é o seguinte, tudo tem uma forma de a gente resolver a nossa vida. Já dá pra perceber que uma das formas é matar todos os pods e esses pods saem recriando automaticamente. E se eu falar pra você que o Kubernetes tem um objeto que faz exatamente isso? Esse cara é chamado de deployment.

**[00:47]** Então basicamente a hierarquia de grandeza do Kubernetes funciona mais ou menos dessa forma. Eu tenho um deployment, aí eu tenho um replica set, aí eu tenho o meu pod. O que acontece se eu criar um deployment? Esse deployment vai criar um replica set. Esse replica set vai gerar meus pods. Se eu mudar a versão do meu deployment, esse meu deployment vai ver que a versão foi mudada e o que ele vai fazer, baseado nisso ele vai criar um outro replica set, vai matar todas as réplicas anteriores e vai subir as réplicas novas automaticamente.

**[01:38]** É isso que o deployment faz. Mas eu vou mostrar pra você como é complexo você criar um deployment. Então, se prepara, eu vou duplicar esse arquivo do replica set e eu vou chamar ele aqui de deployment, porque é muita coisa que a gente vai ter que mudar. Prepare-se, a gente vai fazer o seguinte, a gente vai mudar esse kind pra deployment e tá tudo certo galera, é só disso que a gente precisa fazer. Eu sei que pode parecer uma mudança boba, mas eu preciso que você entenda que deployment é diferente de replica set, que o deployment utiliza sim um replica set.

**[02:24]** Antes de eu aplicar esse deployment aqui, o que eu vou fazer? Eu vou dar um kubectl get a replica set, ele vai mostrar esse replica set aqui, eu vou dar um kubectl delete replica set e eu vou passar esse meu replica set agora aqui, vou dar um kubectl get pods, matou, não tem mais nenhum pod rodando. Agora o que eu vou fazer? Eu vou fazer o seguinte, até esqueci de mostrar aqui pra vocês, eu vou colocar a versão aqui do Hello Go, o latest, que era aquela versão que a gente estava mexendo, imagina que é a versão 1.

**[03:10]** Agora o que eu vou fazer? Vou fazer o seguinte, kubectl apply-f k8s deployment, prontinho, ele acabou de criar meu deployment. Vamos ver agora, kubectl get pods, e você vai ver aqui que eu tenho todos os meus pods rodando bonitão aqui pra mim, tudo bonito, mas você vai perceber que a gente tem um nome um pouco diferente agora no nome dos nossos pods. Eu tenho aqui go-server, aí eu tenho um número que é repetido em todos eles, e daí eu tenho uma identificação diferente para cada pod. O que isso aí significa?

**[03:58]** Vamos lá, eu vou fazer o seguinte, olha só que interessante, eu vou dar um kubectl get deployments, você vai ver que eu tenho um deployment chamado go-server. Agora eu vou dar um kubectl get replica-set, e olha só que interessante, o replica-set ele é criado baseado no nome do deployment, mas um nome randômico pro replica-set. Quando eu pego os meus pods aqui, você vai perceber que o nome do meu pod é dado baseado no nome do meu deployment, tracinho, o do meu replica-set. Então esse número aqui é o número do meu replica-set, e esse número aqui é um número randômico que ele gera pra não conflitar nomes de pods iguais, porque não pode acontecer.

**[04:51]** Então agora tá claro aqui pra você que a gente tem deployment, dentro do deployment tem replica-set, no replica-set ele gerencia um bocado aqui de pods. Agora eu vou fazer aquilo que a gente estava querendo fazer com o replica-set e não funcionou, mas nós vamos fazer com o deployment, e você vai ver que vai funcionar bem bonitão. Olha só, vou chegar aqui no deployment, vou mudar essa parada pra v2 agora, e eu vou aplicar agora mesmo o nosso deployment. Então vou aqui, apply-f deployment, eu vou tentar ser rápido, get pods, e olha só o que aconteceu agora aqui, quando eu estou dando um get pod.

**[05:39]** Ele tá terminando alguns pods e criando outros pods pra mim automaticamente. Então o que ele tá fazendo? Ele tá matando os pods antigos que estavam com as versões antigas, e está criando pods novos com as versões mais novas. O mais legal de tudo isso é que por padrão acaba tendo zero downtime, porque ele primeiro vai matar um pouco de pods, mas tem pods antigos ainda rodando, aí ele vai subir novos pods aqui. Aí quando esses pods subirem, ele vai matando os outros e vai subindo os outros, então ele vai fazendo uma troca progressiva, pra você não ficar fora do ar nem um segundinho conforme você tá terminando. Então agora que a gente já tem provavelmente os 10 pods novos rodando, a gente pode tirar a prova dos 10, a prova dos 10 que fala?

**[06:33]** Prova real, minha mãe falava prova real. A gente pode dar um kubectl describe pod, vou passar o nome do nosso pod e vamos ver qual imagem esse cara tá usando. Vamos lá, cadê meu segredo? Aqui ó, V2, legal? Ou seja, ele matou todos os pods lá com a tag latest e subiu novos pods com a versão 2. Então já dá pra você perceber que no dia a dia, quando você for subir a sua aplicação, você não vai subir replica 7 na mão, você vai subir deployments, porque os deployments eles ficam um nível acima do replica 7 e daí ele vai conseguir trabalhar, legal? Agora olha só que interessante, vou dar um kubectl get replica 7 e olha só que maneiro, você vai perceber agora que eu tenho dois replica 7 criados, esse replica 7 aqui é o replica 7 antigo, lembra?

**[07:39]** Esse era o replica 7 antigo, que fazia o que? Que a gente tinha a versão latest aqui, e esse aqui é o replica 7 novo, que eu tenho a versão que tá rodando agora. Então você vai perceber que o kubernetes nesse caso, ele não mata o replica 7, ele mantém o replica 7 lá, mas a única coisa que vai acontecer é que ele não vai estar utilizando o replica 7, pode ver que tá zerado, porque ele tá usando o novo replica 7. Isso aí é um ponto extremamente importante. Então fica ligado, porque esses conceitos são os conceitos que fazem a diferença, porque muitas vezes a gente pega, dá um kubectl apply-f e bota lá e nem sabe o que tá acontecendo por trás.

**[08:31]** Então a ideia é sempre você se ligar, você mudou a versão, o kubernetes vai criar um novo replica 7, gerar uma replica 7 e o replica 7 antigo ele vai ser drenado pra não ter nenhum pod rodando naquele momento. Maravilha? Então espero que você tenha curtido o que eu falei aqui e até o nosso próximo vídeo. Tchau.

---

← [O problema do ReplicaSet](../m03-primeiros-passos-na-pratica/f305-m03-a04-o-problema-do-replicaset.md) · [Rollout e Revisões](../m03-primeiros-passos-na-pratica/f305-m03-a06-rollout-e-revisoes.md) →
