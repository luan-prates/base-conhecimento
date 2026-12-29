---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 3
titulo: "Restart Policy"
duracao: "12:34"
status: transcrita
conteudo_id: 706
video_id: "cb327eef-5105-47bd-a0a6-a1c697976ffc"
temas: []
---

# Restart Policy

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Image Pull Policy](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a02-image-pull-policy.md) · [Command e args](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a04-command-e-args.md) →

## Conteúdo

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 1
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
        image: kubedevio/simulador-do-caos:v1
        ports:
        - containerPort: 3000
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  type: NodePort
  ports:
  - port: 80
    targetPort: 3000
    name: http
    protocol: TCP
    nodePort: 30000
```

## Transcrição

**[00:00]** Bom, agora a gente vai falar sobre um ponto importante, um primeiro passo aqui para garantir resiliência da nossa aplicação dentro do Kubernetes. Nós vamos falar sobre Restart Policy. O Restart Policy é uma regra que eu determino no meu pod para o que ele vai fazer caso um processo em algum container que esteja executando dentro dele seja encerrado. em algum container que esteja executando dentro dele seja encerrado, e aí eu posso colocar regras como, para ele sempre restartar o container não importa se a aplicação foi encerrada com sucesso ou não quando eu determino a wall ele sempre vai restartar o meu container, eu posso definir para ele só restartar só se foi encerrado com erro se a minha aplicação foi encerrado com erro, se a minha aplicação foi encerrada com erro ele vai lá e restarta, putz foi encerrada com sucesso já fiz ali o que eu tinha que fazer ele vai lá e não vai restartar ou eu posso especificar para ele nunca restartar e aí um ponto importante o restart policy eu especifico no pod e ele vai ser utilizado em todos os containers e na verdade o pod ele vai restartar o container e não pode o container individualmente então se eu tiver mais de um container lá e um só tiver dado erro ele vai restartar só esse cara isso é importante você tem mente certo vamos ver aqui na prática como funciona é eu tenho aqui um manifesto de um projeto aqui que eu utilizo para mostrar esses cenários de erro em aplicação que é aplicação simulador do caos vai estar aí embaixo na

**[01:42]** descrição do vídeo tanto o link do projeto o código desse projeto que é um projeto escrito em Node.js agora eu não lembro se ele é em Node.js ou TypeScript mas enfim é um desses dois e vai estar também aqui esse manifesto para você rodar aí no seu ambiente eu não vou fazer aqui do zero porque cara é um manifesto que a gente já fez aqui algumas vezes na estrutura é muito parecida depois simplão é com o serviço aqui expondo a aplicação no caso e roda aqui na porta 3000 e eu tenho aqui um cluster kubernetes simples também com o k3d pode ser no kind pode ser no k3d pode ser em qualquer cluster Kubernetes O importante é que você tenha aí o cluster Kubernetes O comportamento vai ser o mesmo, certo?

**[02:30]** Então aqui eu vou executar kubectl apply-f deploy No caso aí aqui já estava Então eu vou vir aqui, kubectl get pods E vamos ver qual é o restart policy que está nesse momento aqui nesse pod que eu tenho aqui rodando deixa eu pegar aqui e vou executar o kubectl describe pod executo ele vai mostrar aqui pra mim opa fiz errado né não describe não é k CTR Get pod Coloca aqui o nome Menos O e emble A gente vê aqui Agora sim, vai estar aqui Deixa eu ver aqui, cadê? Restart policy always E você percebe que aqui, ó A regra do restart policy É no nível do pod Aqui eu tenho o container E aqui eu tenho o restart policy Certo? Então aqui está como always, então o que vai acontecer? Eu vou pegar aqui e vou botar lado a lado o meu terminal e a minha aplicação aqui, o simulador do caos e eu vou executar aqui o watch para ele verificar aqui continuamente, executar continuamente aqui o comando então vou executar aqui o watch Kubectl Get pod e vou executar Beleza, ele está aqui executando Aí eu tenho aqui Eu tenho o nome do meu pod, tenho aqui O status, o journey e eu tenho a quantidade De restarts aqui do container E aí eu vou fazer o seguinte Eu vou encerrar a aplicação com sucesso Se eu encerrar, beleza vou encerrar aplicação com sucesso se eu encerrar beleza encerrou aqui ó ele matou aqui o meu container e criou aqui de novo tanto que agora

**[04:13]** ele tá aqui com restart um ele restartou uma vez esse container aqui ó eu encerrei a aplicação com sucesso como se eu tivesse executado o processo E ele encerrou ali, beleza Funcionou de boa Mas mesmo assim restartou E agora eu vou simular aqui com um erro Se eu executar de novo Olha lá, ele já diz, ó Deve um erro no meu pod Mas se a gente esperar um pouquinho Ele vai lá e vai restartar Daqui a pouquinho esse cara vai estar como ready de novo E aqui o restart vai estar com 2 Opa, deu ali um crash go back, beleza? São alguns status que a gente vai ver mais na frente Mas olha lá, ele já deu ali o restart como 2 E agora está tudo funcionando de novo Se eu olhar aqui, está tudo funcionando de novo Então, não importa se a aplicação foi encerrada com sucesso ou se foi encerrada com erro, ele vai restartar quando eu coloco o restart policy como always. Agora, vamos fazer o seguinte, eu vou parar aqui, vou voltar com o meu VS Code e eu vou alterar aqui no template aqui do meu pod para que ele utilize aqui o restart policy certo como onfail beleza e aí o que acontece ele já até mostra aqui um amarelo já até mostra aqui um alerta porque quando eu com o deployment ele só aceita restart policy como always já que o deployment ele vai gerenciar ali a execução dos meus pods na junto com o

**[05:54]** replica 7 vai garantir que eu tenho ali os meus pods sempre em execução eu só posso utilizar aqui o restart policy como always certo tanto que se eu aplicar aqui cadê CTR apply menos f deployment olha lá ele fala olha o deployment ele não suporta o onfail ele só suporta o always certo então eu vou Então eu vou fazer o seguinte. Eu vou deletar aqui. Para a gente conseguir alterar aqui. E eu vou fazer o seguinte. Eu vou pegar aqui. Esse metadata aqui. Vou recortar. Vou tirar esse template.

**[06:41]** E vou colocar aqui direto no spec. Vou botar aqui junto no spec, vou tirar esse carinha, certo? Vou botar aqui o label aqui, app web, para a gente não trabalhar com deployment direto, a gente trabalhar aqui com o pod. Ah, mas Fabrício, a gente vai aqui com o pod, ah mas Fabrício, a gente vai trabalhar com o naked pod aqui e tal, não tem problema aqui porque a gente vai fazer vai atender de boa, a gente não vai ter problema nenhum é que a gente só quer ver o restart aqui do container, eu não preciso de um gerenciador de pod nesse momento, um controlador para gerenciar aqui, isso aqui já vai me atender, então um gerenciador de pode é nesse momento um controlador para gerenciar que isso aqui já vai me atender então eu vou pegar aqui agora clube ctr a pai menos f deflame executa vai criar o pódio que eu vi aqui com o ctr e at pode estar rodando se eu atualizar beleza, agora a gente vai voltar aqui para o watch, certo?

**[07:48]** E vamos ver o que vai acontecer, no caso agora ele já está com o on fail, certo? Então, se eu executar aqui para ele encerrar a aplicação com um erro, clicar aqui, vamos ver o que que vai acontecer. Ah lá, ele foi e restartou. Restartou ele de boa. Se eu for aqui de novo, pá, ele vai lá e restarta de novo. Vai dar um erro, né? Beleza? Por enquanto, ah lá, minha aplicação vai tá fora, né? Que ele tá aqui recuperando, ele vai restartar, ele deu o erro, mas ele vai restartar assim como aconteceu antes beleza a beleza deu o restart Ok minha aplicação voltou a funcionar ficou aqui um tempinho fora mas voltou a funcionar eu não fiz nada não tive aqui intervenção nenhuma agora se eu encerrar aplicação com sucesso vamos ver o que que vai acontecer encerrei a lá ó ele entrou com status complete ou seja ele encerrou a execução ali do container beleza o meu o meu pode entrou aqui com status complete porque porque o meu pode ele foi encerrado com sucesso ele foi encerrado de uma forma que ele tinha que executou que tinha que executar e depois foi encerrado não teve erro nenhum e aí por conta dessa configuração aqui que eu fiz ele entende não beleza a aplicação funcionou como esperava mesmo agora vamos botar aqui o never vamos botar aqui para ele nunca restartar e aí eu vou aplicar de novo certo deixa eu ver aqui o que aconteceu deixa eu ver aqui

**[09:37]** o que aconteceu ah tá eu atualizei aqui no caso eu botei para atualizar o meu pod, mas no caso ele não vai atualizar, tem que deletar e depois aqui eu crio de novo, só porque eu não posso fazer o update ali no meu pod, eu não posso alterar o estado dele porque porque o pode ele não tem esse gerenciamento de alteração de versão não tem a escala habilidade não tem a resiliência eu não tenho um controlador aqui em cima por isso que ele deu esse erro é importante deixar isso não vou não vou cortar aqui no vídeo não quero que vocês vejam isso então é importante o papel do controlador do réplica 7 do deployment mas aqui ok rodou ele está como o never com restart policy never se eu executar aqui com erro ele vai lá e opa também não botei aqui o get pod ele deu erro e beleza ele encerrou com erro bota aqui o status de erro está aqui 45 segundos ele não vai voltar se eu quiser que ele volte eu vou ter que fazer de novo o delete e depois o apply, certo?

**[11:01]** e aí, executo kubectl get pod está aqui, e agora tá rodando se eu vir aqui agora também executar o ótimo cubicetl get pode ele vai ficar aqui constantemente na e seu encerrar aplicação com sucesso agora ele também não vai restartar ele vai entrar como completed e tudo certo então quando eu coloco o restart pos como never ele ou vai dar erro vai mostrar aqui o status de erro ou ele vai mostrar o completed ele não vai realmente estartar o meu container e você percebe na dessa forma que ele restarta o container, ele não vai restartar o pod.

**[11:47]** Tanto que a gente rodou aqui o naked pod, dessa forma aqui. Então, é importante você ter isso aqui muito bem definido, a política correta, certo? Lembrando que no deployment ele vai estar sempre como always, e aí você deve estar se perguntando, pô Fabrício, mas seimento ele vai estar sempre como always e aí você deve estar se perguntando por Fabrício mas se no depoimento ele tá sempre como always e eu não vou usar aqui o naked pod não vou criar o pod direto onde é que eu vou utilizar esse cara calma que a gente vai falar mais na frente sobre outras estratégias outros objetos de de deploy no Kubernetes e aí vai fazer sentido utilizar esse cara, beleza? Então, por enquanto, eu só quero que você entenda o restart policy, beleza? Então, vamos para o próximo.

---

← [Image Pull Policy](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a02-image-pull-policy.md) · [Command e args](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a04-command-e-args.md) →
