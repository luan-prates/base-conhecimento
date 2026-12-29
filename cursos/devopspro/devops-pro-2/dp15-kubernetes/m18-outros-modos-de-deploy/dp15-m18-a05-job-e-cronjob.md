---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Outros modos de deploy"
aula: 5
titulo: "Job e CronJob"
duracao: "01:38"
status: transcrita
conteudo_id: 136
video_id: "319f88fc-7481-4bf9-86f6-42b5bda1e1ff"
temas: []
---

# Job e CronJob

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Outros modos de deploy](dp15-m18-outros-modos-de-deploy.md)

← [DaemonSet](../m18-outros-modos-de-deploy/dp15-m18-a04-daemonset.md) · [Jobs](../m18-outros-modos-de-deploy/dp15-m18-a06-jobs.md) →

## Transcrição

**[00:00]** É muito comum nas nossas aplicações, temos alguns processos, algumas rotinas, que não necessariamente vai ser uma API, que não necessariamente vai consumir de uma fila, ou que vai rodar num console, mas que é um processo em batch, que você vai lá, pega algum dado de um banco e armazena em outro, ou que você faz um call, uma página e armazena o dado no banco sempre tem alguma rotina nesse nesse cenário que que segue esse cenário então para isso o kubernetes também tem recursos para suportar que você já viu que não adianta utilizar o pod para isso que você vai cair na armadilha do Naked Pod, que pode acontecer do processo ser encerrado e não concluir o que estava fazendo.

**[00:51]** Também não dá para utilizar o deployment porque essa rotina é até um final. Quando acaba o processamento, ele é encerrado. E o deployment é um processamento contínuo, é uma API, é leitura de fila, e não serve, não dá para trabalhar com ele para processar menos embeds. Para isso, no Kubernetes, eu tenho o job. O job é que executa esse tipo de processo. E o job vem acompanhado de um outro objeto chamado cronjob, que faz a mesma coisa que o job só que de forma esquedulada na verdade ele cria jobs conforme o intervalo de tempo que você estipular vai passar. Vamos dar uma olhada neles na prática.

---

← [DaemonSet](../m18-outros-modos-de-deploy/dp15-m18-a04-daemonset.md) · [Jobs](../m18-outros-modos-de-deploy/dp15-m18-a06-jobs.md) →
