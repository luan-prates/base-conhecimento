---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciando a distribuição dos Pods"
aula: 6
titulo: "Node Affinity Aplicação"
duracao: "02:29"
status: transcrita
conteudo_id: 146
video_id: "15743355-3a9d-4a04-a91e-5cba835f0afd"
temas: []
---

# Node Affinity Aplicação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciando a distribuição dos Pods](dp15-m19-gerenciando-a-distribuicao-dos-pods.md)

← [Pod Affinity AntiAffinity Exemplo](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a05-pod-affinity-antiaffinity-exemplo.md) · [Taint e Tolerations](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a07-taint-e-tolerations.md) →

## Transcrição

**[00:00]** Todas essas regras que eu falei antes são baseadas em configurações do pod, mas eu tenho também o Tent. O Tent, ele cria uma anti-afinidade baseada no nó. Com isso, o nó é que define qual o pod que vai ser executado ali. Ele dá uma marcada no nó, ele coloca uma chave, um valor e um efeito. Eu posso utilizar três tipos de efeito diferentes. Eu posso utilizar o Preferred No Scheduler, para que o pod preferencialmente não seja agendado dentro daquele nó. Eu tenho o No Scheduler, para que não seja agendado naquele nó de forma nenhuma. E eu tenho o No Execute. Esse cara não pode ser executado nesse nó por que que eu coloco no execut porque pode acontecer de eu colocar o tente depois que o pode foi agendado para aquele nó aí com isso ele acaba ficando lá e eu posso querer que ele não seja executado não quero executar esse pod de forma nenhuma.

**[01:06]** Aí para me auxiliar com o Tent, eu tenho o Toleration. Onde eu coloco no pod que o pod tem tolerância àquele Tent. Ou seja, ele quebra a regra daquele Tent. Então eu coloco chave, valor e efeito da mesma forma que eu coloco no Tent. Aí ele vai gerar uma tolerância e aquilo passa a não valer para aquele pod. Eu posso utilizar o Tent e o Toleration em diversos cenários, eu posso utilizar em cenário em que eu quero alguns nós com hardware especial para executar por exemplo, pods que trabalham com machine learning, posso trabalhar com um cenário de manutenção que eu vou lá e coloco olha eu não quero que nenhum pode ser executado aqui porque eu tô fazendo manutenção ali no meu nó então cara o tente e o toleration a mão na roda inclusive o node controller ele tem alguns recursos que utiliza o tente para definir que os pods não serão executados naquele nó. Por exemplo, estou com um problema de disco, problema de memória, ele define isso dentro do nó que está com esse problema e garante que nenhum pod vai ser executado naquele nó por esse tempo que o nó está com algum problema de pressão de disco, pressão de rede, algum problema relacionado a hardware.

**[02:26]** Bora dar uma olhada em como esse cara

---

← [Pod Affinity AntiAffinity Exemplo](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a05-pod-affinity-antiaffinity-exemplo.md) · [Taint e Tolerations](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a07-taint-e-tolerations.md) →
