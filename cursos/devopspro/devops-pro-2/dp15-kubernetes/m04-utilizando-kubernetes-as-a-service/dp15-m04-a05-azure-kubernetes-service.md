---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Utilizando Kubernetes as a Service"
aula: 5
titulo: "Azure Kubernetes Service"
duracao: "04:49"
status: transcrita
conteudo_id: 93
video_id: "1af0d02d-fec3-43ab-9dff-54851d39dfc0"
temas: []
---

# Azure Kubernetes Service

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Utilizando Kubernetes as a Service](dp15-m04-utilizando-kubernetes-as-a-service.md)

← [Azure CLI Linux](../m04-utilizando-kubernetes-as-a-service/dp15-m04-a04-azure-cli-linux.md) · [Scaleway](../m04-utilizando-kubernetes-as-a-service/dp15-m04-a06-scaleway.md) →

## Transcrição

**[00:00]** Agora que você tem instalado o Azure CLI na sua máquina ou Azure CLI, vamos entrar no portal do Azure e criar o nosso cluster Kubernetes. Eu vou entrar aqui no meu portal do Azure, portal Azure, entrar aqui com o meu usuário. Ok, já estou aqui autenticado. Ok, já estou aqui autenticado e vou entrar aqui no menu All Services, Containers, Kubernetes Services e vai abrir aqui o dashboard com todos os meus serviços Kubernetes, no caso aqui eu não tenho nenhum. Vou adicionar no caso eu também não tenho um resource, eu vou criar um novo, vou colocar aqui o kubedev, ok, vou criar aqui o nome do cursor, também vou colocar kubedev e aqui eu escolho a região, se você for utilizar em produção e tiver alguma restrição você pode escolher aqui ó brasil só que no caso no brasil ele é um pouco mais caro então quando eu vou estudar ou não tem restrição de região para fazer o uso do meu cluster eu coloco aqui estados unidos que costuma ser mais barato aqui eu escolho a versão você vê que a versão as versões mais recentes estão em preview vou utilizar aqui a default no caso vou botar aqui 1.17.9 aqui no caso eu escolho qual vai ser o tamanho das minhas VMs

**[01:43]** aqui eu vejo também o preço de cada uma delas, consigo ordenar por custo e tal, eu vou escolher aqui a B2MS, selecionei, aqui eu escolho quantos nós eu quero começar o meu cluster, caso aqui eu vou colocar dois e vou colocar aqui pra fazer o review e a criação do meu cluster ele vai ver se está tudo certo, se as configurações estão corretas já posso criar o meu cluster eu vim aqui e criar esse processo demora um pouquinho uns 10 15 minutos E aí Agora a criação do meu curso Kubernetes está completa. Para fazer o acesso utilizando o kubectl na minha máquina, eu preciso agora baixar as credenciais da minha máquina.

**[03:19]** Eu vou abrir aqui um PowerShell. Certo? E vou executar aqui um comando usando o Azure menos menos resource group kubedev menos name kubedev no caso aqui eu to colocando meu resource group e o nome do cluster que eu coloquei aqui. Você vai colocar o que você colocou aí no seu exemplo. E é muito importante colocar essa flag aqui também ó, overwrite existing.

**[04:16]** Essa flag aqui ela vai reescrever caso já exista algum cluster com esses dados aqui. É muito comum acontecer isso quando você está subindo e descendo o cluster conforme você está estudando. Fica ali as vezes as credenciais antigas, então eu sempre coloco o PIS sobre o escrever. E está aqui ó, já me regiou no config do meu kubectl, e aqui kubectl

---

← [Azure CLI Linux](../m04-utilizando-kubernetes-as-a-service/dp15-m04-a04-azure-cli-linux.md) · [Scaleway](../m04-utilizando-kubernetes-as-a-service/dp15-m04-a06-scaleway.md) →
