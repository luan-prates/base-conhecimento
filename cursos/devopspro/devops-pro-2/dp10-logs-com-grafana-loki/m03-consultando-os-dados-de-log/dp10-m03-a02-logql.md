---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Logs com Grafana Loki"
modulo: "Consultando os dados de Log"
aula: 2
titulo: "LogQL"
duracao: "25:25"
status: transcrita
conteudo_id: 228
video_id: "a04b27db-ef1d-436a-854e-cf2686091181"
temas: []
---

# LogQL

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Logs com Grafana Loki](../dp10-logs-com-grafana-loki.md) › [Consultando os dados de Log](dp10-m03-consultando-os-dados-de-log.md)

← [LogCLI](../m03-consultando-os-dados-de-log/dp10-m03-a01-logcli.md)

## Material complementar

### Código Fonte

Código-fonte completo referente à aula, com todos os exemplos desenvolvidos.


import requests
import random
import time


URL = "http://165.227.253.109/produto"
lista_produtos = []

def popular_lista():
    global lista_produtos
    lista_produtos = []
    for item in get_all():
        lista_produtos.append(item["id"])
    print(lista_produtos)

def get_all():
    r = requests.get(url = URL)
    return r.json()

def get_by_id(id):
    r = requests.get(url = URL + "/" + str(id))
    popular_lista()
    return r.json()

def add_produto(produto):
    r = requests.post(url=URL, json=produto)
    popular_lista()
    print(lista_produtos)

def delete(id):
    r = requests.delete(url = URL + "/?id=" + str(id))
    popular_lista()
    return r

popular_lista()

while(True):
    n = random.randint(1,1000)

    if(n % 5 == 0 and len(lista_produtos) > 0):
        delete(random.randint(1,len(lista_produtos)-1))

    if(n % 2 == 0):
        add_produto({"nome": "Produto","preco": 1000,"categoria": "Categoria"})

    get_all()
    print("Executou")
    print(len(lista_produtos))
    time.sleep(1)

## Transcrição

**[00:00]** Agora que o LogSeg já está instalado, vamos ver como é que funciona o LogQL, que é a linguagem de consulta dos logs. Ele é muito parecido com o PromQL, do Prometheus, mas no final, no resultado da busca baseada em labels, ele vai me devolver um stream, que é justamente o dado do log, e depois eu manipulo esses dados. Vamos ver na prática melhor como funciona. Para começar a consultar os logs eu preciso primeiro ter logs. Então eu vou mostrar pra você aqui o kubectl, get pods, eu tenho a aplicação aqui rodando, tá rodando normal como eu fiz antes, utilizando a API de cadastro de produto, está um pouquinho lento aqui, mas beleza, já está mostrando aqui, estou utilizando DigitalOcean também, mas pode utilizar aí, Kind, K3D, K3S, tanto faz, não tem problema nenhum, beleza, está aqui rodando, eu criei aqui para essa situação um script em python onde eu vou ficar fazendo várias operações eu vou fazer get post put fazer várias operações aqui na api para a gente começar a ver alguns logs sendo gerados aqui na aplicação, certo? Então eu vou executar esse cara, mas para isso eu vou criar aqui uma janela a mais, certo?

**[01:32]** Deixa eu dar um zoom aqui, não vai fazer tanta diferença, porque isso só vai ficar rodando aqui, mas deixa eu botar aqui certinho, beleza. Python 3, eu vou colocar esse script na plataforma você tem que ter o python instalado vou botar o passo a passo de instalação do python mas é bem simples executo ele já começou a executar pra mim ali as operações que eu coloquei no script. Opa, deu um erro aqui, não tem problema, roda de novo aqui a aplicação, beleza, e ele vai ficar ali executando. Tá rolando. E agora, só para ter certeza, deixa eu ver aqui, ó, kubectl get pods, vou pegar aqui o meu pod, copiar aqui o nome dele, kubectl, logs, ah, está gerando os logs aqui para mim no console, beleza, deixa eu diminuir um pouquinho esse cara aqui, está certo, já tem aqui o log, e agora eu vou começar a consultar esses logs utilizando o log-sele mas antes eu preciso novamente criar o port forward aqui para poder acessar localhost o meu log, certo? vou criar aqui, opa deixa eu fechar aqui, deixa eu criar ele aqui lateral, a gente também não vai ficar acessando muito ele, mas deixa eu só conferir aqui o nome do serviço é lock, a porta é a 3100, eu vou executar aqui beleza já tá aqui rodando eu abri aqui um

**[03:50]** navegador deixou a mulher aqui 3100 barra matrix tá lá, estou acessando então o log, beleza tudo certo, então eu tenho aqui o console que a gente vai utilizar de consulta o port forward e eu tenho aqui também o script rodando, beleza, vamos dar uma olhada aqui, fechar aqui e vamos executar as nossas consultas, como eu falei, o LogQL funciona muito parecido com o Prometheus, trabalhando com consultas baseadas em labels. E o primeiro comando que eu vou utilizar aqui é o que eu utilizei lá no teste de instalação do LogSérieI, instalação do log-serie-i que é o log-serie-i-labels. Esse cara ele vai mostrar pra mim quais as opções de labels que eu tenho pra criar a seleção do meu log, pra filtrar o meu log. Lembrando que eu faço a seleção do log baseado nas labels e ele vai me trazer como retorno o string que é o log em si, é o dado do log e que eu também posso utilizar outros comandos para formatar melhor esse log, para visualizar e até para fazer uma subseleção.

**[05:18]** A gente vai dar uma olhada nisso aqui também, mas vamos focar aqui na seleção primeiro. aqui também mas vamos focar aqui na seleção primeiro então beleza eu tenho aqui ó a minha label job que é que eu vou utilizar aqui tem o app tem container tem uma porrada mas eu vou utilizar aqui o job e pra verificar o que eu posso utilizar como valor de seleção eu vou executar aqui ó log cli labels job ele mostra para mim quais opções de valores que eu tenho para essa label no caso aqui eu vou focar nesses dois na verdade eu vou focar na API no MongoDB eu não vou ver o log dele não, vou ver da API então eu vou focar nesse valor aqui então eu vou selecionar os logs que pertencem a seleção de job onde eu tenho a label job e o valor dessa label é default api certo para isso eu vou executar uma query eu tenho que botar aqui uma string eu tenho que passar string dessa seleção dessa query e eu vou fazer novamente bem parecido com o promqr abro chaves coloco aqui o job e o nome no caso vai ser default barra api nada nada que eu inventei só peguei aqui do que já tem aqui como resultado essa query certo executo a não me retornou

**[07:00]** que que houve que acontece a putz tem a colocar aqui ó entre aspas porque ele recebe uma string tem que botar aqui aspas simples e aspas duplas agora sim ele retorna pra mim os logs que eu tenho nessa filtragem aqui recebendo o job default API certo? Pô legal tem aqui os logs mas cara estou pegando todos os logs eu posso agora melhorar essa seleção essa seleção eu no caso aqui utilizei só igual né tem aqui só o filtro de igual, mas assim como no Prometheus, eu posso utilizar aqui várias seleções diferentes, eu posso utilizar o job igual, que é o que eu fiz aqui, eu posso colocar aqui também utilizando negação, onde ele vai fazer dessa forma aí vai mostrar tudo que não é do log certo vai mostrar aqui ó do cilium me mostrou aqui esse aqui do caso do cilium deixa eu ver aqui outro aqui ó do mongo então tudo que não é da API, ele vai me mostrar. Aqui, ó, AppMongo, ContainerMongoDB.

**[08:27]** Aqui, ó, Job, DefaultMongoDB. Tudo que não é da API, ele me mostra. Ao passo que se eu vir aqui, ó, botar API, ele já vai me mostrar o contrário. Ele já vai me mostrar o da API. Deixa eu ver se eu acho aqui o valor da API. Cadê? Aqui, ó, default, cadê o aqui ó, API, certo? O job default API e os dados da aplicação em si, ó, log level, o controller, aqui ó, no caso a mensagem entrou no get all, a ação que eu estou utilizando, isso aqui são todos da API. Além de igualdade e a não igualdade, né, diferente, ele também aceita expressão regular.

**[09:26]** Então eu posso colocar aqui, deixa eu achar aqui no meu teclado, beleza, aqui ó, igual to, ele vai considerar isso aqui expressão regular. posso colocar uma expressão regular posso colocar dessa forma copiar aqui botar aqui ó um pai que deixou colar e vou botar mong que ele vai fazer dessa forma ele vai selecionar todos que o job foi igual a API e o Mongo. Executo. E ele vai, aqui, filtrar para mim. Ah, é MongoDB. Faz certo que dá certo. É isso aqui. Deixa eu só confirmar aqui em cima. Aqui, o job API. Ué, cadê mongodb deixa eu dar uma olhada aqui é log cli labels job deixa eu só confirmar se é ah é mongodb de fumo mongodb mesmo dá uma olhada aqui é o da minha aplicação a rapaz é que aqui eu tenho os principais resultados aqui do meu do meu da minha aplicação e mostra que o default dos últimos eu vou fazer o seguinte ó um outro recurso que eu posso colocar aqui é definir o limite de mil registros aí vai me mostrar mais registros agora eu consigo ver mais coisas aqui ó isso tudo são os logs que ele está gerando aqui ó minha aplicação está rodando freneticamente aí ele vai me mostrar aqui uma porrada

**[11:09]** deixa eu subir aqui mais ele já está me mostrando uma porrada aqui, deixa eu fazer o seguinte tirar aqui o MongoDB, melhor, vou tirar a API deixa eu ver aqui ebook que eu tenho vou botar aqui mostra o filho e aqui em cima em algum lugar vai tomar o sim um filho um filho um filho um cabelo mongol de b o bbv botar a p eo cim agora acho que vai pegar o api e cadê o signo?

**[13:06]** cadê o signo? aqui, ó e agora eu tenho o signo também então eu tenho um dos dois e eu posso colocar também dessa mesma forma eu posso colocar negação tirando aqui o igual colocando aqui exclamação ele vai fazer a mesma coisa o que não tiver nessa expressão regular já me mostra o lock mostra aqui tendo o lock vai ter uma porrada, vai ter os outros que não fazem parte do signum e da API certo? então eu posso selecionar por igualdade diferença e igualdade diferença mas baseado em expressão regular, me trazendo o resultado que vai ser o stream do log, que é justamente o valor aqui dos logs, o resultado dos logs.

**[14:01]** Esses logs, eles estão meio que mal formatados. Lembrando também, também posso colocar esse limite aqui a quantidade de registros certo o seguinte também esse log aqui está mal formatado nem mostra direto a expressão mostra o resultado inteiro eu não consigo visualizar isso melhor certo mas pra visualizar melhor esse cara eu consigo pegar o resultado que vai ser o stream e formatar ele colocar num outro formato e esses formatos eu chamo de expressões de parceria ou se no caso na documentação tá parcer expression eu consigo pegar o stream e fazer um parcer desse resultado certo então eu consigo dessa forma aqui ó passando deixa eu utilizar a mesma query no caso aqui eu só vou usar o da api acertar esse cara, botar ele aqui com chaves, botar só o igual e agora eu vou formatar esse cara, vou utilizar aqui um pipe, que esse pipe ele simboliza o seguinte, com o resultado dessa query você vai pegar esse string e vai executar aqui essa expressão de parcer esse parcer expression e aqui no caso vou usar o log fmt e formatar com o formato de padrão de log ele já muda aqui o modo que eu visualizo aqui não

**[15:41]** fica tão claro porque como eu estou utilizando o console e não formata legal quando a gente for ver no grafana que vai ser com a ferramenta visual fica mais claro essa visualização aí eu volto nessa square aqui para ver melhor certo mas eu posso utilizar como parcer expression tanto JSON quanto logFmt e o regex também. Eu também consigo criar expressões regulares para formatar. Mas você vê que a gente até mudou a posição aqui no console. Por quê? Porque ele começa a mostrar aqui. Event ID igual a 0. Log level igual a info. Logger. Ele vai mostrando aqui os elementos com aqui as label de chave valor certo e baseado nessas labels aqui depois da formatação a gente consegue fazer um filtro também eu consigo filtrar da seguinte forma eu venho aqui e formato log fmt certo? passo aqui um pipe de novo e digo eu quero a action igual a get ele vai lá e mostra para mim, todos em que a action é igual a get.

**[17:06]** Cadê a action? Aqui, action, get. Certo? Então, não só na formatação, que vai ficar mais claro no Grafana, mas também para a gente criar subfiltros. Então, eu consigo pegar o stream, pegar o resultado da query, formatar esse cara utilizando um password expression e utilizar labels, expressões de labels ou filters expressions também aqui, utilizando a formatação que eu defini certo? eu também posso fazer o seguinte eu posso filtrar sem formatação, posso colocar aqui esse cara aqui deixa eu ver se está certo aqui está ok executo tem que ser um string aqui olha lá ele vai também filtrar dessa forma utiliz utilizando essa forma aqui, só que dessa forma aqui, ele vai pegar e filtrar onde tiver get ele vai pegar a busca no resultado do stream inteiro muito parecido ali com o que o Elastic faz e dessa forma aqui fazendo o Pastel Expression eu consigo filtrar pelo campo correto no caso a Action, você vê que já muda aqui, tanto que ele até faz uma seleção diferente, porque ele está filtrando de formas diferentes.

**[18:48]** Então, dessa forma aqui, eu estou buscando só onde tem action, e dessa forma aqui, eu estou buscando em toda a expressão onde tem o get, não importa onde ele estiver no resultado do spin. Eu vou fazer de qualquer forma. E essa expressão aqui funciona também da mesma forma com a forma de busca aqui. De igual, diferente e expressão regular. Posso colocar aqui igual. Posso colocar aqui diferente opa, está errado aqui, no caso aqui tira o pipe, bota aqui ó, ele vai procurar onde estiver diferente, tanto que aqui ele está dando erro de esterilização, aqui no caso é o delete, certo? Posso botar aqui também expressão regular, aí no caso, volto o pipe, tiro o igual e vem o till, e eu boto aqui, por exemplo, get post post e vai me mostrar os dois post, get, get, post e mesma coisa diferente vem aqui, vai para a exploração, e vai me mostrar tudo que não tiver get e nenhum post find one delete certo?

**[20:26]** e vai mostrar os outros resultados então posso fazer aqui dessa forma filtrando direto no screen ou posso também fazer aqui buscando direto mas com formatação e utilizando o campus certo? então tem essas duas formas de seleção. Aí vai cada caso que você quer utilizar. Fora isso, eu também posso pegar o resultado do stream, fazer um pass e formatar melhor o resultado. Porque dessa forma que está aqui, eu não consigo visualizar muito bem. Está esquisito a visualização eu consigo pegar esses dados e formatar porque não é tudo que está aqui que eu quero ver, às vezes eu quero ver simplesmente um dado específico ali do meu log, então consigo fazer isso utilizando format expression eu vou utilizar a mesma query faço aqui o path e agora eu adiciono aqui um outro cara que é o line format aí com line format eu vou passar aqui a expressão de formatação e ele funciona bem parecido com um template do helmm, que também é baseado em Go então eu utilizo o modo de template do Go eu boto aqui o URL, aí eu vou exibir só a action e a URL num log formatado executo opa, ah, não fechei aqui, pera aí, não fechei aqui a expressão da query, executo,

**[22:12]** olha lá, ele mostra para mim, cadê a formatação, aqui, ele mostra para mim o post e a url, o post e a url e mostra pra mim exatamente isso no caso esses jogos aqui não tem nem a action e nem a url então ele mostra dessa forma assim ó vazio sem nada então tem que melhorar esse cara inclusive vamos fazer o seguinte vamos seguir aqui ó formatação vamos botar aqui um pai também buscando que buscando a forma que esse cara tenha a action opa action igual ao get vou botar aqui dessa forma executo olha lá, ele retorna para mim get e a url certo?

**[23:21]** então eu consigo utilizar aqui dessa forma se eu quiser colocar aqui action é igual a get ou o post eu não posso utilizar a expressão regular aqui eu vou utilizar o seguinte eu vou ver aqui ó or action igual a post. Tiro aqui e executo. Aí no caso eu vou botar OR ou END, tanto faz. Tanto faz cada operação, O e E. Posso utilizar os dois. GET e POST. Aí vai me mostrar aqui mostrar aqui formatadinho do jeito que eu quero, certo?

**[24:08]** E eu posso também mudar isso aqui, botar action no caso eu executa a morte em foguete ea url então dessa forma eu vou conseguir filtrar os jogos que estão armazenados lá no meu rock muito parecido com o Prometheus, inclusive eu posso fazer uma combinação de queries, a gente vai ver isso quando estiver vendo o Grafana, e você consegue montar essa forma mais eficiente de filtragem dos seus logs, certo?

**[25:01]** Utilizando o Passer Expression, o Filter Expression e também o Format Expression. Eu vou colocar aí embaixo na plataforma a referência da documentação para vocês verem as outras expressões que eu posso utilizar de formatação, porque não tem só o Line Format, ok? Aí agora é questão de exercitar.

---

← [LogCLI](../m03-consultando-os-dados-de-log/dp10-m03-a01-logcli.md)
