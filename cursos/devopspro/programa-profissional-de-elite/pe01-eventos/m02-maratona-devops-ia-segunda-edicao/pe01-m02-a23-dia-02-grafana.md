---
tipo: aula
curso: "Programa Profissional de Elite"
disciplina: "Eventos"
modulo: "Maratona DevOps + IA - Segunda Edição (Novembro de 2025)"
aula: 23
titulo: "Dia 02 - Grafana"
duracao: "10:30"
status: transcrita
conteudo_id: 1375
video_id: "27f92a89-bb80-4496-bf6d-c980e239349b"
temas: []
---

# Dia 02 - Grafana

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Eventos](../pe01-eventos.md) › [Maratona DevOps + IA - Segunda Edição (Novembro de 2025)](pe01-m02-maratona-devops-ia-segunda-edicao.md)

← [Dia 02 - PromQL](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a22-dia-02-promql.md) · [Dia 02 - Como conectar a IA](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a24-dia-02-como-conectar-a-ia.md) →

## Transcrição

**[00:00]** A gente vai conectar aqui no grafana, ok? E aí, pra isso, eu vou pegar lá o endereço do meu grafana, kubectl get service, beleza? E aí eu tenho aqui o endereço do grafana, certo? E aí eu vou pegar ele aqui e vou colocar ele aqui, beleza? E aí ele vai abrir aqui a tela de autenticação do Grafana. Para eu acessar o Grafana aqui pela primeira vez, eu vou fazer o seguinte, eu vou botar o usuário aqui, admin, e para obter a senha, essa senha do admin, eu tenho um comando para isso, que ele vai consultar uma secret lá do Kubernetes, esse cara aqui.

**[00:50]** ele vai consultar a secret lá do kubernetes aqui ó aí ele vai pegar aqui e vai me dar essa senha beleza então aqui vai ficar disponível para vocês aí esse comando para vocês acessarem o dashboard certo e aí eu vou fazer aqui o seguinte você vê que eu já tenho acesso aqui ao grafana beleza Se você olhar aqui em Explore, eu tenho uma ferramenta de consulta lá. Se você olhar... Putz, cara, eu consigo jogar minhas queries aqui também. Pô, legal, então não preciso usar lá necessariamente o Prometheus. Mas se você reparar, cara, aqui eu não tenho o Prometheus, né?

**[01:41]** Por quê? Porque o Prometheus, ele é, aqui, um DataSense separado. Ele é uma base de dados separada do Grafana. O Grafana, ferramenta de dashboard, ele é uma ferramenta criada pela Grafana Labs, independente do Prometheus. Tanto que o Prometheus, ele está aqui, ó. O Prometheus, Eu tenho um projeto aqui, Prometheus. Prometheus.io. Eu tenho aqui o site do Prometheus. O Grafana Labs é outro projeto. É porque muitas vezes a gente vê o Grafana e o Prometheus juntos e parece que é a mesma coisa, mas não é. O Grafana, ele é um outro projeto. Certo? Ele é um projeto de dashboard do Grafana Labs.

**[02:32]** Se a gente olhar aqui o Grafana e vir aqui em Connections e DataSource, eu posso adicionar um DataSource. E você vai ver que ele tem suporte a várias bases de dados. Ele tem suporte a Prometheus, Graphite, InfluxDB, OpenTimeSeriesDB, Lock, Elasticsearch, Jaeger, Tempo, Zipkin e por aí vai. Então a gente tem diversas ferramentas que eu posso utilizar aqui. Beleza? Show de bola? Então, agora o que eu vou fazer aqui? Eu vou vir aqui no Prometheus. e vou adicionar esse DataSource. Eu tenho que botar o endereço do Prometheus. Como o Prometheus está sendo executado no Kubernetes junto com o Grafana, qual o endereço que eu vou utilizar aqui? Então, o que eu vou colocar aqui? Eu vou colocar o nome do serviço do Prometheus. Por quê? Porque o Kubernetes tem um DNS interno que ele faz essa resolução de endereço, certo? E aí, Com isso, acaba que eu não preciso colocar endereço IP. Na verdade, não é uma boa prática você trabalhar com endereço IP em containers. Isso é muito importante ter em mente. Então aqui, o que eu vou fazer? Eu vou vir aqui e vou executar o pubctr get service e aí eu vou colocar aqui, cadê o nome do meu service? Prometheus Server. Coloco aqui.

**[04:15]** Beleza? HTTP, dois pontos, barra, barra, Prometheus server. E aí eu vou salvar esse cara. E aí, beleza, DataSource, eu vou ter acesso aqui ao meu DataSource, o Prometheus. Beleza? E aí eu posso vir aqui em Explore, e aí eu posso, inclusive, montar agora as queries baseadas aqui no meu Prometheus. Certo? Posso vir aqui, inclusive, pegar aquela QEG que eu já tinha aqui separado, colocar aqui, certo? Disponível para poder executar. E aí já mostra aqui a informação com gráfico. Beleza?

**[05:04]** Então agora o que a gente vai fazer? A gente vai montar um dashboard. Para montar um dashboard, para você conseguir montar um dashboard, você vai fazer o seguinte, você vai vir aqui no Grafana, Home, Certo? Dashboards. E vai criar aqui um dashboard do zero. Todo dashboard vai ser composto de várias visualizações, de vários cards, vários gráficos diferentes. Você pode, inclusive, combinar gráficos de métricas, gráficos de logs, você pode colocar tudo isso junto. Aqui, no caso, eu criei um dashboard e aí a gente vai trabalhar com um card apenas. Eu posso determinar aqui o meu data source, E aí, ele vai me dar aqui um painel para eu editar. E aí, aqui embaixo, a tela é muito parecida. Você vê aqui, ele tem também a parte de métrica para eu colocar aqui. Então, por exemplo, vou colocar aqui, vou copiar aqui a minha query, vou colocar aqui, certo? E aí, a gente vai conseguir visualizar aqui a minha métrica.

**[06:13]** Beleza? E aí aqui ele tá mostrando as últimas seis horas, mas eu posso vir aqui e botar os últimos 30 minutos, os últimos, sei lá, 15 minutos e por aí vai. Aí eu consigo ver a quantidade de requisições que tá rolando aqui agora. Beleza? Maneiro, né? E aí eu posso salvar, botar aqui meu dash, certo? E aí ele mostra aqui pra mim. Ok? Maneiro, né? Agora, você deve estar pensando. Pô, Fabrício, mas eu não quero linha, eu quero em barra. Não tem problema. Você pode escolher aqui. Aqui do lado, você consegue escolher o tipo de visualização.

**[07:03]** tá aqui ó aqui no caso isso aqui é ruim que aí vai botar um número apenas é um valor apenas mas eu posso colocar aqui ó é state timeline isso aqui é feio né a métrica aqui no caso posso botar pizza mas também não é não é eficiente isso aqui a visualização não é legal posso botar aqui ó ali a linha que é o ideal né vou botar aqui evento só para encher Ah, não precisa salvar porque já estava. Beleza, certo? Vou voltar aqui, aí eu consigo trabalhar aqui dessa forma. Eu vou botando aqui vários dashboards. Legal, né? E aí você deve estar pensando, pô Fabrício, maneiro. Mas cara, eu não saco ainda de CronQR, eu não saco ainda tanto de métrica para montar um dashboard como esse. Eu vou deixar disponível para vocês aqui um dashboard pronto que vocês podem utilizar eu vou deixar disponível aí para vocês aqui ó o dashboard onde a gente pode vir aqui ó dashboard certo e aí a gente vai fazer o seguinte ó new import e aí eu coloco aqui o json que na verdade o dashboard ele é um json e aí eu posso carregar aqui importar e aí beleza eu tenho um dashboard pronto e ele ainda é separado aqui para o ambiente eu posso ver aqui ó meu ambiente eu consigo ver as informações Tec-homolog, Tec-produção. Aqui, produção tá com algum problema. Ele tá com algum problema aqui pra rodar esse cara. Deixa eu ver aqui o que aconteceu. Deixa eu ver aqui. A princípio tá ok. Eu vou dar uma olhada. A gente vai dar uma analisada nisso aqui. Porque que não tá com essas merdas? Mas aqui, ó. Eu consigo visualizar aqui as informações. Beleza? Montar aqui com o meu dashboard. Tem um outro ponto legal.

**[09:09]** no grafana.com aqui no grafana leds pegar ele aqui e aqui no grafana se a gente acessar aqui grafana.com tá é Se a gente vir aqui em Open Source, eu tenho aqui Dashboard Templates. E aí, aqui, eu tenho diversos templates que a comunidade deixa disponível aqui para eu utilizar aqui, caso eu queira, para poder acessar aqui as informações da minha aplicação ou do meu ambiente. Eu tenho aqui, por exemplo, eu já tenho aqui o link para vocês de um dashboard do Kubernetes. Então é muito fácil importar esse dashboard. Eu posso vir aqui, copiar o ID do dashboard e colocar aqui para ser utilizado. Dashboards, new, import, colocar aqui o ID e fazer o load.

**[10:12]** E aí eu seleciono aqui e pá, beleza, ele vai importar. Beleza? Então eu consigo adicionar aqui diversos dashboards. Beleza? Então vamos lá, pessoal. Só pra gente encerrar aqui, vamos falar sobre a inteligência artificial.

---

← [Dia 02 - PromQL](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a22-dia-02-promql.md) · [Dia 02 - Como conectar a IA](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a24-dia-02-como-conectar-a-ia.md) →
