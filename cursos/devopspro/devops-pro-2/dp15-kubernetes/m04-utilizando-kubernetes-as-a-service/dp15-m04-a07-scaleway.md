---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Utilizando Kubernetes as a Service"
aula: 7
titulo: "Scaleway"
duracao: "04:05"
status: transcrita
conteudo_id: 95
video_id: "3a06d2cc-6556-460a-9080-db0d8ca79b96"
temas: []
---

# Scaleway

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Utilizando Kubernetes as a Service](dp15-m04-utilizando-kubernetes-as-a-service.md)

← [Scaleway](../m04-utilizando-kubernetes-as-a-service/dp15-m04-a06-scaleway.md) · [Instalação com Kubeadm](../m05-cluster-kubernetes-com-kubeadm/dp15-m05-a01-instalacao-com-kubeadm.md) →

## Transcrição

**[00:00]** A fazer a criação do nosso Kubernetes as ações no Scaleway, a gente entra aqui no Scaleway Loga, você tem que ter um cadastro, claro. O meu aqui eu já coloquei a senha e já vai logar direto. E aqui é o dashboard do Scaleway, mostra aqui quanto você tá consumindo, quantas instâncias você tem, mas o serviço que a gente vai utilizar é esse aqui, o Capture. Eu vou criar um cluster. Aí aqui eu posso nomear, botar aqui, qual é o 8s video aula, a região é sim Paris, eu posso utilizar aqui a versão do kubernetes ele tem aqui as versões mais recentes para utilizar aqui eu escolho qual os novos quantos nós eu vou ter no meu pool de de nós eu coloco aqui a máquina e vai mostrar que o preço mudar aqui ele vai mostrando quanto eu vou ganhar quando eu vou gastar na verdade eu vou colocar aqui essa máquina que de neve menorzinho que já me atende aqui para estudar você vê que custa aqui ó 16 16 euros por mês é um valor razoável, vem aqui, confere, beleza, deixa de desmarcar esse auto scale aqui, não quero auto scale, e cria o cluster, passa pela criação aqui do cluster, e vai criar aqui o control plane, o vou vir aqui embaixo e pego aqui o meu config. aí beleza, vem aqui e pega esse cara vou renomear ele aqui pra config

**[02:28]** pera, beleza, corto ele daqui vou lá na minha pasta de usuário aqui, .cube e troco aqui o config para esse atual vou abrir aqui o cursor, kubectl, get, nodes ele ainda pode estar subindo os nós ainda está subindo, vamos dar mais um tempinho. Esse segundo está demorando bastante na verdade. Ah, já foi foi então vamos fazer um teste aqui o ctr igual a index tá lá, com ctrl get pods tá lá, funcionando fazendo o meu deploy aí agora é só utilizar o cluster

---

← [Scaleway](../m04-utilizando-kubernetes-as-a-service/dp15-m04-a06-scaleway.md) · [Instalação com Kubeadm](../m05-cluster-kubernetes-com-kubeadm/dp15-m05-a01-instalacao-com-kubeadm.md) →
