---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 14
titulo: "Startup Probes - Introdução"
duracao: "01:57"
status: transcrita
conteudo_id: 717
video_id: "e5cd32ff-e276-495e-9599-a13a3f8dc55f"
temas: []
---

# Startup Probes - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Readiness Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a13-readiness-probes-tcp.md) · [Startup Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a15-startup-probes-http.md) →

## Transcrição

**[00:00]** Bom, agora eu quero falar com você sobre o nosso último probe, que é o Startup Probe. O Startup Probe, ele serve para você verificar ali se a sua aplicação, ela já foi inicializada. Pô, Fabrício, mas não é a mesma coisa que o Ready? Não, o Startup, ele funciona na inicialização, no start da sua aplicação. Ele garante que já tá tudo funcionando porque existem casos que a sua aplicação ela vai demorar ali um tempo maior na para conseguir ser inicializado e o startup ele protege a sua aplicação para que o liveness ou até o próprio redness ele não seja inicializada e não comece a fazer a verificação de saúde ou se a aplicação está pronta antes da hora que deve ser então configurar o startup vai garantir uma inicialização segura da sua aplicação então se a sua aplicação ela leva um pouco mais de tempo para inicializar cara utilizar o startup vai te ajudar muito porque o liveness e red Readness só vão começar a serem utilizados, a serem disparados, depois que o Startup dá positivo.

**[01:13]** Você pode colocar ali no Startup o tempo que você achar melhor. Você pode colocar 30 segundos, 1 minuto, 2, 5, 10, não importa. Mas a partir do momento em que o startup retorna um positivo, ou seja, que a aplicação foi startada, e aí começa o liveness e o redness, mesmo que tenha levado menos tempo do que você colocou. Então, cara, acerta direitinho o startup, que isso vai ajudar e proteger a sua aplicação. A gente vai fazer aqui a implementação tanto no HTTP GET, quanto no ESEC, quanto no TCP e aí você vai ver isso com muito mais clareza.

---

← [Readiness Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a13-readiness-probes-tcp.md) · [Startup Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a15-startup-probes-http.md) →
