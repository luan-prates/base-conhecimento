---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 18
titulo: "Taint e Tolerations - Padrão do Kubernetes"
duracao: "05:13"
status: transcrita
conteudo_id: 839
video_id: "0310a977-8214-4c55-bb8e-a56b0843635e"
temas: []
---

# Taint e Tolerations - Padrão do Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Taint e Tolerations - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a17-taint-e-tolerations-pratica.md) · [Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a01-introducao.md) →

## Conteúdo

Documentação sobre Taint e Tolerations
 https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/#taint-based-evictions

## Transcrição

**[00:00]** Antes da gente encerrar, uma curiosidade bem legal aqui em relação ao Tent e ao Toleration. Eu tenho aqui, deixa eu abrir aqui o meu VS Code agora. Eu tenho aqui a nossa aplicação sem Toleration nenhum. E eu tenho aqui também um Kind Config, um arquivo de configuração para a gente criar um Cluster Kubernetes. Eu tive um Cluster no Kind. Você vai ver que, cara, só tem o Control Plane aqui. Eu não tenho nenhum worker node e aí você pode estar pensando, pô Fabrício, mas pera aí no cluster kubernetes, quando eu tenho o control plane o control plane não vai executar os meus pods porque o control plane orquestra o cluster kubernetes por padrão ele não vai fazer isso então vamos criar aqui e ver porque exatamente ele não faz aqui a execução dos meus containers com meu pod eu vou vir aqui vou executar o kind create cluster e vou passar aqui o config todos esses arquivos vão estar aí embaixo tá então vamos Então, vamos lá, Kint config, deixa ele executar aqui, ah, não tem aqui o doc sendo executado, deixa eu aqui o doc, deixa eu pegar ele aqui, cadê o doc, pá, beleza, já começou e agora eu vou executar aqui e vai criar aqui o meu ambiente, né? Deixa ele terminar aqui a criação, tá o Cluster Kubernetes, se eu executar aqui kubectl get nodes ele tá aqui com os três control planes se eu executar aqui o kubectl apply-f deployment ele vai criar aqui o meu deployment

**[01:41]** mas se eu vir aqui kubectl get pods, ele vai ficar com todos eles pendentes, por quê? Porque eu não tenho aqui nenhum worker node, mas vamos dar uma olhada aqui em um detalhe bem interessante, se eu executar aqui kubectl describe nodes, eu vou ver aqui que na verdade o meu control plane os meus control planes eles tem aqui olha ele tem aqui um entente olha só que interessante eu tenho aqui um entente para que para ele não executar aqui na nenhum pode e aí dessa forma ele não vai executar aqui nenhum pod no meu cluster Kubernetes aqui.

**[02:27]** Porque eu só tenho o control plane. Agora, se eu vir aqui e adicionar. Se eu botar aqui no meu container uma toleration. Falando aqui, a chave vai ser na aqui o control plane o operador na vou botar aqui o operador operator exist aqui ó existe certo dessa forma aqui e eu colocar aqui o effect como no schedule aqui já até me mostra aqui ó no schedule e aplicar esse cara aí a coisa muda só aplicar aqui de novo a beleza se eu der aqui um get podes olha lá já mudou aqui o comportamento ele começa a criar aqui por quê Porque eu adicionei a toleration em relação ao tente que tem nos meus control planes aqui no caso ele ficou impede por falta de recurso aqui tem 16 na colocar aqui quatro vai e aí tá de boa colocar aqui beleza a jack pode vai estar aqui Rodando normalmente Ou eu posso fazer o seguinte Eu posso tirar aqui O Toleration Executar, vou dar aqui o Apply Se eu botar aqui o GetPods Ele vai ficar aqui Pendente de execução Certo? E eu vou fazer o seguinte Eu vou pegar aqui Um dos nós, Kubectl GetNodes Peg pegar aqui o control plane

**[04:07]** e executar aqui kubectl, tent node, colocar aqui o meu node e eu vou tirar lá o meu tent desse control plane, deixa eu pegar ele aqui, no caso é esse carinha aqui, control plane, deixa eu pegar ele aqui, no caso é esse carinha aqui, control plane, dessa forma, aqui ó, eu vou tirar o tente, e aí ele vai ser executado, ó, ele vai começar a executar, se eu vir aqui, cubctl get pod, menos o wide, certo? Aí ele vai executar aqui todos lá no control brain que eu tirei ali o tente uma curiosidade legal para você entender ainda melhor como funciona o tente novamente, eu vou deixar a documentação aí e teste, reteste para você entender bem o funcionamento desse cara porque quando a gente fala em distribuição de pods dentro do nosso cluster kubernetes node selector, node affinitylector, Node Affinity, Pod Affinity, Pod Anti-Affinity, Utility Toleration, são extremamente importantes.

---

← [Taint e Tolerations - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a17-taint-e-tolerations-pratica.md) · [Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a01-introducao.md) →
