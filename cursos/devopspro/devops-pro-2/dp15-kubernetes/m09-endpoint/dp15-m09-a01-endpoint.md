---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "EndPoint"
aula: 1
titulo: "EndPoint"
duracao: "03:42"
status: transcrita
conteudo_id: 108
video_id: "96da9966-8261-4811-b9c6-8d5b6ddc3e98"
temas: []
---

# EndPoint

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [EndPoint](dp15-m09-endpoint.md)

← [ExternalName](../m08-entendendo-services/dp15-m08-a05-externalname.md) · [Utilizando Namespace](../m10-namespace/dp15-m10-a01-utilizando-namespace.md) →

## Transcrição

**[00:00]** Bom, você viu como é que são criados os services dentro do Kubernetes. Mas, o que acontece debaixo dos panos ali, entre o service e o pod? No momento em que você cria um service e utiliza os selectors para vincular aos pods, outro objeto no Kubernetes também é criado por debaixo dos panos. Esse objeto é o endpoint. O endpoint, ele nada mais é do que uma coleção com todos os pods que são vinculados a esse service, que o server consegue utilizar para gerar comunicação com os workloads que se comunicam com ele. Vamos dar uma olhada nesse cara. Eu tenho aqui o exemplo do NodePort. Vou executar aqui, ó. exemplo do Node Port vou executar aqui ó kubectl get pods kubectl apply f e criou aqui para mim kubectl get pods criando meus pods eu botei 20 réplicas, né? Vem aqui, beleza. Deixa eu ver aqui, Kubectl get-services, tá lá o meu service, API service, e agora eu quero verificar os endpoints que foram criados e estão vinculados a esse service. Para isso eu executo kubectl get endpoints endpoints. Aqui ó, eu criei os endpoints. No caso, deixa eu dar uma olhada aqui.

**[01:39]** Cadê o pod? Aí eles ainda estão como pendentes. Ah, tem agora um rodando, cadê o pod eles ainda estão como pendentes tem agora um rodando cadê então aqui eu só tenho esse IP por enquanto, que é o 10.1.30.73 por quê? porque só tem esse cara aqui rodando deixa eu copiar aqui pra gente ver o bctl get describe pod provavelmente é esse ip 10.1.30.73 então ele pegou o ip do meu pod e vinculou aqui em um endpoint certo vamos dar uma olh por que os outros pods não estão rodando.

**[02:26]** Ainda estão em pendentes. Deixa eu dar uma olhada aqui no manifesto. Hum, está tudo certinho. kubectl describe pod Pode. Ah. Deve ser aqui. E dou um apply. Fazer o bind com o service no momento em que o pod está rodando. Então, isso é muito eficiente, porque se o pod ainda não foi inicializado, ele não entra no serviço para executar as rotinas, os workloads que aquele service pode receber como requisição de algum pod, algum serviço externo.

**[03:22]** Então, tenha sempre em mente, criou o serviço vinculou pode ao serviço você vai tá criando ali por baixo dos panos o endpoint esses são criados de forma automática depois a gente vai ver como fazer isso manualmente também vinculando a outros serviços mas isso lá na frente

---

← [ExternalName](../m08-entendendo-services/dp15-m08-a05-externalname.md) · [Utilizando Namespace](../m10-namespace/dp15-m10-a01-utilizando-namespace.md) →
