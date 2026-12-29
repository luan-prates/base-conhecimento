---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Azure Kubernetes Service"
aula: 2
titulo: "Introdução ao Azure Kubernetes Service"
duracao: "08:25"
status: transcrita
conteudo_id: 1178
video_id: "72c80771-e972-47be-ad83-f5d7ebb6feb1"
temas: []
---

# Introdução ao Azure Kubernetes Service

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Azure Kubernetes Service](dp17-m06-azure-kubernetes-service.md)

← [Introdução](../m06-azure-kubernetes-service/dp17-m06-a01-introducao.md) · [Criação do Azure Kubernetes Service](../m06-azure-kubernetes-service/dp17-m06-a03-criacao-do-azure-kubernetes-service.md) →

## Conteúdo

##### Azure Kubernetes Service

[https://azure.microsoft.com/en-us/products/kubernetes-service](https://azure.microsoft.com/en-us/products/kubernetes-service)

##### 

##### Valores

[https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/](https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/)

[https://azure.microsoft.com/en-us/pricing/calculator/?service=kubernetes-service](https://azure.microsoft.com/en-us/pricing/calculator/?service=kubernetes-service)

## Transcrição

**[00:00]** Bom, afinal de contas, o que é o Azure Kubernetes Service, o AKS? Ele é o serviço de Kubernetes gerenciado, ele é a plataforma de Kubernetes como um serviço no Azure. Se você lembrar, ou se você olhar lá no curso de Kubernetes, eu tenho três formas básicas de criar um cluster Kubernetes. Eu posso criar local, utilizando K3S ou Kind eu posso criar utilizando ambiente on-premise criando minhas máquinas virtuais instalando Linux e fazendo todo o setup do Kubernetes ou utilizar ele como um serviço utilizar ele como uma plataforma e é a forma em que eu sempre recomendo que você utilize, principalmente no ambiente de produção, porque quem vai cuidar do Kubernetes é o Cloud Provider.

**[00:53]** Então, você não vai ter que se preocupar com o control plane, fazer todo o processo de atualização e tudo mais do Kubernetes, que você já deve saber que é complexo. E o AKS é esse serviço dentro do Azure e concorre com o EKS da AWS com o GKE do Google, o OKE do Oracle e por aí vai. E qual é a vantagem de você utilizar o AKS? Bom, principalmente se você utiliza ambiente Azure, cara, a vantagem é que você vai estar utilizando todo o ecossistema do Azure. Se você quiser trabalhar integrado com Azure DevOps, você vai utilizar com muito mais facilidade. Se você estiver utilizando os serviços do Azure, cara, a integração é muito simples, é muito rápida e você vai ter todo o benefício do ambiente Azure.

**[01:41]** Aqui é a página do AKS, do Azure Kubernetes Service, e aqui tem grande parte das informações do serviço. Como eu disse, ele é o ambiente gerenciado de Kubernetes, onde você tem integração total com o Azure, e cara, é um Kubernetes. Você vai utilizar ele para aplicações web, você vai utilizar para aplicações que vão executar os seus workers, vão estar consumindo ali numa mensageria, inclusive. Você pode utilizar o serviço de mensageria do Azure aqui integrado. Você consegue rodar também arquiteturas baseadas em microserviços. Enfim, é um cluster Kubernetes. Você pode ter todo o seu ambiente cloud native rodando aqui no AKS.

**[02:28]** E aqui tem algumas informações, ele fala que é um Kubernetes simplificado, que ele é feito para ter toda a experiência de código para cloud, ele é integrado com sistemas de monitoramento e log do próprio Azure, mas nada impede que você coloque lá o seu Prometheus, o seu Grafana dentro do Kubernetes, como você pode fazer aqui no DevOps Pro, você vai poder fazer aqui também no AKS, nada impede isso, mas é claro que trabalhar integrado com os serviços do Azure vai te dar uma série de vantagens. Ele tem recursos aqui de Cloud to Edge, para você trabalhar com IoT. Tem aqui a parte de Network do Azure.

**[03:17]** Você consegue criar redes complexas aqui, integrado com o AKS, no seu ambiente Azure. Enfim, é um serviço de Kubernetes. Quando a gente fala em precificação, é importante você entender que o AKS tem vários tipos de precificação, tem algumas camadas de serviço. Primeiro ponto que é importante você saber é que você vai pagar pelo recurso computacional que você vai colocar lá. Os seus nós, as máquinas que vão servir de worker nodes, você vai pagar por isso. E aí você tem as opções de precificação, o modelo de cobrança do Edge, onde você vai escolher entre o Pass as you go, ou seja, é o on demand, que você vai pagar conforme você vai utilizar, sem contrato de fidelização e nada disso. Você tem aqui o saving plans, onde você tem um contrato de um ou três anos.

**[04:15]** Tem aqui o spot e o reservation. Então, se você quiser, por exemplo, rodar o worker nodes para executar os seus serviços de mensageria, onde você está processando ali de forma assíncrona, você pode utilizar, por exemplo, aqui instâncias spot, sem problema nenhum, e aí você vai diminuindo a cobrança em relação a ele. E é importante também você saber que você tem aqui as camadas de serviço onde você vai ter aqui o automático que ainda tá em preview e o estandarte e além disso você tem aqui ó o contrato de SLA nas formas de SLA onde você não tendo SLA você vai utilizar aqui um free tier você não vai pagar pelo gerenciamento. Aí, se você quiser um standard, você vai pagar aqui, ó, 0,579 centavos por cluster por hora, aí você tem que fazer esse cálculo por mês.

**[05:14]** E se você quiser o SRA e o LTS, você vai pagar aqui, ó, 3,469 por hora no cluster, certo? Isso é o gerenciamento. E além disso, você tem aqui mais informações sobre a precificação, dá para você colocar aqui o cálculo das suas instâncias, utilizar a calculadora aqui para você colocar aqui uma simulação do seu ambiente é uma boa prática como eu já mostrei aqui algumas outras vezes tem que entrar aqui ó tem o kubernetes service calculator e aí eu consigo vir aqui botar o kubernetes e fazer toda a base de cálculo vamos ver aqui por exemplo quanto vai custar esse ambiente que nós vamos rodar nesse momento?

**[06:05]** Eu vou botar aqui o Ist, o S2, certo? E aí eu vou colocar a camada para Free, não produção. Vou botar aqui o meu ambiente de teste. Inicialmente ele vai me botar aqui, 70 dólares e 8 cents. Mas eu vou definir aqui qual o perfil de máquina que eu vou utilizar. Vou botar aqui uma máquina Linux. Vou botar aqui a minha instância. Qual vai ser a minha instância? Vai ser o standard V2. Deixa eu botar aqui. Vai ser o V2. Vai ser o D2. Deixa eu ver aqui. É D2, V2. Deixa eu ver se eu acho aqui, D2V2. Vamos ver se eu acho aqui. D2V2.

**[06:51]** Vou botar aqui o V3. Opa, cadê? Ah, está aqui, o V3. E aí ele já mostra aqui para mim o custo. Vai ser 70.08. Então aí eu consigo ter aqui, se eu quiser botar aqui ó por exemplo mais duas máquinas ele vai ó para 140 dólares por mês e aí você pode estar pensando por favor mas é muito caro e tal pensa que esse valor é por mês a gente não vai trabalhar com o mês inteiro eu vou trabalhar aqui com algumas horas então você pode fazer esse custo por hora tá você pode fazer aqui essa sua estimativa enfim eu vou colocar aí aqui também outro ponto você pode botar é o save in plans botando aqui ó por três anos e aí ó você vê que cara o custo já cai bastante eu colocar aqui é um ano e já cai aqui também consideravelmente enfim você consegue colocar aqui as suas estratégias de precificação não consegue colocar aqui tudo que você precisa e você vai ter uma precificação estimada ok então eu vou deixar aqui o link aí embaixo do acaece também dessa calculadora para você ter uma ideia porque vai variar dependendo ali do momento que você tá assistindo para você ter uma ideia aí de valores então agora que você sabe não que que é o AKS as principais características e aqui a forma de precificação vamos implementar ele aqui na prática utilizando o terraform

---

← [Introdução](../m06-azure-kubernetes-service/dp17-m06-a01-introducao.md) · [Criação do Azure Kubernetes Service](../m06-azure-kubernetes-service/dp17-m06-a03-criacao-do-azure-kubernetes-service.md) →
