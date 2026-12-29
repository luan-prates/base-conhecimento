---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciando a distribuição dos Pods"
aula: 9
titulo: "Node MasterTaint"
duracao: "04:12"
status: transcrita
conteudo_id: 149
video_id: "4d877d55-cc05-442b-9c58-3fcd1c4dc2b4"
temas: []
---

# Node MasterTaint

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciando a distribuição dos Pods](dp15-m19-gerenciando-a-distribuicao-dos-pods.md)

← [Taint Exemplo](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a08-taint-exemplo.md) · [Introdução](../m20-falando-sobre-seguranca/dp15-m20-a01-introducao.md) →

## Transcrição

**[00:00]** Um ponto bem bacana em relação ao Cluster Kubernetes é que eu falei lá atrás que o Kubernetes Control Plane é o que orquestra o Cluster Kubernetes e que os nodes são os que realmente executam os pods que eu crio, os containers, e cria toda essa execução. sabe o que faz o Master ou o control plane não executar pods de workload, pods que eu tô criando para executar alguma aplicação? Eu tenho aqui um cluster kubernetes com um master, aqui eu tô utilizando o kind, mas isso também funciona em qualquer outro tipo de cluster kubernetes e eu tenho aqui um control plane ou master e três workers.

**[00:49]** Vou dar uma olhada aqui no master ou no control plane, eu coloco aqui, kubectl describe node, colocar aqui, dá uma olhada, olha que interessante, isso aqui garante que eu não execute pods no meu master ou no meu control plane, aqui ó, eu tenho aqui node-rogue rol e kubernetes.io barra master então isso garante que eu não execute então deixa eu subir aqui o mesmo depois do endnet a pai f engine vou pegar aqui e colocar uma quantidade maior de réplicas vou pegar aqui réplicas e vamos colocar aqui 10 Ctl get pods o wide o meu control plane não tem nada porque já é esperado control plane não executa esses pods de workload mas se eu remover aquele tent ele vai receber ctl tent node que ele tente ele vai receber o clube ctr tente no dia o pa

**[02:32]** vou pegar aqui o nome dele é daqui em cima aqui beleza e agora eu vou remover esse cara vou escalar ele agora para 20 é mais fácil para distribuir aqui aplico aumentar e tirar essa aba. E aí, aplicou. Não salvei.

**[03:24]** Cadê as 20 réplicas? Ah, agora foi. cadê a gente? cadê a gente? ah, agora foi ah lá, eu começo a ter agendamento e execução no meu control plane no meu master galera, isso aqui é mais pra uma curiosidade pra você ali, caso você esteja no ambiente ali de teste de desenvolvimento quiser colocar menos nós para poder executar você consegue fazer essa brincadeira aqui mas é algo que eu não recomendo tá evitem isso na verdade não façam, eu coloquei isso mais a nível de curiosidade para vocês entenderem como é que o Kubernetes gerencia essa não execução no control plane.

---

← [Taint Exemplo](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a08-taint-exemplo.md) · [Introdução](../m20-falando-sobre-seguranca/dp15-m20-a01-introducao.md) →
