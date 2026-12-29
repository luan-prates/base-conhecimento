---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 4
titulo: "Namespace - Criando objetos no namespace"
duracao: "10:20"
status: transcrita
conteudo_id: 729
video_id: "4c62bf28-011e-4481-a3af-80f684d56c3d"
temas: []
---

# Namespace - Criando objetos no namespace

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Namespace - Criação](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a03-namespace-criacao.md) · [Namespaces - Comunicação entre namespaces (DNS)](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a05-namespaces-comunicacao-entre-namespaces-dns.md) →

## Conteúdo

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
        image: kubedevio/web-color:blue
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
  ports:
  - port: 80
    targetPort: 80
```

## Transcrição

**[00:00]** vamos lá vamos criar agora o nosso deploy dentro de um namespace eu tenho aqui um arquivo emul ou melhor tenho aqui um manifesto que eu vou colocar aqui ele vai estar aí embaixo na plataforma então você pode pegar aí e eu vou criar aqui um objeto no meu kubernetes eu vou colar aqui e esse deployment ele é do nosso webcolor eu tenho um webcolor blue depois a gente vai trabalhar com green também eu tenho aqui o service, beleza? Se eu pegar aqui e executar kubectl apply menos f e colocar aqui o deployment, eu vou ver aqui que ele criou, mas ele vai estar aqui no namespace default, você vê aqui ctrl-get all, certo?

**[00:56]** executar, esse cara aqui ele é do namespace default, posso vir aqui também, ctrl-get all-wide certo? Default Posso vir aqui também, ó CubCTL GetAll-O Wide Certo? E aí ele vai mostrar aqui pra mim Da mesma forma Certo? E, cara, como é que eu sei Que é do namespace default? Se eu executar aqui CubCTL GetAll-N Default Ele vai mostrar o objeto Se eu pegar aqui Cub ctr getall produção a lá eu não tenho nada então a gente confirma que é no default sempre que eu quiser trabalhar com o namespace eu vou passar aqui o menos n essa é a forma de especificar o namespace que eu vou utilizar então agora que eu vou fazer eu vou ver aqui com b que eu vou fazer? Eu vou vir aqui, kubectl, delete, menos f, vou botar aqui o deployment, e vou apagar aqui do default.

**[01:53]** E agora, eu vou criar esse cara no namespace de produção. Eu tenho duas formas de fazer isso. Eu posso especificar isso no meu manifesto, ou eu posso fazer isso via linha de comando. Como é que eu faço isso via linha de comando como é que eu faço isso via linha de comando kubectl apply-f deployment até aqui cara a gente já fez várias vezes mas para especificar o namespace eu vou fazer a mesma coisa que eu fiz no get eu vou passar aqui o "-n", e vou colocar aqui em reprodução. E aí, ele vai aplicar todos esses objetos que estão aqui no meu manifesto lá no namespace de produção e não no default. Lembra que eu falei que toda vez que eu executo uma operação, ele, por padrão, vai para o default? Então, se eu não passar o "-n", ele vai utilizar o default.

**[02:42]** Então, por exemplo, se eu vir aqui agora, kubectl get pod, olha lá, não tem nada. Por quê? Porque eu apliquei isso de produção, no namespace produção, e ele está utilizando aqui o default, porque eu não passei aqui o namespace. Se eu passar aqui o namespace, eu coloco aqui produção, olha lá, beleza, funciona. Eu consigo visualizar o objeto posso inclusive pegar aqui ó um get all bonitão maroto opa aqui menos o menos n produção e a lá beleza ele também é mostra todos os objetos inclusive eu posso pegar aqui ó e mudar aqui fazer o melhor acessar aqui a minha aplicação com o porte for mas mesma coisa tem que passar o name space executar aqui ó cubicetr forte Ford passando aqui deixa eu pegar aqui o meu service barra des eu pegar o nome dele aqui que é o web botando aqui o web pegando a porta 8080 com a porta 80 se eu executar aqui olha lá e não acho o service mas se eu passar aqui o namespace produção olha lá funciona então se eu pegar agora aqui, localhost 8080, está lá.

**[04:08]** Eu tenho aqui a minha aplicação rodando. Então, eu tenho que sempre passar o "-n", caso eu queira executar o apply e especificar o namespace. Agora, se eu quiser fazer isso via manifesto, como é que eu vou fazer? Eu vou vir aqui e agora eu vou fazer diferente. Eu vou trocar aqui um pouquinho. Deixa eu fazer o seguinte. Eu vou copiar aqui, certo? E eu vou criar um outro manifesto. Eu vou criar aqui e vou botar um NS, certo? E aí, para eu especificar um namespace, eu posso vir aqui no manifesto e colocar namespace. E aí eu boto homologação que eu coloquei. Deixa eu verificar aqui. Pubctl getns foi homologação.

**[04:58]** Isso mesmo. Então, eu coloco aqui o namespace. Eu posso, então, executar o apply via linha de comando, especificando o namespace, ou se eu especificar aqui direto no manifesto, eu não preciso especificar o namespace no apply. Então, aqui eu vou até fazer o seguinte, eu vou botar um green, eu vou botar aqui diferente, para a gente ver aqui a diferença. Se eu vir aqui, ó, kubectl apply-f, botar aqui o deploy-ns, que foi o que eu acabei de criar, olha lá, ele cria. Se eu executar kubectl get pods, ou PO, olha lá, ele não mostra nada. Pô, mas eu não passei o namespace, mas eu expliquei no manifesto. Se eu executar aqui kubectl get all menos n homologação, tá lá, ó, tem aqui rodando.

**[05:50]** Eu posso, inclusive, vir aqui kubectl port forward port forward service barra web e aí eu coloco, ó, 8080 80 menos n homologação executo opa a não locação é homologação vem aqui vamos ver aqui service web não achou uai não achou que homologação cadê aqui homologação port ford service web uai ele não aplicou aqui o service a putz faz certo que dá certo que aconteceu são dois manifestos eu tô criando dois objetos então tem que colocar aqui ó tem que colocar aqui também tá vendo aqui ó se eu olhar aqui então agora o ctr get service aqui ó ele criou aqui o service web eu fiz errado vou deixar aqui não vou cortar pra vocês verem como é que funciona eu quero ver que é o que você vejo o erro também então aqui ó delete Kubectl delete service para deletar aqui o do default eu viro aqui agora não tem Kubectl apply-f deploy ns agora sim ó olha lá, ele criou também agora o port forward vai funcionar, olha lá ele não tinha achado o objeto porque eu só coloquei aqui no deployment

**[07:32]** tem que colocar aqui também certo? então aqui se eu vir aqui agora, olha lá ele está com o green que é o que está rodando no namespace homologação, se eu vir aqui agora, colocar por exemplo, produção. Ele vai rodar aqui o blue. Aí eu vou ter aqui as duas versões. Cada uma rodando num namespace separado. E o legal é que esses caras, eles estão todos isolados. Eu consigo dar permissão de acesso para cada usuário para cada nem me espelho eu consigo limitar recurso que a gente vai ver depois então eu tenho aqui como se fossem dois coisas coberna é só que rodando e um cluster coberna é só e aí o legal é o seguinte eu quero matar o ambiente eu quero matar o ambiente de produção não quero matar que o meu Green lá por exemplo ou melhor o homologação não o que é matar o Green eu posso vir aqui ó cubctl delete namespace e matar aqui homologação e aí todos os objetos que estão dentro desse namespace, eles vão ser deletados.

**[08:46]** Então, cara, pra você gerenciar os seus ambientes, cara, é fantástico. Porque você pode ter ali diversos objetos no namespace, se você quiser deletar todos eles, é só você matar o namespace. Se eu vir aqui agora, kubectl get namespace namespace tá lá, ó, eu tenho aqui só o de produção de homologação, ele foi deletado, então é assim que eu gerencio os meus objetos nos namespaces, crio os meus namespaces e gerencio os objetos dentro do namespace é importante você sempre lembrar de ou colocar o namespace na linha de comando ou especificar aqui no manifesto. Porque como você pode ver, se você não colocar aqui, como eu fiz, ele vai pro default e aí pode, cara, causar uma confusão gigante. Eu, particularmente, o que eu gosto de fazer?

**[09:42]** Eu gosto de trabalhar direto via linha de comando. Eu dou um apply ou a criação do objeto e passo o namespace explicitamente na linha de comando. Assim acaba que se você esquecer um, você vai ter uma confusão nos objetos. Às vezes você quer aproveitar o mesmo manifesto para criar em namespaces diferentes, aí você tem que ir um por um ali verificando se está o namespace. Eu gosto de colocar assim, agnóstico, rodando em qualquer ambiente, e aí eu especifico o namespace na hora da criação.

---

← [Namespace - Criação](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a03-namespace-criacao.md) · [Namespaces - Comunicação entre namespaces (DNS)](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a05-namespaces-comunicacao-entre-namespaces-dns.md) →
