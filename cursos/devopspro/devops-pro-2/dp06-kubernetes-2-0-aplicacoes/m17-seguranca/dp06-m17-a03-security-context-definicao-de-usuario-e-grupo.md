---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 3
titulo: "Security Context - Definição de usuário e grupo"
duracao: "14:08"
status: transcrita
conteudo_id: 854
video_id: "c6ab71bc-c92e-42c0-9bea-2e5ea7bae3bd"
temas: []
---

# Security Context - Definição de usuário e grupo

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Security Context - Introdução](../m17-seguranca/dp06-m17-a02-security-context-introducao.md) · [Security Context - Tratando volume e File System](../m17-seguranca/dp06-m17-a04-security-context-tratando-volume-e-file-system.md) →

## Conteúdo

Manifesto Inicial

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: fabricioveronez/conversao-temperatura:v1
        ports:
        - containerPort: 8080
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 8080
  type: LoadBalancer
```

## Transcrição

**[00:00]** Bom, então vamos lá. Vamos começar aqui a trabalhar com o Security Context. Eu tenho aqui no meu VSCode, no meu diretório, um arquivo de manifesto da nossa aplicação conversão temperatura. A gente já utilizou aqui várias vezes. O manifesto vai estar aí embaixo na plataforma. E aqui, no caso, eu tenho um cluster Kubernetes que eu estou utilizando aqui, que é o K3D. que eu estou utilizando aqui é que é o K3D, kubectl, get nodes, faz certo que dá certo, está aqui, estou utilizando o K3D. De novo, você pode usar qualquer cluster Kubernetes, não tem problema nenhum. Eu quero te mostrar aqui com o K3D para você ver que você não precisa criar em um ambiente de cloud, não precisa virtualizar, nada disso. Utilizando o K3D você vai conseguir fazer numa boa então eu já vou ver aqui ó vou executar o kubectl apply menos f opa menos f né faz certo que dá certo para gente aplicar aqui o deploy né e pegando aqui o getall para gente ver aqui se a aplicação já tá rodando não tá rodando ainda né né? Demora aqui um pouquinho pra aplicação subir, né? Ela tá fazendo todo aquele processo de pegar a imagem, executar no, melhor, ser endereçada pro worker node, baixar a imagem, criar ali o container, gerenciar o pod, todo esse processo que a gente já sabe que é o ciclo de vida aqui do pod.

**[01:25]** Então, vamos ver aqui. Agora ele já está rodando. Se eu vir aqui na localhost 30.000, a aplicação já está funcionando aqui. Mas, beleza. Vamos ver agora dentro do container, dentro do container conversão temperatura, como é que esse cara está sendo executado? Se eu vir aqui e executar o kubectl get pod, primeiro, para a gente pegar aqui o nome do pod, e eu vou entrar em modo interativo, vou habilitar o terminal ali dentro do container conversão temperatura que está sendo executado nesse pod. São temperaturas que estão sendo executadas nesse pod. Kubectl exec-it. Pegar aqui o nome do meu pod. E colocar aqui o barra bin barra bash.

**[02:12]** Certo? Olha lá. Estou com o meu terminal agora habilitado. E de cara a gente já vê que eu estou executando esse car como root. Se eu vir aqui, eu já estou executando ele como root. Se eu botar aqui eu botar aqui o eu consigo ver que eu sou o mas se eu verificar aqui no arquivo barra é PC password que é né? Eu consigo ver todos os usuários aqui desse desse meu né? Quais são os usuários que eu tenho criados aqui e eu tenho aqui ó usuário Node que tem como user id é 1000 e também o group id 1000 né ele tem aqui o barra home barra Node como diretório home e aí utiliza por padrão aqui o batch, certo? Então eu tenho aqui um usuário que eu poderia estar utilizando, mas não estou usando por quê? Porque lá na construção da minha imagem eu não defini o user node, então eu acabei não fazendo isso, claro que eu fiz aqui de propósito para vocês verem aqui, mas cara, eu não quero alterar ali a minha imagem para executar aqui no meu cluster kubernetes que que eu posso fazer eu posso definir o security context aqui para fazer com que a minha aplicação não meu container seja executado com outro usuário além do root é e para isso eu vou definir o security context e para definir o security context. E para definir o security context, eu vou fazer isso, eu posso fazer isso, na verdade, de duas formas. Eu posso definir a nível de pod e a nível de container.

**[03:53]** Eu vou mostrar aqui para você os dois, mas vamos ver aqui primeiro a nível de pod, onde ele vai pegar todos os pods, todos os containers que estão sendo executados aqui no meu pod. Então, aqui no mesmo nível do container, eu vou colocar security context, certo? E eu vou definir aqui os parâmetros, ó, eu tenho o run as non root, onde eu defino que eu não quero que ele execute como root, né? Eu posso definir isso aqui e eu posso definir também aqui, o run as user e aí eu vou passar o user id, certo? E aqui eu vou botar o, eu vou botar aqui até diferente, eu vou botar aqui 2000 e eu posso colocar aqui também o run as group, também o run as group para botar o id do grupo de usuário e aí eu vou botar aqui sei lá 3.000 certo e aí que que eu vou fazer aqui vou aplicar esse cara de novo é claro que ele vai trocar aqui tudo de novo para mim aí vai criar aqui um outro pode executa que ele vai entrar aqui na configuração vai recriar aqui para mim, ele vai criar outro pod, já que eu alterei o template do pod lá do deployment, se eu vir aqui, kubectl get pod, está aqui criando ainda, daqui a pouco ele vai, vou ficar em status learning, demora aqui um pouquinho, ainda mais que eu botei vários nós, então provavelmente ele está executando ali em um outro nó.

**[05:26]** Vamos ver. Já está em execução. O outro já está sendo eliminado. Agora vamos ver aqui o que está acontecendo. Como é que está sendo a execução agora no meu container atual, dentro do meu pod. kubectl exec-it. Coloco aqui o id do meu pod e eu vou colocar aqui o barra bin barra bash para habilitar o terminal de novo aqui ó olha só que legal ele já bota aqui ó I have no name não não tem o nome né porque que eu defini um id de usuário e um id de grupo que não existe lá no meu arquivo etc pswd, como seria password? Eu acabo as vezes falando password, mas é o p-a-s-s-w-d, certo?

**[06:14]** Eu não tenho esse cara cadastrado lá, mas eu forcei para executar com esse user ID e com o group ID. Se eu colocar aqui o who-m-i, ele vai falar, cara, eu não consegui encontrar um nome para o user id 2000, ele não tem esse cara cadastrado, então você vê que eu posso especificar qualquer user id, qualquer user id aqui vai funcionar, vai funcionar se eu quiser também eu posso ver aqui agora e colocar aqui o mil que é o id do usuário node e aí o comportamento vai ser diferente porque eu vou estar trabalhando com o usuário que ele está cadastrado lá dentro da minha imagem que ele foi criado ali dentro da minha imagem então deixa ele terminar aqui ó beleza ele tá criando aqui de novo não processo novamente ele pode estar executando em um outro nó e aí tá demorando aqui um pouquinho mas vamos ver eu não vou cortar aqui o vídeo que ele é bem rapidinho leva só alguns segundos poderia ter colocado o watch aqui mas não tem problema botar aqui o get pod já está rodando beleza eu vou pegar aqui o id do meu pod kubectl exec-it coloca aqui barra bin barra bash executo beleza ao eu já tô aqui com usuário no se eu vir aqui é mais tá lá o usuário no então simplesmente alterando aqui o security context eu mudei o usuário dentro do meu

**[08:00]** container então não precisei alterar lá a imagem inicial, a imagem da minha aplicação. É claro que o ideal é que você faça isso direto na sua imagem, principalmente porque você vai conseguir trabalhar com o usuário cadastrado dentro da imagem, não trabalhar com o usuário ali simplesmente com o ID. Mas também é importante o seguinte, pode ser que você alterando aqui o Security Context a sua aplicação não funcione, porque se você não tiver o usuário cadastrado corretamente na imagem com as permissões corretas nos arquivos, porque você simplesmente trocar aqui o usuário pode fazer com que esse usuário que você está especificando não tenha permissão para acessar um arquivo específico da sua aplicação, principalmente quando a gente fala em usuário root e a sua aplicação quebrar, ter problema ali na hora de executar. Então o ideal é que você faça alteração na imagem e confirme aqui configurando o security context. Bom, a gente viu aqui como trabalhar a nível de pod, trabalhando aqui com o pod diretamente definindo aqui o usuário, tanto no container web e também em outro que eu vou colocar aqui.

**[09:16]** Deixa eu ver aqui, por exemplo, eu vou botar aqui, por exemplo, um outro container, certo? E aí eu vou botar qualquer container, eu vou botar aqui um um enginex da vida tá e aí eu vou colocar aqui também o enginex vou botar aqui a porta 80 mas não vai fazer diferença porque a gente não vai acessar esse cara então eu vou vir aqui e vou executar aqui ó deixou sair certo e eu vou executar aqui ó. Kubectl apply-f deployment. Esse cara aqui, ele vai ser atualizado. Beleza? E aí, vamos ver o que vai acontecer aqui, ó. Eu vou executar Kubectl get pod. Agora ele está executando aqui os dois.

**[10:03]** Ué, teve uma quebra aqui, o que aconteceu? Deixa eu ver, provavelmente deu algum erro aqui em relação ao usuário, deixa eu ver aqui, provavelmente porque o usuário está como não root, vamos verificar aqui, obctr, logs, aí está vendo, olha o exemplo que eu digo, .tr logs aí tá vendo olha o exemplo que eu digo em relação a em relação aqui ao uso do usuário root deixa eu ver aqui default containing web out of web beleza olha o que que h dando ruim vamos ver aqui o que aconteceu logs vamos botar aqui container enginex aqui, ele deu permissão negada falando, cara, eu preciso aqui ter um super usuário então aqui, eu acabo tendo problema de permissionamento exatamente o que eu falei.

**[11:06]** Quando eu coloco assim a nível de pod, nesse caso, eu acabo tendo problema por quê? Porque o Nginx aqui, especificamente, ele precisa do usuário root. Então, aqui, eu vou fazer o seguinte. Eu vou pegar aqui essa estrutura do security context. vou pegar aqui essa estrutura do security context e ao invés de colocar aqui eu vou colocar aqui dentro do meu container web. Coloco aqui, é claro que eu vou ter um problema aqui de segurança, porque o Nginx está sendo executado como usuário root, mas eu consigo rodar aqui a minha aplicação. usuário root mas eu consigo rodar aqui a minha aplicação deixa eu aplicar aqui ó mctr apply beleza mctr get pods olha lá ele tá criando aqui agora esse aqui não vai ter problema deixa ele terminar vamos lá deixa eu rodar ele aqui get pods pods, beleza, olha lá, está aqui, está terminando, aqui no caso ele está aqui criando, vamos ver, vamos ver aqui, eu cismo em não colocar o watch para ser executado, mas beleza, não tem problema, vamos lá, deixa eu botar aqui o watch aí agora só pra brincar comigo ele vai aparecer logo de cara vamos lá aí eu falei então então beleza deixa eu ver aqui o bctl get pod coloco aqui o id vamos ver como ctrEC menos IT aqui eu vou ter que passar além do nome do meu do meu

**[12:51]** pode eu tenho que passar aqui o container também que no caso eu vou botar aqui web primeiro tá eu vou botar aqui o barra bin barra bash eu tenho que habilitar o terminal em algum container, executo, aí beleza, estou aqui, usuário, Node, se eu vir aqui, 1MI, beleza, estou com o usuário Node. Agora, se eu vir aqui no Nginx, você vai ver que eu vou estar com outro usuário, eu estou com o usuário root. Então, quando a gente trabalha com Security com security context eu posso fazer tanto a nível de pod quanto a nível de container e é importante você entender que se você não fizer essa alteração direto na imagem adicionar usuário especificar o usuário dentro da imagem acaba que você pode ter problemas como aconteceu aqui com o nginx então cara, você pode trocar o usuário direto aqui, mas é uma boa prática você fazer alteração direto lá no container e simplesmente definir aqui o mesmo user id e o mesmo id do usuário só para deixar fixo aqui também, certo? Então, cara, toma esses cuidados quando estiver utilizando o security context para setar o usuário.

---

← [Security Context - Introdução](../m17-seguranca/dp06-m17-a02-security-context-introducao.md) · [Security Context - Tratando volume e File System](../m17-seguranca/dp06-m17-a04-security-context-tratando-volume-e-file-system.md) →
