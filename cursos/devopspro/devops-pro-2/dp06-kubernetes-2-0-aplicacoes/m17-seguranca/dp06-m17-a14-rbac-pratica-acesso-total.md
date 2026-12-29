---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 14
titulo: "RBAC - Prática (Acesso total)"
duracao: "12:06"
status: transcrita
conteudo_id: 865
video_id: "fbeb3ea5-a3f4-49b6-8435-89c880f44da0"
temas: []
---

# RBAC - Prática (Acesso total)

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [RBAC - Prática Kube-Board](../m17-seguranca/dp06-m17-a13-rbac-pratica-kube-board.md) · [RBAC - Prática (Restringindo acesso)](../m17-seguranca/dp06-m17-a15-rbac-pratica-restringindo-acesso.md) →

## Conteúdo

Manifesto

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: kube-board
spec:
  selector:
    matchLabels:
      app: kube-board
  template:
    metadata:
      labels:
        app: kube-board
    spec:
      containers:
      - name: kube-board
        image: fabricioveronez/kube-board
        resources:
          limits:
            memory: "128Mi"
            cpu: "500m"
        ports:
        - containerPort: 3000
---
# service.yaml
apiVersion: v1
kind: Service
metadata:
  name: kube-board
spec:
  selector:
    app: kube-board
  ports:
  - port: 80
    nodePort: 30000
    targetPort: 3000
  type: NodePort
```

## Transcrição

**[00:00]** Então vamos lá, vamos começar aqui a trabalhar nesse projeto para a gente adicionar o service account e o RBAC. Então eu vou abrir aqui de novo o VS Code e aqui no meu manifesto eu vou fazer o seguinte, eu vou adicionar aqui, deixa eu colocar aqui o meu novo manifesto aqui em cima, onde eu vou criar o service account. manifesto aqui em cima onde eu vou criar o serviço account então vou inserir aqui a payeversion vou botar aqui o v1 vou botar aqui o kind como service account e vou colocar aqui o metadata especificando aqui o name e aí eu coloco aqui cubboard certo beleza criado aqui o meu service account é claro eu tenho que colocar o service account aqui também no meu no meu manifesto então vou botar aqui o service account name e aí eu coloco aqui o cubboard beleza botar aqui o cubboard e agora vamos executar aqui o que vai rolar o ctr apply opa apply-f deployment executo aqui ele vai criar aqui no caso criou o cst account configurou aqui o deployment se eu executar o ctr get pod aqui ele já até tá em execução aqui de novo vamos ver o que que vai acontecer aqui com a aplicação volto aqui para ela tá aqui beleza inicial se eu clicar aqui de novo vai continuar dando erro porque porque eu não dei ainda as permissões eu criei um novo account, mas ele não tem permissão de nada. Então, não vai funcionar.

**[01:45]** Então, agora, vamos criar aqui o nosso cluster role e a nossa role. Vamos brincar aqui com os dois e ver como é que eles funcionam aqui na prática. Então, o que eu vou fazer? Eu vou criar aqui as minhas roles e minhas coisas de Rolos aqui mesmo nesse manifesto aqui tá você pode colocar separado você pode colocar em outro arquivo não tem problema mas aqui para ficar mais prático eu vou colocar tudo no mesmo lugar certo então para criar uma cluster role eu vou começar com a que você rolou primeiro eu vou fazer a mesma estrutura que a gente trabalhou de manifesto até agora, vou colocar aqui o API version e aí o API version dele é bem extenso então cuidado, rbac ponto authorization ponto k8s ponto io barra v1, sempre confere aqui direitinho .k8s.io .k8s.io .k8s.io .k8s.io resources opa, resources certo? Você consegue ver aqui, deixa eu até botar um grep aqui para ficar melhor, botar aqui um grep "-i cluster-hole", para ele não trabalhar, não levar em consideração só o minúsculo, levar em consideração maiúsculo e minúsculo beleza aqui ó aí eu tenho aqui certinho RBAC, authorization, k8s.io v1 é importante sempre dar uma conferida ali

**[03:30]** colar aqui tá certinho beleza então agora vou colocar aqui o kind que vai ser o cluster role opa botei aqui separado cluster role vou botar aqui o metadata metadata botando aqui o name como vou botar aqui full access tá vou botar aqui full access beleza e agora eu não vou colocar aqui o spec o cluster role ele também não tem aqui o spec, eu vou botar aqui na verdade as rules que vão ser as regras que eu vou especificar aqui de acesso, quem tiver acesso, quem tiver vinculado a essa role, o que vai conseguir fazer no meu cluster Kubernetes, quais os acessos que vão ter, o usuário ou o o service account eu vou criar aqui a minha primeira role e aí eu vou colocar aqui em API Groups certo e aí eu vou estar eu posso estar dessa forma aqui ou eu posso estar aqui com o formato mais de Array certo e aqui eu vou fazer o seguinte eu vou botar um full access eu vou botar aqui cara tem acesso a todos os API Groups aqui certo e seguinte eu vou botar um full access eu vou botar aqui cara tem acesso a todos os api groups aqui certo e aí eu vou botar também os resources e aí mesma coisa como é full access eu vou dar acesso total colocando aqui o nome aqui dos recursos ou melhor botando aqui um asterisco pra listar todos os recursos e aqui o eu também vou colocar aqui que vai ter full access. Pô Fabio, cê tá dando acesso

**[05:12]** total? Tô dando acesso total. Que eu quero mostrar pra você primeiro funcionando aqui com todos os acessos e depois a gente vai começar a dar uma cortada aqui, a gente vai dar uma limada, certo só isso na definida que o ipi grupos os instantes o verde se aqui que eu vou fazer é seu criar aqui dessa forma vou pegar aqui e executar de novo a cubic tl a pai menos fb foi mente eu vou criar que a minha cluster role, se eu executar aqui, Kubectl get cluster role, eu vou ver aqui, inclusive, várias outras cluster roles, que já tem por padrão aqui do Kubernetes, ligados a certificado, ligados a controladores e por aí vai.

**[06:02]** E eu vou ter aqui também, cadê o meu full access cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê caramba não estou visualizando aqui vamos ver aqui cadê system local aqui ó bem na cara né tá aqui o nosso full access então ele já tá criado aqui mas vamos ver o que que vai acontecer se eu rodar aqui e atualizar lá não acontece nada porque porque eu criei a role não melhor criei aqui a cluster role mas eu não vinculei ao meu serviço account e eu tenho que fazer isso fazendo como eu tenho que utilizar o clusterinding, então eu tenho que criar aqui esse outro objeto que eu vou fazer aqui da mesma forma com APIVersion, colocando aqui, no caso o APIVersion é o mesmo, então já coloco aqui pode visualizar lá no API Resource, não tem problema nenhum e aí eu vou criar aqui o objeto com o kind vou especificar o objeto, vai ser um cluster role binding, certo?

**[07:29]** E aqui eu vou colocar a metadata, colocando aqui o name, o nome da minha cluster role bind, e aí eu vou colocarar aqui dessa forma e aí eu vou botar aqui a declaração dos meus subjetos o que é o subjeto é qual é o sujeito na quais são os usuários aqui no caso vai ser um certo acalte o um usuário, ou um grupo de usuários, que eu vou vincular esse cluster role que eu vou linkar. Quem que eu vou linkar essas regras? Então eu posso ter aqui uma porrada de subjetos. Eu posso ter um service account, eu posso ter um user, eu posso ter um grupo, eu posso ter mais de um service account.

**[08:28]** Todos os sujeitos, todo mundo que vai ter acesso a essas roles que eu quero linkar, que eu quero fazer o bind, eu vou colocar aqui em subjetos. Então, eu tenho sempre que colocar aqui o kind, que aqui no nosso caso é um service account, certo? E eu coloco aqui o kind, que aqui no nosso caso é um service account, certo certo como eu tô trabalhando com cluster role binding eu tenho que também colocar aqui o namespace que esse service account pertence né porque beleza o cluster role binding ele pega o cluster inteiro mas o service account ele é vinculado por namespace, o service account ele é namespace, então eu tenho que colocar o né? Qual é o tipo de objeto, o nome, que no caso vai ser o e aqui o que vai ser no caso aqui o que é o que a gente tá usando nesse momento, certo? Beleza, botei aqui o meu lembrando, eu posso ter vários posso botar mais certos acounts aqui mais usuários e mais grupos de usuários e aqui eu vou botar o role ref né que vai aqui eu vou dizer quais são os cluster roles que eu vou vincular aqui a esses sujeitos aqui usuários, CX Account por aí vai. Então aqui é primeiro eu vou

**[10:08]** botar o API Group posso colocar aqui o mesmo né cadê o API Group o kind eu vou botar um cluster role certo e o nome da minha cluster role vai ser aqui o full access dessa forma aqui então agora eu fiz o bind eu criei a cola entre esses aqui no caso não tem um v1 certo beleza o v1 aqui não entra mas o que que eu fiz aqui é eu criei essa cola entre o cluster role e o meu service account toda vez que eu crio uma role quero vincular a um usuário seja ele service account ou user eu vou fazer aqui dessa forma utilizando o cluster role bind ou role bind caso esteja utilizando uma role certo então beleza eu vou fazer o seguinte o bctr a pai menos f de poema mente a ele carregou aqui tudo já criou aqui o curso e também e agora se eu atualizar a ele funciona diferente do certo esse account quando eu coloco o service account, eu não preciso criar novamente o meu pod, quando eu altero o service account aqui, quando eu coloco aqui o role e a role bind no service account, se ele já tiver declarado no pod, porque eu não preciso mudar o service account, ele já está lá no meu pod, eu só estou mudando as permissões. E aí ele começa a ter acesso aqui.

**[11:46]** Então agora ele começa a funcionar aqui, estando todos os objetos, inclusive aqui os que não existem. Então esse aqui é o full access. Agora no próximo vídeo vamos refinar mais e ver como eu posso limitar as permissões de acesso.

---

← [RBAC - Prática Kube-Board](../m17-seguranca/dp06-m17-a13-rbac-pratica-kube-board.md) · [RBAC - Prática (Restringindo acesso)](../m17-seguranca/dp06-m17-a15-rbac-pratica-restringindo-acesso.md) →
