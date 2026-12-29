---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Helm"
aula: 9
titulo: "Dependência de Charts"
duracao: "17:00"
status: transcrita
conteudo_id: 179
video_id: "2e9120c1-ae80-4650-a20e-af5c3b46c36f"
temas: []
---

# Dependência de Charts

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Helm](dp15-m23-helm.md)

← [Named Templates](../m23-helm/dp15-m23-a08-named-templates.md) · [Notes](../m23-helm/dp15-m23-a10-notes.md) →

## Transcrição

**[00:00]** Um outro recurso bastante interessante que eu posso utilizar no Helm é a utilização de charts dentro do meu chart. Ou seja, eu posso gerar dependência entre charts. Isso por quê? Aqui, por exemplo, eu estou utilizando o MongoDB. No caso aqui, eu criei um deployment para executar esse MongoDB. Mas eu poderia, por exemplo exemplo criar um chart da minha API de produto consumindo um chart de mongodb que aí eu não preciso criar isso tudo aqui que eu criei do mongodb para poder criar minha aplicação eu posso pegar um chart já existente no MongoDB que já tem alguém fazendo manutenção, que alguém já utiliza e reaproveitar esse cara dentro do meu chart aqui da minha aplicação.

**[00:53]** Então, vamos fazer isso agora. Eu vou deletar aqui o MongoDB. Não vou utilizar aqui mais nada do MongoDB. E vou setar aqui um chart já existente no caso eu vou utilizar esse aqui ó da bitname deixa eu pegar aqui a URL que é esse chart aqui da bitname que utiliza o MongoDB e é bem documentado aqui ó com toda a documentação como instalar e como desinstalar como funciona os parâmetros que ele utiliza e eu vou aproveitar esse chart e utilizar no meu chart da minha aplicação eu vou pegar aqui então primeiro passo é vir no meu chart no meu arquivo de chart, onde tem especificação do meu chart e colocar aqui a definição de dependência, ou seja, esse chart aqui tem uma dependência, então eu já vou colocar isso aqui utilizando o campo dependencies e agora eu vou colocar o nome da dependência, no caso aqui o name vai ser mongodb e aqui eu vou utilizar a versão dele no caso vamos dar uma olhada aqui na versão dele dá uma olhada aqui no chat ó versão 925 então pegar aqui 925 e eu vou pegar o endereço

**[02:33]** do repositório botar aqui repository e eu vou pegar lá o endereço do repositório onde é que tá o endereço do repositório lá no manual aqui ó aqui é o endereço do repositório dele coloco aqui beleza tá definido aqui o a minha dependência com esse chart para eu setar os valores do do chart filho né do chart que eu vou utilizar aqui dentro eu coloco no meu VELUS o nome que eu coloquei aqui na dependência no caso aqui MongoDB MongoDB já está até aqui meio caminho andado já está bem adiantado e eu vou dar uma olhada no que eu alterei aqui no caso a imagem a imagem eu vou deixar quieto, não vou mexer mais nisso, o Exist Secret eu também vou tirar não vou utilizar mais esse cara vou utilizar aqui o credentials mas eu tenho que ver qual é a estrutura dele lá deixa eu dar uma olhada na parte de credencial aqui os campos vamos ver aqui é vamos descer mais deixa eu ver onde é que fica isso acho que é mais aqui em cima aqui ó autenticação então tem o root password username o password e o database então eu vou alterar isso lá também no meu IEMO vou colocar então aqui o alf e vou colocar o root deixa eu copiar lá os campos é aqui o root password beleza username vou colocar o password e aqui eu vou botar o database

**[04:34]** show de bola vou colocar aqui mongo root mongo user mongo pwd e aqui eu vou botar o database eu vou mudar vou botar aqui produto vou mais usar o admin não e esse cara pula fora também além disso nesse caso aqui se não me engano ele usa persistência ele cria volume para gerar persistência tá aqui ó ele bota o padrão dele é tudo eu não caso eu não quero eu vou tirar essa persistência aqui que eu não quero mexer com volume agora eu vou botar aqui ó como falso e nesse caso aqui mas se você quiser utilizar não tem problema eu aqui vou deixar como falso então beleza já alterei aqui o meu o meu velo e vou ter agora os meus template vou começar lá pelo config map na do da minha api verificar que tá tudo certinho só que agora eu vou ter que criar um secret pra esse cara, né? Porque agora no meu deployment, eu tenho aqui o meu...

**[05:50]** Eu não vou ter mais aqui o meu secret do MongoDB. Então esses caras aqui, eu vou limar. Limo esse cara aqui. Também tem que mudar o nome do meu serviço do Mongo, né? Porque eu já não estou mais criando ele diretamente. Não vai ser mais esse cara. No caso, nesse caso aqui desse projeto, ele usa MongoDB no final. Então, no caso aqui vai ser o MongoDB, é o Releasing Name, mais o meu nome aqui, que é o MongoDB é o release name mais o meu nome aqui que é o MongoDB que é o do meu chart aqui então eu vou colocar aqui o MongoDB então aqui ó esse é o benefício do template eu não tenho que ficar mudando em uma porrada de lugar tudo bem que agora só tem aqui mas mesmo assim se tivesse em outros lugares eu teria que trocar também só vou direto ali no meu template e agora eu tenho que criar um secret aqui para o meu API e agora eu tenho que criar aqui um secret para minha API API traço secret.yaml secret.yaml vou ver agora aqui criando a minha secret API version v1 kind secret metadata Secret Metadata Vou botar aqui

**[07:33]** Opa Name . Release . Name API Config Map api.name apiconfigmap beleza agora vou botar aqui meu data e vou colocar os dados lá, hum, o que é que eu deletei, deixa eu aproveitar aqui o nome agora eu deleto aqui, tranquilo, vou agora botar esses campos lá no .values.mongodb.auth.metabase Vou pegar aqui e copiar.

**[08:56]** Embaixo é praticamente a mesma coisa. Metabase não, username. E aqui, no no caso é o password aqui no config map eu tenho que mudar para o database beleza agora eu estou aqui certinho o secret também eu tenho que adicionar aqui também o meu secret a copia aqui também precisava aqui só tem que mudar aqui secret map half e aqui no caso eu vou eu coloquei opa secret beleza aqui tá certo aqui também tá certo config map beleza então agora ele vai utilizar aqui a dependência com esse chart também que existe já criado certo aqui de boa e agora eu preciso executar um comando que ele vai pegar as dependências desse meu chart e salvar aqui junto no meu chart para eu poder Eu executo aqui, realme, dependency build.

**[10:49]** Não coloquei aqui o chart. Aí, beleza. O que ele vai fazer? Ele vai pegar essa dependência e vai salvar aqui junto. Eu tenho aqui zipado a dependência e vai salvar aqui junto aqui ó eu tenho aqui zipado a dependência com o MongoDB se eu executar esse cara agora cadê? Não vou botar aqui ó debug executo ele vai criar até mais elementos deixa eu ver aqui que aconteceu container 0 secret map ref env from source deixa eu dar uma olhada no que aconteceu deployment... ah é secret hatch tava aqui errado beleza faz certo que dá certo agora foi colocar agora para verificar tem muito mais elementos aqui ó e cria muito mais objetos porque tem inclusive ele tá bem mais completo que ele cria os service account ele vai criar o o network policy esse cara se não me engano ele não bota o

**[12:30]** network policy a não ser que eu configure não pedir mas o service account ele cria também vai criar as regras de RBAC se não me engano ele nem cria o mongodb utilizando deployment, ele utiliza deixa eu ver aqui, ele utiliza como stateful set se não me engano, deixa eu dar uma olhada aqui ele faz aqui muito mais configurações, deixa eu dar uma olhada aqui como é que ele faz, ah não, no caso ele está utilizando deployments, ah é porque eu tirei o volume, não tirei o volume e ele não vai utilizar, mas se eu olhar aqui na documentação, o comum dele, o default é utilizar stateful set, deixa eu dar uma olhada aqui persistente cadê? Ah serve-se cadê aqui qual cadê o modo dele não é aqui, image, architecture, não, load update, também não é aqui, load balancer, o balanço não faz o que é o que pode fazer mesmo os ciclos aqui ó use state

**[14:21]** full set ou passou na minha cara aqui ó se eu colocar para utilizar, é porque o default dele é falso, mas eu posso colocar para utilizar statefulset no lugar de deployment, mas aqui no caso não é, me enganei só no default, default dele é falso, mas você vê que aqui ele é muito mais completo certo vamos testar esse cara agora rodar aqui vamos ver aqui o que aconteceu, Fate Create Secret Version 1 não faltou aqui o piper base64 b64 encode botar também o cota certo certo, já cai e não deixa, agora foi, pubctl getall está alto, fazendo um processo aqui de criação, está terminando aqui o mongodb rodando aqui o MongoDB rodando aqui

**[16:10]** e aqui já tá criando tá criando aqui ainda o MongoDB já está rodando, só deixar aí ficar pronto aqui o container do MongoDB ficar pronto já está, vamos testar agora aqui api.aula.kubedev swag vem aqui, executo olha lá, funcionou novamente então é assim que eu trabalho com dependência com os meus charts no Helm

---

← [Named Templates](../m23-helm/dp15-m23-a08-named-templates.md) · [Notes](../m23-helm/dp15-m23-a10-notes.md) →
