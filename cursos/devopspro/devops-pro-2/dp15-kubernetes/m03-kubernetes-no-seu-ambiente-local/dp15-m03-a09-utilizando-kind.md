---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Kubernetes no seu Ambiente Local"
aula: 9
titulo: "Utilizando Kind"
duracao: "07:33"
status: transcrita
conteudo_id: 88
video_id: "b09744db-cbb6-4781-8d70-39265234ac9e"
temas: []
---

# Utilizando Kind

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Kubernetes no seu Ambiente Local](dp15-m03-kubernetes-no-seu-ambiente-local.md)

← [Kind Instalação Windows](../m03-kubernetes-no-seu-ambiente-local/dp15-m03-a08-kind-instalacao-windows.md) · [Introdução](../m04-utilizando-kubernetes-as-a-service/dp15-m04-a01-introducao.md) →

## Transcrição

**[00:00]** Agora que eu tenho o meu kind criado, eu vou começar a criar o meu cluster kubernetes. Então, primeiro eu vou criar um cluster kubernetes simples, só um nó. E para isso eu executo o comando kind create cluster. Ele vai baixar a imagem em docker e montar um nó nó pro meu cluster kubernetes executando em um container aqui ó você nota que ele já seta o meu contexto do kubectl então já tá pronto para utilizar se eu executar aqui ó kubectl get nodes vou ver aqui ó o meu kubernetes rodando utilizando o kind esse daqui é o container em execução vamos dar uma olhada no container rodando na minha máquina se eu executar aqui ó docker container ls aqui ó tem aqui o container do kind rodando direto na minha máquina então aqui eu já tenho o meu cluster kubernetes simples com o bctl cliente de apoio mente em dinéx anos menos e opa menos imagens igual a dinéx a criou o bctl get pode não pode ser criado já utilizando o kind, se eu limpar aqui, deixa eu ver se ele levantou, ainda não,

**[01:50]** só um tempinho só para ele levantar, já está rodando, e agora eu posso executar aqui, kubectl port forward pod coloca aqui o nome do meu pod 808080 criou o acesso vou olhar aqui localhost 8080, tá lá meu Nginx rodando no Kubernetes utilizando o kind, ou seja, eu tenho um cluster Kubernetes executando em containers. Não necessariamente você precisa ter só um cluster Kubernetes, você pode criar outros e inclusive nomear esse cluster. Então pra isso nós vamos mudar um pouquinho o comando do eu executo aqui menos menos aí e eu executo aqui ó e coloco meu cluster executo. Ele vai fazer o mesmo processo só que utilizando o nome meu cluster tá criado aqui o meu cluster se eu quiser saber quantos clusters utilizando o kind eu tenho na minha máquina, eu executo aqui, ó.

**[03:25]** kind get clusters. Ele vai listar para mim os dois clusters que eu tenho rodando na minha máquina. Pô, Fabrício, quero deletar um deles que eu não estou utilizando. Por exemplo, o kind que a gente criou. Quero deletar ele. Sem problema. kind delete cluster kind. Ah, no caso aqui o kind é um default. Sem problema. Kind. Delete. Cluster. Kind. Ah. No caso aqui o kind é um default. Então eu não coloco nada. E já vai deletar utilizando o nome kind. Se eu quiser especificar o nome do cluster que eu quero deletar. Eu venho aqui. Kind. Delete. Cluster. Name. Meu. Cluster. Ele vai deletar também o meu cluster. Se eu executar aqui agora eu não tenho cluster nenhum. Utilizando o kind create cluster dessa forma a gente cria um cluster kubernetes com um nó apenas de forma simples. Eu posso utilizar arquivos de configuração do Kind para criar clusters mais complexos onde eu tenho vários nós, onde eu posso ter mais de um control plane, onde eu exponho alguma porta para poder criar um service e externalizar esse serviço. É isso que a gente vai ver agora. Primeiro eu vou criar um cluster com apenas um control plane Então agora eu vou botar aqui Um arquivo emul cluster One Control Plane Control Emul Com o emul criado eu vou criar aqui o meu arquivo de configuração.

**[05:06]** Eu utilizo o kind cluster, api version kind xk8s.io barra v1 alpha 4. Essa estrutura aqui você pode simplesmente copiar e colar deixa eu colocar aqui corretamente nodes aí aqui agora eu vou colocar realmente as especificações dos nós vou colocar aqui holy control plane holy worker role worker então aqui eu estou especificando três nós sendo que um deles vai ser do tipo control plane e para criar o cluster agora é muito simples eu vou fazer a mesma coisa vou utilizar o kind create cluster só que com a diferença que agora eu vou passar o config vem aqui ó cluster one control plane posso colocar aqui um nome ó name multi nodes e executo e vai fazer a mesma coisa passar pelo mesmo processo só que com a diferença que ele vai criar mais nós.

**[06:55]** Encerrou aqui a criação do meu cluster Kubernetes com o Kine. Se eu quiser agora ver os containers rodando, eu posso executar a mesma coisa. docker container ls Agora eu tenho três containers executando meu docker. Ou seja, eu tenho três nós no meu cluster kubernetes utilizando o kind. Agora, se você quiser que seu cluster tenha alta disponibilidade e tenha mais de um control plane é só adicionar aqui mais control planes, beleza?

---

← [Kind Instalação Windows](../m03-kubernetes-no-seu-ambiente-local/dp15-m03-a08-kind-instalacao-windows.md) · [Introdução](../m04-utilizando-kubernetes-as-a-service/dp15-m04-a01-introducao.md) →
