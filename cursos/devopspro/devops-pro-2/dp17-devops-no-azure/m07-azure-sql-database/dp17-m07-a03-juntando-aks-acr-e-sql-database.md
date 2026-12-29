---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Azure SQL Database"
aula: 3
titulo: "Juntando AKS, ACR e SQL Database"
duracao: "22:25"
status: transcrita
conteudo_id: 1183
video_id: "42691503-dad3-4479-80ec-0995640aa031"
temas: []
---

# Juntando AKS, ACR e SQL Database

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Azure SQL Database](dp17-m07-azure-sql-database.md)

← [Criando na Prática](../m07-azure-sql-database/dp17-m07-a02-criando-na-pratica.md)

## Conteúdo

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: kubenews
spec:
  replicas: 1
  selector:
    matchLabels:
      app: kubenews
  template:
    metadata:
      labels:
        app: kubenews
    spec:
      containers:
      - name: kubenews
        image: aulaacr.azurecr.io/kube-news:v1
        ports:
        - containerPort: 8080
        env:
        - name: DB_DATABASE
          value: "dopdatabase"
        - name: DB_USERNAME
          value: "adminuser"
        - name: DB_PASSWORD
          value: "StrongP@ssw0rd!"
        - name: DB_HOST
          value: "pgserver-qiuier.postgres.database.azure.com"
        - name: DB_SSL_REQUIRE
          value: "true"
        resources: {}
---
apiVersion: v1
kind: Service
metadata:
  name: kubenews
spec:
  selector:
    app: kubenews
  ports:
  - port: 80
    targetPort: 8080
  type: LoadBalancer
```

## Transcrição

**[00:00]** Bom, então agora vamos fazer aqui a junção de todos esses serviços, o AKS, o SR e o SQL, o SQL Database. Então, vamos começar aqui de onde a gente parou na última aula, aqui com o nosso projeto aqui de banco de dados. Eu vou até fazer o seguinte, eu vou começar a refatorar aqui esse código já vou alterar aqui já refatorando aqui o main eu vou deixar ele aqui e eu vou fazer o seguinte aqui esse variable aqui eu vou colocar como variables aqui ponto t? Vou começar a separar corretamente esse meu código. E aí, essa parte aqui, o resource eu vou deixar aqui mesmo, porque ele vai fazer parte do todo. Essa parte aqui do banco de dados, eu vou botar aqui, vou cortar daqui e vou colocar aqui como database.

**[01:04]** Database ponto TF. Certo? Colocar aqui, beleza. Então, eu já tenho aqui o banco de dados. Agora, eu vou criar os outros serviços e alterar aqui o que vai ser necessário. Mas, para isso, vamos entender o que precisa ser feito. Eu aqui na o banco de dados e eu vou ter que colocar agora todos os componentes juntos na o o aks o sr e o database para isso eu vou ter que criar aqui uma verete eu vou ter que criar aqui a verete que vai ser a minha rede. E aí, aqui dentro da minha VNet, eu vou ter a subrede aqui para o Kubernetes e ter a subrede também para o banco de dados, certo?

**[01:54]** Então, eu vou ter que ter aqui duas VNets. Então, aqui no meu projeto, eu vou colocar também a parte de network, e aí Network.tf e aí agora eu coloco toda parte de Network então vamos lá vamos começar aqui com o resource do da minha da minha rede Colocar aqui, é edge, opa, edge underscore virtual network, opa, ah não, edge rm virtual network, certo? E aí, aqui, eu vou chamar de dop underscore vnet, beleza?

**[02:42]** dopy underscore vnet beleza? agora, eu vou definir aqui o name e aí vai ser o name eu vou colocar como dopy vnet o resource name o resource group name e também o location, eu vou colocar aqui do meu resource group que eu tenho aqui criado, certo? E deixa eu ver aqui o que está acontecendo. Ah, beleza, tem coisa ainda aqui para colocar. E agora eu vou botar aqui o meu address space, como a gente já fez aqui nas outras aulas. E aí eu vou botar aqui 10.10.0 barra 16. Ok. Deixa eu abrir aqui o terminal só para executar o terraform fmt, para ele formatar aqui. Beleza.

**[03:34]** E aí, em seguida, eu vou agora criar a minha subnet. No caso aqui, resource resource edge subnet é no caso aqui que são opa isso é assim e só se é rm underscore subnet certo e aí eu vou colocar aqui do p&b score db subnet opa bebê subnet e aí eu vou ter aqui o nome da minha subnet o resource group name vou ter aqui também é o virtual network que vai fazer parte né quem vai fazer parte é esse aqui e aqui eu vou botar o address prefix na ou seja qual vai ser o IP de subrede dele.

**[04:26]** No caso aqui, eu vou botar 10.124, certo? Depois disso, depois de definir aqui a minha subnet do banco de dados, depois de definir aqui qual o resource group dele, qual vai ser a virtual network que ele vai fazer parte, eu vou definir aqui também o delegation. O que é o delegation? Eu vou delegar aqui quais os serviços que vão ser utilizados dentro dessa VNet, que o Azure vai conseguir manipular aqui dentro dessa subnet. Então, eu vou colocar aqui o nome desse delegation e aí eu vou chamar ele de pôr seguir sql certo e eu vou dizer aqui o service delegation quais são os serviços que eu vou utilizar aqui certo e no caso aqui vai ser o flex bom serve-se o flex bom serve E no caso aqui vai ser o flexible service, o flexible server. E no caso aqui a ação vai ser de, no caso não vai ser join, esse cara aqui vai mudar ou melhor, não vai ser subnet actions, eu vou utilizar aqui o subnet join na Microsoft Network virtual network, subnets aqui a ação eu vou botar join barra action ou seja eu vou adicionar na no Flexible server aqui nesse nessa minha subnet Ok legal então definir aqui e agora eu vou fazer a mesma coisa na criar aqui uma subnet para

**[06:10]** o meu a ca s rgm underscore subnet e aí aqui no caso eu vou chamar de DOP underscore bebb subnet melhor db não aks subnet certo e aí aqui eu vou montar toda a estrutura igualzinho inclusive deixa eu até copiar aqui colar para não fazer nada errado aqui no caso o DB eu vou botar a caesse é o rissos e grupo vai ser esse virtual Network a mesma coisa e o address aqui eu vou botar dois não preciso colocar aqui o delegation porque eu já vou criar aqui tudo certinho aqui dentro dele não vou precisar desse carinha. Beleza? Então, terraform, fmt.

**[07:06]** Ok. Opa. Botei aqui errado. Terraform, fmt. Beleza? Ok. E aí, agora eu tenho toda a parte de rede aqui já criada. E em seguida, o que eu vou fazer? Eu vou criar o meu AKS, certo? Eu já vou pegar aqui o AKS que eu tenho criado aqui inicialmente da aula anterior. Então aqui para facilitar, eu já vou pegar aqui exatamente o mesmo que eu criei, certo? Você pode copiar e colar daí no caso aqui eu vou botar o aks.tf vou colar aqui certo tem aqui a mesma coisa que eu fiz no capítulo de aks e eu vou também pegar aqui o acr e vai ter aqui a mesma coisa que a gente já fez no capítulo anterior então vou colar aqui ok beleza já tem aqui os dois serviços mas eu preciso fazer uma alteração aqui no AKS porque esse AKS que a gente criou antes ele não não estava vinculado a nenhuma rede, nenhuma VNet.

**[08:26]** Aqui ele precisa estar, porque ele precisa ter a comunicação aqui do banco. Então, aqui no caso, no Node.Pum, eu vou botar aqui o VNet, opa, VNet, subnet, ID. E aí eu vou colocar aqui em qual subnet ele vai fazer parte e também aqui no no de pulo mesma coisa não os dois no de pulos eles precisam estar vincul up a ver net subnet aí de E aí eu vou botar aqui na mesma coisa copiar aqui beleza ok tudo certo e aí aqui eu já fiz a configuração de rede acabou aqui a minha configuração não aqui no meu acr eu não preciso fazer configuração nenhuma tá vai alterar aqui em nada mas aqui ó no meu database eu vou ter que alterar que que eu vou fazer aqui eu vou adicionar aqui um local file certo vou botar o melhor vou botar aqui um bloco locals e eu vou chamar aqui o subnet underscore side porque eu vou pegar aqui o prefixo de rede da minha subnet do AKS.

**[10:09]** Para quê? Para poder dar permissão aqui a esse projeto. Dar permissão aqui ao AKS para o banco de dados. Então, vem aqui, Azure, rm, underscore, subnet, dop, aí eu boto aqui, ó, address prefix, vou botar aqui, ó, pra pegar aqui o IP inicial e aí eu vou utilizar aqui o ceder host dá para pegar aqui o meu IP inicial certo E aí aqui eu vou pegar o último utilizado e aí eu vou chamar aqui de last usable IP no caso aqui eu boto menos dois eu vou pegar aqui o último utilizava certo aqui é só para pegar o IP inicial IP final para utilizar no range ali do meu firewall E aí aqui eu vou alterar primeiro na a minha rede aqui no meu server eu vou botar aqui o deleguete subnet aí de certo e aí eu vou colocar aqui o meu a minha subnet certo o aí de da minha subnet vai ser o edge rm underscore subnet dop no caso aqui é o db db subnet aig certo e aqui também

**[11:56]** outro ponto importante é que eu tenho que declarar aqui embaixo mais dois objetos eu tenho que declarar o resource é é rm private dns zone tem que declarar que uma zona de dns para esse meu banco e veite underscore dns zone dessa forma aqui, beleza? E aí eu vou botar aqui esse nome, botar esse nome aqui mesmo, ou melhor, vou botar private link.postgre s database.wege.com.

**[12:42]** database.web.com e aí aqui eu vou botar o meu E aí aqui eu vou botar o meu resource. resource, e aí agora eu vou botar o meu private DNS zone então vamos lá aqui resource edge edge rm private DNS zone virtual network link, certo? Coloco aqui, vou botar aqui o nome, o resource group name, aqui o meu private DNS e aqui o meu virtual network ID, beleza. E aí aqui, junto com o delegate subnet ID eu tenho que colocar também o meu private DNS Zone ID que vai ser o meu é juro rm underscore DNS Zone Opa DNS Zone do P dns ID beleza ok então definir aqui os meus componentes E aí agora eu vou alterar aqui o file que que eu vou botar aqui eu vou definir o IP inicial do local first usable e IP e aqui o local. Last usable IP beleza tão simples quanto isso acabou acabou eu posso pegar aqui agora na e executar aqui a a criação executar aqui, terraform apply

**[14:26]** deixa eu ver aqui executar ele e aí ele vai recriar aqui toda a estrutura o que ele falou aqui deixa eu ver aqui tem que executar o init, porque eu botei o local file beleza, terraform apply vamos lá o que que ele tá dizendo aqui deixa eu ver aqui alguma coisa que eu fiz errado aqui vamos lá database linha 21 database linha 21 a cadeia aqui deu a perder NS deixa eu conferir o ID private DNS zone ah aqui é private private DNS, ok vamos lá de novo faz certo, dá certo é o perigo do autocomplete de qualquer forma eu vou deixar como esse projeto é maior, ele é complexo eu vou deixar ele disponível para você ver.

**[15:49]** Beleza. Dou um yes. Vamos lá. E aí, como eu disse, esse processo aqui vai demorar, porque são muitas coisas. Estou botando database, estou colocando aqui o ACR, o cluster cluster kubernetes então eu vou deixar ele terminar aqui vou deixar ele criando vou cortar e eu volto quando tiver já tudo criado aqui ó beleza ele terminou de criar aqui tudo né criar o aks o sr e também o sql database e agora o que que eu vou fazer aqui vou abrir o meu vs code eu vou ter aqui o meu kubiconfig e aí eu vou copiar aqui o meu kubiconfig direto para a configuração do meu kubectl barra, pelo diretório home, barra, ponto cube, config, executo aqui, beleza, cubectl, get nodes, para ver se ele está conectando, beleza, lá, conectou, então, vou conferir aqui também, no meu painel do Azure, e aí eu vou entrar aqui, no meu resource group, está tudo criado, o meu AKS, a minha VNet, aqui o meu ACR e o banco de dados.

**[17:09]** E agora, eu tenho aqui o manifesto da nossa aplicação Kubinios, que utiliza o banco de dados PostGri. E aí, eu vou utilizar esse cara aqui como exemplo. Todo o código que eu estou fazendo aqui agora vai estar disponível para você aí embaixo da plataforma. Então, fica tranquilo em relação a isso. Então, vou colocar aqui, deploy.yaml, certo? Vou colar aqui e eu vou colocar os parâmetros aqui corretamente. Eu vou definir aqui daqui a pouquinho a imagem. Deixa eu já pegar aqui o nome da imagem aqui no ACR. Eu vou utilizar no caso. Eu vou pegar aqui o URL.

**[17:57]** E aí é só trocar aqui. Mas daqui a pouco a gente vai mexer na imagem. Eu vou pegar aqui o nome, as credenciais do banco de dados deixa eu voltar aqui pegar aqui não serve pegar aqui para irl beleza colocar aqui a url é o nome do banco que vai ser esse aqui mesmo certo o username está aqui ó ps que é pescar psqadmin, certo? A senha que vamos pegar lá no próprio tf.

**[18:51]** Cadê aqui o database? Vamos pegar aqui essa senha aqui. Opa! Cadê, cadê, cadê? Cadê? Vou botar aqui no manifesto. Cadê o manifesto? Deploy, tá aqui está aqui, está aqui, vou botar aqui, certo, o host, aqui no caso eu vou trabalhar com conexão segura, então é isso, agora, o que eu vou ter que fazer, pegar aqui a imagem que eu tenho pública lá no meu docker hub e renomear para essa imagem aqui então eu vou só pegar aqui essa parte final e vou baixar a imagem limpar aqui ó docker com Fabrício Veronese barra cubnews aí eu vou pegar lá a minha imagem deixei terminar aqui de fazer o download e aí logo depois eu vou renomear autenticar e subir a imagem para utilizar no kubernetes então agora que com você ter eu vou executar na verdade aqui o aze a cr, passando aqui o name do meu repositório.

**[20:11]** Vai ser esse aqui. Ok, vamos ver se ele autenticou. Vamos lá. Ah lá, autenticou. E aí, agora, o que eu vou fazer? E aí agora, o que eu vou fazer? Eu vou executar o docker tag, docker tag com a imagem atual, passando aqui para a subir lá pro repositório deixa ele terminar vamos lá deixa ele, é rapidinho aqui o push tá demorando um pouquinho, pode ser minha internet provavelmente deixa eu beber uma água aqui enquanto isso beleza, olha lá, ele tá terminando de subir Oi e aí ele terminando Ok eu vou executar o cubo CTR a pai menos f depor aí. E aí beleza executa agora com o de CTR e all vamos ver ela ele tá aqui criando vamos ver aqui tá aqui pendente o IP ele tá criando ó tá vendo aqui ele tá criando aquele já criou o IP daqui a pouco já vai aparecer a aplicação aqui funcionando. Deixa eu só ver aqui primeiro.

**[21:45]** Kubectl get all. Vamos lá. Aqui já está rodando. Então, olha lá. Já está em execução. Eu posso testar aqui. Teste. Botar aqui a notícia. Olha lá. Funcionando tudo tranquilo. Utilizando todo o poder aqui do Azure para rodar a aplicação, utilizando o AKS, o Azure Container Hash, o ACR e também o Database. Então, de novo, esse código vai estar disponível para você, é só você baixar, analisar, acompanhar a aula e reproduzir no seu ambiente.

---

← [Criando na Prática](../m07-azure-sql-database/dp17-m07-a02-criando-na-pratica.md)
