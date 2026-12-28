---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Introdução"
aula: 4
titulo: "Como o Kubernetes trabalha"
duracao: "07:22"
status: transcrita
conteudo_id: 17727
video_id: "ba63be12-9970-4340-8965-4e33dce1b423"
temas: []
---

# Como o Kubernetes trabalha

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Introdução](f423-m01-introducao.md)

← [Problemas que o Kubernetes resolve](../m01-introducao/f423-m01-a03-problemas-que-o-kubernetes-resolve.md) · [K8S](../m01-introducao/f423-m01-a05-k8s.md) →

## Transcrição

**[00:00]** Eu vou trazer agora um resumo bem simplificado de um panorama geral de como o Kubernetes trabalha, só para você entender. Então, pensa o seguinte. A gente tem aquela aplicação inicial que eu mostrei, que tinha uma máquina ali, e você precisa fazer o upgrade e o downgrade dela manual. Beleza. Porém, agora na prática, em conceito teórico, como que isso funciona dentro do Kubernetes? Então, eu vou explicar mais ou menos aqui, só para você entender um pouco da dinâmica. Então a gente tem aqui o tráfego chegando e eu posso colocar aqui na frente, por exemplo, vou chamar aqui esse cara de Ingress. Não precisa necessariamente de um Ingress, eu poderia simplesmente receber o tráfego diretamente no Load Balancer, porque o Ingress é um Load Balancer. De Ingress aqui a gente tem o Nginx, que é muito famoso, Nginx Ingress, e tem também um que eu mais gosto, que é o Træfle. O Træfle me atendeu melhor, ele é mais leve e ele é feito em Go.

**[00:55]** Então ele tem uma performance, em alguns benchmarks, melhor do que o Nginx Ingress. Existem outros, mas esses dois são gratuitos e os mais populares. O tráfego eu gosto muito até mesmo pela documentação. Então, pensando nesse cenário, a gente teria o tráfego chegando aqui no Ingress. E o Ingress, eu posso, por exemplo, receber esse tráfego aqui sendo de um domínio, de um subdomínio, de separar para o path, por exemplo. Imagine que eu tenho um URL cycle.com.br. Então, esse tráfego aqui, ele bate neste ingress. Aqui. Então, eu configurei.

**[01:42]** Toda vez que eu digitar aqui esse domínio, vai cair aqui no meu ingress. E aqui no ingress, eu posso verificar se tem um subdomínio, se é o URL completo, se é um path, por exemplo, barra full cycle, barra custo, não sei o que lá. Porque com isso... Eu posso, por exemplo, direcionar esse tráfego para um recurso interno, se mostrando mais internamente, não estou falando de Node, nada do tipo, chamado, por exemplo, um Cluster IP. Então, um Cluster IP. O Cluster IP, basicamente, é um Load Balancer. Posso falar Cluster IP ou Load Balancer, tanto faz. A vantagem do Cluster IP é que o Load Balancer tem custo. Já um Cluster IP é um IP interno que não é exposto pela internet. Então, se eu tento acessar um Cluster IP, eu não tenho acesso. O Load Balancer eu tenho acesso.

**[02:31]** Em alguns clouds, o Load Balancer, ele tem um custo. Então, por exemplo, se chegou aqui o full cycle, aí eu simplesmente verifico ali se chegou para cá e mando para um Cluster IP específico. Aí, se chegou, por exemplo, um barra, não sei o que lá, aí eu mando para outro Cluster IP ou Load Balancer. Então aqui eu mando para outro. E esse cara aqui. Por sua vez. Ele vai mandar para um Deployment. Então aqui ele manda para um Deployment.

**[03:19]** Que tem esse deployment. Ele tem os pods. O deployment já tem os pods. Que tem uma aplicação efetivamente rodando. Obviamente o deployment tem mais coisas aqui. Que eu poderia atrelar a ele. Um secret para ter nossas environments. Eu posso ter um HPA para ter aqui a escala. Então nesse deployment. Eu vou falar que eu vou ter, por exemplo, Dois pods. O pod, resumindo aqui, é a minha aplicação em si. É a menor instância dentro do Kubernetes. O menor recurso dentro do Kubernetes. Então, meu deployment é... Ele tem a definição que eu falo. Eu vou ter dois pods aqui. Ou seja, duas cópias dessa aplicação rodando. Então, chegou o acesso aqui no Ingress. O Ingress manda para um ClusterIP específico.

**[04:05]** Meu ClusterIP aponta diretamente para o meu deployment. Ou seja, ele direciona esse tráfego para cá. ClusterIP ou Load Balancer. Lembrando que, se for um Load Balancer, eu posso acessar direto. Se for um ClusterIP, eu só acesso pelo meu Ingress. Porque é a minha ponta de saída. É a minha ponta de entrada. Porque não tem IP externo. É apenas um IP interno ali dentro da rede. E aqui, esse deployment, eu falo que eu vou ter dois pods. Aí aqui, eu poderia ter outros conceitos também, onde eu coloco um HPA. E perceba que eu consigo escalar diferentes aplicações de forma isolada. Então, por exemplo, esse aqui aponta para um deployment. Esse aqui já aponta para outro. Copiar aqui. Então isso aqui aponta para outro. Outro deployment. Então, eu posso escalar eles de forma diferente. Então, por exemplo, se esse aqui é um serviço mais crítico, eu coloco um... Então, por exemplo, eu coloco aqui, ó, um chamar aqui de HPA.

**[05:06]** O que esse HPA faz? Eu falo, ó, ele vai ter um mínimo de dois pods e um máximo de, por exemplo, cem pods. E cada um aqui, eu defino... Vou melhorar esse cara aqui. Isso. E cada um aqui, eu defino um HPA diferente. Então, eu falo para esse deployment aqui, o HPA dele é de dois pods no mínimo e no máximo 100. Então, nesse 100 aqui, eu consigo, por exemplo, monitorar o uso de CPU e memória de cada pod. E quando eu falo assim, vai ter um target. Então, se o target, por exemplo, a quantidade de CPU utilizada ali está ultrapassando, por exemplo, 60%, coloca mais pods. Então, ele vai fazer essa escala automática. Então, ele vai colocando os pods.

**[05:52]** E, conforme o tráfego vai diminuindo, ou seja, o uso de CPU e memória vai diminuindo meus pods, ele vai matando os pods. Então, ele automaticamente coloca recursos computacionais, que é o pod, a minha aplicação em si rodando aqui dentro de um pod, que é a mínima instância, e vai retirando ela também. Então, isso é um conceito extremamente fantástico. E perceba que você consegue ter partes da sua aplicação escalando de forma diferente. Então, diferente daquela máquina antiga lá, que apenas, imagina que só o nosso... Estou em uma Black Friday. E só o meu checkout ali que está tendo muito acesso. Mas eu preciso escalar toda aquela máquina. Ali, então, as outras partes estão todas ociosas. Aqui, eu consigo, por exemplo, se tiver o meu checkout aqui, rodando nessas aplicações, então eu consigo escalar só ela. Então, veja que eu economizo.

**[06:41]** Mas as outras partes aqui que têm poucos acessos, que têm pouca utilização, eu não preciso escalar. Mesmo que eu precise, ele vai escalar de forma automática. Esse é o grande ponto. Então, de forma muito bem resumida, é assim que funciona. Obviamente, a gente vai entender isso aqui na prática, mas isso aqui é só para você entender as vantagens. Então, pensa num mundo de microserviços. O quanto isso daqui utiliza? O quanto isso aqui nos ajuda? Como você pode escalar microserviços, parte da tua aplicação, de forma isolada. Isso é muito bom. Muito bom mesmo. Vai resolver vários problemas que, com certeza, se você não passa ainda, você vai passar.

---

← [Problemas que o Kubernetes resolve](../m01-introducao/f423-m01-a03-problemas-que-o-kubernetes-resolve.md) · [K8S](../m01-introducao/f423-m01-a05-k8s.md) →
