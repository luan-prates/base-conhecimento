---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Kubernetes no seu Ambiente Local"
aula: 6
titulo: "MicroK8S"
duracao: "14:24"
status: transcrita
conteudo_id: 85
video_id: "a3ef850c-7adf-45e7-9590-3b4471ac5f1e"
temas: []
---

# MicroK8S

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Kubernetes no seu Ambiente Local](dp15-m03-kubernetes-no-seu-ambiente-local.md)

← [Utilizando Multipass e MicroK8S](../m03-kubernetes-no-seu-ambiente-local/dp15-m03-a05-utilizando-multipass-e-microk8s.md) · [Instalando o Kind](../m03-kubernetes-no-seu-ambiente-local/dp15-m03-a07-instalando-o-kind.md) →

## Transcrição

**[00:00]** Agora que a gente já sabe utilizar o multipass, eu preciso criar um microk8s dentro do multipass. Primeira coisa é criar uma máquina. Vou botar aqui multipass launch, menos n para acertar o nome, k8s, vou utilizar k8s novamente, novamente menos ser a quantidade de núcleos o menos menos e dois os m4g utilizar 4gb e 20gb e vai pegar minha máquina ele vai criar minha máquina como ele já tem a imagem do Ubuntu na minha máquina ele não vai fazer o download novamente, ele reaproveita aí o processo é bem mais rápido Com a minha máquina criada, agora eu tenho que instalar o micro K8s. Eu vou aqui eu vou botar o 1.18 o kubernetes 1.18 eu vou colocar aqui 1.18 barra stable e vou executar

**[01:53]** e vai fazer um download e executar a inst é o usuário que está executando essa máquina virtual, para poder utilizar o micro K8s. para poder utilizar o micro K8s. Para isso, vou utilizar novamente multipass exec K8s sudo usermod-a-g micro K8s ubuntu executo ele agora eu vou puxar o usuário ubuntu agora eu vou dar permissão do kubernetes exec a8s opa a8s sudo chmod menos f menos r ubuntu cadê aqui barra aqui a um carro não é um chmod não, é um chon

**[03:50]** beleza eu preciso colocar como proprietário desse arquivo agora beleza, multipass restart a oi pass, restartou aqui a máquina Restartou aqui a máquina, vamos fazer um teste, executar aqui um deploy. barra bin barra micro k8s .hubctl tem que ser esse aqui create deployment ingenex image ingenex e-mail enginex criou fazer uma cópia do comando só que o ctr get pods tá lá criando meu container internamente então já está funcionando o meu kubernetes. Ok, consegui fazer a instalação do meu kubernetes na minha máquina virtual utilizando o micro k8s, só que

**[05:34]** eu quero acessar remotamente da minha máquina acessar o kubernetes que está lá na minha máquina virtual com o micro k8s. Para conseguir fazer isso é muito tranquilo. Eu executo aqui primeiro o comando multipra microk8s.cubectl config view, menos, menos, log. O que ele vai fazer aqui? Ele vai imprimir para mim, na tela, as configurações de acesso do kubectl eu venho aqui e copie esse cara e agora abro com bloco de notas mesmo, abro aqui na outra janela, colo aqui, salvo, sem problema, limpar aqui, se executar aqui get pods ponto muito importante se eu abrir aqui num bloco de notas ele está apontando local host, porque o config dele

**[07:16]** está apontando para o microk8s pois eu peguei lá da máquina local o que eu vou ter que fazer agora é executar aqui multipass list pegar esse local o que eu vou ter que fazer agora é executar aqui ó multi-epss-list pegar esse ip que é o ip da máquina e colar aqui no lugar do ip local do local host salvei agora vai funcionar ó funcionou então agora eu consigo acessar o meu kubernetes aqui ó get nodes aqui funcionando já o meu cluster o acesso ao cluster kubernetes com o micro k8s agora vamos imaginar o seguinte cenário eu quero mais de um nó no meu cluster kubernetes utilizando o multipass e o microk8s dá pra fazer? Claro que dá vamos primeiro criar aqui uma outra máquina multipass launch-n k8s2 vou botar dois núcleos botar aqui 2 GB de RAM 2 GB de disco botar 20 GB vou criar essa máquina Vou fazer todo o processo de instalação novamente. o tal o papo de neto o tal e por 8 s o s o s que o time em um ponto 18 barras igual a 1.18 barra stable

**[09:33]** essa é a instalação toda novamente foi multipatch foi, multipass, agora eu vou nas permissões do usuário Ubuntu, multipass exec master, sudo user-mods nga nga e para o K8S Ubuntu master não K8S2 int ps exec a8s2 int f exec a8s2 sudo minus f minus r ubuntu .cube o que houve? ah não, botei aqui o comando ch1 beleza, deixa eu limpar aqui a beleza aqui o multi-pass start Ok, agora vou dar sóou multipass shell k8s

**[11:48]** entrei aqui e eu vou executar o comando micro k8s add node, eu vou adicionar um nó olha lá ele cria o comando aqui pra eu poder criar o join com esse cara eu vou copiar esse comando e vou sair lá no K8S2 opa shell e vou colar aqui o join vamos lá vou sair deixa eu ver aqui como é que ficou o kubectl get nodes, olha lá, estão as minhas duas máquinas, agora o k8s2 também faz parte do meu cluster. Caso eu queira remover, eu vou colocar micro multipass, euass shell k8s

**[13:28]** e vou colocar aqui micro k8s remove node k8s2 aí vai removendo o nó, eu vou sair daqui e lá no meu meu k8s2 multipass shell k8s2 o que eu vou fazer? eu dou um micro k8s e aí vai sair k8s.live aí vai sair saiu, vou ver aqui, exit, ver... exit é l, get a nodes acabou, só tem um nó aqui do meu cluster

---

← [Utilizando Multipass e MicroK8S](../m03-kubernetes-no-seu-ambiente-local/dp15-m03-a05-utilizando-multipass-e-microk8s.md) · [Instalando o Kind](../m03-kubernetes-no-seu-ambiente-local/dp15-m03-a07-instalando-o-kind.md) →
