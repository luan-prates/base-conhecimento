---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Estratégias Avançadas de Implantação"
aula: 9
titulo: "Sync Waves na Prática"
duracao: "10:52"
status: transcrita
conteudo_id: 1127
video_id: "a46ba6fa-045d-43b8-bc65-29a656f9d8eb"
temas: []
---

# Sync Waves na Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Estratégias Avançadas de Implantação](dp18-m05-estrategias-avancadas-de-implantacao.md)

← [Resource Hooks na Prática](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a08-resource-hooks-na-pratica.md) · [Introdução](../m06-argocd-cli/dp18-m06-a01-introducao.md) →

## Conteúdo

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: mongodb
spec:
  selector:
    matchLabels:
      app: mongodb
  template:
    metadata:
      labels:
        app: mongodb
    spec:
      containers:
        - name: mongodb
          image: mongo:5.0.0
          ports:
            - containerPort: 27017
          env:
            - name: MONGO_INITDB_ROOT_USERNAME
              value: mongouser
            - name: MONGO_INITDB_ROOT_PASSWORD
              value: mongopwd
---
apiVersion: v1
kind: Service
metadata:
  name: mongodb-service
spec:
  selector:
    app: mongodb
  ports:
    - port: 27017
      targetPort: 27017
  type: ClusterIP
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: movies
spec:
  selector:
    matchLabels:
      app: movies
  template:
    metadata:
      labels:
        app: movies
    spec:
      containers:
      - name: movies
        image: fabricioveronez/rotten-potatoes:v1
        ports:
          - containerPort: 5000
        env:
          - name: MONGODB_DB
            value: admin
          - name: MONGODB_HOST
            value: mongodb-service
          - name: MONGODB_PORT
            value: "27017"
          - name: MONGODB_USERNAME
            value: mongouser
          - name: MONGODB_PASSWORD
            value: mongopwd
---
apiVersion: v1
kind: Service
metadata:
  name: movies
spec:
  selector:
    app: movies
  ports:
  - port: 80
    targetPort: 5000
    nodePort: 30000
  type: LoadBalancer
```

## Transcrição

**[00:00]** Você já viu então como trabalhar com o Sync Phases, criando os hooks para executar qualquer ação, dependendo da fase que você está, no Pre-Sync, no Sync ou no Post-Sync. Agora, eu quero mostrar para você na prática como trabalhar com o Sync Wave, onde eu vou ter, na verdade, um controle sobre a ordem de criação dos meus recursos. E muitas vezes isso é extremamente necessário, porque você precisa que alguns objetos sejam criados antes de outros. E eu mostrei na introdução, no vídeo anterior, sobre as ordens de criações que o Argo CD faz por padrão. Está lá na documentação, está lá no link que eu deixei disponível.

**[00:47]** Mas, muitas vezes eu quero sincronizar, ter um controle dessa sincronização com elementos que são iguais e aquilo ali não vai me atender. E aí, como é que eu faço para ter esse controle de sincronização? Eu vou mostrar aqui para você. Mas, para a gente ver na prática isso funcionando eu vou utilizar aqui uma outra aplicação. Porque aqui seria simplesmente, beleza criar aqui o webcolor, o service e tudo mais. Mas não seria tão prático. Eu vou mostrar aqui um outro cenário. Então o que a gente vai fazer aqui? A gente vai, na verdade trabalhar com uma outra application. Vou criar uma outra application aqui para a gente vai fazer aqui? A gente vai, na verdade, trabalhar com uma outra application. Vou criar uma outra application aqui para a gente utilizar e também um outro projeto.

**[01:33]** Então, vamos criar aqui a outra application. Eu vou copiar aqui essa estrutura, porque vai ser praticamente igual. E eu vou botar aqui, app-ço web só pra gente ter aqui eles diferentes e aí eu vou colar aqui eu vou utilizar o mesmo project eu vou botar aqui o nome da application como review de filmes que aí eu vou utilizar aqui uma aplicação que é um review de filmes e aqui eu vou utilizar o mesmo repositório eu só vou mudar aqui de o path de K8s para review vou colocar aqui review e eu vou mudar aqui também o namespace vou botar review então você pode pegar a mesma application certo e só fazer essas alterações aqui ok e aí agora eu vou ter que alterar também o meu repositório colocando aqui na o diretório com o manifesto de depoia que da aplicação então eu vou colocar aqui botar aqui rev tem que ser o mesmo nome lá do path vou criar aqui o arquivo Opa fiz besteira botar aqui ó review certo agora eu vou colar aqui o conteúdo.

**[03:08]** E aí vamos entender aqui quais são os componentes que eu vou fazer de deploy. O primeiro é o deployment do MongoDB. Então eu vou rodar aqui o MongoDB no cluster Kubernetes. O segundo vai ser o service do meu MongoDB. Eu vou expor o MongoDB aqui para ser utilizado. O terceiro componente, o terceiro objeto, vai ser o deployment da minha aplicação web. Beleza? E aqui eu vou ter o service da minha aplicação web. Então, eu estou agora fazendo o deployment de um banco de dados MongoDB e também da aplicação que vai consumir ele. Fazendo dessa forma aqui, do jeito que está o deployment, eu não tenho controle sobre a criação desses objetos.

**[03:55]** E aí eu posso ter um problema. Por quê? O MongoDB pode ser criado antes da aplicação web. E aí como é que a aplicação vai popular e consultar as informações? Não dá certo, né? Então, eu preciso garantir que o MongoDB e o service aqui do MongoDB, eles vão ser criados antes. É aí que entra o SyncWave, porque aí eu consigo controlar a ordem dessas execuções. E aí como é que eu faço isso da mesma forma que eu fiz com o Hulk eu vou ter aqui uma a notation para adicionar aqui no meu objeto Então vamos lá vou botar aqui a notations certo e a notícia é claro que vai ser diferente, não vai ser a mesma. Eu vou colocar aqui, argo cd.argo proj.io barra syncwave.

**[04:55]** Dessa forma aqui. Opa, faz certo que dá certo. Barra, io barra syncwave. Dessa forma aqui. E aí, dois pontos. Eu vou colocar aqui agora a ordem que eu quero que ele execute. E como é que eu consigo controlar essa ordem? Eu vou colocar aqui um número, vou botar aqui, por exemplo, menos um, e quando o ArgoCd vai criar os meus objetos, ele pega aqui essa annotation, pega aqui os valores, e ele vai executando do menor para o maior. Certo? Então, ele sempre vai fazer a execução dessa forma, pegando do menor e indo para o maior. Então, se eu botar aqui "-1", e colocar aqui "-1", aqui menos um e colocar aqui menos um aqui na no meu service aqui do MongoDB que eu também tem que garantir que ele execute primeiro eu sei que esses dois vão ser criados primeiro a eu quero agora que a aplicação web e o service da aplicação web sejam criados depois que eu vou fazer eu vou botar um valor maior do que menos um posso botar aqui 0 fabrício posso colocar aqui é 0 e 1 na no mongol db posso botar no mundo de b0 e depois botar um aqui pode não tem problema o que você tem que fazer é garantir que a ordem vai ser executada do menor para o maior.

**[06:26]** Sabendo disso, você consegue ter o controle total sobre a criação dos seus objetos. Então eu venho aqui, Annotation, aqui a mesma coisa, certo? E aí eu vou vir aqui e vou subir esse cara. Vou adicionar aqui. Cube CTR. Apply. Ih, que Cube CTR? Vou fazer aqui o commit. Olha a minha cabeça doida. Vou vir aqui. Review de filmes. Aí eu vou subir. Olha a cabeça doida. Vamos lá. Agora sim, subir aqui. E aí agora sim, eu vou... Deixa eu vir aqui para a tela inicial. Eu vou vir aqui e vou executar.

**[07:14]** Cube CTL. Apply. Menos F. App. Review. Opa. Web. Web App. Certo? Executo aqui. Olha lá. Beleza. Olha lá. Ele vai... Opa. Caramba. Aqui. Ele vai começar a fazer a sincronização. Vamos ver aqui. Ele fazendo. Deixa eu ver aqui. Opa. Deu ruim. Deixa eu ver aqui o que aconteceu a a putz faz certo que dá certo né eu tenho que colocar aqui na verdade eu botei aqui o eu estou trabalhando com um número na mas na verdade aqui eu tenho que colocar é string certo então eu deletar aqui de novo.

**[08:09]** Deixa eu deletar aqui, delete. Beleza. Não vou cortar isso aqui do vídeo, porque, cara, é importante vocês verem esses erros. Aqui, vou botar aqui, na verdade, eu tenho que botar aspas porque é string. Ah, mas você está botando o número, beleza, mas aqui no YAML ele vai trabalhar com string. Então vem aqui, beleza, vou botar aqui, faz certo que dá certo, regra de ouro vamos lá aqui ó fiz o comitê e agora eu vou executar de novo deixou só voltar aqui pra tela de applications ok agora eu venho aqui executo e agora eu venho pra cá vamos ver aqui ó a lá ele cria primeiro o MongoDB Service. Olha lá.

**[09:05]** Está criando aqui o deploy. E você vê que ele espera o deploy estar pronto. Então, ele só vai criar a minha aplicação web quando o MongoDB estiver funcionando. E aí, eu consigo consultar o MongoDB, popular o MongoDB e utilizar a aplicação da forma correta. Então, com um pequeno ajuste, você vê que é um ajuste muito simples, especificando aqui o seu 5-Wave, colocando na ordem correta, você consegue fazer o deploy correto, eficiente da sua aplicação. Você não vai ter problema em relação ao uso da aplicação na e os estágios que são necessários para criar os objetos então aqui ó ele vai aqui já está populando que já está o hotend potatoes aí ó já tá aqui a minha aplicação funcionando garantindo que o banco de dados dados foi criado antes de rodar a aplicação.

**[10:09]** E aí eu sei que a aplicação não vai ter problema na hora de inicializar. Então é muito importante você entender o conceito do Sync Phase e do Sync Wave, que você vê que são pequenos ajustes, pequenas diferenças que você faz na hora de configurar o Argo CD, as suas applications, mas que vão fazer toda a diferença para a sua aplicação funcionar e se comportar da maneira correta. Então, pega esse capítulo, exercita, revisa, pega a sua aplicação, coloca para ser executada, troca as ordens, bota uma ordem que vai ter problema para você ver acontecendo, para você dominar esses conceitos.

---

← [Resource Hooks na Prática](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a08-resource-hooks-na-pratica.md) · [Introdução](../m06-argocd-cli/dp18-m06-a01-introducao.md) →
