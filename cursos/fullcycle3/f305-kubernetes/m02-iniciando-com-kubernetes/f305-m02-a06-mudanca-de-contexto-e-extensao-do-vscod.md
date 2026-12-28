---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Iniciando com Kubernetes"
aula: 6
titulo: "Mudança de contexto e extensão do VSCod"
duracao: "06:05"
status: transcrita
conteudo_id: 6846
video_id: "3e9e4283-9283-453b-a13d-ba221306c840"
temas: []
---

# Mudança de contexto e extensão do VSCod

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Iniciando com Kubernetes](f305-m02-iniciando-com-kubernetes.md)

← [Criando cluster multi node](../m02-iniciando-com-kubernetes/f305-m02-a05-criando-cluster-multi-node.md) · [Criando aplicação exemplo e imagem](../m03-primeiros-passos-na-pratica/f305-m03-a01-criando-aplicacao-exemplo-e-imagem.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior eu mostrei para você como que a gente criou aí, utilizando o KIND, um cluster com vários nodes, legal? E a gente também falou do contexto, né? Quando eu quero mudar de um cluster para o outro, eu passo o contexto e falo qual o nome do outro cluster que está configurado. Agora, o grande ponto é o seguinte, eventualmente você pode ter diversos clusters na sua máquina online e etc, e às vezes fica até um pouquinho chato você saber quais clusters eu tenho disponível e etc, qual é o contexto que eu vou utilizar. Lembrando que todas essas informações elas ficam no kube-config, que eu já falei disso pra você, legal?

**[00:47]** Então, para você não ter que ficar olhando isso, você tem algumas formas de você saber quais clusters que você tem disponível, que você pode mudar o contexto. Se você for aqui em kubectl e for aqui em, se você der um kubectl apenas, você vai ver que você vai ter uma opção aqui chamada de, cadê? Deixa eu achar, deixa eu colocar aqui que vai ficar melhor pra eu olhar. Aqui está o cluster config, port forward, gif, cadê o bendito aqui? Eu vou passar de vergonha, aqui, esse aqui, config, modify, kubernetes config files, tá?

**[01:36]** Se eu digitar aqui, kubectl, config, ele vai perceber aqui que eu posso passar um outro comando. Um outro comando que eu posso colocar aqui é o list, tá? Eu posso listar as opções de outros clusters que eu posso ter, legal? Como que eu faço isso? Eu vou dar kubectl get clusters, opa, kubectl config get clusters. E olha só o que eu recebi aqui. Eu tenho três clusters configurados no meu kube config agora aqui. Um cluster é o minikube, porque eu tenho o minikube instalado aqui na minha máquina. O outro é o kindfullcycle que a gente criou.

**[02:32]** E eu tenho um outro cluster que eu estou rodando aqui na Digital Ocean, legal? Então, olha só que interessante. Vamos imaginar que eu quero mudar pra esse cluster aqui. Então, o que eu posso fazer? Eu posso dar um kubectl config use context e eu posso passar o nome desse cara aqui. Prontinho, mudei o context pra esse cara. Se eu chegar agora aqui no kubectl get nodes, você vai ver agora aqui que eu vou estar pegando os nodes de uma máquina que está lá na Digital Ocean, por exemplo, legal? Se eu quiser voltar lá para o kindfullcycle, eu volto e assim vai.

**[03:20]** Então, eu consigo listar os meus clusters e, ao mesmo tempo, eu consigo também mudar de qual cluster que o meu kubectl vai trabalhar. Mas, às vezes, trabalhar dessa forma não é muito bacana. Por quê? Porque não é tão prático assim. E como normalmente nós desenvolvedores sempre estamos aí utilizando Visual Studio Code, eu vou passar uma dica aqui pra você. Se você for no seu Visual Studio Code, for na parte das extensões, você digita aqui, kubernetes, você vai baixar essa extensão aqui, kubernetes, da própria Microsoft, legal? O que essa extensão vai fazer?

**[04:06]** Ela vai te ajudar em algumas coisinhas. Primeira coisa que ela vai te ajudar é isso aqui. Eu tenho o meu kubernetes ativo aqui, essa extensão. Ela vai mostrar aqui pra mim quais são os clusters que eu tenho nesse momento. Deixa eu atualizar aqui. Então, perceba aqui que está vendo que ele está uma setinha nesse DO, NC, aqui, Code? Porque é o que eu tenho ativo nesse momento e o meu contexto está nesse cara. Agora, vamos imaginar agora que eu quero voltar para o meu Kind Full Cycle. Eu poderia chegar aqui, rodar Kind Full Cycle, ou eu posso chegar aqui com o mouse, clico com o botão direito e eu coloco aqui, set as current cluster. Quando eu fizer isso, ele está rodando automaticamente esse container, esse comando aqui pra mim.

**[05:04]** Então, se eu der aqui, por exemplo, eu dei CTRL-C, galera. Eu não rodei esse comando aqui. Eu não rodei esse comando, dei CTRL-C. Então, se eu der um kubectl agora, get nodes, você vai ver que eu estou no Full Cycle. Se eu clicar agora aqui em set current cluster nesse cara aqui, se eu der um kubectl get nodes, você vai ver que eu estou na digital hoje. Se eu clicar aqui, voltei para o Full Cycle. Então, uma forma muito prática de você conseguir trabalhar com o kubectl, com o Kubernetes, é você instalar essa extensão e aqui você tem os clusters que você tem disponível para você poder administrar, que é o que está baseado, no final das contas, no seu config file do Kubernetes.

**[05:50]** Maravilha? Então, essa era uma dica que eu queria passar aqui para você para facilitar um pouco a sua vida durante todo esse processo. Obrigado por assistir.

---

← [Criando cluster multi node](../m02-iniciando-com-kubernetes/f305-m02-a05-criando-cluster-multi-node.md) · [Criando aplicação exemplo e imagem](../m03-primeiros-passos-na-pratica/f305-m03-a01-criando-aplicacao-exemplo-e-imagem.md) →
