---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Jenkins"
modulo: "Módulo Jenkins"
aula: 8
titulo: "Jenkinsfile"
duracao: "19:32"
status: transcrita
conteudo_id: 214
video_id: "a541e3e2-b1bc-4d37-bf12-2d353f9db609"
temas: []
---

# Jenkinsfile

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Jenkins](../dp08-jenkins.md) › [Módulo Jenkins](dp08-m01-modulo-jenkins.md)

← [Criando a Pipeline](../m01-modulo-jenkins/dp08-m01-a07-criando-a-pipeline.md)

## Transcrição

**[00:00]** No vídeo anterior nós criamos a nossa pipeline aqui no Jenkins, mas eu ainda tenho que configurar ela efetivamente, porque aqui ela está simplesmente imprimindo um teste lá no console. E não é isso que eu quero, eu quero colocar os meus estágios de criação de imagem, fazer o push da minha imagem no meu repositório e executar no meu Kubernetes. E para fazer isso eu tenho que justamente alterar o meu Jenkins file que está lá no meu repositório, foi esse cara aqui que eu coloquei para gente testar, inclusive aqui ó imprimindo o teste. Mas qual a estrutura desse cara, né? Eu coloquei aqui e não expliquei direito o que que isso aqui tá fazendo. A primeira coisa é que o Jenkins File, ele utiliza a linguagem Groove pra configurar o script. E cada configuração aqui tem o seu papel no nosso stage. Por exemplo, aqui é a configuração da minha pipeline. Sempre que eu vou criar uma pipeline, eu vou colocar aqui pipeline e colocar aqui só o inicial. Esse cara é a configuração da pipeline propriamente dito então todo script do de jenks file de pipeline seja aqui ou lá no Jenkins eu tenho que colocar essa esse bloco aqui entre chaves em seguida eu preciso configurar o

**[01:40]** agente o agente é quem vai executar essa rotina. No caso, o agente aqui pode ser qualquer um. Então, eu vou utilizar o N. Então, esse cara define quem é o agente que vai executar essa rotina. Podem ser vários agentes. Eu posso, por exemplo, utilizar um agente uma imagem docker eu posso utilizar um kubernetes a gente vai fazer isso em seguida mas no caso aqui eu tô configurando o agente da pipeline como qualquer um que pode ser qualquer um que pode executar certo e você vai ver que esses agentes podem ser configurado em rotina separada. Isso quer dizer o que? Se eu colocar um agente no início e eu precisar de um passo que precise de um agente específico, eu posso configurar nesse passo sem problema nenhum. Então beleza, aqui eu tenho o meu agente definido. em seguida eu tenho que configurar os meus estágios no caso aqui vai ser o stage certo e abre e fecha um bloco também e colocar o meu stage como cadê check out source ok coloquei aqui o meu check out e dentro do meu stage de check out eu preciso colocar os meus steps que são os passos que eu vou executar aqui

**[03:28]** dentro da minha pipeline no meu estágio da minha pipeline então vou colocar aqui ó steps certo então aqui vai ser um step de que eu vou fazer um git url ou seja vou pegar aqui o meu repositório do git da branch master então aqui eu tô pegando aqui o meu fonte assim como eu tô descrevendo aqui o checkout source emida, o próximo estágio que eu vou fazer é o de construção da minha imagem Docker. Então, eu vou ter um bloco também justamente para isso. Deixa eu copiar aqui e colar aqui e vou só alterar aqui para build image e aqui eu vou tirar esses steps e vou adicionar aqui o step que eu vou executar que no caso vai ser um script opa vou colocar aqui certinho inventar certinho beleza então aqui o que que eu fazendo? Eu tô executando um script de criação de imagem. Eu tenho esse objeto aqui que é o meu a representação do e tô executando aqui ó colocando aqui Fabrício Verones, API produto, aqui no caso eu tô utilizando a variável env build ID, eu estou pegando o ID do build e estou especificando aqui qual é o arquivo dockerfile, certo beleza, e aqui o meu contexto

**[05:26]** certo, então eu já coloquei aqui mais um step mais um stage aqui com o step de execução do meu docker build deixa eu dar um ctrl z em seguida eu vou com o resultado da construção da minha imagem que está aqui nessa variável docker-app, eu vou criar mais um stage que vai ser o push da minha imagem. Então, eu vou colocar aqui também mais um stage. Certo? E vou colocar novamente aqui os steps no caso o steps vai ser novamente a execução de um script só que aí esse script vai ser diferente eu vou pegar e vou executar a parte de push da minha imagem deixa eu aumentar aqui o que eu fiz? eu falei óh docker com esse registro que é o registro do docker hub e aqui eu passo a minha credencial lá que eu armazenei no Jenkins, eu executo aqui, ó, baseado na imagem que eu construí, eu dou um docker push latest e um docker push com o build id, que foi o mesmo que eu construí aqui, certo? Então, beleza. Aqui eu fiz o processo de construção da minha imagem do post.

**[07:07]** Deixa eu colocar aqui também, post image. Certo. Então, aqui eu fiz o post da minha imagem. Deixa eu salvar aqui e vou fazer o commit. Alterando para construir a imagem. Certo, vou vir aqui e vou comitar. Beleza, agora eu posso rodar novamente a minha pipeline e vamos ver ele construindo aí a minha imagem docker vamos ver aqui o que que aconteceu vamos ver aqui o que que faltou linha 31 vamos ver aqui a execução do script.

**[08:07]** Deixa eu ver o que ele tem aqui de errado. Está faltando um script aqui. Está faltando uma chave aqui. Certo, certo. Correção. Vou botar aqui qualquer comentário. Opa. Subiu novamente E agora eu vou construir Novamente aqui Clicando em construir agora Aí vai começar a executar a pipeline Eu consigo ver aqui o console output.

**[09:10]** Agora ele está fazendo a construção. Pegou o código. Está fazendo o docker build. Agora ele está aqui o push. Vamos dar uma conferida, hubdocker.com. Aqui ó, minha API de produto.

**[10:04]** Se eu olhar aqui ó, ele pega a tag, que é o build ID, e pega o latest também, comentou agora há pouco. Então, beleza. Já fiz aqui o meu processo de CI. Agora, eu preciso fazer o meu processo de CD, que é a entrega dessa imagem lá no meu Kubernetes. Para isso, eu vou adicionar mais um stage. E esse stage eu vou adicionar lá no meu Jenkins file, vem aqui ó e adiciona aqui o stage de deploy e vou colocar o deploy kubernetes. Só que aqui eu tenho que fazer algumas alterações, porque no meu arquivo de manifesto do meu deployment eu utilizo aqui uma tag, eu já até subi aqui com a versão teste, foi a que a gente utilizou antes, mas aqui eu não posso fixar a tag, eu tenho que colocar aqui de uma forma que eu consiga parametrizar, então eu vou alterar para utilizar essa chave aqui, tag, dentro do meu deployment.

**[11:26]** Assim, eu consigo especificar qual tag eu vou utilizar. Eu volto lá no meu Jenkins file e aqui no meu deploy com Kubernetes, eu vou criar também um environment. Vou criar aqui um environment. environment criar aqui um environment esse environment eu vou definir a variável que eu vou utilizar no meu na minha tag lá do manifesto então vou botar aqui o meu tag version e vou setar a minha variável lá que vai ser também o buildid deixa eu até pegar aqui também ó buildid certo e vou colocar aqui os steps de entrega no kubernetes vou colocar aqui os meus steps e vou especificar aqui o meu script vou pegar o meu script aqui a minha colinha para poder explicar em seguida certo aqui o meu script, ok, aqui também, certo, então aqui eu tenho o meu script, o que eu estou fazendo aqui? estou adicionando a versão da tag certo estou aqui só imprimindo para ver se está

**[13:08]** correto lá o meu arquivo depois eu executo com o comando kubernetes deploy passando o kubiconfig e aqui nos configs eu configuro onde estão os meus arquivos. No caso, estou aqui na pasta K8S e eu estou mandando executar também na hierarquia, nas subpastas também. Então, beleza. Deixa eu colocar aqui engantado. Certo? Só que tem um detalhe. Nesse caso, eu preciso mudar também o meu agente porque aqui eu estou executando qualquer agente, qualquer agente pode executar os meus steps os meus stages e nesse caso que eu estou trabalhando no caso do deploy kubernetes isso não se aplica, por quê?

**[14:04]** porque eu preciso de um agente que seja o kubernetes que seja o cloud provider lá que eu configurei então eu preciso mudar aqui o meu agente eu Que no caso vai ser o Kubernetes. Vou botar aqui minúsculo. Passo aqui. E aqui no caso eu tenho que especificar o meu cloud. Vai ser o Kubernetes. Aqui eu vou colocar o nome que eu configurei lá no meu cloud. Se eu tivesse colocado prod. Colocar prod. Aqui homolog. Vou colocar colocar homolog e por aí vai então aqui eu vou utilizar o novamente lá a minha parte lá e agora eu tô disparando a parte lá em novamente vamos ver como é que vai acontecer aqui tá novamente lá, processo de build agora ele está conectando lá com o kubernetes, criando o pod e está executando. Se eu entrar lá no meu pod de entrega para poder executar os comandos

**[15:52]** de deploy, ele está criando ainda, vamos voltar lá para ver o que ele está fazendo, está falando que está offline ainda porque eu ainda estou criando esse pod, deixa ele começar, ah lá, tá fazendo o pull da imagem. Vamos ver como é que tá agora. Ah lá, tá executando. Então agora o pod tá executando a rotina lá. Imprimiu o resultado lá do meu manifesto. Beando agora está todo o depoimento vamos ver como é que ele está ainda está rodando E aí e a minha pai pela se eu olhar aqui no meu pode falar tá terminando o pode que executou a minha pai pela em e que tá criando aqui o da minha aplicação e é que pode novamente casa que olha tchau e aqui ó meu ip e se eu entrar aqui barra carregou minha aplicação aí ó, instalo beleza vamos fazer o seguinte agora eu vou mudar aqui a versão

**[17:32]** aqui está a versão 1 eu vou aqui o meu código, versão 2, aqui ó, Vou comitar. Versão 2. Beleza. Dispaga aqui novamente. novamente ele vai fazer todo o processo novamente inclusive aqui me mostra os estágios da execução anterior quanto tempo levou tudo onde é aqui, vai mostrando aqui o progresso e aqui ó finalizou vamos dar uma olhada aqui como é que ficou e aqui ó foi para versão 2 então eu consigo montar minha pipeline já trocando versão pegando lá do meu versionamento e com os stages corretos aqui, fazendo meu processo de CI e o meu processo

**[19:29]** de CD.

---

← [Criando a Pipeline](../m01-modulo-jenkins/dp08-m01-a07-criando-a-pipeline.md)
