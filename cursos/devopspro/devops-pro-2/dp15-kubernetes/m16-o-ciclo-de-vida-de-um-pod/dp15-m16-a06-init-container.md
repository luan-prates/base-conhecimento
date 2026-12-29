---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "O Ciclo de Vida de um Pod"
aula: 6
titulo: "Init Container"
duracao: "05:35"
status: transcrita
conteudo_id: 128
video_id: "0b8cd7d0-1ca6-408c-8a2b-a92d91e483e6"
temas: []
---

# Init Container

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [O Ciclo de Vida de um Pod](dp15-m16-o-ciclo-de-vida-de-um-pod.md)

← [Init Container](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a05-init-container.md) · [Introdução](../m17-lidando-com-volumes-no-kubernetes/dp15-m17-a01-introducao.md) →

## Transcrição

**[00:00]** Eu tenho aqui a nossa API com o MongoDB, no caso aqui, o ConfigMap, o Deployment, o Service. Eu só não tenho aqui com o volume no Mongo. Eu ignorei aqui o volume porque eu não quero ter essa complicação aqui nesse momento. Não quero ter que criar volume, não quero nada disso. Quero focar na inicialização do container. Então aqui no meu deployment da API, eu vou adicion inicialização do container. Então aqui no meu deployment da API. Eu vou adicionar o init container. Novamente. O que ele vai fazer? Ele vai ficar procurando ali. Vendo se o MongoDB está no ar. Eu vou dar um ns lookup. Um comando. E até ele achar. Ele vai ficar ali procurando. Direto. Para poder inicializar o container caso não ache vai ficar ali direto sem inicialização vamos ver aqui ó name vou criar aqui ó init pod vou criar a imagem a imagem que eu vou utilizar uma busybox que ela vai receber o comando que eu quero executar no caso aqui o nslookup eu vou na verdade até colocar um shell que eu vou botar um loop, vou colocar aqui command, dois pontos e meu serviço no caso vai ser o mongo service

**[01:55]** deixa eu até copiar aqui certinho mongo service vou colocar ele completo aqui default.svc.cluster.local beleza bota aqui do eco aguardando o banco de dados banco de dados aqui bota sleep 2 ok agora eu vou criar aqui o meu pod opa e aqui ó kubectl apply vou aplicar só api f api beleza aqui ó kubectl get pods aqui ó kubectl get pods tá lá ó, tá sendo executado colocar aqui novamente ainda tá executando ali e eu vou dar uma olhada no log desse cara kubectl logs api, ele vai pedir o que? Bad request, olhada aqui, passar aqui o container, ele me mostra o do container,

**[03:54]** no caso lá, sem o container, ele me exibiu o do container principal, não está rodando porque está esperando o pod init se alive, mas quando eu coloco o nome do container que é o init container init pod no caso o nome né vem aqui ele me mostra o que que tá acontecendo não tá achando não tá achando esse cara beleza então agora eu vou executar também a criação do MongoDB pra poder ele vamos só dar uma conferida aqui no tá lá ó, tá direto, tá rodando direto ali e nada. Vamos aplicar agora esse cara beleza, num get pods, tá subindo, o mongo tá subindo, quando ele subir eu já vou conseguir enxergar lá no meu pod no meu init container criando rodando beleza rodando porque ele achou lá o meu mongodb agora vou deixar aqui esse init container para garantir que ele só vai ser estartado quando encontrar o meu mongodb quando o meu mongodb estiver

---

← [Init Container](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a05-init-container.md) · [Introdução](../m17-lidando-com-volumes-no-kubernetes/dp15-m17-a01-introducao.md) →
