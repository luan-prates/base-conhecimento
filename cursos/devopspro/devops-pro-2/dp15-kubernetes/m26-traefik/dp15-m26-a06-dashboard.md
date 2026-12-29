---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Traefik"
aula: 6
titulo: "Dashboard"
duracao: "01:31"
status: transcrita
conteudo_id: 201
video_id: "1eb638f8-8368-4635-8c0c-79feacbbe274"
temas: []
---

# Dashboard

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Traefik](dp15-m26-traefik.md)

← [Middleware](../m26-traefik/dp15-m26-a05-middleware.md) · [Introdução](../m27-cert-manager-e-lets-encrypt/dp15-m27-a01-introducao.md) →

## Transcrição

**[00:00]** Lá na aula de Ingress Controller, nós utilizamos o Nginx Ingress Controller como exemplo de como criar nossas rotas baseadas em domínio para acessar o Kubernetes. E também disse para vocês que eu tenho várias opções. Tenho o Kong, tenho o Ambassador, tenho uma porrada. Mas aqui eu quero apresentar um novo Ingress Controller para vocês, o Traffic. O Traffic é muito interessante porque ele dá suporte a várias ferramentas. Eu posso utilizar ele com Kubernetes, posso utilizar ele com Mesos, posso utilizar ele com Docker. E ele funciona justamente como um proxy reverso fazendo load balancer. Por que você deve utilizar o Traffic ao invés do Nginx?

**[00:47]** Você pode utilizar o Nginx? Pode, não tem problema nenhum. Mas o traffic é muito mais completo porque ele tem o conceito de rotas e junto com o conceito de rotas você tem os middleers que interceptam as requisições que você faz em uma rota e aplica ali alguns comportamentos ou aplica algumas limitações autenticação enfim cara é uma mão na roda o uso de middles com rotas no traffic vamos dar uma conferida em como instalar esse cara como criar as rotas os middles usar o dashboard que ele também tem uma ferramenta de dashboard muito interessante. Tudo isso a gente vai começar a ver agora.

---

← [Middleware](../m26-traefik/dp15-m26-a05-middleware.md) · [Introdução](../m27-cert-manager-e-lets-encrypt/dp15-m27-a01-introducao.md) →
