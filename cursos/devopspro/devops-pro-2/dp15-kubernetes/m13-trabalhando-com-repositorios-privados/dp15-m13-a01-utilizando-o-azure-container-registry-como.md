---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Trabalhando com repositórios privados"
aula: 1
titulo: "Utilizando o Azure Container Registry como repositório privado no Kubernetes"
duracao: "08:24"
status: transcrita
conteudo_id: 115
video_id: "ff7dc2d3-1ca9-4a81-b7bf-335ab7e1a553"
temas: []
---

# Utilizando o Azure Container Registry como repositório privado no Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Trabalhando com repositórios privados](dp15-m13-trabalhando-com-repositorios-privados.md)

← [ConfigMap e Secrets com linha de comando](../m12-gerenciamento-de-configuracao/dp15-m12-a02-configmap-e-secrets-com-linha-de-comando.md) · [Startup, Readiness, Liveness Probes](../m14-self-healing-em-seus-pods/dp15-m14-a01-startup-readiness-liveness-probes.md) →

## Transcrição

**[00:00]** Agora que você sabe como trabalhar com gerenciamento de configuração, vamos aprender como trabalhar com repositórios privados. A gente fez isso lá no vídeo de imagem Docker, só que utilizamos o Docker Login e utilizamos a criação de container direto com o Kubectl. Vamos ver agora como fazer isso utilizando o Kubernetes. A primeira coisa que eu tenho que fazer é criar o meu repositório privado. No caso aqui eu vou utilizar o Azure Container Registry, que eu já falei para vocês sobre ele lá na parte em que eu falei sobre imagem em Docker. Mas aqui a gente vai criar do zero de novo. Container Registry, eu crio aqui o Container Registry. Eu crio aqui o container registry, vou criar um resource group para ele, vou colocar aqui o kubedev, ok, registry name vou colocar também kub básico, review create, vou criar aqui já foi criado, vou aqui pro resource, beleza aqui é o meu dashboard do Azure Container Registry, põe access key e abrito o admin user e aí aqui eu tenho usuário e senha para poder utilizar vou subir agora a imagem para o Azure Container Registry como eu já criei a minha imagem docker ela bem possível que esteja aqui docker image ls tá aqui ó a minha imagem eu vou fazer um

**[01:47]** pulo dessa imagem direto lá para o Azure Container Registry mas para fazer isso eu tenho que mudar a tag dela para isso eu uso o docker tag vou criar aqui a minha tag atual e vou colocar agora do Azure Container Regis, pede logo catálogo v1.0.0 vamos ver se criou tá aqui ó minha imagem já com o namespace o repositório e a tag já pronta para o Azure Container Reg. Vou limpar aqui e vou agora autenticar com docker login a usuária é kubedev a senha eu vou copiar aqui no access key, copio aqui e colo aqui, access key, copio aqui e colo, autenticou e agora eu vou subir essa imagem, docker push, coloco aqui, pede logo catálogo, v1.0.0 subiu, agora vamos dar uma olhada lá está aqui aqui ó, a minha imagem já está mostrando o dashboard, se eu vier em repositórios, está aqui ó, minha imagem certinha, a tag v1, beleza, vamos agora trocar o manifesto do Kubernetes lá da minha API para poder pegar a imagem do meu Azure Container Registry. Vamos abrir aqui.

**[04:06]** Meu deployment. E eu tenho que mudar agora. Deixa eu só colocar aqui. É só pegar o meu namespace e trocar. Só que se eu fizer dessa forma, vamos aqui dar uma olh agora, kubectl get pods, ele vai tentar criar, só que não vai conseguir autenticar porque tá privado vou ver aqui cubctl describe pod e ele não tá conseguindo puxar imagem porque porque eu não consigo autenticar lá no Azure container hash eu não tenho as credenciais. Então agora eu vou criar o secret com as credenciais lá do meu Azure Container REST e vou alterar aqui o meu deployment para colocar aqui de forma que eu consiga fazer autenticação. Então primeiro eu vou criar meu secret aqui, kubectl create secret docker registry, vou colocar aqui o nome acr kubedev e vou colocar aqui os valores docker server, colocar aqui o meu servidor se você tiver utilizando o doc hub que é o

**[05:48]** default você não precisa colocar o doc server é opcional só se você não estiver utilizando o doc hub como eu estou utilizando o acr aqui eu tenho que colocar aqui também docker username vou pegar aqui kubedev docker password e agora vou colocar também meu docker registro agora que tá criado aqui eu vou adicionar aqui no final deixa eu só ver o alinhamento aqui tá certinho nós está certinho e meio de por si que está ok e coloca aqui nem o nome da ciclo de que eu vou utilizar no caso aqui é o acr o bidev beleza e agora eu dou um outro apply aqui kubectl apply fk8s api deployment

**[07:29]** criei aqui vamos dar uma olhada kubectl get pods a lá dessa vez está rodando vamos conferir? Coloco aqui o IP do servidor. 32.335. Está aqui a minha API funcionando. De boa. Inclusive, retornando lá o valor que eu inseri no vídeo anterior. Então, agora, já estou conseguindo trabalhar com a minha imagem privada, lá com o meu Azure Container Registry. Você consegue utilizar qualquer Docker Registry seguindo esses passos. Pode utilizar o Azure Container Registry, consegue usar o da AWS, que é o Elastic Container Registry e também o Docker Hub da forma privada.

---

← [ConfigMap e Secrets com linha de comando](../m12-gerenciamento-de-configuracao/dp15-m12-a02-configmap-e-secrets-com-linha-de-comando.md) · [Startup, Readiness, Liveness Probes](../m14-self-healing-em-seus-pods/dp15-m14-a01-startup-readiness-liveness-probes.md) →
