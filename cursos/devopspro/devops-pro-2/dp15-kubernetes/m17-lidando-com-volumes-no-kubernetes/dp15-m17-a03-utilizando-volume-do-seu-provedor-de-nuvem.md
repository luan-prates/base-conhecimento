---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Lidando com volumes no Kubernetes"
aula: 3
titulo: "Utilizando volume do seu provedor de nuvem"
duracao: "08:46"
status: transcrita
conteudo_id: 131
video_id: "4d57d681-3839-408e-a827-aa0c74e772c2"
temas: []
---

# Utilizando volume do seu provedor de nuvem

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Lidando com volumes no Kubernetes](dp15-m17-lidando-com-volumes-no-kubernetes.md)

← [Criando um Volume HostPath](../m17-lidando-com-volumes-no-kubernetes/dp15-m17-a02-criando-um-volume-hostpath.md) · [StatefulSet](../m18-outros-modos-de-deploy/dp15-m18-a01-statefulset.md) →

## Transcrição

**[00:00]** Utilizar aqui o volume host path não foi uma boa, porque o MongoDB pode ser endereçado para ser executado em qualquer nó do Cluster Kubernetes. Então, vamos utilizar aqui uma forma de volume distribuído. Como eu expliquei antes, os provedores de nuvem normalmente fornecem serviços de persistência também. E o Scaleway é um dos casos se eu olhar aqui no meu kubernetes kubectl get storage class eu já tenho ali alguns storage class prontos para utilizar junto com meu persistent volume claim então eu vou criar um persistent volume claim utilizando esse cara ao invés de utilizar o volume lá que eu tinha criado então eu não vou precisar criar um precedente volume porque ele cria automaticamente para mim no momento em que eu solicito um precedente volume claim e eu vou fazer isso agora eu vou deixar esses dois aqui certo vou só fazer uma cópia desse arquivo e renomear ele vou vir aqui ó e vou botar aqui scaleway então scw vou fechar esse cara aqui. Vou colocar aqui também, ó.

**[01:26]** SCW. E agora eu vou colocar... Vou tirar aqui esse selector. Vou colocar o storage class name deles. Tem que ir lá e ver novamente. No caso, eu vou utilizar esse aqui, ó. Que é o retain. Porque eu quero reter esse meu volume Vou utilizar aqui Quero 5 GB mesmo Beleza, só isso aqui Pubctl Apply F MongoDB Mongo PVC apply f mongodb mongopvc scdado aplico ele, criou para mim, vamos dar uma olhada, ctr get pvc, já tem aqui o meu presidente volmclan criado, já me aponta aqui qual é o volume foi criado dinamicamente a capacidade o acesso né no caso é read write on também storage class que eu tô utilizando se eu dar uma olhada lá no meu Presidente volume o bctl get pv ele criou aqui para mim ó puxar aqui ó ele criou um volume aqui para mim também se eu for lá na minha na minha conta do Scaleway botar ele aqui colocar aqui instâncias e aqui ó eu tenho um volume aqui criado que é o que eu estou utilizando no

**[03:10]** meu Presidente Volume tem aqui também os volumes das minhas máquinas e aqui no caso eu tenho as máquinas lá do Kubernetes que eu estou com quatro nós voltando lá eu vou agora alterar o meu depoimento vou pegar aqui o nome desse presidente volume claim vou colocar aqui no meu depoimento e começar agora utilizar esse presidente volume claim o resto é que eu não mudo que eu tô utilizando presidente volume claim eu só tô mudando o nome do presidente volume claim e vou aplicar esse cara substr apply f no caso ah deployment beleza aplicou fazer um get pod aqui já tá rodando fazer um teste aqui agora novamente vou testar aqui agora o execute tá aqui ó vazio vou fazer o cadastro aqui agora aqui ó, vazio, vou fazer 200 cadastrou

**[05:02]** já voltou aqui meu dado agora eu vou fazer o teste real que é deletar esse pod kubect, get pods, está aqui meu Mongo criado, subctl, delete pod, deletei, vou pegar aqui está criando aqui já foi agora eu tô utilizando o volume distribuído vou até fazer o teste novamente que eu não executei aqui o get pods pegando o detalhamento de onde estava esse pod ver aqui ó outro nó deixei terminar a criação já foi mas ele tá num nó diferente vou executar esse cara aqui

**[06:43]** tá lá ó meu nó mesmo assim ele tá aqui, por quê? Porque eu tô utilizando agora um volume distribuído e além disso eu tô utilizando um volume criado dinamicamente. Se eu quiser criar um outro PVC, um outro pre-assistente caso precisar fazer de utilizar um outro volume em outra aplicação também funcionaria aqui ó fazer aqui uma outra cópb, mongopvc, no caso 2, criar aqui, já criou, get PVC, já está com outro volume, estou com outro volume aqui, eu tirei o e-mail e eu dou um refresh e aqui eu tenho mais um volume e aqui no caso o outro ele mostra até em qual nó que ele tá endereçado porque eu tô com o pod utilizando ele ele me mostra lá onde está atachado esse esse cara aqui no caso ainda não criei o

**[08:26]** pode então ele não está taxado em nenhuma instância então eu posso aqui nesse caso aqui eu posso criar quantos volumes o meu dinheiro aguentar então esse uso dinâmico é bem interessante quando você não sabe quando você vai utilizar o volume quantos volumes você vai utilizar

---

← [Criando um Volume HostPath](../m17-lidando-com-volumes-no-kubernetes/dp15-m17-a02-criando-um-volume-hostpath.md) · [StatefulSet](../m18-outros-modos-de-deploy/dp15-m18-a01-statefulset.md) →
