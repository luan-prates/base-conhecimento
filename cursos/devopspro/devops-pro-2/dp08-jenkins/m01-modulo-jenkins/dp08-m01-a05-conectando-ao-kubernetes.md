---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Jenkins"
modulo: "Módulo Jenkins"
aula: 5
titulo: "Conectando ao Kubernetes"
duracao: "06:02"
status: transcrita
conteudo_id: 211
video_id: "45864903-a5e4-4a18-a0c7-2c088639b657"
temas: []
---

# Conectando ao Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Jenkins](../dp08-jenkins.md) › [Módulo Jenkins](dp08-m01-modulo-jenkins.md)

← [Configurando as Credenciais](../m01-modulo-jenkins/dp08-m01-a04-configurando-as-credenciais.md) · [Preparando o repositório Git](../m01-modulo-jenkins/dp08-m01-a06-preparando-o-repositorio-git.md) →

## Transcrição

**[00:00]** Agora eu preciso configurar o Cloud Provider no Kubernetes. O Cloud Provider é o que conecta o meu Jenkins ao meu cluster Kubernetes. No caso, aqui eu só tenho um cluster Kubernetes, mas eu posso ter Kubernetes Produção, Kubernetes Teste, Kubernetes Homologação, posso ter uma porrada. E na sua pipeline você vai configurar em qual que você vai se conectar. você vai configurar em qual que você vai se conectar. Mas antes de ir pra configuração do meu eu tenho que fazer uma alteração nos meus agentes no Jenkins. Pra isso eu entro aqui em gerenciar Jenkins, configuração de segurança global e vou alterar aqui em agentes pra que o acesso a eles seja com porta randômica assim eu consigo fazer com que a conexão com meu cobernet funciona se eu não fizer isso aqui o meu pode não consegue se conectar de volta com Jenkins para fazer o depósito Então beleza aplico aqui vou salvar beleza feito isso eu consigo agora e em configuração do sistema e configurar o meu cloud provider vem aqui embaixo agora tem aqui configurações de cloud cadê cadê aqui embaixo ele diz que a configuração é numa página separada clico aqui para entrar na configuração e aqui é a página de configuração dos Clouds. Eu vou escolher aqui o Kubernetes, eu posso colocar vários Kubernetes diferentes, como eu falei, posso colocar aqui prod, homolog, enfim, poderia utilizar aqui o nome do ambiente

**[01:43]** que eu quero configurar. No caso, só tem aqui o só tem um, vou utilizar esse aqui mesmo. Abro aqui em aqui eu vou colocar a credencial do meu que eu já criei anteriormente, vou fazer um teste de conexão, ó lá, funcionou a conexão, beleza. Aqui eu não preciso colocar nada, porque como eu tô utiliz o config aqui do meu arquivo ele já pega o url não tem problema nenhum caso eu não quisesse utilizar a credencial eu tenho que configurar aqui passo a passo recomendo utilizar a configuração que é muito mais simples. Então aqui embaixo eu vou adicionar o URL do meu Jenkins, vou só utilizar aqui o mesmo que está aqui em cima, que é só o URL que eu estou usando mesmo, vou configurar aqui o meu pod, vou colocar aqui uma label no meu pod, esse pod que eu vou configurar aqui é o meu agente dentro do Kubernetes, porque o que vai acontecer? Quando eu for fazer o deploy no Kubernetes, o Jenkins vai, quero marcar esse pod com esse label aqui do Jenkins, falando que ele é um slave. Beleza, já adicionei aqui. Agora, eu vou configurar também o pod retention. O pod retention é o que ele vai fazer com esse pod quando terminar o processo. Se eu colocar aqui never, ele nunca vai reter esse pod.

**[03:30]** Esse pod nunca vai ficar lá, salvo depois que executou. Ele vai ser excluído lá da minha listagem de get pods. Quando eu coloco aqui always, ele sempre vai manter. E quando eu coloco aqui onfail, ele só vai reter quando eu coloco aqui onFairy ele só vai reter quando acontecer alguma falha que aí eu entro no log vejo o que aconteceu enfim eu então vou colocar no onFairy beleza agora o próximo passo é configurar o meu pod template porque aqui eu vou definir qual é o pod que eu vou utilizar, qual imagem de container que eu vou utilizar, o que vai ter dentro dele, tudo isso eu coloco aqui no meu pod template. Aqui como nome eu vou colocar pod template e eu vou entrar aqui em details namespace eu não vou utilizar nenhum Labels Vou botar aqui Cubepod Vou colocar O meu Container template Certo Aí aqui eu vou usar o nome jnlp a imagem docker vai ser jenkins barra jnlp traço slave latest essa imagem aqui que eu vou utilizar vou colocar aqui

**[05:12]** o working directory, vou tirar aqui o agent, esse cara aqui eu coloco em branco, esse cara também sai aqui está tudo certo certo e o pod retention já tá lá como on fail beleza configurado aqui tudo certo a pod retention aqui on fail então beleza tá tudo certo é só salvar Beleza, está tudo certo, é só salvar. Ok, assim eu configuro o meu Cloud Provider. Já posso partir agora para usar propriamente o meu Jenkins integrado com o Kubernetes.

---

← [Configurando as Credenciais](../m01-modulo-jenkins/dp08-m01-a04-configurando-as-credenciais.md) · [Preparando o repositório Git](../m01-modulo-jenkins/dp08-m01-a06-preparando-o-repositorio-git.md) →
