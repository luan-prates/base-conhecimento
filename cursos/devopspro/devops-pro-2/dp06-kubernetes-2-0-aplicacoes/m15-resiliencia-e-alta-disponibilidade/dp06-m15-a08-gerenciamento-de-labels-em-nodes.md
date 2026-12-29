---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 8
titulo: "Gerenciamento de Labels em Nodes"
duracao: "07:30"
status: transcrita
conteudo_id: 829
video_id: "c727ab65-5b3b-4c91-81c0-3e6335091f56"
temas: []
---

# Gerenciamento de Labels em Nodes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Node Selector - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a07-node-selector-introducao.md) · [Node Selector - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a09-node-selector-pratica.md) →

## Transcrição

**[00:00]** Antes da gente trabalhar com o Node Selector, vamos entender como trabalhar aqui visualizando e inserindo labels nos nossos nós do Cluster Kubernetes. Eu já falei com você sobre o kubectl get nodes, que é justamente o comando para listar os nós do Cluster Kubernetes. Aqui, no caso, eu estou usando um Cluster Kubernetes no Azure, estou utilizando um cluster Kubernetes criado com AKS, mas você pode utilizar qualquer cluster Kubernetes em qualquer Cloud Provider e também no seu ambiente local. que você utilize ambiente de cloud, porque a gente vai falar sobre distribuição de nós, a gente vai falar sobre distribuição dos pods dentro do cluster kubernetes, então é interessante utilizar um ambiente de cloud, mas se você quiser fazer local também não tem problema nenhum, vai ter algumas alterações, mas você vai conseguir fazer de boa, certo?

**[01:01]** Então, junto com o kubectl get nodes eu posso fazer o seguinte junto aqui com o get nodes eu posso colocar aqui o comando show labels e aí ele vai mostrar pra mim as labels também junto com a listagem você vê que cara deixa eu diminuir aqui um pouquinho e executar de novo mas você vê que cara não é legal de visualizar, né? E mostra aqui as labels, e principalmente no ambiente de cloud, ou o ambiente bem configurado e bem administrado, Kubernetes, você vai ter diversas labels também nos seus worker nodes e nos nodes que formam o control plane. que formam o control plane. Então, esse show labels não é muito legal. Então, para você visualizar melhor as labels dos seus nós, eu recomendo que você utilize aqui o kubectl describe nodes, certo?

**[01:59]** E aí você pode colocar o nome do nó aqui para você ver ali um específico caso você queira. E aí, se você subir aqui, você vai... Deixa eu limpar aqui e executar de novo. Cubicetr, get nodes, para a gente ver aqui o nó. Vou pegar aqui o nome de um nó. E eu vou executar aqui o Cubicetr describe nodes. Coloco aqui o nome do nó e a gente vai ter aqui o describe agora sim ficou melhor aqui ficou bem mais visível aqui bem formatado então se eu subir aqui ó a gente vai ver a descrição do nosso do nosso nó do nosso worker node aqui ó eu tenho diversas labels aqui, ó, agent pool, eu tenho aqui qual a arquitetura, né, do meu, desse meu nó, eu tenho aqui a instância, né, o tipo de instância, eu tenho o sistema operacional que no caso é o Linux, olha só, eu tenho também a parte de região, eu tenho aqui alguns referentes ao edge, tem aqui embaixo um que a gente vai utilizar daqui a pouquinho, mais pra frente, ó, a topologia da região aqui, dizendo qual é a região a zona de disponibilidade também que esse cara tá sendo executado então você vê aqui ó que esse nó está sendo executado no ist us e aqui está rodando na zona de disponibilidade Ist e o S2. Então, esse a gente vai ver daqui a pouquinho. Então, aqui você consegue ver as labels do seu nó aqui ou dos seus nós no cluster Kubernetes.

**[03:36]** Certo? Bom, legal. Então, aqui você vai visualizar dessa forma. Mas agora, como é que eu faço para adicionar uma label caso eu queira? Eu quero marcar o meu nó não meu worker Node ou meu control plane com uma característica utilizando a label para isso eu vou utilizar o comando kubectl label certo nodes certo para especificar que eu quero trabalhar com as labels do meu nó e aí eu vou colocar o nome do nó certo aí pode ser qualquer nó que você esteja ali trabalhando e aí eu vou colocar aqui a label que eu quero adicionar que eu quero alterar aqui no meu nó no caso eu vou botar aqui o disk type que é o que a gente vai utilizar aqui como exemplo vou especificar que esse cara aqui ele utiliza um ssd executo a lá ele vai adicionar essa label aqui no meu no meu node se eu vir aqui em describe agora eu vou ver que esse carinha ele tá aqui ó cadê cadê cadê tá aqui cadê cadê cadê cadê cadê cadê cadê vamos procurar ele tá aqui ó aqui ó disk type SSD ele bota aqui em ordem alfabética então adicionou aqui a minha label eu posso alterar também caso eu queira posso adicionar aqui ó label node posso botar aqui HD executo aí olha só que legal ele dá um erro que diz olha já existe na essa label com esse valor aqui SSD se você quiser alterar você vai botar aqui um overwrite né eu vou sobre escrever e aí ele altera para mim eu vir aqui botar agora um describe tá lá né

**[05:30]** aqui o meu cadê aqui ó disse que tá aí que agora hd mas eu vou fazer o seguinte eu vou botar aqui o ssd mesmo botar aqui o overwrite certo e ele vai alterar aqui novamente eu posso também na remover uma label caso eu queira não sei nem porque que eu fiz o overwrite aqui porque eu vou remover mas para remover a label é diferente eu vou executar aqui o kubectl label nodesoco aqui o nome também do meu nó, do meu cluster e agora, pra remover eu simplesmente coloco aqui o nome da label coloco aqui o nome da label, e eu não vou colocar o valor, eu logo em seguida eu coloco aqui um traço, executo ele vai, ó, remover a label pra mim, se eu vir aqui um traço, executo, ele vai remover a label para mim.

**[06:25]** Se eu vir aqui agora, cadê? Describe nodes. Ele está aqui, se eu vir aqui em cima, não está mais aqui a minha label no meu nó. Então, beleza, é assim que a gente vai trabalhar adicionando e removendo labels nos nossos nodes. Certo? Você pode colocar no seu worker node ou também no seu control plane. Certo? A gente vai ver até, inclusive, que no control plane tem como fazer algumas configurações bem legais baseadas em labels. Mas a gente vai ver isso mais para frente. Mas trabalhar com labels dessa forma nos seus nós vai fazer com que você consiga distribuir melhor as suas aplicações nos nós do Cluster kubernetes e também para organizar melhor os seus work nodes você vai conseguir categorizar muito melhor então use e abuse do uso de labels também nos seus nós do Cluster kubernetes Porque eles vão ter basicamente a mesma função que você faz nos objetos também.

---

← [Node Selector - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a07-node-selector-introducao.md) · [Node Selector - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a09-node-selector-pratica.md) →
