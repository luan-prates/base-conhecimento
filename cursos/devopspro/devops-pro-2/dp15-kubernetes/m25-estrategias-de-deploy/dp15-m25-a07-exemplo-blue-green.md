---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Estratégias de Deploy"
aula: 7
titulo: "Exemplo Blue/ Green"
duracao: "10:08"
status: transcrita
conteudo_id: 193
video_id: "ff3a8d35-ffed-4c62-978f-b3c2905a2fda"
temas: []
---

# Exemplo Blue/ Green

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Estratégias de Deploy](dp15-m25-estrategias-de-deploy.md)

← [Blue / Green](../m25-estrategias-de-deploy/dp15-m25-a06-blue-green.md) · [Canary](../m25-estrategias-de-deploy/dp15-m25-a08-canary.md) →

## Transcrição

**[00:00]** Agora nós vamos ver como trabalhar com o Blue Green Deployment, onde eu vou ter a minha versão atual, com a minha quantidade de réplicas. Eu vou fazer um espelho de réplicas, só que da versão mais nova, e vou fazer essa troca imediata. E para começar, eu vou utilizar a mesma base que eu tenho aqui anteriormente. Só que eu vou ter que fazer algumas alterações a mais nesse deployment. Primeiro que eu vou ter que criar um deployment novo. Eu vou ter que fazer uma copy aqui, deixa eu já começar. Vou fazer aqui, copy deployment v2 e aqui eu vou criar a v1. Por quê? Porque eu tenho que ter dois deployments nesse caso, porque eu tô criando em paralelo e eu vou chavear utilizando o service.

**[00:49]** Então aqui eu tenho a v1 e eu vou ter que adicionar também o label aqui, botando version, botando aqui v1 Certo? Vou botar aqui version V1 A label aqui Também tem que estar batendo Porque tem que estar igual E aqui eu vou botar A mesma coisa Deixa eu botar aqui Version V2 V2 E aqui Eu boto a V2 Também E aqui no caso eu vou estar com a versão 2 da minha aplicação aqui tá com a versão 1 versão 1 certinho tudo ok aqui a quantidade de répteis também igual e agora eu vou alterar também no meu service porque o meu service é que vai chavear qual versão vai estar corrente ali que vai estar utilizando naquele momento, no caso agora eu vou estar aqui pegando a V1 que se eu pegar aqui e colocar dessa forma o que ele vai fazer? Ele vai balancear tanto a V1 quanto a V2 quando eles estiverem em paralelo, eu não quero isso, eu quero que ele pegue só uma versão específica.

**[02:08]** No caso agora, inicialmente, a V1. Então, beleza. Deixa eu olhar aqui o grafana. Nosso grafana está aqui limpo. Beleza, não tem dado nenhum. E eu vou executar aqui. Vou aplicar agora a minha aplicação com a v1 deixa eu limpar aqui kubectl apply f eu vou colocar primeiro o deployment v1 o meu ingress e o meu o meu service aplico, beleza tá aqui os três pubctl get pods tá lá, ó, rodando de boa vou disparar aqui o meu o meu curl, tá aqui, ó eu vou até disparar ele aqui ó, já tá disparando pegando, ó, v1, porque no meu service eu tenho aqui, já está disparando e pegando v1 porque no meu service eu tenho aqui pegando a versão 1, se eu olhar lá no meu grafana, deixa eu dar uma olhada aqui nele, já começou a pegar aqui os dados da minha requisição, pegando os dados da v1, deixa ele pular aqui que depois a gente vai pegar os dados da V2 também, vendo essa troca do Blue Green.

**[03:31]** Deixa ele dar uma estabilizada aqui e eu vou fazer essa troca. Aqui, já deu uma estabilizada, já está aqui o número de requisições interessante no gráfico tem aqui ainda o período de um minuto e eu vou fazer essa alteração para fazer a alteração do meu da minha versão 1 para versão 2 eu vou colocar aqui um bash para poder fazer a troca lá o chaveamento do meu service já vou deixar aqui a janela mas antes eu preciso subir a minha aplicação 2, vou botar aqui o get pos, eu tenho aqui ó a minha aplicação rodando de boa versão 1 eu tenho que incluir, tem que também botar aqui acabou que eu não fiz isso na versão na versão 1, que eu deixei sem a v1 mas aqui eu tenho que botar a v2, senão ele vai atualizar e vai dar um problema aqui no meu deployment eu tenho que ter dois deployments aí separados, com a v1 e a v2 agora eu vou aplicar aqui, kubectl apply f deployment v2 tanto que ele criou, ele criou uma versão, um novo deployment, get pods está lá, ó, criando em paralelo, no caso aqui, ó, com a versão 2, e ele está lá, ó, já está com os dois rodando, mas se eu olhar aqui no grafano, ele só está pegando o 1.

**[05:07]** Por quê? Porque o meu service está com a regra aqui do version também, ele está pegando todos os pods que tem o app, a API versão e o version, no caso, versão 1. Eu tenho que agora fazer a troca disso instantaneamente para poder funcionar o meu bluegreen deployment para fazer isso eu vou utilizar um recurso do kubernetes que é do kubectl que é o kubectl patch eu vou aplicar um patch mudando essa versão mudando essa versão, mudando essas anotações do meu service, ou mudar os metadados do meu service. Para isso, eu vou colocar lá o batch lá do lado, deixa eu pegar ele aqui e voltar lá para o meu Grafana, botar aqui o meu batch aqui embaixo, para poder fazer isso aqui na hora e a gente ver essa troca.

**[06:05]** Eu vou colocar aqui, Cube CTL, Patch, Service, vou botar aqui, API, traço, versão, traço, Service. Vou botar aqui para ele aplicar a troca e eu vou colocar aqui vou botar aqui as chaves primeiro aí eu coloco spec dois pontos coloco aqui as minhas chaves vou colocar agora o meu selector estou mudando para version botar a v2 é isso mesmo deixa eu colocar aqui certinho é isso e eu vou aplicar e vai fazer a troca instantaneamente aplicou o patch e ele já vai começar a mostrar aqui pra mim essa troca de versão instantânea do meu da minha aplicação efetuando aqui o blue green aqui ó fazendo a troca já aqui instantânea aqui está mostrando progressivo porque eu tô pegando

**[07:47]** a amostragem de um minuto se eu colocar aqui por exemplo 5 segundos e a lá ele mostra instantânea tinha dois mil dois aqui né dois é no caso 2000 e botou aqui botou aqui, ó. 2 também. Cara, nem 2 mil. É 2.0, né? Porque é padrão americano. 2.0. E aqui, ó. 2.0. Instantâneo. A mudança foi feita na hora. Tanto que aqui, ó. O volume de tráfego não mudou. Ele foi feito aqui instantâneo. Eu mudei do um para o dois instantaneamente aí no caso se eu quiser deletar agora a versão um eu consigo eu posso aqui sem problema por exemplo CTR delete no caso aqui F deployment versão um posso deletar uma boa porque já foi chaveado aqui para versão 2 ou putz deu algum problema aqui deu alguma treta não foi com sucesso eu posso chavear aqui novamente ó por um numa boa que ele vai fazer esse change também imediatamente ele se change também imediatamente. Fez aqui, daqui a pouco ele começa a coletar os dados e vai estar lá com a troca aqui ó, fez a troca imediatamente para mim, certo? Deixa eu colocar aqui o 2 novamente, vai trocar e eu posso agora deletar a versão um.

**[09:25]** Lembrando o seguinte, ele é legal por conta dessa troca imediata, mas eu tenho aí o consumo em dobro de recurso, porque se eu vier aqui ó, eu tenho as duas versões rodando simultaneamente aqui no meu Clusterubernetes kubectl delete agora eu posso fazer aqui a exclusão do meu da minha versão aqui ó e tá rodando de boaça certo? a troca foi feita com sucesso, aqui foi aquela troca da 1 pra 2 da 2 pra 1 e agora eu troquei de volta mas aí funcionando de boa

---

← [Blue / Green](../m25-estrategias-de-deploy/dp15-m25-a06-blue-green.md) · [Canary](../m25-estrategias-de-deploy/dp15-m25-a08-canary.md) →
