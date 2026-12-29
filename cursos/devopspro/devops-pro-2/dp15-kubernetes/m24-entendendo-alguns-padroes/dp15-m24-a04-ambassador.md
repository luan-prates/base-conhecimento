---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Entendendo alguns padrões"
aula: 4
titulo: "Ambassador"
duracao: "01:21"
status: transcrita
conteudo_id: 184
video_id: "ff0a5c7b-8600-4f86-a3d4-342ee6dbd38c"
temas: []
---

# Ambassador

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Entendendo alguns padrões](dp15-m24-entendendo-alguns-padroes.md)

← [Adapter](../m24-entendendo-alguns-padroes/dp15-m24-a03-adapter.md) · [Controllers](../m24-entendendo-alguns-padroes/dp15-m24-a05-controllers.md) →

## Transcrição

**[00:00]** Integração entre serviços nunca é algo simples. E hoje, com o dinamismo que temos com os microserviços, fica ainda mais difícil lidar com a comunicação entre processos. Isso pode acabar aumentando a complexidade dos nossos softwares e o código que a gente precisa gerenciar. Mas como hoje trabalhamos em cenários baseados em containers, e o ideal é que cada container cumpra apenas um papel de forma especializada, por que não ter um container especializado em lidar com comunicação entre os serviços? E aí que entra o padrão embaçador. Com o padrão embaçador, eu crio um container que fica responsável por criar a ponte entre o serviço e outro. E aí, qualquer aspecto dessa comunicação, o processo que implementa o embassador é que se preocupa com isso.

**[00:53]** Para o meu processo principal, é apenas uma chamada local, já que o embassador atua como sidecar dentro do mesmo pod. E qualquer alteração nos requisitos de chamada entre os serviços, eu não preciso alterar o meu processo principal, só alterar meu container embácido. Então sempre que você quiser trabalhar com comunicações complexas entre serviços, pense primeiro em criar um embácido antes de alterar o seu projeto principal.

---

← [Adapter](../m24-entendendo-alguns-padroes/dp15-m24-a03-adapter.md) · [Controllers](../m24-entendendo-alguns-padroes/dp15-m24-a05-controllers.md) →
