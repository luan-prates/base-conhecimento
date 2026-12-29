---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Outros modos de deploy"
aula: 2
titulo: "StatefulSet"
duracao: "20:37"
status: transcrita
conteudo_id: 133
video_id: "94e93d08-7b6e-4da8-a6c5-6023d4543ab5"
temas: []
---

# StatefulSet

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Outros modos de deploy](dp15-m18-outros-modos-de-deploy.md)

← [StatefulSet](../m18-outros-modos-de-deploy/dp15-m18-a01-statefulset.md) · [DaemonSet](../m18-outros-modos-de-deploy/dp15-m18-a03-daemonset.md) →

## Transcrição

**[00:00]** Bom, vamos lá. Eu vou criar aqui um stateful set também de um nginx, só que nós vamos fazer uma brincadeira aqui do nginx com init container. O init container, ele vai criar uma página com o nome da máquina. Eu vou pegar o nome do pod que está criando aquele processo e vou atachar no index.html. Vamos lá. E vou criar aqui o meu Stateful set. E vamos ver também toda o todo o processo de criação dos volumes. Eu vou entrar ali no e vocês vão ver todo o processo de criação do volume e a escalabilidade dele. Vamos dar uma olhada aqui, API version, apps barra v1, kind, vou trabalhar com state state full set vou colocar aqui meu spec vou utilizar service name tem que colocar aqui o nome do serviço que eu vou utilizar vinculado a esse cara botar aqui o nginx state ver que aí já

**[01:42]** um pouquinho diferente do deployment, vou colocar aqui só uma réplica por enquanto, a gente trabalhar, selector, colocar aqui o match label, no caso NGINX Vou botar aqui no template Deixa eu dar uma melhorada aqui na indentação Opa Metadata Vou colocar aqui labels Vou botar aqui mesmo, copiar esse cara aqui, no caso vou botar spec e primeiro colocar o init container a imagem vai ser também um busybox vou botar tag não, comand colocar aqui em cima sh vou colocar aqui echo hostname

**[03:36]** vou escrever lá onde fica o meu index.html então o que ele vai fazer aqui ele vai pegar o nome do host e vai imprimir lá dentro do index.html beleza vou colocar ele dentro de um volume então aqui eu já tô utilizando inclusive aqui conceito de compartilhamento de volume fazendo aqui o compartilhamento do meu volume com o... Ih, aqui foi certo.

**[04:33]** No caso aqui não tem essa última parte. Então eu estou fazendo um compartilhamento de volume entre o meu init container e o meu container. Vou colocar aqui o name www. www colocar o nome lá do volume certo e aqui eu vou criar o meu container no caso vai ser o nginx a imagem vai ser o index também, port vou colocar aqui container port 80 name web vou declarar o meu volume só que aqui é um pouquinho diferente eu não coloco lá simplesmente o volume por quê?

**[06:08]** porque eu estou trabalhando com um template que vai criar vários volumes porque eu estou trabalhando com um stateful set então muda um pouquinho aqui o cenário eu coloco utilizando o volume volume claim template que eu vou fazer um template e um persistent volume claim vou botar aqui a metadata opa name opa pera ai name vai ser o www e aqui eu vou colocar a especificação CSSModes video-write-once eu só vou escrever em um nó vou utilizar stories-class name deixa eu ver aqui qual que nós vamos utilizar, get storage class vou utilizar esse aqui, o retent, beleza, vou colocar aqui o meu resource eu quero requisitar aqui

**[07:50]** storage 1 giga certo, está dando erro aqui no spec o que eu vejo aqui no spec, o que eu ve aqui no spec, aqui, a, beleza, certo, aqui eu já tenho o meu init, tá legal que aqui a gente vê tanto o uso do init container quanto do statefulset, container quanto do statefulset. Deixa eu inicializar.

**[09:15]** Tá inicializando ainda. Tá inicializando rodando beleza. Vamos dar uma olhada lá no meu quantidade de recursos. Tem aqui minhas instâncias vamos meus volumes, aqui ó tem um volume aqui ó de 1 Giga taxado no nó que eu tô utilizando o meu statefulset, agora que que eu vou fazer? vou escalar esse cara, vou botar aqui, sei lá, 10 e vou aplicar novamente. Apliquei. Se eu estivesse utilizando um deployment, todos os pods já estariam em processo de criação, mas como eu estou utilizando o stateful set, olha aqui. Olha lá, ele está inicializando primeiro o um pra depois inicializar o 2, o 3, o 4, o 5 e por aí vai.

**[10:11]** Inicializou o 2. Enquanto ele não inicializa um pod, ele não continua escalando com os outros. Enquanto ele não inicializa, ele vai fazendo isso até chegar, no caso aqui, vai chegar no 9, né? Porque ele começa de 0. Então, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9. 0, 1, 2, 3, 4, 5, 6, 7, 8, 9. Então quando eu quero escalar de uma forma ordenada, eu utilizo o StatefulSet. Eu venho aqui, se você der uma olhada, eu tenho agora uma penca de volumes criados aqui ó e aqui uma porrada o guete aqui ó e ele vai vai criando vai criando até chegar no 9 é só que agora se eu olhar aqui esse meus podes eu não tenho acesso a eles porque eu não criei aqui o serviço eu não tenho acesso a eles mesmo utilizando o padrão do DNS do Kubernetes porque eu não criei um headless service mas vamos fazer esse teste na prática primeiro aqui ó deixa eu pegar esse cara, pegar o primeiro, vou fazer aqui, ó, kubectl port forward pod 808080.

**[11:53]** Eu executo aqui, ó, tá lá, agora eu posso vir aqui, local roxo 8080, e eu tenho acesso ali, ó ali ó, index state 0, ok. Mas eu vou entrar agora com um pod em modo interativo aqui e fazer um teste fazendo um crawl internamente, fazendo um crawl diretamente de dentro do meu cluster kubernetes. Vou vir aqui ó, kubectl run, isso aqui a gente já viu, modo interativo com tty, image, vou utilizar o kubedev.io barra ubuntu curl, criar aqui o nome como ping test restart igual a never, rm para ele remover quando terminar, barra bin barra bash ele vai me dar o cursor e eu vou fazer o ping nesse cara o pad padrão qual é? É o nome do serviço, certo? Na verdade é o nome da instância, deixa eu pegar aqui o nome da instância navegador, vamos ter que criar outro cursor aqui, então, opa, dou um aqui, ó, zero, ponto, o aqui ó zero ponto o nome do serviço no caso vai ser o State Default ponto SVC ponto cluster ponto local vou executar ah lá não

**[13:42]** consegue resolver porque eu não tenho ainda o meu serviço, vou criar esse cara agora e ver a diferença em relação ao que a gente já criou nos nossos outros exemplos, vamos ver aqui, API version, v1 kind service e o complete aqui metadata name aqui eu tenho que utilizar o mesmo nome nome que tá lá em cima então vou pegar aqui ó indynex state beleza vou botar aqui spec aqui forte 80 web e aqui eu começo a falar sobre o headless porque eu coloco cluster ip e boto none porque eu não quero um ip para esse service, eu não quero um DNS pra esse service. Eu quero simplesmente dar um DNS, dar um nome, na verdade, não é nem DNS, não tô criando um servidor aqui pra eles, mas eu quero dar um nome neles no meu DNS. Quero dar um nome aqui os meus pods na minha rede pro DNS

**[15:28]** resolver esse nome internamente. No caso aqui eu vou criar aqui então com isso eu vou nomear os meus pods utilizando esse padrão aqui ó o nome do meu pod o nome do serviço o namespace svc cluster local esse vai ser o nome dele no meu cluster aí com isso o DNS vai encontrar no caso eu vou aplicar aqui eu vou criar mais uma janela aqui de console kubectl apply f service aplico criei kubectl get pods já tem meus 10 e mais aqui o teste, vamos ver aqui, kubectl get service tá aqui ó olha que interessante ele não tem ip porque o cluster ip eu coloquei como nome mas se eu vier aqui no endpoint kubectl get endpoint Mas se eu vier aqui no endpoint, kubectl get endpoint, eu tenho aqui os endpoints configurados.

**[16:55]** Mas eu não consigo acessar diretamente utilizando esse service. Como é que eu vou acessar? Utilizando o nome dado para acessar ali pela resolução de domínio, que no caso é exatamente o que a gente fez aqui no outro console. Eu viro aqui, executo, agora ele me retorna o conteúdo da página web. Agora vamos fazer o seguinte, vou diminuir aqui o número de réplicas vou colocar aqui 4 até voltar aqui para esse cara aqui nesse outro console e vou aplicar se eu aplicar aqui o nginx executo get pods olha lá ele vai terminando, mas ele vai terminando um seguido do outro ele não vai tudo de uma vez e nota que ele vai como uma pilha, ele vai empilhando os novos pods, né?

**[18:00]** e na hora de remover, ele remove do mais novo até o mais antigo. Olha lá. Ele faz como uma pilha. Ah, terminando. Beleza, eu coloquei... E agora eu não lembro quanto eu coloquei. Acho que eu coloquei quatro. Deixa eu ver aqui. Quatro, tá certo. Então, só mais esse. Beleza. Se eu entrar lá no meu volume, vou atualizar aqui eu tenho os meus volumes só que eles não estão atachados porque porque eu coloquei para ele reter o reclaim policy desses volumes tá como retém não tá como delete se eu escalar novamente para 10 ele vai utilizar esses mesmos volumes não vou colocar 10, mas vou colocar aqui por exemplo 7, que a gente vai ver alguns ainda disponíveis vai subir novamente tá criando lá beleza mas se eu olhar aqui ó ele já começa a popular esses mesmos volumes coloquei sete lá no caso eu vou deixa eu ver aqui, 5, daqui a pouco aí começa o sexto lá, mas se eu olhar aqui, eu estou com, agora aí já taxou, já inicializou, beleza se eu olhar aqui eu tenho aqui ainda os meus três dos outros dez que ainda estão disponíveis aqui os outros dez que eu criei, tá? Então é assim que eu trabalho com o

**[20:00]** statefulset é bem interessante o comportamento é bem diferente em relação ao deployment e em alguns casos faz sentido utilizar por exemplo quando eu estou escalando um banco de dados por exemplo MongoDB aqui faz sentido utilizar um statefulset qualquer processo que utilize o volume e eu preciso escalar faz sentido utilizar o statefulset revmq por exemplo faz sentido utilizar o statefulset no lugar do deployment porque eu preciso ter exatamente esse comportamento com esse tipo de processo

---

← [StatefulSet](../m18-outros-modos-de-deploy/dp15-m18-a01-statefulset.md) · [DaemonSet](../m18-outros-modos-de-deploy/dp15-m18-a03-daemonset.md) →
