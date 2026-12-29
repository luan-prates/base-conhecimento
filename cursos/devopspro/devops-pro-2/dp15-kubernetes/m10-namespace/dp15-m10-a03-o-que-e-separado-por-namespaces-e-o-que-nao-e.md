---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Namespace"
aula: 3
titulo: "O que é separado por namespaces e o que não é ?"
duracao: "01:42"
status: transcrita
conteudo_id: 111
video_id: "aaa5e14b-3f15-491b-bbe5-6bf50f413650"
temas: []
---

# O que é separado por namespaces e o que não é ?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Namespace](dp15-m10-namespace.md)

← [Comunicação entre Namespaces](../m10-namespace/dp15-m10-a02-comunicacao-entre-namespaces.md) · [Subindo a aplicação](../m11-deploy-de-uma-aplicacao-do-github-ao/dp15-m11-a01-subindo-a-aplicacao.md) →

## Transcrição

**[00:00]** Um ponto muito importante é que nem todos os objetos do Cluster Kubernetes são separados por namespaces. E para você saber se um objeto é separável ou não por namespaces, é muito simples. Lembra daquele comando kubectl api resource, que eu listo todos os resource objects do meu Cluster Kubernetes? Eu vou utilizar ele também também mas eu vou utilizar de outra forma eu vou colocar aqui ó namespaced ou seja ele é namespaced ele pode ser separado por namespace e coloco aqui true aí vai me mostrar aqui, ó. A lista diminui bastante.

**[00:45]** Me mostra tudo que é separável com o namespace. Ele me mostra aqui, ó. Deployment, replica set, demon set, que a gente vai ver lá na frente. Secrets, tudo isso eu posso separar utilizando o namespace. E o que eu não posso, eu coloco aqui, ó. Para ver, false. E eu vejo aqui os objetos também. Eu consigo ver API Service, não é separável. Namespaces, o próprio objeto namespace não é separável. Os nodes não são separáveis também. Os persistent volumes também não são. Aqui, persistent volumes não são separáveis então aqui eu consigo ver qual objeto é separável por namespace e qual não é então tá na dúvida utiliza o comando kubectl api resource com a flag namespace aí você coloca true ou false para você descobrir o que é ou não

---

← [Comunicação entre Namespaces](../m10-namespace/dp15-m10-a02-comunicacao-entre-namespaces.md) · [Subindo a aplicação](../m11-deploy-de-uma-aplicacao-do-github-ao/dp15-m11-a01-subindo-a-aplicacao.md) →
