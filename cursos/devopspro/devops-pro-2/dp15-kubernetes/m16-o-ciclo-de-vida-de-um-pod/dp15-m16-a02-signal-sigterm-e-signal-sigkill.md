---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "O Ciclo de Vida de um Pod"
aula: 2
titulo: "Signal SIGTERM e Signal SIGKILL"
duracao: "01:38"
status: transcrita
conteudo_id: 124
video_id: "1cf7df5a-ff35-4227-aa75-bbbc1f40209e"
temas: []
---

# Signal SIGTERM e Signal SIGKILL

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [O Ciclo de Vida de um Pod](dp15-m16-o-ciclo-de-vida-de-um-pod.md)

← [Introdução](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a01-introducao.md) · [Post Start e Pré Stop](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a03-post-start-e-pre-stop.md) →

## Transcrição

**[00:00]** Sempre que um container é encerrado, e não importa a razão, pode ser porque executaram um kubectl delete, ou o liveness probe falhou, ou porque eu vou diminuir a quantidade de réplicas, sempre vai ser disparado para o container um signterm e em seguida um signkill. Signterm e signkill não são exclusivos do Kubernetes. O signterm também é disparado quando você executa um comando kill ou killAll no Linux. E o signKill quando você executa um kill-9. O signTerm é a forma mais delicada de encerrar um processo. É como se eu estivesse falando, olha, eu vou encerrar você, beleza? Vai se arrumando aí. Aí eu dou um tempo para o processo ir liberando os recursos e encerrar de forma adequada. O Sine Kill já chega chutando a porta e encerra da forma que tiver, não quer nem saber. O período de tempo entre o disparo do Sine Term e o Sine Kill, por padrão, é 30 segundos, mas isso pode ser alterado modificando o campo Termination Grace Period Seconds no pod.

**[01:07]** Então é muito importante saber o tempo que a sua aplicação leva para encerrar de forma tranquila para você configurar isso no pod. Praticamente todas as linguagens de programação e plataformas possuem eventos para tratar o Sign Term e o SciQ. Mas pode ser que por algum motivo não seja possível. E mais, pode ser que você precise de um evento para o start da sua aplicação. Pensando nisso, o Kubernetes possui o PostStart e o Prestop Hooks.

---

← [Introdução](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a01-introducao.md) · [Post Start e Pré Stop](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a03-post-start-e-pre-stop.md) →
