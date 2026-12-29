---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 19
titulo: "ConfigMap como Volume"
duracao: "05:36"
status: transcrita
conteudo_id: 774
video_id: "9e400d79-f8d6-4e5e-8d03-4d6132df06b1"
temas: []
---

# ConfigMap como Volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [ConfigMap e Secrets como Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a18-configmap-e-secrets-como-volume.md) · [Secret como Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a20-secret-como-volume.md) →

## Conteúdo

Manifesto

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

Página HTML

```text
<html>
<head>
    <title>
        Página de Teste do Curso</title>
</head>

<body>
    <h1>
        Página de Teste do Curso
    </h1>
</body>
</html>
```

## Transcrição

**[00:00]** No nosso primeiro exemplo aqui, eu vou mostrar para você como trabalhar com o ConfigMap, ok? Eu tenho aqui o Cluster Kubernetes rodando na DigitalOcean, certo? É o mesmo Cluster Kubernetes que eu utilizei nos exemplos anteriores. Eu só removi aqui tudo que eu tinha criado. Se você quiser rodar no seu ambiente local, vai funcionar também, tá? Mas utiliza aí já a da digitalocean já que provavelmente você já tem aí criado também aqui no caso eu tenho um arquivo de manifesto que vai estar aí embaixo na plataforma também é um deploy de um nginx aqui rodando no com o deployment e o service aqui expondo esse cara eu já tô com ele aqui rodando.

**[00:46]** Se eu vir aqui, Kubectl get all, ele já está rodando aqui no meu ambiente. Se eu acessar esse cara aqui pela URL, o que vai acontecer? Deixa eu abrir aqui. Eu vou acessar a página tradicional da instalação inicial do Nginx. Olha lá, welcome to Nginx, mas eu quero mudar isso, eu quero utilizar uma outra página html sem ter que recriar a minha imagem ali do enginex, copiando o html para dentro da imagem para poder criar o container e a forma que eu posso fazer isso é pegar uma página html criar um config map para essa página apontando como um arquivo e mapear esse arquivo como um volume dentro aqui do meu pode no meu container certo então é isso que eu vou fazer eu vou primeiro criar aqui a página que vai ser o index ponto html certo e vou pegar aqui a página, que vai ser o index.html, certo?

**[01:45]** E vou pegar aqui a página de exemplo. Uma página simples, vai. Página de teste do curso, certo? Vou até tirar aqui esse acento, porque eu não botei o encode aqui. Provavelmente vai dar ruim, né? Mas só para fim didático está tudo certo. E aí, com esse arquivo aqui que eu vou fazer primeiro eu vou criar o config map eu poderia criar com um arquivo de manifesto e tal mas aqui eu vou criar via linha de comando mesmo então vou utilizar o cubit ctr cliente config map certo eu vou chamar aqui de página é em diné certo eu vou botar aqui o from file certo botando apontando aqui no index.html vou criar aqui esse cara clube ctr get config map certo aqui ó página em direct e eu vou fazer aqui ó clube ctr describe config map o papel ele pega aí config map o config map coloco aqui e ela tá lá a minha página né aqui no config.map com o nome index.html que é o nome do arquivo e agora eu vou fazer o seguinte eu vou mapear esse cara como um volume eu venho aqui como ele é um volume criado manualmente estático e é um config.map eu poderia colocar simplesmente aqui ó botando o volume poderia fazer com o volume cliente também

**[03:29]** mas aqui eu vou fazer direto e aí eu vou botar aqui o name como página certo e vou apontar aqui config map que vai ser o tipo de volume que eu vou utilizar. E eu vou utilizar aqui o nome página em Dinex. Certo? Tão simples quanto isso. E aí, eu venho aqui e agora eu vou fazer o mount. Eu venho aqui e boto volume mount. Opa! Mount, certo? E eu vou definir aqui como mount path certo botando aqui o usr shared ou melhor share barra nginx barra html dessa forma aqui certo E aí que que eu vou fazer vou aplicar ele vai recriar aqui para mim cadê aqui o comando aqui beleza Opa aqui deu o name como inválido deixa eu colocar aqui deixa ver o que eu botei aqui como errado a faltou aqui era ir mount peck e faltou aqui o nem né nem me botar aqui o nome é a faceta que dá certo o nome aqui do meu volume certo e aqui eu aplico novamente. Configurou, Kubectl, GetPod.

**[05:07]** Está lá, criando aqui, container, create. E aí, deixa eu aplicar aqui novamente. Olha lá, página de teste do curso. Eu consigo ver aqui que ele agora está utilizando a página lá no config map. Então, cara, eu consigo trabalhar aqui com o config map para fazer a configuração das minhas aplicações tranquilamente. E agora vamos ver como fazer isso com o Secret.

---

← [ConfigMap e Secrets como Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a18-configmap-e-secrets-como-volume.md) · [Secret como Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a20-secret-como-volume.md) →
