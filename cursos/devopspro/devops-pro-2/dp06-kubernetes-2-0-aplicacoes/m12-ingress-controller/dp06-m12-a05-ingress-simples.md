---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ingress Controller"
aula: 5
titulo: "Ingress Simples"
duracao: "12:07"
status: transcrita
conteudo_id: 789
video_id: "d139f57f-5a02-4051-8dd9-b865541f2aaf"
temas: []
---

# Ingress Simples

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ingress Controller](dp06-m12-ingress-controller.md)

← [Kubernetes na Nuvem](../m12-ingress-controller/dp06-m12-a04-kubernetes-na-nuvem.md) · [Ingress baseado em path](../m12-ingress-controller/dp06-m12-a06-ingress-baseado-em-path.md) →

## Conteúdo

Aplicação Exemplo

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-blue
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web-blue
  template:
    metadata:
      labels:
        app: web-blue
    spec:
      containers:
      - name: web-blue
        image: fabricioveronez/web-color:blue
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: web-blue
spec:
  selector:
    app: web-blue
  ports:
  - port: 80
    targetPort: 80
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-green
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web-green
  template:
    metadata:
      labels:
        app: web-green
    spec:
      containers:
      - name: web-green
        image: fabricioveronez/web-color:green
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: web-green
spec:
  selector:
    app: web-green
  ports:
  - port: 80
    targetPort: 80
```

## Transcrição

**[00:00]** Bom, então vamos lá. Vamos começar a criar aqui as nossas regras de redirecionamento para os nossos pods através do Ingress Controller. E para fazer isso, eu vou utilizar o Ingress, que é o objeto que está vinculado ao Ingress Controller, que vai ter essas regras de rota. Onde, baseado num path ou num domínio, ele vai redirecionar para o service que eu vou utilizar para acessar os meus pods. Eu aqui, no caso, eu tenho aqui um cluster Kubernetes criado com o Kind. Eu vou mostrar aqui todos os exemplos com o Kind e depois, no final, a gente vai ver isso rodando na nuvem com aquele domínio que eu configurei lá na GoDaddy, certo? Então aqui eu tenho o cluster kubernetes com o kind, se eu executar aqui kubectl get service, ou melhor, vou botar aqui get all, pegando lá o namespace ingress nginx, eu vou ter aqui também o Nginx Ingress Controller E junto aqui eu tenho também o deploy de duas aplicações que eu fiz aqui nesse ambiente Eu criei aqui um deploy com o WebColor com a imagem do Blue, com o fundo azul E também com aqui o fundo verde E criei o serviço e para cada um deles e cada um deles tá rodando aqui com duas réplicas certo então a gente vai começar a utilizar esses dois todo esse código tanto o config do kind quanto esse deployment vão estar

**[01:43]** aqui embaixo na plataforma. Então, é só você pegar aqui o código, aplicar aí, que você vai ter o mesmo ambiente que eu vou ter aqui, certo? Aqui, no caso, eu também vou utilizar o nip.io para criar os domínios. Mas você pode configurar no arquivo host sem problema nenhum, beleza? Bom, aqui a gente vai criar primeiro um ingress simples uma regra simples onde eu vou sempre redirecionar qualquer é requisição qualquer chamada que bateria no meu inglês controle pra um lugar apenas baseado em qualquer pf e baseado também em qualquer domínio então pode ser aí o seu ingress default caso nenhuma regra aconteça ele vai sempre pra esse cara então vou vir aqui vou botar aqui o meu vs code e eu vou criar um arquivo novo aqui chamado ingress.yaml certo e pra criar o meu ingress eu vou utilizar a estrutura de manifesto, padrão YAML com todos aqueles campos que a gente já utilizou aqui.

**[02:50]** Começando pelo API version, certo? E aqui eu vou colocar o API version que vai ser o networking.k8s.io barra v1 certo? esse cara aqui vai ser o nosso primeiro API version depois eu tenho o kind que vai ser o ingress depois eu vou ter o metadata certo? onde eu vou colocar aqui o nome e aí eu vou botar aqui ingress simples tão simples quanto isso vou colocar aqui que nome e aí eu vou botar aqui ingress simples, tão simples quanto isso, vou colocar aqui que vai ser o padrão, eu poderia colocar default, mas vou deixar aqui como simples e vou colocar aqui o spec, toda a especificação aqui do meu ingress, onde eu vou ter as regras de rotas, eu posso ter mais de uma regra aqui declarada no inglês caso eu queira então aqui eu vou definir as minhas regras as minhas rules certo e vão ser aqui baseadas em http beleza então aqui eu vou botar os paths no caso que vai ser aqui o barra aqui eu tô definindo que o path que vai ser aqui o barra, aqui eu estou definindo que o path que vai ser utilizado vai ser o barra, na verdade eu fiz errado, aqui são as declarações de path, e agora sim eu vou botar corretamente aqui o path, que vai ser o barra, ou seja, vai ser aqui o raiz, certo? Vai ser o path raiz, qualquer domínio, porque eu não especifiquei aqui um domínio a gente vai ver depois o domínio também vou botar aqui o path type

**[04:32]** certo? e aí no caso aqui eu vou botar prefix calma que a gente vai falar sobre esse cara aqui mais pra frente mas a princípio você só coloca aí prefix que vai funcionar e em seguida eu vou definir aqui o back-end no back-end eu vou definir o meu service, qual service que eu vou redirecionar a requisição assim que ela entra, então eu vou colocar aqui a name e aí eu vou colocar o service web green, que vai ser justamente o service que eu criei aqui para a página green, para a página que tem o fundo verde. Então, eu vou vir aqui no Ingress de novo. Vou definir aqui a porta que eu vou redirecionar, certo?

**[05:22]** Que vai ser a porta número 80, certo? Então, tão simples quanto isso. Eu criei aqui uma regra de redirecionamento, onde não importa o domínio, porque eu não defini domínio nenhum aqui, e não importa aqui também o path, porque eu botei o path raiz, ele vai redirecionar aqui pro web green, pro service web green, que ele vai redirecionar aqui pro web green, pro service web green, que vai lá redirecionar pros pods do webcolor com a página verde então se eu aplicar esse cara kubectl apply menos f ingress.yaml executei aqui eu executo aqui kubectl get ingress, certo?

**[06:08]** Olha lá, eu já tenho o ingress criado. E aqui ele mostra, olha como é que é legal. Quando eu listo aqui, ele já até mostra. Não importa o host, ele vai redirecionar aqui para esse cara, certo? Então, como é que ficou aqui? Deixa eu pegar aqui é abrir aqui o navegador e mostrar pra você aqui o que vai ser esse qual vai ser esse comportamento do meu é do meu inglês controle no meu índice no caso eu vou ter aqui o meu cobert eu ajeitar aqui eu vou ter aqui o meu Kubernetes. Deixa eu ajeitar aqui. Eu vou ter aqui o meu Kubernetes. Certo? E colocando aqui o meu Ingress.

**[06:53]** Certo? O meu Ingress Controller que vai estar aqui logo na frente. Vou botar aqui Ingress Controller. Qualquer chamada para esse ingress controller ele vai redirecionar aqui para o service do green deixa eu até colocar aqui mais um quadrado aqui que vai representar o service do green e eu tenho também o blue, vou botar aqui também o blue, certo? É claro, depois deles vai ter aqui o pod e tudo aqui em seguida, mas eu vou botar só aqui a estrutura base, inclusive vou colocar aqui ele verdinho e aqui eu vou botar azul, deixa eu só mudar esse fundo aqui Certo?

**[07:45]** Para ficar dessa forma aqui Ficar bem ilustrado Então qualquer chamada Qualquer requisição que eu fizer aqui Nesse momento ele vai bater aonde? Vai bater aqui, ó No green, certo? O blue ele não vai redirecionar por enquanto Então se eu vir aqui, ó Qualquer chamada ele vai pegar aqui ó e vai vir pra cá pro green certo então vamos lá vamos rodar aqui agora pra gente ver o resultado se eu pegar aqui agora então se eu colocar aqui por exemplo localhost dessa forma aqui na ele não está funcionando porque ele não está funcionando né eu criei aqui o meu inglês não criei uma regra só que acontece o seguinte eu criei essa regra só que eu não vinculei ao meu ingress controller o meu nginx ingress. Lembra que eu falei, quando eu estava explicando sobre Ingress, que eu posso ter mais de um Ingress no meu Kubernetes e eu posso criar os Ingress para apontar para cada um desses Ingress Controllers?

**[08:57]** Ou seja, cada Ingress que eu crio, ele precisa estar vinculado a um Ingress Controller específico, ao Nginx, ao hproxy, não importa, ele vai ser vinculado. E aqui eu ainda não fiz isso. Como é que eu faço isso? Eu preciso declarar aqui junto com o ingress, eu preciso declarar o ingress class name, o nome da classe do meu ingress controller. E como é que eu faço para descobrir isso? Eu tenho aqui no meu terminal, executando o kubectl, eu posso executar aqui o get ingress class. E aí ele vai listar para mim aqui, exatamente quais são os ingress class que eu tenho, com quais Ingress Controllers que eu consigo trabalhar.

**[09:47]** No caso aqui, eu tenho o Nginx, que foi o que a gente acabou de instalar, o que eu tenho instalado aqui no meu ambiente. Se você tivesse outros Ingress Controllers, como o Hproxy, não importa, você teria o Ingress Class também listado. Então, colocando aqui, agora aplicando aqui a minha regra de Ingress, eu verificando aqui também, por CTL Get Ingress, inclusive ele agora atualizou aqui para o Class Nginx, eu tenho agora o vínculo desse Ingress com o Ingress Controller do enginex. Então, se eu atualizar agora, ele funciona. E aí você percebe que assim, eu não coloquei nenhum domínio, eu estou acessando aqui via localhost.

**[10:36]** Se eu colocar aqui 127.0.0.1.nip.io, simulando o domínio, na verdade, utilizando o domínio, aqui com nip.io, ele vai redirecionar aqui também para o green. Se eu duplicar aqui e colocar um subdomínio chamado, sei lá, teste.127.0.1.nip.io, ele vai ter o mesmo comportamento. Então, aqui é uma regra padrão. Ele vai sempre redirecionar para esse cara. Quero mudar, quero redirecionar aqui para o Blue. Não tem problema. Eu atualizo aqui o Ingress, aplico aqui. Ele vai atualizar.

**[11:23]** E aí, quando eu bater aqui de novo, ele vai redirecionar aqui pro Blue ele tava ali atualizando a regra né beleza aqui funcionou foi beleza então ele agora tá redirecionando pro Blue eu vou botar aqui o Green de novo certo e eu vou deixar aqui o green como padrão por enquanto. Vou aplicar aqui e deixar dessa forma. Mas agora que a gente criou essa regra padrão, o que vai ser mais genérico, vamos dizer assim, vamos botar agora regras diferentes. Eu quero agora criar uma outra regra, só que agora baseada em path. Mas a gente vai ver isso no próximo vídeo.

---

← [Kubernetes na Nuvem](../m12-ingress-controller/dp06-m12-a04-kubernetes-na-nuvem.md) · [Ingress baseado em path](../m12-ingress-controller/dp06-m12-a06-ingress-baseado-em-path.md) →
