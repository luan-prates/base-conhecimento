---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Services"
aula: 2
titulo: "Utilizando ClusterIP"
duracao: "10:34"
status: transcrita
conteudo_id: 6855
video_id: "45b95e75-c7d3-47cd-bc6a-579aa553c8ea"
temas: []
---

# Utilizando ClusterIP

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Services](f305-m04-services.md)

← [Entendendo o conceito de services](../m04-services/f305-m04-a01-entendendo-o-conceito-de-services.md) · [Diferenças entre Port e targetPort](../m04-services/f305-m04-a03-diferencas-entre-port-e-targetport.md) →

## Transcrição

**[00:00]** Bom pessoal, chegou a hora de a gente colocar a mão na massa e ver qual é que é dessa história desse tal de service. Então vamos lá, vamos brincar com esse cara aqui. Eu vou criar um arquivinho aqui de manifesto chamado de service.yml. Nesse meu arquivo de service, adivinha o que eu vou fazer? Eu vou criar aqui o nosso primeiro service. Então vamos lá, api-version, vou colocar v1, o kind nesse caso, adivinha qual kind vai ser? Vai ser service, é o tipo do nosso objeto. Metadata, a gente vai colocar o nome do meu service, então vou colocar aqui por exemplo o GoServer, por exemplo, eu poderia até colocar service na frente somente pra gente ter explicitamente que isso é um service, mas eu não preciso no final das contas. E agora aqui eu vou colocar uma spec basicamente. O que essa spec vai fazer? A especificação do nosso serviço. Primeira especificação que eu quero colocar aqui é o que a gente chama de selector. Mas Wesley, o que é um selector?

**[01:08]** Vamos lá, quando eu coloco o selector, esse cara aqui vai ser o responsável por filtrar todos os pods que vão estar incorporados nesse serviço, ou seja, imagina que eu tenho 500 pods na minha aplicação, quando eu acessar o meu service, quais pods devem estar associados a esse serviço? Então por conta disso a gente tem um selector, algo que a gente usa pra filtrar e saber quais pods a gente vai fazer essa associação. Agora olha só que interessante, a gente não tem aqui no nosso, deixa eu fechar aqui, a gente aqui no nosso deployment, a gente não tem aqui selector, match labels, app, go server, esse cara aqui é o responsável por indicar qual cara que a gente vai fazer essa seleção.

**[02:04]** Então nesse caso é app, go server. Então o que eu estou falando aqui no meu selector no final das contas? Eu estou falando, olha meu service, seguinte você vai pegar todos os pods cuja ele tem ali na parte de match labels dentro do selector dele, onde app é igual a go server, ok? E daí ele vai filtrar, ele vai falar opa esse deployment tem como label aqui no match labels app igual a go server, tem? Então todos os pods desse deployment vão fazer parte desse serviço. Então esse é o filtro, é dessa forma que você consegue diferenciar um serviço do outro. Às vezes eu crio um serviço do endinex, ele vai filtrar apenas os pods que tem um match label com a regra lá que a gente colocar app endinex, server 2.endinex, você escolhe o tipo da label que você quer colocar aqui. No nosso caso aqui, selector, app, go server.

**[03:10]** Então quer dizer o que? Que nesse momento ele vai pegar todos os pods que o match labels aqui está como app 2.go server, legal? Outra coisa aqui importantíssima, legal? Que vai ser o seguinte, type, legal? Qual que é o type desse nosso serviço? Por padrão, de forma geral, nós temos aí quatro tipos de serviço. Um tipo de serviço é o cluster IP, node port, load balancer e a gente tem até um que a gente chama normalmente de headless server. Nesse momento, nesse vídeo aqui, eu quero explorar com você um pouco mais a parte de cluster IP. A gente já vai falar sobre serviço, eu vou mostrar pra você um pouquinho mais na prática como que isso funciona.

**[04:03]** Então vou colocar assim, cluster IP, legal? E agora eu vou colocar aqui, port, quais são as portas que eu vou acessar nesse momento em relação a esse cara aqui. Então nesse nosso caso aqui, eu vou dar um nome pra essa porta, você não é obrigado a colocar, mas eventualmente você pode ter um serviço que expõe várias portas, então normalmente é recomendável você colocar. Uma outra coisa que é interessante é que é recomendável sempre você colocar alguma coisa, traço alguma coisa pra definir o tipo de porta. Então nesse caso eu vou colocar o server, traço o serviço aqui mesmo pra definir o nome dessa porta aqui pra gente. Mas agora a gente tem que lembrar uma coisinha aqui, esse nosso serviço go, no nosso container, a gente está disponibilizando, aqui não está colocado, a nossa porta 80, ou seja, quando alguém acessa a porta 80 do nosso container, a gente consegue trabalhar.

**[05:09]** Então vou chegar aqui no cluster e vou colocar assim, port 2.80 e eu vou colocar aqui também protocol TCP. E prontinho galera, a gente já tem o nosso serviço criado aqui nesse momento. Vamos ver como é que essa parada funciona? Vamos botar esse cara pra rodar? Vamos! Então como que eu faço? Cubectl, apply-fk8s, service, vou dar um enter e pronto, criou o meu serviço. Wesley, ele criou? Como que eu sei que criou o serviço Wesley? Seguinte, Cubectl, get services ou get svc, tanto faz, ele vai trazer aqui pra você.

**[06:08]** Deixa eu dar um clear aqui, pra gente ver um pouquinho melhor. Então, o que acontece galera? Nós temos agora aqui dois serviços, esse serviço aqui, kubernetes, ele é o serviço padrão do kubernetes, que ele vai utilizar para receber requisição, API, etc. E esse outro serviço aqui, é o serviço que nós criamos. E se você olhar agora aqui, ele tem um type chamado de cluster IP, e o mais interessante nesse momento, é que ele tem o que? Ele tem um IP 10.9.6.8.2.2.3.2. Não se preocupe, o próprio kubernetes nesse caso aqui, ele gerou pra gente. Mas eu não sei se você acabou percebendo, é que esse cluster IP, ele é um IP interno do servidor.

**[07:05]** Então, todo mundo que estiver dentro do meu kubernetes, e tiver esse, e conseguir acessar esse IP, ele vai bater nesse serviço, esse serviço aqui, vai escolher qual daqueles pods, ele vai conseguir acessar. Bacana? Então, isso aqui é algo muito, mas muito importante mesmo, para você ter essa ideia. Então, ou eu chamo o cara pelo IP, ou inclusive, o próprio kubernetes, ele trabalha com resolução de DNS, então eu posso chamar o cara pelo nome do serviço mesmo. Então, vamos imaginar que eu tenho uma aplicação X, e vamos imaginar que esse cara é um banco de dados.

**[07:53]** Eu quero fazer uma conexão com o banco de dados, então, por exemplo, eu coloco root, dois pontos, root, arroba, go server, traço o serviço. Então, isso aqui vira o meu host. Então, esse host aqui, ele é visível aqui dentro do kubernetes. Então, sim, você vai poder acessar esse cara. Então, na maioria das vezes, o que vai acontecer é que você vai chamar o cara pelo nome, e não necessariamente pelo IP, apesar de ele ter um IP, legal? Wesley, como que eu acesso esse cara agora aqui? Vamos lá. Lembre, eu estou fora do cluster, eu não consigo entrar no cluster e acessar esse cara. Então, o que eu consigo fazer novamente é um redirecionamento de porta, para que quando eu acesse uma porta da minha máquina, eu consiga fazer o que no final das contas?

**[08:50]** Acessar esse determinado serviço, legal? Então, isso aqui que eu vou querer fazer agora com você. Como que você faz isso? Usando o port forward. Port forward, se você olhar aqui, kubectl port forward, e lembra que a gente estava usando como pod aqui? Agora não vai ser mais pod, vai ser service. E aqui você vai colocar o nome do serviço, que é go-server-service, a porta 8000 para a porta 80, aqui pra mim. Vamos lá. Prontinho, ele já está fazendo esse apontamento. Agora, o que eu posso fazer? Vamos aqui, eu vou dar um curl http://localhost 2.8000 e eu tenho aqui o hello full cycle. Então, qual que é a diferença disso aqui que a gente fez agora, do que da outras vezes? É que da outra vez, a gente fez isso chamando de um pod, diretamente de um pod. Agora a gente está fazendo isso chamado de um serviço. E esse serviço aqui, quando é chamado, ele vai escolher automaticamente um daqueles 10 pods que a gente colocou, para distribuir a carga ali pra gente. Maravilha? Então, esse é o nosso primeiro tipo de serviço, o famoso cluster IP. Maravilha? No próximo vídeo, a gente vai ver outro tipo de serviço aí também. Abraços!

---

← [Entendendo o conceito de services](../m04-services/f305-m04-a01-entendendo-o-conceito-de-services.md) · [Diferenças entre Port e targetPort](../m04-services/f305-m04-a03-diferencas-entre-port-e-targetport.md) →
