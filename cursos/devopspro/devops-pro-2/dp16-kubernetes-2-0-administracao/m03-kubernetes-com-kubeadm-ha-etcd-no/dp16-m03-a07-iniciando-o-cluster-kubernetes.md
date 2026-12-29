---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Kubernetes com Kubeadm - HA - ETCD no Control Plane"
aula: 7
titulo: "Iniciando o Cluster Kubernetes"
duracao: "08:50"
status: transcrita
conteudo_id: 1094
video_id: "3567e9a9-2b5e-492e-9bf1-1b258d8fc3a7"
temas: []
---

# Iniciando o Cluster Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Kubernetes com Kubeadm - HA - ETCD no Control Plane](dp16-m03-kubernetes-com-kubeadm-ha-etcd-no.md)

← [Instalação Kubectl, Kubeadm, Kubelet](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a06-instalacao-kubectl-kubeadm-kubelet.md) · [Configuração Final](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a08-configuracao-final.md) →

## Transcrição

**[00:00]** Show de bola, então agora que a gente tem tudo instalado, vamos inicializar o Cluster Kubernetes e configurar aqui os control planes. Então, para isso, eu vou fazer o seguinte, eu vou sair aqui do modo de múltiplas execuções, certo? Eu vou fechar aqui tudo, tá? E deixa eu pegar ele aqui, fechar tudinho. E aqui eu vou fazer o seguinte, eu vou começar a inicialização do Cluster Kubernetes E para inicializar Eu vou utilizar aqui Só um dos control planes Eu vou eleger aqui um dos control planes E vou executar a inicialização Depois eu vou juntar aqui os outros também Então eu vou pegar aqui O control plane 1 E eu vou executar aqui O mesmo comando Que eu utilizei Na outra forma de criar o Cluster Kubernetes, no modo simples.

**[00:51]** Eu vou utilizar aqui o kubemini. É claro que os parâmetros aqui vão ser diferentes, porque eu vou trabalhar aqui com o Cluster Kubernetes em alta disponibilidade. Então, os parâmetros que eu vou passar aqui, alguns eu tenho também no anterior, mas tem outros que são diferentes. O primeiro que eu vou colocar aqui, que você já conhece, é o pod network CIDR block, o CIDR, que vai ser o bloco de rede dos meus pods, certo? Então eu vou botar aqui 192.168.0.0 barra 16, ok?

**[01:37]** E agora eu vou adicionar aqui o parâmetro que vai ser o control plane control plane end point que que é esse cara aqui? end point esse comando aqui ou melhor esse parâmetro aqui ele vai definir qual é o ip do meu control plane no caso eu não tinha antes isso porque porque era simplesmente um único control plane e aí beleza o endereço ali do control plane que existia como agora eu tenho três eu preciso definir o endereço que vai ser utilizado para acessar os control planes no caso aqui vai ser o IP do load balance é importante aqui eu colocar o IP é privado do meu de balança inclusive deixa eu abrir aqui na digital osha para poder pegar esse IP Mas por que que eu vou utilizar o IP privado porque é o mesmo esquema que a gente fez no outro na outra instalação se eu colocar o IP privado ou melhor se eu colocar aqui o IP público aqui que que vai acontecer eu vou sempre sair da rede para poder acessar pela internet o meu cluster kubernetes e eu não quero isso vou fazer tudo internamente na minha rede então aqui eu vou pegar o IP privado do meu load balancer, que é aqui, ó, 10.0.0.5 e vou colocar esse carinha aqui.

**[03:14]** Certo? Pra gente poder criar aqui o endpoint do control plane. Beleza. Agora, eu vou passar aqui um outro parâmetro que é o upload set. O que esse cara vai fazer? Ele vai subir os certificados do control plane para eu poder criar o cluster Kubernetes e unir outros control planes. Se eu quiser fazer a junção de outros control planes eu preciso fazer isso. Beleza? Beleza. Coloquei aqui o upload set e agora eu vou utilizar aqui o API API server set extra sans, esse cara aqui você já sabe, ele adiciona aqui IPs ou domínios também para liberar o acesso ao control plane, para eu poder chamar aqui o control plane a partir de outros IPs ou outros domínios, no caso aqui o que eu vou fazer, eu vou botar o IP público do load balance, porque aí eu vou utilizar como endpoint principal o IP privado, o endereço do IP privado mas eu também posso acessar pelo IP público.

**[04:29]** Então, se eu quiser executar o kubectl para acessar ali de fora, eu vou conseguir fazer. Beleza? Coloquei aqui e aí só isso. Você vê que mudou pouca coisa em relação à inicialização anterior, no capítulo anterior. E aí todo o processo de pre-flight, configuração, criação dos certificados, ele vai fazer aqui também. Então vamos esperar ele terminar aqui e aí a gente volta. Show de bola que ele terminou de criar aqui o cluster kubernetes com todas as etapas aqui ó que a gente fez no processo de instalação do kubernetes simples é tem aqui o comando de configuração do clube ctr e aqui você vê que agora ele tem dois comandos ele tem o join pro control plane e tem o join aqui para os worker nodes então se eu vir aqui agora e executar aqui ó a configuração copiar aqui vou colar certo vou executar aqui e botar kubectl get nodes só tenho um nó aqui então agora eu posso executar aqui esse comando, o join dos control planes, nas outras máquinas que vão ser control planes.

**[05:52]** Então eu pego aqui, vou copiar, vou abrir aqui o CP2. Já vou colar aqui também, ó, beleza. E aí aqui eu vou pegar o três e também vou executar o mesmo comando. Vamos lá, beleza, ok, executo. Aqui o processo demora mais que o Worker Node, porque cria o control plane e. Beleza, mas ele já terminou. E aqui ele está fazendo. Se eu vir aqui agora e executar kubectl get nodes. Eu tenho agora aqui os três control planes.

**[06:40]** E ele está batendo lá no load balance. Eu estou me comunicando com o load balance e ele me batendo lá no ou de balança não tô me comunicando com o de balança e ele me dá aqui é a informação tô interagindo e ele faz o balanceamento de carga batendo lá no hprox então aqui né ele já terminou Beleza então consegui unir aqui os meus control planes e aí você pode estar pensando assim ah Fabrício, pô, mas eu terminei aqui, já fiz tudo e executei aqui o clear no terminal, o que eu faço? como é que eu faço para criar esse comando e fazer outros joins de control planes? tem aqui também um comando para isso que vai estar aí na documentação que você consegue executar lá e ele cria aqui de novo o join pra o control plane, certo?

**[07:29]** Então, beleza, a gente conseguiu aqui adicionar os control planes, inicializar o cluster kubernetes e adicionar o control plane, vamos agora juntar aqui também os worker nodes e pra isso, como eu limpei aqui o meu terminal eu vou executar aqui também os worker nodes. E para isso, como eu limpei aqui o meu terminal, eu vou executar aqui o comando para criar o join command para os worker nodes. Então, eu vou colar aqui. Beleza, lá, foi. E agora eu pego esse comando, certo? Vou copiar aqui e eu vou até fazer o seguinte, eu vou fechar aqui e vou abrir só Os worker nodes E aí eu executo Aqui o multisec Colo aqui Certo? E aí Ele vai fazer a criação Ou melhor, ele vai juntar O cluster kubernetes Os worker nodes no cluster kubernetes Beleza? você vê que é rapidinho. Vou vir aqui no CP01 e aí aqui agora eu venho aqui e coloco o kubectl getnodes. Beleza, ele agora criou aqui o meu cluster Kubernetes. Acabou? Não.

**[08:46]** Tem algumas outras configurações adicionais que a gente vai ver no próximo vídeo.

---

← [Instalação Kubectl, Kubeadm, Kubelet](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a06-instalacao-kubectl-kubeadm-kubelet.md) · [Configuração Final](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a08-configuracao-final.md) →
