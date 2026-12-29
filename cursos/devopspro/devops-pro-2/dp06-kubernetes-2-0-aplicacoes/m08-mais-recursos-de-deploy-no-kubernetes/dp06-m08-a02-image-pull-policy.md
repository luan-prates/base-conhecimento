---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 2
titulo: "Image Pull Policy"
duracao: "19:21"
status: transcrita
conteudo_id: 705
video_id: "570f38e0-39be-41be-bbc1-a1e34771c6b7"
temas: []
---

# Image Pull Policy

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a01-introducao.md) · [Restart Policy](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a03-restart-policy.md) →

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
        image: kubedevio/web-color:latest
        ports:
        - containerPort: 80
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
    targetPort: 80
    name: http
    protocol: TCP
    nodePort: 30000
```

## Transcrição

**[00:00]** Bom, a primeira coisa que a gente vai falar aqui é sobre o Image Pool Policy. O que é Image Pool Policy? É a política de download, não, de pool da imagem de container que vai ser utilizada para criar o container. Você já sabe que todo container é criado a partir de uma imagem. E quando eu crio o meu container com o Docker, ele verifica se essa imagem se pare localmente para poder ser utilizada por conta do sistema de arquivo né e tudo mais você viu isso no curso de docker aqui no kubernetes acontece da mesma forma toda vez que eu especifico a criação de um pod através do meu deployment vai criar o replica set e tudo mais, o kubescheduler ele vai verificar a especificação do pod que eu quero criar, do que eu quero rodar no kubernetes, vai eleger qual nó que vai executar esse cara e dentro do nó vai acontecer todo o processo de verificar se a imagem está lá, fazer o pool da imagem para poder criar o container e executar o pod. É a mesma forma que eu executo um container com docker container run, mas a gente tem aí outros recursos no kubernetes.

**[01:16]** Mas a forma que eu executo é a mesma. Eu preciso da imagem para poder criar o container. O image pull policy é a política que eu vou implementar para baixar essa imagem. Eu tenho três políticas que eu posso utilizar. Eu posso definir que a minha política de pool policy para baixar a imagem pode ser always, ou seja, toda vez que eu for criar um container, que eu for criar ali o meu pod, eu vou baixar essa imagem novamente. E aí, se tiver alguma alteração, ele vai lá e pega essa alteração. Eu posso também definir que a política vai ser o if not present. Ou seja, caso não exista essa imagem no meu nó, eu vou baixar essa imagem. Caso já tenha, eu não vou fazer nada.

**[02:10]** Eu vou utilizar a imagem que já está lá. E o Never é para eu nunca pegar. Esse Never você acaba não utilizando tanto, porque você precisa inserir essas imagens previamente no Kubernetes. Aí você teria que colocar todas essas imagens dentro dos nós e tal não é tão prático assim os mais utilizados acaba sendo o always e o if not present então agora eu vou te mostrar isso mais na prática para você entender melhor certo eu aqui no caso eu tenho aqui um cluster kubernetes né kubectl get nodes eu pego aqui o meu cluster e eu só tenho um nó. Criei aqui com K3D, você pode criar com Kind, não tem problema nenhum. É só você ter aí um cluster Kubernetes, certo?

**[02:56]** E aqui, eu abrindo aqui o meu VS Code, eu tenho também já um manifesto pronto. Esse manifesto é igualzinho que a gente já fez para rodar a aplicação WebColor. Então, eu não vou te mostrar de novo, porque você já sabe como fazer aqui a criação de um deployment, criar aqui o service. No caso aqui, eu botei o NodePort, com a porta 30.000, mas de qualquer forma, esse manifesto vai estar aí embaixo na plataforma para você acompanhar aqui comigo. É só você copiar, colar e colocar aqui no seu editor e executar aqui junto. Certo? Então, eu vou fazer o seguinte. Eu vou executar aqui, kubectl apply-f deployment. Ele vai executar aqui.

**[03:42]** E se eu verificar aqui em kubectl describe pod no caso só tem um pod rodando ele vai mostrar aqui só esse não tem problema que é o que a gente acabou de criar mas se eu olhar aqui ele vai mostrando pra mim os eventos de criação e ele tem aqui o pool image, ou seja, ele vai pegar aqui a imagem. No caso, eu estou utilizando aqui a imagem em kubedev.io webcolor latest, ou seja, eu estou pegando a última versão da imagem. Novamente, não é uma boa prática fazer isso, colocar aqui a imagem latest, porque tem todo aquele lance de garantir da impotência, pode ser que atualize a versão ea minha aplicação tem um comportamento diferente e tudo mais não é uma boa prática mas porque eu quero te mostrar aqui do imã de poupou esse é faz todo o sentido de mostrar dessa forma então aqui ele já baixou a imagem eu roda aqui de novo a eleria aqui o container, ele start o container se eu vir aqui e executar localhost 30.000 tá lá funcionando na aplicação só tem uma réplica ok agora vamos entender aqui qual é a política que eu tô utilizando aqui por padrão eu utilizo sempre o always como é que eu sei disso só vir aqui ó clubectl get pods aqui o nome do meu pod eu vou pegar aqui clubectl get pod colocar aqui o nome menos o e amos certo se eu executar aqui aqui algum lugar, ele vai ter aqui, cadê?

**[05:26]** O image, aqui, image pool pods, always. Ou seja, toda vez que eu executar um pod, que eu criar um pod dentro do meu cluster Kubernetes, e ele for executado ali em um node, ele vai baixar a imagem, independente se essa imagem já existe no nó ou não vamos testar isso aqui? eu vou fazer o seguinte aqui eu tenho a aplicação rodando como o blue a minha imagem blue que o fundo é azul eu vou fazer o seguinte deixa eu pegar até aqui o nome da nossa imagem. Eu vou fazer o seguinte, docker pool e vou pegar aqui o green.

**[06:13]** Ou seja, eu estou baixando a imagem com o bidev webcolor green. Estou baixando aqui localmente. E aí eu vou fazer o seguinte, eu vou mudar a tag latest. Eu vou botar agora a tag latest como a green. E aí vamos ver o que vai acontecer. Eu vou pegar aqui, certo? E vou executar o docker tag, certo? E vou mudar aqui pra tag latest. Você pode fazer isso com uma imagem sua, você pode construir aqui o webcaller sem problema nenhum vou executar aqui, aqui no caso eu bote ó a tag latest que agora é a green e eu vou fazer o seguinte vou executar o docker 1 colocando aqui a tag latest na subindo esse cara. Eu vou fazer o seguinte, eu vou subir aqui, vamos verificar aqui, eu vou botar aqui o Hub Docker e a gente vai dar uma olhada no que vai acontecer. Você, novamente, você pode pegar essa imagem, mudar a tag, não tem problema nenhum, certo? Eu vou, inclusive, colocar aí embaixo o repositório do GitHub desse projeto caso você queira reconstruir colocar sua tag não tem problema eu vou colocar aqui o kubedev aqui o webcolor deixa eu ver aqui ó

**[07:57]** cadê aqui no caso não botei é push, faz certo que dá certo né, agora sim né, no caso dei o pull, no caso aqui eu vou ter que fazer de novo, vou ter que executar aqui o docker tag latest e agora aqui o push, por isso que não tinha funcionado, viajei, agora sim vamos ver vamos ver aqui foi agora o latest acabou de subir certo então agora o que vai acontecer se eu pegar agora esse pod aqui pegar aqui esse pod e deletar o que vai rolar eu deletando aqui ele esse pod ele por ser ter sido excluído réplica 7 ele vai criar um novo pode porque ele vai garantir ali a quantidade de podes em execução e como o ímãs de pulpo ele está como always que que ele vai fazer ele vai pegar essa imagem novamente então como eu criei aqui um crucho kubernetes com um nó só eu sei que esse cara ele vai ser executado no mesmo nó ou seja eu sei que aquela imagem ela tá aqui nesse nó eu tenho uma imagem latest lá webcolor latest aqui nesse cara só que o que vai acontecer ele vai pegar a imagem de novo porque que eu ia mas por pode citar como always então ele vai mudar aqui se eu atualizar aqui se eu ficar aqui atualizando em algum momento vai ficar verde e eu não mudei nada só botei a tag latest e aí ele vai pegar justamente a latency de novo que foi alterada.

**[09:45]** Então vamos lá, kubectl, delete pod, executo, ele deletou. Vamos ver aqui. Beleza. Agora deixa eu verificar de novo. No caso é get pod. Aí está terminando, já está rodando. Então se eu atualizar aqui Vamos ver, olha lá Está como verde Ele está aqui com o fundo verde Porque foi o que eu acabei de alterar Ou seja, ele pegou a imagem de novo Ele tinha a imagem já armazenada no nó Mas ele foi lá e pegou de novo Eu posso colocar aqui agora Por padrão ele vem de novo. Eu posso colocar aqui agora. Por padrão ele vem com always. Mas eu posso colocar aqui. Deixa eu pegar aqui.

**[10:32]** O image.pullport e se colocar if not present. Ou seja, ele só vai trocar. Ele só vai pegar a imagem de novo. Caso essa imagem não exista no nó. No caso, a gente sabe que ela já existe que está agora com o fundo verde mas agora eu vou fazer o seguinte eu vou fazer a mesma coisa só que agora com o fundo azul vou pegar aqui o blue na cubicete docker image pool e vou pegar lá a imagem blue executo, ele vai pegar lá a imagem no caso já tinha aqui né, então agora eu vou fazer o seguinte, docker tag, passando aqui o blue e vou colocar agora como latest troquei aqui e vou subir agora essa imagem.

**[11:27]** Vou botar aqui com o docker push. Opa. Botando aqui a tag latest. Opa. Fiz besteira. Faz certo que dá certo. Latest. Beleza. Vai subir a imagem de novo. Se eu olhar aqui. Cadê? Vamos lá. Está aqui. vai subir a imagem de novo se eu olhar aqui cadê vamos lá tá aqui, ó ele já subiu alguns minutos atrás certo? e agora eu vou fazer o seguinte esse cara agora tá com a imagem blue, só pra gente ter certeza, tá? Só pra gente ter certeza disso eu vou fazer o seguinte eu vou executar aqui ó a doc container run menos é a p eu vou botar aqui 81 81 é 80 e aí eu vou colocar aqui na web color latest certo ele vai rod vai rodar, ih, esqueci de botar o "-d", mas não tem problema, né?

**[12:27]** não tem problema, eu vou colocar aqui deixa eu abrir aqui opa, local local host 80, ah não é 81, 81 tá lá, ó, é o fundo azul, então a latest agora é azul. Vamos, então, agora matar o nosso pod. De novo. Kubectl get pod. Está aqui. Vou pegar aqui e vou executar. Kubectl delete pod. E aí, eu vou fazer aqui agora o seguinte já vou juntar aqui com o watch para pegar aqui as informações do pod novo ctr get pod executo opa esqueci de botar o nome aqui do pod pode, né? Faz certo, dá certo. Show, ó lá, ele deletou. Ele tá agora, ó, criando de novo e, cara, deletou, né?

**[13:30]** Deletou e eu tenho agora um rodando. Então, como tá if not present, né? Que é, ou seja, ele só vai pegar a imagem A imagem não exista Já no meu Node Olha lá Azul Ah rapaz Por que isso aconteceu Porque eu não botei aqui Eu não apliquei o ImagePoolPolicy Se eu vir aqui Cadê Vamos lá CubCTL GetPod Menos O YAML Cadê? Vamos lá. Cube CTR. Get pod. Menos O. E emul. Cadê? Cadê? Cadê? Cadê?

**[14:19]** Aqui. Ah, não. Cadê? Ué. Ah, tá aqui, ó. Image pool policy always. Então, putz, não ia funcionar. Mas não tem problema. Vamos fazer de novo aqui. Kubectl apply-f. Deploy. Ok. Não tem problema. Faz certo, dá certo, né? Vamos lá. Vamos ver o que vai acontecer aqui agora. Se a gente olhar aqui. Ah, agora sim, ó. If not present. Então agora ele vai funcionar. Então vamos fazer o seguinte. Vamos testar aqui de novo. Agora. Já que ele está aqui com o azul. E está com o blue. Vamos fazer agora o mesmo processo. Com o green. Docker tag. Ah não. Vou botar aqui. Docker.

**[15:04]** IMAGES. Aí aí sim eu pego aqui, beleza, docker tag, agora vamos ver aqui a imagem, aqui o green e o latest estão iguais, aqui o blue diferente, então agora eu vou executar o doc push, para subir aqui o latest, certo? Ok. Agora eu venho aqui para verificar se mudou. Deixa eu ver aqui. Aqui, ó.

**[15:57]** Mudou, foi três minutos atrás. E agora eu vou fazer o seguinte. Eu vou executar de novo aqui local a gente vê a cade o docker container run beleza eu vou deixar aqui sem o menos de deus também que a gente depois vai matar ele ok aqui no caso está com a 3000 localhost 81 81 tá lá ó agora tá com verde exclusão certo e eu vou voltar aqui o bictr opa o bictr get pode falar e tá processando aqui tá terminando né e já tem aqui um em execução. Então, agora, ele não vai mudar pro verde, né?

**[17:10]** Ele tá no azul aqui, né? Se eu atualizar, ele não pode ir pro verde, mesmo o verde sendo agora o latest, porque eu botei o if not present, certo? Se eu atualizar aqui, ó, ó lá, ó a lá eu posso fazer aqui à vontade que ele não vai atualizar porque porque dentro do meu nó eu já tinha imagem leite a mais tarde atualizada não é a atual beleza mas ele já existe lá certo então é assim que funciona o ímã. Como eu disse, eu posso usar aqui o Never, mas o Never eu teria que colocar a imagem em todos os nós e tal. Não é muito prático em relação a isso. Pode ser que você queira colocar se você estiver rodando no ambiente on-premise e por questões de segurança, mas tem outras formas de você garantir segurança da imagem.

**[18:01]** A gente vai falar mais sobre isso. Então, eu nem recomendo que você utilize muito o neve certo bom então você já percebe aqui é como funciona na o ciclo de criação ali do meu pode pelo menos esse ciclo inicial onde eu pego a imagem verifica se está no nosso não tiver ele vai verificar dependendo da política ele vai baixar novamente. O que eu recomendo para você? Primeira coisa é, cara, não utilizar isso aqui. Esse carinha aqui, usar o latest, não faça isso, não utilize, certo? E o que eu recomendo fora isso? Utilize o always por padrão mas o always ele vai fazer com que você baixa a imagem o tempo todo então pode fazer sentido você colocar aqui o if not present eu recomendo que você coloque o if not present tá mas você tem que garantir que você não vai mudar a tag da imagem. Você vai sempre, que você criar uma imagem nova, você vai incrementar, você vai mudar e vai ter que atualizar a imagem no seu manifesto.

**[19:14]** Não utilizem o latest. Bom, legal. Então, vamos passar aqui para o próximo tópico.

---

← [Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a01-introducao.md) · [Restart Policy](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a03-restart-policy.md) →
