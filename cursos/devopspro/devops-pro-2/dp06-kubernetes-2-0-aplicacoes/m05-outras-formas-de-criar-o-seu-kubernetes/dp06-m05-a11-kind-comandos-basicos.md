---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 11
titulo: "KIND - Comandos Básicos"
duracao: "04:37"
status: transcrita
conteudo_id: 670
video_id: "bce113c1-ad67-4ccc-9873-899c3e03cc2d"
temas: []
---

# KIND - Comandos Básicos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [KIND - Introdução](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a10-kind-introducao.md) · [KIND - Alterando a configuração do Cluster](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a12-kind-alterando-a-configuracao-do-cluster.md) →

## Conteúdo

Link do KIND:
 https://kind.sigs.k8s.io/

## Transcrição

**[00:00]** Bom, vamos lá. Então vamos entender aqui como fazer os comandos básicos para criar o nosso Cluster Kubernetes com o Kind. A primeira forma de criar aqui o Cluster com o Kind vai ser utilizando aqui o comando kind create cluster. E você percebe que a ordem aqui da execução é diferente do K3D, né? O K3D coloca K3D cluster create e o kind é kind create cluster vai ser muito normal você às vezes confundir se você utiliza os dois eu faço isso o tempo inteiro inclusive se acontecer aqui cara já sabe que é porque eu tô acostumado a utilizar os dois às vezes eu esqueço a ordem e essa aqui é a forma mais simples você Você vai colocar kind create cluster, executar, e ele vai fazer todo o processo de criação do seu cluster Kubernetes utilizando containers doc.

**[00:51]** Você vê que ele vai pegar a imagem, vai fazer todo o setup da mesma forma que acontece com o K3D. Mas aqui ele demora um pouquinho mais. Como eu disse, o kind é um pouco mais pesado, a imagem é um pouco mais pesada, o setup é mais complexo, então o processo de inicialização demora um pouquinho mais, então vamos esperar aqui terminar. Aqui foi, ele fez aqui já o processo, ele pegou aqui a imagem, preparou o Node, você vê que ele tem aqui uma interface, a console dá aqui mais informações e ele é mais ilustrativo que o K3D, ele tem uma interface muito mais legal, muito melhor de visualizar.

**[01:37]** Então ele pega aqui a imagem, depois ele prepara os Nodes, aí ele bota aqui uma caixinha como se fosse ali um node apenas ele faz a parte de configuração o start control plane instala o CNI instala o storage classic a gente vai ver quando a gente for falar sobre volume e aí depois faz o setup e ali agora se eu executar aqui o kubectl get nodes tá lá ó eu tenho o cluster cluster Kubernetes aqui rodando com o kind, eu tenho aqui, ó kind control plane, então se eu der um clear aqui e executar docker container ls, ah lá, ó eu tenho aqui um container docker criado, você vê que nesse cenário, ele não tem lá o load balance que o K3D tem, então aqui ele só cria realmente um container legal então eu criei aqui o meu curso cobernext da maneira mais simples se eu quiser estar os meus custos cobernext criados com carne que eu posso criar mais de um eu tenho aqui o comando a carne de get clusters certo e aí eu consigo ver aqui os clusters que eu tenho criado e o nome dele, no caso aqui é o kind porque é o nome padrão, não passei ali nenhum nome na hora de criar o meu cluster, ele coloca aqui o kind, mas eu consigo criar vários, inclusive eu posso vir aqui e colocar kind create cluster botar aqui o nome meu cluster e aí ele vai criar novamente aqui vai ser mais rápido porque eu já tenho aqui dois clusters aqui ó kind get clusters eu consigo

**[03:29]** agora ter dois Fabrício como é que eu faço para gerenciar múltiplos clusters Kubernetes aqui na minha máquina relaxa que você vai ver isso mais para frente mas aqui ele já faz todo o setup do kubectl igualzinho o K3D faz para você. Então sempre que você quiser criar mais um cluster e quiser colocar um nome para ele, você vai passar aqui o parâmetro, a flag name. Então se eu vir aqui de novo, kind get clusters, eu tenho aqui os dois clusters. E caso eu queira deletar o cluster, eu vou vir aqui, kind delete cluster, certo? Aqui no caso, eu vou passar sem o nome, porque eu quero deletar aqui o kind, e aí ele vai deletar para mim.

**[04:17]** Se eu vir aqui agora, get clusters, eu só tenho um, e eu posso vir aqui com delete também, e executar com o name, passando aqui o meu cluster. E aí ele vai fazer a exclusão do cluster Kubernetes para mim. Então esses são os comandos básicos, mas agora vamos aprofundar um pouquinho mais.

---

← [KIND - Introdução](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a10-kind-introducao.md) · [KIND - Alterando a configuração do Cluster](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a12-kind-alterando-a-configuracao-do-cluster.md) →
