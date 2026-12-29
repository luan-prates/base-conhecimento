---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Kubernetes com Kubeadm - Single Control Plane"
aula: 7
titulo: "Joins dos Worker Nodes"
duracao: "03:41"
status: transcrita
conteudo_id: 1086
video_id: "e1ea3a49-c20d-48a6-8680-2890c036d1ab"
temas: []
---

# Joins dos Worker Nodes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Kubernetes com Kubeadm - Single Control Plane](dp16-m02-kubernetes-com-kubeadm-single-control.md)

← [Iniciando o Cluster Kubernetes](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a06-iniciando-o-cluster-kubernetes.md) · [Rodando a aplicação](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a08-rodando-a-aplicacao.md) →

## Transcrição

**[00:00]** Vamos agora então adicionar aqui os nossos worker nodes. Eu já criei aqui o comando de novo, com o kubadm join. Então eu vou pegar aqui esse comando e eu vou fechar aqui por um tempinho o control plane. E vou deixar os dois worker nodes aqui abertos e vou executar aqui simultaneamente. Vou colar aqui o comando, beleza? Executo. E ele vai fazer aqui todo o processo. Você vê que é um processo bem mais rápido, porque eu não estou criando o Cluster Kubernetes de novo. Eu estou só me juntando a um Cluster Kubernetes já existente. Então, agora eu já posso sair aqui e vou vir aqui agora no meu control plane, certo?

**[00:50]** E ver aqui se funcionou. Se eu executar aqui agora o kubectl get nodes, eu já tenho aqui o meu cluster kubernetes com o control plane e também com os meus worker nodes. Mas tem um ponto muito importante. Se você reparar aqui o status do meu cluster Kubernetes, você vê que ele está aqui como not ready. Ou seja, ele não está pronto. Nenhum desses nós eles estão prontos. E isso acontece por quê? Porque eu não tenho o meu CNI aqui sendo executado, eu não tenho um container network interface, eu não tenho aqui um software que gerencia a parte de rede dos meus containers, dos meus pods, então eu preciso fazer aqui a instalação.

**[01:47]** No nosso caso aqui, eu vou utilizar o Calico, que é um dos mais utilizados hoje no mercado. Eu vou deixar aí embaixo também, no manual, os comandos para fazer a instalação. É importante você ter implementado também as regras de firewall do Calico, senão ele também não vai funcionar. Então, eu vou executar aqui. E aí, a gente vai ter aqui, depois ele funcionando. Eu estou utilizando aqui o 3.29.0, certo? Aí ele vai fazer aqui a instalação. No caso aqui, eu coloquei primeiro as extensões. E agora eu vou colocar aqui é os outros recursos que eu preciso beleza show de bola agora se eu executar aqui kubectl get nodes ele ainda tá aqui como not ready mas daqui a pouquinho ele vai funcionar pra gente verificar se tá instalado com sucesso, é só ver aqui com o kubectl get ns pra pegar os namespaces e aqui, ó, eu tenho o namespace calico system que é criado, então eu venho aqui kubectl get all menos n calico system e aí a gente Consegue ver, já está tudo aqui Sendo executado Beleza, então Daqui a pouquinho já deve estar Com tudo rodando, já está Com tudo ready Então eu já tenho aqui o meu cluster Kubernetes funcionando Já posso começar A utilizar, mas eu vou fazer o seguinte

**[03:28]** eu vou rodar aqui um teste no próximo vídeo mas eu vou mostrar para você também como pegar essa configuração do kubectl e rodar aqui na minha máquina local vamos ver isso no próximo vídeo

---

← [Iniciando o Cluster Kubernetes](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a06-iniciando-o-cluster-kubernetes.md) · [Rodando a aplicação](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a08-rodando-a-aplicacao.md) →
