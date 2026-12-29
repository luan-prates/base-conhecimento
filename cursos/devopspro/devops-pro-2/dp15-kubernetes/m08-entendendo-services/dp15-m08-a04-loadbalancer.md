---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Entendendo Services"
aula: 4
titulo: "LoadBalancer"
duracao: "07:21"
status: transcrita
conteudo_id: 106
video_id: "e9794bbf-2b06-493f-9d06-e1ee280c4334"
temas: []
---

# LoadBalancer

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Entendendo Services](dp15-m08-entendendo-services.md)

← [NodePort](../m08-entendendo-services/dp15-m08-a03-nodeport.md) · [ExternalName](../m08-entendendo-services/dp15-m08-a05-externalname.md) →

## Transcrição

**[00:00]** O CES do tipo load balancer, ele gera também essa comunicação externa, só que você utiliza o seu serviço de provedor de nuvem para fornecer um IP para você poder acessar esse serviço. Então, quando você utiliza o load balancer, você está pedindo um IP para o seu provedor de nuvem, ele vai te fornecer o IP para aquele serviço e você vai acessar os seus pods através desse IP, porque ele vai fazer a conexão com esse serviço. Esse tipo específico funciona em serviços de cloud. Claro, tem como utilizar também em serviços on-premises, mas ele exige uma configuração. Vamos dar uma olhada agora como é que funciona o tipo load balance. Para utilizar o load balance eu vou utilizar os mesmos arquivos. O deployment eu não mudo nada, vai ficar aqui da mesma forma. E o service eu vou mudar aqui o tipo de NodePort para load balance. Fora isso é a mesma coisa lembrando que tenho sempre que manter o selector da mesma forma que está aqui o label do meu pod, manter isso igual se eu mudar aqui vou mudar aqui no selector também mas como está tudo igual vai ser essa forma mesmo então vou aplicar esses arquivos kubectl apply f vou botar aqui para executar todos executou beleza kubectl getall

**[01:40]** eu acho que eu não mostrei para vocês ainda o getAll, mas o getAll ele pega todos os objetos aqui ó, ele vai mostrar os pods, no caso aqui só tem um, os services, o deployment e o repcassete então sempre que eu quiser ver tudo, kubectl getAll então ok, agora eu vou olhar aqui, kubectl, get services, poderia ver aqui, mas aqui está mais fácil. Aqui, ele está com external IP pending. Por que isso? Porque eu estou utilizando aqui o micro K8s. E o micro K8s não está conectado a um provedor de nuvem. Então esse cara nunca vai funcionar para mim, porque eu não tenho um provedor de nuvem para me fornecer um IP.

**[02:32]** Como eu falei antes, tem como você fazer funcionar utilizando ferramentas como o Metal LB, tem técnicas para isso. Mas da forma que a gente está utilizando aqui no curso não vai funcionar então se você estiver utilizando Kind, Micro K8s, cenário on-premise quando você está criando o Kubernetes com o KubeADM ou com o K3s não vai funcionar o load balancer eu preciso ter aqui um Kubernetes as-access que esteja rodando em cloud com serviços de load balance em cloud então segura um pouquinho aí que eu vou mudar esse cara para um serviço de nuvem pronto já mudei aqui agora eu estou utilizando o scaleway estou com dois nós lá no Scaleway e eu vou executar novamente lá o deployment e o service. GetAll Mesma coisa, está criando aqui Meu código no Kubernetes Aqui está pendente Mas vamos dar um tempinho que ele vai criar um IP Para mim, aqui eu acabei de subir Então ele está subindo ainda os objetos Vou dar mais um tempinho aqui Para a gente ver Tudo rodando certinho subir então está subindo ainda os objetos vou dar mais um tempinho aqui pra gente ver tudo rodando certinho agora tem tudo rodando liso aqui ó

**[04:12]** tenho meu pod rodando e agora eu tenho aqui ó um external ip isso quer dizer que agora eu consigo utilizar externamente o meu pode vem aqui ó pegar lá de novo aquele best eu vou executar aqui ó o cão HTT Opa para pontos barra a barra colocar aqui o IP, eu não preciso colocar o outro IP lá, trinta e poucos mil igual foi com o NodePort porque agora eu estou utilizando o LoadBalance eu estou utilizando um IP que o provedor de nuvem me entregou, então ele vai utilizar a porta do serviço que é a porta 80, então aqui está certinho temperatura vamos pegar lá o URL do serviço que é a porta 80. Então aqui está certinho.

**[05:06]** Temperatura. Vamos pegar lá o URL. Mais fácil. Vem aqui. Completar aqui. Olha lá. Funcionou novamente. Aqui. De boa. Vou escalar aqui também upload API replicas 10 escalou, ctrl, get pods get pods tá lá criando dá um tempinho aqui pra ele criar ó lá, já tem alguns já funcionando, só tem mais dois ali pra criar, já dá pra gente testar aqui de novo, vem aqui ó lá vmv criar já dá para gente testar aqui de novo vem aqui ó a DMV e aqui tá vendo de novo a lá mudou e já vai fazer aqui ó balanceamento também isso tudo utilizando o IP lá do meu provedor de nuvem com o CES do tipo load balance é assim que funciona o load balancer, tão simples quanto isso. Ele é mais simples até que o NodePort, porque o NodePort eu tenho aqui bind de porta e

**[06:52]** aqui com o load balancer eu não tenho, só tem um IP lá que o meu provedor de nuvem vai me entregar. É importante colocar isso para você que esse IP que o load balancer obtém é cobrado tá então quanto mais serviços load balancer você tiver mais caro vai ficar a sua fatura lá na frente a gente vai ver como resolver esse problema utilizando English Controller mas por enquanto vamos utilizar dessa forma beleza

---

← [NodePort](../m08-entendendo-services/dp15-m08-a03-nodeport.md) · [ExternalName](../m08-entendendo-services/dp15-m08-a05-externalname.md) →
