---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Instalando e Configurando o Prometheus"
aula: 3
titulo: "Configuração do Prometheus"
duracao: "17:35"
status: transcrita
conteudo_id: 1298
video_id: "56face11-9272-48c7-a72b-eed96fdb5d7d"
temas: []
---

# Configuração do Prometheus

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Instalando e Configurando o Prometheus](dp21-m02-instalando-e-configurando-o-prometheus.md)

← [Instalação no Docker](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a02-instalacao-no-docker.md) · [Instalação no Kubernetes](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a04-instalacao-no-kubernetes.md) →

## Conteúdo

#### Prometheus.yaml

```
# Configurações globais do Prometheus
global:
  # Intervalo padrão para coleta de métricas de todos os targets
  scrape_interval: 15s
  # Intervalo para avaliação de regras (alertas e recording rules)
  evaluation_interval: 15s
  # Timeout padrão para requisições de coleta de métricas
  scrape_timeout: 10s

# Configuração dos jobs de coleta de métricas
scrape_configs:
  # Job para monitorar o próprio Prometheus
  - job_name: 'prometheus'
    static_configs:
      # Target do Prometheus (ele monitora a si mesmo)
      - targets: ['localhost:9090']  

  # Job para monitorar a aplicação de conversão de temperatura
  - job_name: 'conversao-temperatura'
    static_configs:
      # Target da aplicação dentro do Docker Compose
      - targets: ['conversao-temperatura:8080']
        labels:
          # Label customizada para identificar o serviço
          service: 'conversao'
    # Endpoint onde as métricas estão expostas na aplicação
    metrics_path: '/metrics'
    # Intervalo específico de coleta para esta aplicação (5 segundos)
    scrape_interval: 5s
    # Timeout específico para esta aplicação (2 segundos)
    scrape_timeout: 2s
```

#### Compose.yaml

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
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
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

**[00:00]** Então vamos lá, vamos começar aqui a configurar o Prometheus para ele fazer aqui a coleta de métrica da minha aplicação, no caso aqui o meu conversor de temperatura, e entender melhor como é que é feita a configuração e toda a estrutura que eu tenho para configurar o Prometheus. Um ponto muito importante aqui, O Prometheus tem a sua configuração aqui feita baseada em arquivo YAML. Como várias outras ferramentas de DevOps e de Cloud, o Prometheus trabalha muito com YAML também, assim como Docker, Kubernetes e por aí vai. Então a configuração dele é feita com arquivo YAML que você vai criar essa configuração e vai executar um Prometheus passando esse arquivo para ele, ele vai ver o arquivo e vai seguir essa configuração, você já viu aqui comigo que eu tenho essa configuração aqui sendo mostrada no painel aqui do próprio Prometheus, então tudo isso aqui é a configuração do Prometheus no padrão YAML. Ah Fabrício, mas eu preciso colocar isso tudo aqui? Não, você pode criar um arquivo menor com o que você quer alterar e os campos que não estiverem aqui ele vai fazer a configuração utilizando um valor default, utilizando aqui o valor padrão. Então vamos começar aqui a criar um arquivo arquivo com as principais configurações do Prometheus. Eu vou colocar esse arquivo aqui junto com o Compose. Você pode colocar em qualquer lugar da sua máquina, do seu projeto. Se você tiver um projeto maior, pode colocar em outro diretório também. O importante é você mapear depois corretamente. Então eu gosto de criar aqui como Prometheus.

**[01:51]** YAML e aí aqui um ponto importante você tem que lembrar aqui que ou você coloca YAML ou YML tanto faz não tem problema nenhum o que você vai ter que depois fazer é referenciar corretamente aqui no comando mas aí eu mostro depois não tem problema nenhum então aqui criei o meu arquivo prometeu e o primeiro campo que eu vou colocar aqui vai ser o global o global ele significa que as configurações globais do Prometheus ou seja tudo que está aqui no global ele vai englobar as configurações de uma forma geral do Prometheus configuração as configurações globais do Prometheus então vamos lá então aqui eu defini o global e o primeiro parâmetro que eu vou definir aqui vai ser o Scrap Interval. O que é esse Scrap Interval? Esse Scrap Interval é o intervalo padrão para a coleta das métricas dos meus targets, dos meus jobs, dos meus endpoints, das minhas aplicações, dos meus ambientes e por aí vai.

**[03:04]** Então, quando eu defino aqui o Scrap Interval, eu estou fazendo uma configuração global no meu Prometheus, falando que todos os Endpoints que eu vou configurar abaixo, ele vai fazer a coleta a cada 15 segundos. De 15 em 15 segundos, ele vai lá no Endpoint e vai coletar a métrica. Vai lá no Endpoint e vai coletar a métrica então aqui é importante você colocar um valor que faça sentido você não pode colocar ali é um valor tão alto porque aí você vai perdendo a precisão imagina que quanto maior esse espaço de tempo menor precisão você vai ter nas métricas porque você vai ter um intervalo muito maior ali entre uma coleta e outra. Mas também se você colocar aqui um valor muito pequeno, sei lá, a cada segundo, você vai onerar o Prometheus, que ele vai ficar ali o tempo inteiro fazendo a coleta e também a aplicação que vai ficar fornecendo essas métricas, né, que vai ficar fornecendo ali no endpoint.

**[04:06]** Então, é importante você ter uma medida que seja coerente. Então, beleza. Aqui eu vou colocar o Scrap Interval. Depois, eu tenho aqui o Evaluation Interval. E o que é esse Evaluation Interval? Esse cara é o intervalo para avaliação de regras, ou seja, para manipulação dessas métricas que eu vou coletar, esse Evaluation Interval, ele vai, periodicamente também, baseado nessas métricas, fazer a manipulação das métricas coletadas para transformar em outros dados e também para trabalhar com os alertas. Ou seja, a cada 15 segundos ele vai fazer a verificação lá do meu alerta baseado nas métricas coletadas. A gente depois vai falar mais sobre o Evaluation Interval, mas ele aqui é mais para fazer essa avaliação e essa transformação de dados, certo? Depois eu tenho o Scrap Timeout. O Scrap Timeout é o tempo que eu vou deixar aqui de tolerância antes dele declarar aqui um timeout na hora de coletar uma médica. Fui ali no endpoint, putz, levou mais de 10 segundos aqui pra me retornar. Putz, timeout, né, tem algum problema ali no endpoint. Então, Essas aqui são as configurações básicas. Tem mais? Tem mais, mas agora não vou entrar nesse nível de detalhe. Você pode dar uma olhada também na documentação, mas a gente vai ver também mais configurações depois. Agora, depois que eu coloquei aqui as configurações globais com Scrap Interval, Evaluation Interval, Scrap Timeout, eu vou definir aqui o meu

**[05:50]** Scrap configs, ou seja, as minhas configurações de Scrap, de coleta das minhas métricas, ok? E aí aqui eu posso colocar diversas configurações diferentes, eu posso trabalhar com diversas configurações diferentes. Aqui na documentação do Prometheus, aqui ó, na parte de Prometheus Server Configuration, eu tenho aqui ó, todos os parâmetros que eu posso trabalhar de configuração aqui no meu arquivo prometheus.yml. Ele tem uma estrutura aqui de exemplo, certo? Inclusive aqui, ele tem um template aqui, o global, o scrap interval, o scrap timeout, ele mostra aqui também os protocolos que eu posso trabalhar, o evaluation interval, tem aqui external labels e por aí vai. Como eu disse, a gente vai depois aprofundar mais.

**[06:44]** Mas aqui em Scrap Config, você vê que eu tenho aqui a parte de configuração dos meus scrap, das minhas buscas por métricas. E aí, eu sempre vou colocar aqui no início o meu job name, vai ser o nome aqui do meu job, certo? que vai ser referenciado ali na minha label, nas informações da minha métrica. Normalmente aqui, no job name, você vai colocar, sei lá, o nome da sua aplicação ou o nome do que você está coletando naquele momento. Se você estiver coletando ali do Kubernetes, você pode colocar ali um job name, sei lá, os services, quando você estiver coletando os dados dos services, dos pods, quando estiver coletando ali os dos pods e por aí vai. Aqui no caso, como a gente está trabalhando com a aplicação e com o próprio Prometheus, eu vou colocar o nome do Prometheus, que vai ser os dados do Prometheus e também da aplicação. No caso aqui, vamos botar até aqui primeiro o Prometheus, certo? Então, o job name, ele é isso. Ele vai aparecer ali nos dados de métrica. Depois, eu tenho que definir aqui a a configuração da minha coleta do meu Scrap. E aí eu tenho aqui várias configurações disponíveis. Eu tenho o TLS config, HTTP config. Eu tenho aqui o Azure Service Discovery. Eu posso colocar aqui também informações do Kubernetes e por aí vai.

**[08:13]** Como eu estou trabalhando aqui com o endereço fixo, estou trabalhando aqui com o Scrap fixo, com o endereço que eu vou definir aqui, eu vou definir o Static Configs, certo? Static Configs, que é a configuração estática, o endereço não vai mudar. Ah, Fabrício, mas e o Kubernetes? Kubernetes vai trabalhar com Service Discovery, a gente vai ver isso depois. Mas aqui, Static Configs, vai atender aqui o que a gente precisa implementar. E aí, depois que eu defino aqui o Static Configs, eu preciso botar os targets. Quais são os alvos que eu vou trabalhar? Quais são os endereços que eu vou trabalhar? No caso aqui, eu posso colocar localhost porta 9090. Por quê? Porque eu vou pegar a informação do Prometheus. O Prometheus já está rodando local, E aí, eu vou colocar aqui a porta 9090 e tá tudo certo. Então, o Prometheus é bem simples aqui de fazer a configuração. Agora, vou colocar aqui também o da minha aplicação. Job name, certo? Vou botar aqui conversão temperatura, ok. Vou definir aqui o static configs com o endereço aqui da minha aplicação.

**[09:30]** Ah, Fabrício, mas você está colocando aqui conversão temperatura. Por que isso? Cara, a gente está trabalhando aqui com Docker. Então, eu preciso colocar aqui o nome do service que eu declaro aqui no Compose, certo? Eu tenho... Se aqui fosse app, eu colocaria aqui app. qualquer nome que eu colocar aqui eu tenho que colocar aqui também para ele poder acessar e aí a porta é 8080 beleza acabou acabou só isso aqui já funcionaria mas eu posso colocar aqui outras configurações também eu posso por exemplo adicionar aqui algumas labels, alguns elementos, chave, valor, para que o Prometheus adicione nos dados de métrica desse target aqui. Então, por exemplo, posso definir aqui, labels, service, conversão, temperatura, e aí ele vai adicionar junto com as labels que já vão fazer parte da minha métrica, e vai colocar esse cara aqui também. Vai ficar mais claro depois, quando a gente falar sobre PromQL, quando a gente trabalhar consultando as métricas.

**[10:36]** mas eu poderia colocar aqui também. Outro ponto também importante aqui é que eu posso alterar também aqui as configurações globais que eu coloquei aqui em cima. Então, por exemplo, eu posso definir aqui, nesse meu job aqui, que o scrap interval é de 5 segundos. Eu posso colocar aqui também que o meu Scrap Timeout, botar aqui ó, o meu Scrap Timeout, ele é de 2 segundos. Então, aqui no Prometheus, ele vai ter o Scrap em intervalo de 15 e o timeout de 10. Aqui ele vai ter o intervalo de 5 segundos e o timeout de 2 segundos. Então é por isso que é importante você saber que dá para mudar essa configuração também. Lembra que eu falei que é é importante você ter aqui um conhecimento sobre a aplicação sobre o ambiente para colocar aqui as informações do scrap então aqui você pode colocar um intervalo maior para aplicações ambientes de uma forma geral e putz Essa aplicação aqui ela tem uma criticidade, eu preciso ter um intervalo menor ali das minhas métricas, preciso de mais precisão, não tem problema, você pode vir aqui e colocar aqui e tá tudo certo, você define aqui com mais precisão, você coloca o intervalo aqui maior que tá tudo certo.

**[12:05]** outro ponto também eu falei aqui que por padrão ele vai buscar aqui em cada endpoint no caminho aqui barra matrix então aqui ele vai buscar em barra matrix eu posso mudar isso aqui também posso vir aqui e definir o matrix path colocando aqui um outro caminho caso eu queira no caso nesse caso aqui eu não vou colocar porque eu já tenho aqui o barra matrix mas eu posso fazer essa alteração aqui se eu quiser então basicamente esse é o arquivo de configuração do Prometheus tem muito mais coisa que você vai ver aqui comigo na evolução do curso mas com isso aqui você já consegue fazer uma configuração inicial. Agora vamos adicionar esse arquivo aqui no meu Docker. Eu vou vir aqui e vou adicionar o arquivo. Como eu estou trabalhando com Docker, eu vou mapear ele aqui como um volume no meu container.

**[13:06]** É importante você colocar aqui corretamente o prometheus.yml e aqui ó, barra etc prometheus prometheus.yml, fazer isso aqui da maneira correta, certo? E aí aqui já tem mapeado corretamente o diretório do container. Então é importante isso aqui tá batendo pra tá correto pra depois funcionar da maneira correta. Então, agora eu vou vir aqui e vou executar o comando docker compose, vou aumentar aqui um pouquinho, up.d, ou melhor, traço d, docker compose up, traço d, beleza. Eu acho que é melhor executar ali no outro terminal, vir aqui que fica melhor, eu consigo aumentar aqui mais, docker compose up, menos d, a lá, beleza, docker container is, tá aqui, vamos dar uma conferida agora aqui no Prometheus, se eu der um refresh, vamos ver lá, vou conferir, já mudou aqui um pouquinho, vamos ver aqui embaixo, olha lá, ele adicionou conversão temperatura e já tem aqui, cadê, cadê, aqui ó, já tem o Prometheus, então se agora a gente vir aqui ó, em Target Health, olha lá, eu tenho aqui ó, o Prometheus, aqui com o Zendpoint, e eu tenho aqui também o conversão temperatura eu poderia também aqui ó inclusive colocar um outro endereço posso colocar aqui ó vou colocar aqui um outro conversão temperatura vou botar aqui só conversão e eu poderia agrupar aqui no meu arquivo outro endereço aqui de endpoint ó aqui ele recebe vários poderia colocar aqui ó conversão vai funcionar também então vamos lá

**[14:52]** Deixa eu subir aqui. O up, olha lá, ele vai criar aqui pra mim. Ah, eu tenho que trocar aqui o bind de porta, né? Faz certo, dá certo. 8181, né? Vamos ver aqui. Up, olha lá, ele criou aqui pra mim, certo? Opa, tá aqui. Se eu vir aqui agora e atualizar, opa. Eu tenho que matar o Prometheus para ele recarregar o arquivo de configuração. up-d aí vai parar aqui tudo e aí vai executar aqui novamente tá parando aí os meus dois containers e aí beleza aí vai estar aqui novamente se eu atualizar vamos lá Ah lá, ele pega aqui os dois endpoints, inclusive está aqui como unknown, daqui a pouco, ah lá, foi, está como web, então eu posso colocar vários endereços aqui diferentes. E aí, olha aqui, a label que eu coloquei no arquivo de configuração, service conversão temperatura, aqui não está. E se eu colocar aqui errado o meu endpoint no arquivo de configuração, vou botar aqui conversa, ele vai dar erro. Então, é importante colocar corretamente, colocar direitinho para não dar ruim. Faz certo que dá certo, brother. Faz certo que dá certo. Se fizer errado, vai dar errado. Faz certo que dá certo, que vai funcionar de boa. Olha lá. Atualizo. Opa!

**[16:28]** vamos lá opa a lá beleza ele aqui ó conversa 8080 esse cara aqui vai dar ruim lá prometeu se eu atualizar aqui ó a lá ó ele mostra que aqui tá aqui tá down lá ele mostra aqui ó ele tem dois um tá como up e aqui o outro não aqui tá tudo certo então se eu corrigir aqui ele vai funcionar de boa Vamos lá, vamos ver aqui, deixa eu ir recriar aqui, aqui ó, ele foi, e aí agora se eu atualizar aqui, olha lá, up, up, tá tudo certo, aqui ele tá ainda como I know, mas Olha lá, já normalizou, tá tudo certo. Então é assim que você vai fazer a configuração no ambiente Dock e é assim que você vai fazer a configuração do Prometheus, utilizando aqui o arquivo prometheus.yaml, que é o arquivo de configuração. Agora, vamos ver como esse cara funciona no Kubernetes, como fazer a instalação do Prometheus no Kubernetes.

---

← [Instalação no Docker](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a02-instalacao-no-docker.md) · [Instalação no Kubernetes](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a04-instalacao-no-kubernetes.md) →
