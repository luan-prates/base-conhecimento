---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Instalando e Configurando o Prometheus"
aula: 2
titulo: "Instalação no Docker"
duracao: "18:18"
status: transcrita
conteudo_id: 1297
video_id: "9f2babfb-287a-4d1d-9bdc-5bae5e76604a"
temas: []
---

# Instalação no Docker

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Instalando e Configurando o Prometheus](dp21-m02-instalando-e-configurando-o-prometheus.md)

← [Introdução](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a01-introducao.md) · [Configuração do Prometheus](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a03-configuracao-do-prometheus.md) →

## Conteúdo

#### Docker Compose

```
services:
  conversao-temperatura:
    image: fabricioveronez/conversao-temperatura:v1
    ports:
      - "8080:8080"
    networks:
      - monitoring

  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
    networks:
      - monitoring

volumes:
  prometheus_data:      

networks:
  monitoring:
    driver: bridge
```

## Transcrição

**[00:00]** Bom, o primeiro passo aqui é fazer a instalação em um ambiente Docker, utilizando containers Docker local na nossa máquina. E é importante falar aqui que esse setup eu não recomendo que você utilize em produção, porque vai utilizar o Docker puro, o Docker Compose e por aí vai. Agora, é muito interessante você ter esse setup do Prometheus no seu ambiente de desenvolvimento, você colocar ele num Dev Container da vida e aí quando você começar a desenvolver a sua aplicação o Prometheus subir e você ter ali como consultar as métricas da sua aplicação ou até pro ambiente de estudo pra você fazer aqui o curso e não precisar ali ter um cluster Kubernetes o tempo todo, fechado? Então não utilize aqui em produção.

**[00:45]** O objetivo agora é fazer aqui a criação do Prometheus, fazer aqui a execução dele com uma aplicação muito simples. Então eu vou utilizar aqui uma aplicação que provavelmente você já conhece, que é a conversão temperatura. Uma aplicação aqui em Node.js que simplesmente é uma aplicação web que converte Fahrenheit para Celsius e Celsius para Fahrenheit. utilizando o ExpressJS que é um framework web em Javascript. Como eu disse, aplicação simples que vai funcionar aqui numa boa e já tem aqui implementado o ease endpoint com as métricas. para implementar esses endpoints. Calma, eu vou mostrar nos próximos capítulos. Vamos focar aqui realmente em fazer o setup do Prometheus com o Docker. Fechado? Então vamos lá. O link do projeto aqui, conversão temperaturei, vai estar aí embaixo caso você precise e a gente vai fazer aqui a instalação do Prometheus.

**[01:45]** Para você dar uma olhada, eu vou abrir aqui o site do Prometeus. Calma aí. Aqui, esse é o site do Prometeus, prometeus.io. Cuidado na hora de colocar no Google, há Prometeus que pode vir também, Prometeus da mitologia grega, então coloca Prometeus.io, Prometeus Kubernetes, Prometeus CNCF, que você vai conseguir acessar numa boa. Vindo aqui na documentação, tem todo o passo a passo de instalação aqui também. Aqui eu tenho os primeiros passos, onde ele fala como fazer aqui o setup na sua máquina local, sem utilizar a Docker. Eu não vou abordar aqui esse tipo de setup, mas tem aqui também a instalação utilizando o Docker, utilizando o Kubernetes e por aí vai. Então, qualquer dúvida pode colocar aqui no nosso fórum, pode colocar lá na discussão, no nosso grupo de discussão, concorde ou vir aqui na documentação para tirar as dúvidas também vou deixar o link aí também da documentação vale a pena você assistir o vídeo e dar uma olhada lá também beleza não só aqui ver o passo a passo de instalação mas também ver a documentação como um todo certo então legal vamos vir aqui eu tô com o meu terminal aberto E primeiro passo você tem que ter o docker instalado na sua máquina e o docker sendo executado, beleza? Senão vai que não tem ainda o docker e aí não vai funcionar de jeito nenhum. Então tendo aí rodando, o próximo passo é, eu vou abrir aqui o terminal, eu tenho aqui o diretório aula.

**[03:15]** e eu vou abrir aqui o meu VSCode, ou qualquer editor que você esteja utilizando, não tem problema nenhum. Aqui no caso eu estou rodando o VSCode mesmo, pode ser o cursor, pode ser qual que você quiser. Beleza, está aqui. E aí? Aqui eu não tenho nada, o meu diretório está vazio. Como eu vou trabalhar com o Docker, eu vou utilizar aqui o Docker Compose, que é o arquivo YAML para declarar aqui a execução de containers. O objetivo não é entrar aqui em Docker e explicar sobre Docker, nada disso. Tem o curso de Docker para isso. Então aqui eu já entendo que você sabe o que é o Docker, Docker Compose, imagem e tudo mais. Então vamos começar aqui. Eu vou criar o meu arquivo compose.yaml e o primeiro passo é colocar para executar a minha aplicação.

**[04:06]** então eu vou declarar aqui os services que vão ser os containers que eu vou executar e aí eu vou definir aqui conversão temperatura ok e aí tudo que é necessário para criar aqui o container a imagem e aí eu vou colocar aqui Fabrício Veronens barra conversão temperatura aqui vou trabalhar com a imagem com a tag v1 você pode utilizar aqui essa imagem aqui também e aí eu vou declarar aqui a porta 8080 que a aplicação utiliza e por enquanto é isso vou fazer melhor Eu já vou aqui declarar a network, a rede que eu vou utilizar. Eu ainda não coloquei, ainda não comecei aqui a utilizar realmente rede, porque eu só tenho um container, mas por enquanto eu já vou colocando aqui para não ter problema. Então já declaro aqui, boto aqui networks, a rede, vou botar aqui monitoramento, poderia ser qualquer outra sem problema.

**[05:08]** E aí, é isso. Tenho aqui criado o meu Docker Compose. Eu vou deixar depois o código aí embaixo disponível também para você pegar aí, caso você queira copiar e colar aqui, mas eu recomendo que você faça esse exercício também. Olha aqui o vídeo, dá uma pausa, digita para você pegar essa memória aqui muscular, para você entender como é estruturada aqui o YAML e todas as partes. Então, ok? Aqui eu já declarei aqui tudo que eu preciso para rodar a aplicação. Vamos testar ela aqui. Vou executar aqui o comando docker compose up-d, certo? E aí eu vou executar. Ele vai baixar aqui a imagem, no caso a imagem eu já tenho aqui. E aí vamos dar uma olhada. Docker container ls.

**[05:56]** aqui ó rodando de boa deixa eu agora abrir aqui local host 8080 tá lá minha aplicação tá rodando e como eu disse se eu vir aqui local host 8080 barra matrix eu já tenho aqui ó o endpoint utilizado para disponibilizar aqui as métricas da aplicação então você vê que esse aqui é o formato que o Prometheus utiliza para ler as métricas da aplicação, do ambiente e por aí vai. Eu preciso disponibilizar um endpoint dessa forma. Como é que faz? Vou mostrar nos próximos capítulos. Por enquanto, só se liga aqui nesse formato que é importante. Você tem que disponibilizar aqui o endpoint. Por padrão, Normalmente é no endpoint barra metrics, mas você pode mudar isso, pode ser um outro endpoint, sem problema nenhum. Depois a gente vai ver como fazer isso em outras aplicações. Então aqui a minha aplicação já está rodando, eu implementei as métricas, tudo certo.

**[07:04]** Agora, eu vou colocar aqui o Prometheus como um outro container. E aí, o mesmo processo. Prometheus. Vou botar aqui Prometheus. O mesmo processo para criar aqui o Cersei. Eu vou chamar aqui de Prometheus. Vou botar aqui a imagem que eu vou utilizar. No caso aqui, eu vou utilizar a imagem Prom. barra Prometheus. E aí, aqui eu preciso colocar a tag com a versão. Vamos procurar aqui o nome dessa imagem lá no Docker Hub e vamos colocar a imagem mais atual. Claro, a imagem mais atual no momento que eu estou gravando aqui. Então vamos lá, hub.docker.com. Beleza, está aqui. Eu vou buscar a imagem. Está aqui a imagem oficial do Prometheus.

**[07:55]** E aí aqui em tags eu tenho aqui as versões. Poderia colocar aqui a latest, mas eu não vou colocar. Eu vou colocar aqui a última versão disponível nesse momento, que é a v3.5.0. Ah, Fabrício, não é essa versão que tem aqui agora. Coloca aí, testa e vê se vai ter o mesmo comportamento. E aí provavelmente vai ter. Aí beleza, defini aqui a imagem e agora eu vou botar aqui a porta que eu vou acessar o endpoint, a página, o terminal web do Prometheus. O padrão, o Prometheus utiliza aqui a porta 9090, então eu vou fazer aqui um bind de porta da porta 9090 com a 9090. Certo? Legal. Acabou? Poderia deixar só isso aqui? Poderia. Só que, o que acontece? Eu disse que o Prometheus Server tem o seu Time Series Database. Ele tem o seu banco de dados baseado em linha do tempo, para poder armazenar as métricas em cada instante em que é coletada. Se eu não colocar aqui mais nada, se eu deixar dessa forma, é claro, aqui adicionando também a parte de rede, para não esquecer, mas se eu fizer só isso aqui, toda vez que eu matar esse container e executar ele novamente, eu vou perder as minhas métricas, eu vou perder as minhas informações. Então, para que isso não aconteça, eu vou adicionar aqui um volume para que ele armazene as informações do Time Series Database. É opcional. Se você quiser colocar isso só para rodar no seu ambiente de estudo sem persistir nada, beleza, vai funcionar de boa.

**[09:36]** Mas eu acho que é válido você saber aqui como mapear o volume correto, no diretório correto, e também para você manter as informações das métricas que você está coletando para a sua aplicação, de repente, para você fazer um laboratório, fazer um teste no seu ambiente. Então aqui eu vou declarar o volume, botar aqui o Prometheus data, certo? Dessa forma aqui. E aí, aqui, junto, eu vou declarar o volume que eu vou utilizar. No caso aqui, Prometheus Data, o nome do volume, e aqui o diretório barra Prometheus. Então, aqui, esse diretório aqui vai ser onde vai ser persistido as informações do Time Series Database. Acabou aqui essa configuração? Não. Como eu estou colocando aqui o volume, eu preciso adicionar aqui um um comando para passar o parâmetro aqui para o Prometheus, na inicialização do Prometheus, aonde eu vou trabalhar com o TimeSeriesDatabase, onde é que eu vou persistir o TimeSeriesDatabase, no caso aqui o barra Prometheus. Então aqui eu vou adicionar também esse comando.

**[10:54]** Coloco aqui config.tsdb, certo? Ou melhor, storage.tsdb.path. E aí, eu coloco aqui, ó, barra Prometheus. Então, passando aqui essa flag, storage.tsdb.path, e aí colocando aqui o barra Prometheus, eu estou falando, olha, armazena as informações do Time Series Database aqui no barra Prometheus. Ok? Legal. Então, agora acabou. Por enquanto, acabou. Certo? Então, vamos lá. Vamos executar esse cara aqui de novo e ver o que vai acontecer. docker compose up-d. E aí, executo aqui de novo. Ele vai criar aqui agora o Prometheus. A aplicação já está rodando. Agora ele vai colocar aqui o Prometheus. Legal.

**[11:51]** Então, agora, eu vou abrir aqui o meu terminal web, ou melhor, o meu browser, e acessar o terminal web pelo endpoint, pela porta que eu defini ali no Compose, que foi a porta 9090, que é a porta do Prometheus, a porta padrão do Prometheus. Aqui ele não rodou. Deixa eu dar uma olhada aqui. Vamos lá, deixa eu ver aqui o que aconteceu. Vamos lá. Espera aí. Vamos ver aqui, doc compose logs prometheus. Vamos ver aqui. Ah, ponto importante, faz certo que dá certo. Eu não coloquei também aqui a flag, o parâmetro de configuração do meu config file. Eu não defini aqui o meu arquivo de configuração.

**[12:48]** Mas Fabrício, você não colocou arquivo nenhum de configuração ainda. Calma, a gente vai colocar, mas por enquanto eu só vou colocar aqui esse parâmetro e a gente daqui a pouco volta aqui e vê tudo funcionando corretamente aqui com toda a configuração. Então vamos lá, eu vou botar aqui em barra etc, barra prometheus, barra prometheus.yml. beleza ok detalhezinho importante mas é legal eu nem vou cortar aqui eu quero que vocês vejam esses erros para vocês verem o que acontece aqui é vida real tem que ver o que está realmente acontecendo então aqui a aula prometeu rodou de novo vamos dar uma olhada aqui docker container ls agora sim ó tá rodando de boa então agora se eu vir aqui 90 90 lá o prometheus ele tá funcionando e aí esse cara aqui essa interface é a interface do prometheus eu falei que a interface dele não é lá grande coisa mas já dá para você executar algumas consultas dá para você ver aqui algumas informações Então vamos dar uma olhada aqui rapidinho. Essa tela aqui inicial, aqui o query, é onde eu vou colocar os meus comandos promql, as minhas consultas promql para visualizar as métricas. Então aqui é onde eu vou trabalhar com as minhas queries.

**[14:15]** você vê aqui ó que eu posso mudar aqui o tema né botar claro ou escuro eu vou deixar assim escuro tem aqui na parte de configuração para você colocar aqui algumas configurações na interface e aqui você clicando ele vai direto para a documentação então putz está com dúvida vem aqui na documentação que você já tem acesso direto por aqui então aqui beleza parte de consulta de query aqui do lado em alertas você vai ver todas as regras de alerta para disparo de alertas aqui no Prometheus a gente vai ver isso mais na frente mas você vai conseguir visualizar aqui E aqui em status eu consigo ver mais informações aqui do Prometheus. Então vamos começar aqui embaixo. Em server status eu tenho aqui as informações do Prometheus Server. Aqui a versão dele, revisão, a branch, o runtime que eu estou executando e por aí vai.

**[15:11]** Aqui eu tenho informações do Time Series Database, meu banco de dados baseado em linha do tempo. Aqui embaixo eu tenho os command lines que eu passei, as flags, os parâmetros que eu coloquei. ele colocou dois, sim o resto ele definiu aqui o padrão, o config file, aqui embaixo deve ter o storage, tem aqui o tsdb, cadê o path, aqui o prometheus e por aí vai. Depois aqui eu tenho a parte de configuração onde eu vejo Qual é o arquivo de configuração que o Prometheus está utilizando nesse momento? Pô, Fabrício, mas a gente não fez nada ainda. Sim, ele está utilizando aqui um default, um padrão que é criado aqui por ele, certo? E aí, aqui eu tenho a parte do Alert Manager, configuração do Alert Manager. Legal.

**[16:05]** Agora aqui em cima vem a parte que também é muito importante. Aqui em Target Health eu tenho definido todos os Endpoints, todas as aplicações que o Prometheus vai fazer aqui a captura, que ele vai fazer ali o Scrap, que ele vai fazer a coleta das métricas. Então você vê aqui que ele tá coletando as métricas do Prometheus. Pô Fabrício, mas ele coleta as métricas dele mesmo? Ele coleta. Você vai ter aqui a coleta de métrica também do próprio Prometheus. Aqui eu tenho as labels, que são os elementos chave-valor que eu vou utilizar em filtro aqui na hora que a gente estiver trabalhando com métrica. A gente vai ver isso depois. Aqui foi o momento que ele fez a última captura, o último Scrap que foi a 6 segundos atrás mais ou menos e aqui a duração do último Scrap que foi aqui de 3 milissegundos então eu boto 3 milissegundos ali para capturar e aí aqui no State ele tá como Up ou seja resultado dele nessa coleta tá up então ele tá no ar então percebe que se eu tiver com qualquer problema aqui na coleta das minhas métricas ele vai mostrar aqui também certo e aí aqui eu tenho as regras de rules e aí a gente vai ver isso depois quando tiver trabalhando com o set e também com o disparo de alertas definição de alertas mas a gente depois vai voltar aqui e também aqui os elementos de Service Discovery que depois a gente vai também visualizar, certo? A gente vai ver aqui o que são esses Discovery Labels, aqui os Target Labels, tudo isso a gente vai ver depois. Então, a interface do Prometheus é mais ou menos essa aqui. Agora, legal, conseguimos colocar aqui o Prometheus para rodar, está rodando aqui em containers, mas, putz, Fabrício,

**[18:03]** Estou rodando aqui o Prometheus Server, mas como é que eu vou capturar aqui a minha aplicação? Vou começar a coletar as métricas da minha aplicação. Vamos fazer isso agora no próximo vídeo na configuração do Prometheus.

---

← [Introdução](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a01-introducao.md) · [Configuração do Prometheus](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a03-configuracao-do-prometheus.md) →
