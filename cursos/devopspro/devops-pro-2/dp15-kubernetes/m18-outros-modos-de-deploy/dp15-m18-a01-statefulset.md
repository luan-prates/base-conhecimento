---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Outros modos de deploy"
aula: 1
titulo: "StatefulSet"
duracao: "01:55"
status: transcrita
conteudo_id: 132
video_id: "630654b4-0bba-414e-ab14-500b8d16e2bc"
temas: []
---

# StatefulSet

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Outros modos de deploy](dp15-m18-outros-modos-de-deploy.md)

← [Utilizando volume do seu provedor de nuvem](../m17-lidando-com-volumes-no-kubernetes/dp15-m17-a03-utilizando-volume-do-seu-provedor-de-nuvem.md) · [StatefulSet](../m18-outros-modos-de-deploy/dp15-m18-a02-statefulset.md) →

## Transcrição

**[00:00]** Utilizar deployment me dá escalabilidade e resiliência para o meu processo, mas existem alguns cenários que eu preciso ter mais controle no processo de escalabilidade. Com deployment é tudo muito aleatório e nem sempre isso vai ser bom, porque existem casos em que eu preciso de uma escalabilidade e um processo de atualização mais ordenado. Eu preciso que meus pods escalem de forma sequencial. E ainda indo um pouco além, existem casos que eu preciso de uma identidade bem definida, seja identidade de rede ou mesmo nome da instância. Fora que em alguns casos eu preciso lidar com o gerenciamento de estado do processo, ou seja, volume. Eu preciso garantir que cada réplica tenha o seu próprio volume. Como a gente já viu, o DEPOINT por mais que seja top em algumas situações, ele não tem esse comportamento. Então para trabalhar dessa forma, é preciso usar outro elemento do Kubernetes. No caso, eu vou utilizar o StatefulSet. Com o StatefulSet, eu consigo ter uma escalabilidade progressiva. Porque vamos dizer que eu escale o meu processo para 10 réplicas.

**[01:06]** Ele cria o primeiro. Aí, quando o primeiro estiver rodando, ele vai lá e cria o segundo. E por aí vai. Além de manter um padrão de nomenclatura, ele sempre segue o padrão. Nome do réplica sete, traço, a ordem que as réplicas são criadas. No caso, ele começa sempre com 0. Então vai 0, 1, 2, 3, por aí vai. Vamos dizer que eu tenho um réplica 7 do Nginx. Ele vai seguir o padrão Nginx-0, Nginx-1, Nginx-2 e por aí vai. E o padrão de nome na rede também é assim. Mas para conseguir garantir isso, eu preciso criar um headless service. Com ele, eu consigo criar um padrão de nome de rede, mas sem gerar um IP específico para aquele service.

**[01:54]** Vamos dar uma olhada nisso.

---

← [Utilizando volume do seu provedor de nuvem](../m17-lidando-com-volumes-no-kubernetes/dp15-m17-a03-utilizando-volume-do-seu-provedor-de-nuvem.md) · [StatefulSet](../m18-outros-modos-de-deploy/dp15-m18-a02-statefulset.md) →
