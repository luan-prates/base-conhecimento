---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller"
aula: 2
titulo: "Instalando o Ingress Controller"
duracao: "04:25"
status: transcrita
conteudo_id: 158
video_id: "50c06e4c-521b-4a1d-9b12-59d29641dddf"
temas: []
---

# Instalando o Ingress Controller

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller](dp15-m21-expondo-a-sua-aplicacao-com-ingress.md)

← [Introduçao](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a01-introducao.md) · [Configurando host localmente](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a03-configurando-host-localmente.md) →

## Transcrição

**[00:00]** Bom, a primeira coisa a se fazer é instalar o Ingress Controller. No caso aqui, eu vou utilizar o Nginx Ingress Controller. Mas tem que tomar cuidado, porque tem dois Nginx Ingress Controller. Tem o Nginx Ingress Controller da própria Nginx, e tem o Nginx Ingress Controller mantido pelo projeto mesmo do Kubernetes. Eu vou utilizar, no caso, o que é mantido pelo projeto mesmo do Kubernetes. Eu vou utilizar no caso o que é mantido pelo Kubernetes. Vou abrir aqui ó e vou procurar Nginx Ingress Controller, já estou até aqui. Aqui ó, Nginx Ingress Controller. Tem que tomar cuidado porque tem esse aqui ó, que é o da Nginx, que é diferente, certo? E tem esse aqui que é o mantido também pelo Kubernetes aqui. E pra fazer o deploy, eu venho aqui, deployment, e ele tem aqui várias opções de instalação. Você pode instalar aqui utilizando a AWS, Doc4Mac, Minikube, GCE, GKE, Edge, Digital Ocean, Bare Metal.

**[01:11]** No caso de uso do Micro K8s com Multi Pass ou então o Kind, você vai fazer a instalação utilizando o Bare Metal. Assim como também quem está utilizando o Cl kubernetes com o kubedm no meu caso aqui eu estou utilizando o scaleway utilizando um cluster no scaleway vou clicar aqui e vou copiar esse comando aqui tem um kubectl apply vamos dar uma olhada aqui rapidinho o que que tem onde que tem aqui nesse link vem aqui ó ele tem um manifesto para criar tudo que é necessário para utilizar o ingress controller ele cria o namespace cria um service account cria os config maps com configuração, cluster role, aqui embaixo cluster role binding, role também.

**[02:11]** Então, aqui eu tenho tudo que eu preciso para criar o meu Nginx English Controller no meu cluster. No caso que eu vou copiar e vou colar aqui para executar esse manifesto no meu cluster ele vai criar todos os objetos está criando tudo e reforçando se você está utilizando o kind ou o multipass com o microk8s você vai utilizar a instalação baremeta assim também como o kubedm mas aqui já instalou tudo eu dou uma olhada kubectl get namespace e ele criou aqui o namespace ingress nginx se eu executar aqui kubectl getall-n ingress-enginex ele vai me mostrar que os objetos já criados no namespace do ingress-enginex então o ingress-controller já está funcionando se eu pegar aqui esse external IP e colocar no URL, ele já joga para o Nginx. Aqui ele não vai achar nada porque eu ainda não criei nenhum ingress, não tem nenhuma regra de rota criada, eu não tenho ingress, não tenho service, não tem nada. Então tá certo, se ficou dessa forma aqui tá funcionando no caso lá com o micro k8s o kind não vai ter aqui o load balancer e você vai utilizar essa porta aqui né no caso aqui vai ser

**[03:59]** uma outra porta você vai utilizar essa porta apontando lá para máquina que você tá acessando lá do multi PS ou seu container no kind certo então beleza eu tenho aqui o meu inglês controle instalado e agora eu vou setar o domínio para apontar para esse IP aqui para esse external IP aqui que tá criado

---

← [Introduçao](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a01-introducao.md) · [Configurando host localmente](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a03-configurando-host-localmente.md) →
