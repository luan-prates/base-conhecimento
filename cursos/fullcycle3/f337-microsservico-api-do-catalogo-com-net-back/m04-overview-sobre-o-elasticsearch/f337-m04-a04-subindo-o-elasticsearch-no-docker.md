---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Overview sobre o ElasticSearch"
aula: 4
titulo: "Subindo o ElasticSearch no docker"
duracao: "06:33"
status: transcrita
conteudo_id: 11451
video_id: "25e0dd6c-03e7-4a7d-8c68-a02552b63491"
temas: []
---

# Subindo o ElasticSearch no docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Overview sobre o ElasticSearch](f337-m04-overview-sobre-o-elasticsearch.md)

← [Índices e documentos](../m04-overview-sobre-o-elasticsearch/f337-m04-a03-indices-e-documentos.md) · [Operações básicas](../m04-overview-sobre-o-elasticsearch/f337-m04-a05-operacoes-basicas.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais mola aqui do nosso curso. É agora que nós já entendemos um pouquinho como o Elasticsearch funciona, vimos quais são os componentes básicos de um cluster do Elasticsearch, o que são índices, o que são documentos e assim por diante. Nada melhor do que nós entendermos na prática todos esses conceitos, né? Como nós aplicamos esses conceitos utilizando e brincando com o Elasticsearch. Bom, pra isso nós precisamos de uma instalação do Elasticsearch e nós iremos utilizar um arquivo docker-compose com a definição do container do Elasticsearch e esse arquivo também será o arquivo que nós iremos utilizar para todo o nosso ambiente sandbox. Então qualquer aplicação, qualquer container que nós precisarmos rodar aqui na nossa máquina pra testar a aplicação, nós iremos especificar dentro desse docker-compose file.

**[00:45]** Então vamos lá, botão direito aqui na solution, nós iremos adicionar um novo item, esse item será chamado de docker-compose.yml, docker-compose normal mesmo e caso você não se lembre, no último curso, no curso sobre o microserviços do Admin do Catálogo de Vídeos nós criamos também um docker-compose e ali nós especificamos o Elasticsearch. Nós estávamos utilizando o Elasticsearch para a ingestão de logs, então nós podemos utilizar essa mesma especificação. Eu tenho aqui o docker-compose já aberto, então eu vou copiar o arquivo. Esse arquivo, caso você não se lembre, ele está na pasta elastic e docker-compose. Já é o arquivo na raiz da pasta elastic. Beleza, aqui temos a definição, a versão do docker-compose, e serviços nós temos o Elasticsearch, nós temos aqui a imagem que está na versão 7.17.10 e aqui eu vou alterar simplesmente a versão, vou colocar 0.12, que é a versão mais atual no momento em que eu estou gravando.

**[01:45]** O container name nós vamos deixar o mesmo ou podemos alterar também, fica a seu critério. Nós vamos colocar aqui o restart unless stopped, ou seja, ele sempre vai reiniciar, a não ser que a gente pare manualmente essa instância do docker, essa instância, na verdade, desse container. Nós vamos especificar também o volume, onde os dados serão armazenados, da mesma forma como nós especificamos também para o microserviço do administrador do catálogo. Environment, simplesmente dizendo aqui que nós vamos trabalhar com um único nó, simplesmente no ambiente sandbox, no nosso ambiente local aqui, então nós vamos deixar como single node. E as portas padrões aqui, que é a 9200 e a 9300. E bom, nós precisamos especificar também uma network, então nós vamos colocar aqui network, vamos trabalhar com a rede padrão mesmo, com a rede default, e o nome dela será Catalog API.

**[02:43]** Eu vou salvar, e bom, gostaria também de adicionar aqui o Kibana, que é outro componente que nós utilizamos no curso anterior, para criação de dashboards, para visualização dos logs. Então, o Kibana é um client do Elasticsearch, nós conseguimos criar várias coisas no último curso, como eu já mencionei, nós criamos um dashboard, nós também visualizamos todos os logs, foram, vamos dizer assim, geridos pelo Elasticsearch, mas ele também possui outras ferramentas, e uma delas é a DevTools, através dela nós conseguimos utilizar as operações que o Elasticsearch expõe, todas as operações através de sua API REST, nós veremos isso na próxima aula. Mas eu já vou configurar o Kibana aqui, para nós termos o nosso ambiente preparado para o hands-on na próxima aula, beleza?

**[03:30]** Então, eu vou copiar aqui a mesma definição que nós utilizamos para o admin do catálogo. Beleza? Temos aqui a definição da imagem do Kibana, porém nós vamos utilizar a versão 7.17.12 para acompanhar sempre aqui a mesma versão, tanto do Elasticsearch quanto do Kibana. O nome do container é a mesma coisa, nós podemos utilizar o mesmo, ou alterar, fica a critério. A restart, eu vou colocar a unless-stopped também. Então, eu vou deixar aqui um fader, vou colocar a unless-stopped. E a porta, porta padrão também, nós estamos usando o byte aqui na porta 5.6.0.1. O environment, nós estamos especificando simplesmente o URL do Elasticsearch, que é elasticsearch9200, que é justamente o host e a porta onde o Elasticsearch está rodando.

**[04:23]** Beleza, nós vamos colocar aqui que esse container depende do container do Elasticsearch. Nós vamos salvar esse arquivo, vamos até o terminal do PowerShell, já estou aqui com o terminal aberto, e como você já sabe, nós vamos rodar docker-compose-up-d. É isso, os nossos containers já estão rodando. Para validar, eu vou abrir aqui o docker desktop, desculpa, e aqui nós já podemos ver os nossos dois containers, tanto o Kibana quanto o Elasticsearch. Eu vou abrir aqui o meu navegador, para nós validarmos se de fato as instâncias subiram com sucesso. Vou só redimensionar, beleza. Nós vamos acessar localhost e a porta 9200, que é onde está rodando o nosso Elasticsearch, e aqui, perfeitamente, nós temos o cluster name que é docker-cluster, o nome padrão que o docker dá, nós podemos alterar o nome desse cluster aqui, mas nós vamos manter dessa forma a versão que nós especificamos, e assim por diante, o tagline e o noforsearch.

**[05:28]** Então, está tudo certo. E agora nós vamos acessar também o Kibana, e a porta do Kibana aqui é a porta, deixa eu verificar, vamos voltar, porta 5601. 5601. Nós temos aqui que o serviço está indisponível, porém, se nós dermos um refresh, beleza, provavelmente teve algum problema ali e ainda não tinha se iniciado corretamente, mas somente com o refresh ele já funcionou. Bom, nós já vimos essa tela aqui no curso anterior, então, se nós abrirmos o menu, nós temos as opções de dashboard que nós criamos também no último curso, part analytics, com o discover, o dashboard, e assim por diante. E aqui mais embaixo, nós estamos interessados justamente nesse menu DevTools, que é justamente o que nós vamos utilizar.

**[06:18]** Inclusive, eu já tenho aqui algumas informações, alguns comandos que nós estaremos utilizando na próxima aula, e eu vou explicar para vocês cada um desses comandos. Porém, por hoje é só, eu espero que você tenha gostado, vejo você na nossa próxima aula.

---

← [Índices e documentos](../m04-overview-sobre-o-elasticsearch/f337-m04-a03-indices-e-documentos.md) · [Operações básicas](../m04-overview-sobre-o-elasticsearch/f337-m04-a05-operacoes-basicas.md) →
