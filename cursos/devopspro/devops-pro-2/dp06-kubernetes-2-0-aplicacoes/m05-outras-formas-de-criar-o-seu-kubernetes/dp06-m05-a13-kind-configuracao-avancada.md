---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 13
titulo: "KIND - Configuração avançada"
duracao: "08:27"
status: transcrita
conteudo_id: 672
video_id: "d1899aa5-4c1c-440a-874e-0b842d72df21"
temas: []
---

# KIND - Configuração avançada

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [KIND - Alterando a configuração do Cluster](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a12-kind-alterando-a-configuracao-do-cluster.md) · [KIND - Trabalhando 100% Local](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a14-kind-trabalhando-100-local.md) →

## Conteúdo

Link do Calico:
[https://raw.githubusercontent.com/projectcalico/calico/v3.26.4/manifests/calico.yaml](https://raw.githubusercontent.com/projectcalico/calico/v3.26.4/manifests/calico.yaml)

## Transcrição

**[00:00]** Bom, indo mais a fundo aqui na configuração de um cluster Kubernetes utilizando o Kind, tem dois recursos que são bem legais que você pode utilizar aqui também na hora de você criar o seu cluster. O primeiro é você definir a versão do cluster Kubernetes. Por padrão, ele vai pegar ali a última versão que dá suporte na versão do Kind que você está utilizando. Aqui, eu vou pegar o link que está aqui, e vai estar aí embaixo, material complementar, e esse cara aqui, esse link, ele mostra a documentação de cada release, cada versão aqui do Kind que eu tenho para utilizar. No caso aqui, deixa eu ver qual a versão que eu estou utilizando, utilizando aqui o kind version aqui no caso eu tô utilizando a 20 mas já saiu aqui ó a 021 mas foi a três dias atrás e se você olhar aqui embaixo ele diz quais as imagens que eu posso utilizar aqui ó quais as imagens com as versões do kubernetes que eu posso utilizar você vê que aqui ó saiu a versão 1.29 agora o kind 0.21 da suporte então eu poderia utilizar aqui 1.29 se eu quisesse caso tivesse 21 mas aqui no 20 eu tenho aqui ó aí imagens que eu posso utilizar no caso ele só vai até a 1.27 então no seu caso se você tiver instalado agora provavelmente você vai ter a 0.21 que vai ter suporte a 29 mas vamos supor que a não aqui ó ele já tem aqui inclusive

**[01:42]** é a imagem também dando suporte a 1 29 então vamos fazer o seguinte aqui por padrão está botando a 27 mas vamos pegar aqui agora e vamos adicionar a a 029 eu quero a 1.29 aqui ó vou pegar aqui e eu vou pegar aqui o meu o meu arquivo de configuração e eu vou adicionar aqui dentro da role eu vou definir qual imagem que eu posso utilizar e aí eu coloco isso em cada um aqui dos nós certo então dessa forma eu consigo otimizar a versão do kubernetes que eu vou usar a por favor porque eu vou fazer isso cara vai que você quer testar algo não quer estudar uma versão específica do kubernetes isso aqui vai te ajudar que você vai estar trabalhando exatamente com a versão que você quer do kubernetes então eu venho agora aqui e vou executar o kind create cluster name meu cluster e aí eu vou passar aqui o config eu boto aqui ó opa kind.config.yaml e aí vai fazer aqui toda a criação do cluster lá, utilizando a 1.29.0.

**[03:10]** Deixei terminar, porque agora ele vai baixar uma imagem nova. Mas dessa forma, você consegue alterar a versão do cluster Kubernetes. É só você vir na documentação, verificar qual versão que você está utilizando, quais que tem suporte, e aí você pode escolher sem problema nenhum. Você vai poder fazer aqui esse setup, certo? Deixa eu terminar aqui. Aqui, beleza, ele fez todo o processo. Se eu executar aqui, Kubectl, get nodes, ele criou novamente o o cluster só que agora com 1.29 certo essa customização ajuda muito quando você quer montar um cluster kubernetes com uma versão específica mas tem um outro ponto também que é muito importante muitas vezes eu quero criar um cluster kubernetes mas eu quero trabalhar com um container network específico com um software específico para criar a minha rede aqui dos containers ou seja utilizar uma ferramenta que implementa o CNI o container network interface do cluster k. Por padrão, o Kind utiliza um muito simples, que é o KindNetD.

**[04:27]** Eu até anotei aqui para falar corretamente. KindNetD. Mas ele é muito simples. Alguns recursos que, inclusive, a gente vai ver aqui no curso de Kubernetes, ele não vai funcionar. Então, pode ser que você queira criar ali um cluster Kubernetes com o Kind, masira criar ali um cruchê kubernetes com kaiji mas você utilizar ali um outro CNI e dá para fazer isso também como que você vai fazer você vai vir aqui no seu arquivo de configuração eu vou deixar utilizando essa versão aqui mesmo e eu vou fazer o seguinte antes aqui de nodes eu vou colocar uma configuração de networking certo e aqui eu vou botar o seguinte eu quero que ele desabilite o CNI default naquele desabilite o CNI padrão e aí eu coloco aqui como verdadeiro certo e aí que que eu vou fazer eu vou vir aqui vou executar aqui novamente o kind deixa eu deletar aqui o kind atual kind delete cluster vou botar aqui o name meu cluster certo e aí ele vai fazer aqui a exclusão beleza e aí eu executo de novo aqui a criação ele vai fazer todo o processo de novo mas não vai ter o CNI inclusive vai acontecer que ele vai estar lá como not ready aí vai falar cara esse cara não tá, não vai estar pronto ali para rodar. A gente vai ter que fazer a instalação do CNI.

**[06:07]** Vamos dar uma olhada. Deixa só ele terminar aqui. Beleza, aqui, ó, ele terminou. Agora, se eu vir aqui, Kubectl, get nodes, está lá, ó. Eu tenho o cluster, mas ele está como not ready. Ele não está pronto porque eu não tenho o CNI. Então, eu posso vir aqui eu vou pegar o mesmo comando de instalação do CNI que eu utilizei lá no com o kubadm vai estar embaixo também o link que é o uso aqui do cálico executa aqui a instalação ele vai fazer aqui e agora se eu vir aqui com o ctr get nodes ele vai começar aqui a fazer a instalação na domo só ver aqui o get pods e opa eu vou colocar aqui ctr get pods o menosa", aqui ele está fazendo o processo de instalação, está instalando aqui o cálico, demora aqui um pouquinho, mas você vê aqui, ele tem os mesmos componentes que a gente viu lá com o kubemap, certo?

**[07:22]** Então vamos dar uma olhada aqui de novo o bictéria e getnodes tá lá ó agora tá tudo como ele então dessa forma você consegue criar o seu cluster kubernetes com o caid falando olha não utiliza o cni padrão porque putz tá muito simples que eu quero fazer e aí você consegue colocar o cni que você quer realmente utilizar. Cara, isso aqui é fantástico quando você quer montar o seu ambiente de teste específico com o ambiente que está rodando lá no seu ambiente de produção, no seu ambiente de homologação. É só você ver qual é o CNI que está rodando lá. Você pode colocar aqui também e você vai conseguir montar, cara, olha, o melhor ambiente, o ambiente mais próximo do seu ambiente de homologação e de produção, certo?

**[08:16]** Mas calma que tem mais um recurso do Kite que eu quero mostrar para você que também vai te ajudar muito, principalmente no desenvolvimento local de aplicações com Kubernetes.

---

← [KIND - Alterando a configuração do Cluster](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a12-kind-alterando-a-configuracao-do-cluster.md) · [KIND - Trabalhando 100% Local](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a14-kind-trabalhando-100-local.md) →
