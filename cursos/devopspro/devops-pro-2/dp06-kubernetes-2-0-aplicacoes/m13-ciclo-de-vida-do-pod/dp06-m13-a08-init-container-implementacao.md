---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ciclo de Vida do Pod"
aula: 8
titulo: "Init Container - Implementação"
duracao: "11:16"
status: transcrita
conteudo_id: 802
video_id: "448fd3aa-cd89-4492-b360-e3e368b23aff"
temas: []
---

# Init Container - Implementação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ciclo de Vida do Pod](dp06-m13-ciclo-de-vida-do-pod.md)

← [Init Container - Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a07-init-container-introducao.md) · [Init Container - Troubleshooting](../m13-ciclo-de-vida-do-pod/dp06-m13-a09-init-container-troubleshooting.md) →

## Conteúdo

Ambiente Inicial

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-color
spec:
  selector:
    matchLabels:
      app: web-color
  template:
    metadata:
      labels:
        app: web-color
    spec:
      containers:
      - name: web-color
        image: fabricioveronez/web-color:blue
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: web-color
spec:
  selector:
    app: web-color
  ports:
  - port: 80
    targetPort: 80
  type: LoadBalancer
```

 NGINX Init Container

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
spec:
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      initContainers:
      - name: start
        image: fabricioveronez/ubuntu-curl:v1
      containers:
      - name: nginx
        image: nginx
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: nginx
spec:
  selector:
    app: nginx
  ports:
  - port: 80
    targetPort: 80
    nodePort: 30000
  type: LoadBalancer
```

## Transcrição

**[00:00]** Bom, vamos lá. Vamos ver um exemplo prático aqui de uso do init container. Eu tenho aqui um cluster Kubernetes, certo? Rodando aqui com K3D. Você pode utilizar qualquer cluster Kubernetes. E eu vou abrir aqui o VS Code. Eu tenho aqui uma aplicação inicial. É a nossa aplicação WebColor, que a gente já utilizou aí atrás. E eu vou criar um exemplo que vai ser o seguinte eu quero criar um depósito de um enginex para pegar o html dessa aplicação aqui e persistir no enginex para rodar aí a mesma página aqui que eu tô rodando no recolor mas no meu outro pode com o enginex então para isso que que eu vou fazer aqui? Primeiro eu vou rodar esse cara. Eu vou pegar ele aqui e vou rodar.

**[00:46]** kubectl apply-f initial. E esse manifesto vai estar aí embaixo na plataforma. E eu vou fazer o seguinte. Eu vou criar um novo deployment aqui. Certo? .yaml. E no init container eu vou fazer um call para esse endpoint aqui do webcaller no caso eu vou fazer aqui com o service, eu vou acessar aqui pelo service e eu vou persistir esse resultado, esse download do HTML em um volume dentro do meu pod e eu vou compartilhar isso com o pode principal dessa forma a gente vai ver aqui a inicialização do container com o init container a inicialização nosso pode com o init container e também compartilhamento de filesystem vamos ver aqui na prática que o desenvolvimento vamos lá a primeira coisa eu vou criar aqui um deployment como eu sempre faço.

**[01:45]** Vou colocar aqui, deployment, utilizando aqui, eu vou botar o nome de Nginx, certo? Botar aqui Nginx, Nginx, Nginx, Nginx. E aqui eu vou colocar também a imagem do Nginx, certo? imagem do enginex certo esse essa estrutura aqui inicial eu vou colocar aí embaixo para você acompanhar junto comigo tá essa estrutura aqui beleza então vamos lá vou pegar aqui vou colocar aqui o service beleza aqui eu vou botar o app como Nginx. Aqui também. Opa. Botar aqui o nome de Nginx. Colocar aqui o app Nginx.

**[02:33]** Aqui também porta 80. E aqui a porta 80. Como eu disse, essa estrutura inicial eu vou deixar aí para você junto na plataforma. E agora eu vou aplicar esse cara. Kubectl apply-f deployment como eu tô rodando ele aqui com K3D e eu não fiz aqui o publish de porta eu vou fazer o seguinte eu vou utilizar aqui o port forward mesmo ok então kubectl port forward vou colocar aqui o nome do meu set barra de next e aí vou colocar aqui porta 8080 80 beleza vamos lá agora eu vou vir aqui e vou local roxo 8080 eu tô abrindo aqui o end next na como deveria estar realmente se comportando agora eu quero fazer o seguinte eu quero pegar aqui esse meu deployment e alterar para inicializar um container tem um container aqui de start que vai armazenar essa página do webcolor em um volume e mapear esse volume aqui no meu container principal então a primeira coisa que eu vou fazer aqui vai ser declarar um volume na que vai fazer o meu enginex-vol certo? meu enginex-vol e aí o tipo de volume que eu vou utilizar aqui vai ser o emptydir porque porque eu só quero compartilhar esse diretório entre os dois containers o init container e o meu container principal, para eu poder ter o arquivo ali e executar e disponibilizar pelo Nginx.

**[04:13]** Depois que o meu pod foi eliminado, não me preocupo com o conteúdo desse volume. Então, vai ser um empty dir mesmo. Eu vou botar aqui um size limit de 30 megas vou botar aqui um tamanho para ele de 30 megas é mais do que suficiente e eu já vou fazer o seguinte eu declarei aqui o volume eu já vou marcar ele aqui no meu container então eu vou executar aqui um volume mount vou declarar e vou colocar aqui o mount path que vai ser usr-share-enginex-html, certo? Vou colocar aqui nesse diretório. E aqui eu vou utilizar o meu volume engine ginex.vol. Então, já mapeei esse volume aqui no diretório, onde eu quero que o arquivo seja armazenado, o index.html.

**[05:13]** Dessa forma aqui, se eu executar agora esse cara, ele vai dar ruim, porque ele aparentemente vai dar ruim. Por quê? Porque eu não vou ter mais arquivo nenhum aqui. eu executar aqui deixa eu ver até aqui na clube ctr get pode na e está rodando aqui na deixa eu ver aqui o que vai rolar deixou executar aqui o que vai acontecer a lá e dá ruim porque eu não tenho arquivo index html nenhum botem num o volume mapeado no empty de não tem arquivo nenhum não vai funcionar então agora eu quero criar um init container aqui no meu pode pra ele pegar aqui o resultado de um cão aqui de uma chamada pra esse em de ponte do web cola para poder armazenar aqui ea gente vê a página rodando no meu Nginx aqui, de forma compartilhada com o volume.

**[06:13]** Então, aqui no spec, eu vou junto com o container declarar aqui o init container. E a declaração do container vai ser da mesma forma. Eu vou colocar aqui, eu vou chamar aqui de Ubuntu vou botar aqui de start tá botar aqui o nome dele de start vou definir a imagem como é a imagem Fabrício Veronese barra Ubuntu Cull que nada mais é do que uma imagem da distribuição Ubuntu com o CRO instalado, eu tenho aqui o Ubuntu com o CRO instalado para poder executar o comando e aqui eu vou simplesmente colocar o comando de inicialização que vai ser o comando, deixa eu colocar aqui como lista vai ser aqui o comando deixa eu pegar ele deixa eu colocar aqui como lista vai ser aqui o comando sh certo vou botar aqui o menos ser beleza e aqui eu vou colocar o comando que eu vou executar aqui o cão Lembrando que o cão aqui no meu caso eu vou executar ele internamente no Cluster Kubernetes, porque eu vou chamar na verdade essa aplicação aqui a webcolor.

**[07:30]** Então eu já coloco aqui web-color e eu vou botar aqui "-o", persistindo aqui o resultado no diretório barra app barra index.html certo então eu vou pegar o resultado dessa chamada e vou persistir aqui no barra app barra index.html acabou não eu tenho que fazer aqui a mesma coisa do volume mount mapear esse volume aqui que eu criei dentro desse container aqui, então vamos lá volume mount, certo? e aqui no caso eu vou botar o diretório barra app, mapeado, e o nome vai ser aqui o enginex, e aí vamos ver agora o que vai acontecer eu vou agora sair daqui e agora eu vou executar aqui dessa forma o cubictl apply menos f vou botar aqui o deploy e vou colocar aqui para ir logo em seguida executar o watch com o cubictl get pod para a gente ver o que vai acontecer executo opa que que aconteceu aqui vamos ver deu algum ruim aqui em relação ao init encher a aqui a minha imagem ou que algum ruim deixa eu ver o que que eu ver aqui e a botei imagem né na verdade aí imagina faz certo que dá certo agora sim aplico aqui a lá

**[09:17]** beleza olha só percebe que ele aqui ó ele vai executar o meu init. Ele está fazendo o processo de execução aqui, inicialização. Primeiro executou o init container e depois ele executou aqui o meu pod. Então, ele teve esse processo inicial. Se a gente ver aqui agora, ele tem que me mostrar lá o arquivo. Não mostrou por quê? Porque eu não fiz o portfólio de na fábrica vai certo que dá certo o bctl forte ford na botando aqui o serviço barra foi de nex que eu coloquei 80 80 80 beleza agora a eu tenho aqui a minha página é claro ele aqui no caso deu problema com conta do acento aqui tá fez o download aqui mas deu problema no encode na string mas aqui ó tá funcionando e você percebe que ele nem muda aqui na porque eu fiz a requisição e aí vai pegar o nome daquele servidor né no caso do pódio que processou naquele momento então agora você entendeu como é que funciona o init container ele vai ser aqui o container que vai ser executado antes dos containers do seu pod serem criados em um processo de inicialização é como se estivesse lá botando o pod para funcionar no tranco e é claro como aqui é uma lista eu posso colocar diversos containers para ser executado e não ser executados sequencialmente eu posso colocar aqui também inclusive ó isso se request resource limit é um container como se você tivesse declarando aqui também certo e novamente caso de problema que ele não vai

**[11:08]** inicializar a sua aplicação beleza é importante você tem isso aqui em mente também

---

← [Init Container - Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a07-init-container-introducao.md) · [Init Container - Troubleshooting](../m13-ciclo-de-vida-do-pod/dp06-m13-a09-init-container-troubleshooting.md) →
