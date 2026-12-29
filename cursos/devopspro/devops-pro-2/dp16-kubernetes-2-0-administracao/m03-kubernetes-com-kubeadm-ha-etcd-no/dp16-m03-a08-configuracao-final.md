---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Kubernetes com Kubeadm - HA - ETCD no Control Plane"
aula: 8
titulo: "Configuração Final"
duracao: "09:07"
status: transcrita
conteudo_id: 1095
video_id: "7dbeeba2-24d0-433e-b405-3bff485f6725"
temas: []
---

# Configuração Final

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Kubernetes com Kubeadm - HA - ETCD no Control Plane](dp16-m03-kubernetes-com-kubeadm-ha-etcd-no.md)

← [Iniciando o Cluster Kubernetes](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a07-iniciando-o-cluster-kubernetes.md)

## Transcrição

**[00:00]** Agora que a gente tem aqui o Cluster Kubernetes criado, eu preciso fazer algumas configurações extras no Cluster. Eu preciso terminar aqui para que ele seja utilizado. Então, primeiro, eu preciso fazer aqui, se eu executar aqui o kubectl get nodes, eles estão aqui, os meus nós, o control plane e os worker nodes, eles ainda estão como not ready por que? porque eu ainda não instalei o software que vai gerenciar a rede dos meus containers que implementa o CNI o container network interface e aí para isso eu vou fazer aqui a instalação do calico, mas eu não vou fazer aqui direto no terminal aqui do Control Plane.

**[00:49]** Eu vou fazer o seguinte, eu vou fazer direto da minha máquina para você ver também como configurar aqui a minha máquina para acessar o cluster Kubernetes. E da mesma forma que a instalação que eu fiz no capítulo anterior, que a instalação que eu fiz no capítulo anterior, eu tenho aqui o diretório barra etc barra kubernetes, certo? E aí dentro dele eu tenho aqui o admin.conf, que é o arquivo com as credenciais de acesso do cluster kubernetes. Então se eu pegar aqui cat admin.conf, eu tenho aqui o arquivo de configuração. Então eu vou pegar esse conteúdo aqui, API version, até o API version, e vou colocar aqui no meu cluster, ou melhor, no meu kubectl.

**[01:38]** Então eu vou vir aqui, barra, kub, config config na minha máquina. E aí, vamos lá, abriu aqui o VS Code na minha outra janela. Eu vou pegar aqui e vou colar. Só que aqui ele coloca o IP privado do meu load balancer. Eu vou vir aqui, vou pegar o IP público e vou trocar esse cara para eu poder acessar externamente, então agora se eu vir aqui na kubectl get nodes está lá, consigo acessar o meu cluster kubernetes, então agora eu vou pegar aqui os comandos de instalação do calico os aqui os comandos de instalação do Calico, os mesmos comandos que eu utilizei no capítulo anterior, deixa ele terminar aqui, beleza, aqui também, e aí deixa ele terminar e a gente vai ver aqui, kubectl, limpar aqui, get nodes, vamos ver aqui, ainda tá como not ready, beleza, não tem problema, tá legal, daqui a pouquinho ele muda, mas enquanto, ah, aqui já tá como ready, daqui a pouco vão todos os outros ficar como ready também, cadê ela, já tá ficando, olha lá, só tem mais dois, daqui a pouco, tá lá, beleza, está ficando. Só tem mais dois. Daqui a pouco está lá.

**[03:05]** Beleza, tudo funcionando. Agora que eu tenho aqui o meu nó configurado, o meu Cluster Kubernetes configurado, eu posso começar a usar daqui? Posso, sem problema nenhum. Mas se você olhar aqui, os meus nós aqui do Cluster Kubernetes, ele tem aqui as roles, quais são os papéis que cada máquina, cada nó aqui, exerce no meu Cluster Kubernetes. Eu tenho aqui os control planes como control plane e eu tenho aqui os worker nodes com nada, com none. Vamos alterar isso para ficar organizadinho Mostrar o que tem ali em cada máquina Quais são as roles que eles estão exercendo Para fazer aqui essa alteração Eu preciso adicionar aqui Labels nos meus worker nodes Se eu vir aqui, Kubectl Describe Describe node aqui ó, kubectl describe node e botar aqui ó, cp-1, eu vou ver aqui ó, as informações desse nó e se eu for aqui em cima, eu vejo que tem aqui ó, as labels desse nó, certo? Mostrando aqui a arquitetura, o sistema operacional, e eu tenho aqui esse control plane.

**[04:29]** Esse control plane diz, olha, essa máquina tem um papel de control plane. Então, é só adicionar essas labels aqui que ele vai identificar a role e fica mais organizado. Isso não afeta na hora de você executar os seus containers dentro do Kubernetes, mas é essencial para a organização e governança do seu ambiente. Aqui, no caso, como já tem control plane, beleza. Mas além de ser control plane, essas máquinas que são control planes, elas também têm aqui o etcd na eu tenho também aqui o o etcd rodando em cada uma dessas máquinas então vou adicionar a label aqui certo então para isso eu venho aqui e coloca o cubectl label Node aí no caso aqui cp1, node-hole kubernetes.io etcd igual a etcd.

**[05:28]** De novo, não precisa se preocupar com isso aqui, de copiar o comando. Vai estar aí no documento que vai estar aí embaixo, beleza? Então, botei aqui, label it, vou botar aqui o 2, beleza? E aqui o 3, certo? Executo, beleza? E aí agora se eu executar aqui o get nodes, está lá, o control plane e etcd também. E agora nos worker nodes eu vou fazer a mesma coisa. Eu vou pegar aqui o comando e vou executar aqui. Só que, no caso, vai ser o worker. Coloco aqui. Beleza. Aqui, no caso, agora eu vou botar o 2.

**[06:17]** Depois eu vou botar aqui o 3. E por aí vai. Ok. Olha lá. Ok. Ah lá. Ok lá. Ctrl Plane, ETCD e o worker. Então agora eu tenho o meu ambiente Kubernetes organizadinho. Vamos testar esse cara agora? Deixa eu pegar ele aqui. Vou copiar o manifesto que eu utilizei também na outra aula. Vou abrir aqui o meu VS Code. opa, faz certo, dá certo, beleza, pegar aqui o vídeo, aqui eu já tenho o deployment do meu Nginx, no caso aqui já tá com o NodePort E aí eu vou fazer o seguinte. Eu vou vir aqui.

**[07:07]** E vou executar o apply. Cube CTR. Apply. Menos F. Deployment. E aí, beleza. Vamos ver aqui como é que ficou. Cube CTR. Get all. Pegou aqui. Está rodando beleza e eu vou pegar aqui a porta no caso que ele gerou, que está utilizando o NodePort é 32539 e vou pegar aqui o ip de um worker node Deixa eu pegar aqui o worker node pegar esse carinha aqui vamos adicionar aqui, pegar aqui a porta, vamos lá, beleza, funcionou, ok?

**[07:55]** Então agora conseguimos criar aqui o nosso cluster Kubernetes com alta disponibilidade. Um ponto aqui muito importante, como a gente está trabalhando com um ambiente on-premise, eu teria que ter também aqui um segundo load balancer, certo? Para servir de balanceador de carga com os worker nodes aqui para poder acessar os meus serviços que estão no NodePort. Não utilizaria aqui o mesmo load balancer com o HProxy. E um outro ponto também aqui é que, como eu só tenho aqui um HProxy rodando, eu tenho um ponto de falha que vai ser o meu próprio load balancer. Mas você pode utilizar aqui o HProxy com o KeepAlived, onde você consegue criar outras réplicas e ter o compartilhamento de IP. Eu não vou abordar isso aqui porque não faz parte do escopo de criação do cluster Kubernetes em si, mas você pode fazer isso sem problema nenhum.

**[08:58]** Então é assim que a gente faz a criação de um cluster Kubernetes com alta disponibilidade. Então agora vamos para o próximo capítulo.

---

← [Iniciando o Cluster Kubernetes](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a07-iniciando-o-cluster-kubernetes.md)
