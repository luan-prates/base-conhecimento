---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 13
titulo: "Visão geral do dashboard padrão"
duracao: "09:26"
status: transcrita
conteudo_id: 7163
video_id: "5c29c6cf-c8a9-4880-bb54-692002641a19"
temas: []
---

# Visão geral do dashboard padrão

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Executando prometheus pela primeira vez](../m03-prometheus/f309-m03-a12-executando-prometheus-pela-primeira-vez.md) · [Utilizando cAdvisor](../m03-prometheus/f309-m03-a14-utilizando-cadvisor.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente teve uma ideia básica de como que a gente consegue subir o nosso servidor do Prometheus, com a configuração inclusive do prometheus.yaml para que a gente consiga fazer ele se auto monitorar. Agora vamos acessar aquela área administrativa dele para ver como é que ele se sai. Vamos lá, seguinte meu povo, a gente estava aqui então, onde a gente fez o job para ele se auto monitorar e a cada agora cinco segundos ele vai ficar acessando seus próprios dados. Então o negócio é o seguinte, se você acessar aqui o prometheus9090, estou dando localhost, você vai entrar nesse painel de controle lindíssimo que ele possui, se não me engano ele vem com essa opção de dark mode etc, mas isso aqui é detalhe. Eu acho que os principais pontos que eu quero apresentar aqui pra você é principalmente essa parte de status.

**[01:12]** Por que? Porque nessa parte de status a gente consegue ver isso aqui, targets, e nesses targets a gente consegue no final das contas fazer um alinhamento e entender o que está no ar, ou seja, o que ele está monitorando. Então agora a gente consegue ver que ele está monitorando o localhost 9090 barra matrix e agora aqui ele tem as labels que ele está trabalhando, o job prometheus, a instância é essa aqui, e aqui ele mostra qual foi a última last scrape, a última vez que ele foi e pegou os dados. É bem interessante essa parte aqui, porque você consegue mais ter aquela confirmação de que tudo que você está monitorando está up aqui, se a gente tiver algum serviço que estiver com algum problema ele vai estar down e a gente consegue ter essas informações. Então isso é um processo bem importante aqui pra você. Ainda nessa parte de status a gente tem algo aqui bem interessante que é a parte de configuration, e nessa parte de configuration é basicamente o que a gente está utilizando de configuração.

**[02:30]** Obviamente que ele remove todos os, como se diz, ele remove todos os nossos comentários e ele pega basicamente o que está rodando de configuração. Então ele inclusive traz campos que a gente omitiu e ele coloca aqui de forma mais explícita. Então pode ver que ele tem um job chamado prometheus, o scrape intervalo a cada 5 segundos, quando eu não passo o metric pass, isso aqui é importante eu falar pra vocês. Quando a gente chegou aqui, eu não passei uma opção chamada o metric pass, pode ver que ele está caindo aqui em localhost 9090. Então o que isso significa? Que por padrão ele vai usar o default que é barra metrics. Então isso significa que se eu acessar localhost 9090 barra metrics, é aqui que a gente vai pegar as métricas do prometheus. Então a cada cinco segundos o próprio prometheus acessa essa página e olha todas essas métricas aqui muito loucas que ele acaba pegando dele mesmo. Então a cada cinco segundos ele pega todas essas métricas e importa lá para o sistema dele.

**[03:47]** Então são essas métricas, são os endpoints que o prometheus trouxe aqui pra gente. Então isso aí é um ponto importantíssimo de você se ligar. Não esquece, você não passar barra metrics no metric pass, ele já vai pressupor sempre que você está utilizando o barra metrics. Cadê aqui o nosso camarada? Follow, redirect, static configs, etc. É basicamente esse cara aqui. TSDB status, ele vai trazer as principais informações aqui do time series database. A command line flags que foram executadas na hora que a gente trabalhou, na hora que a gente subiu. Basicamente essa aqui foi que a gente forçou para dizer que esse era o arquivo prometheus.yml. E aqui a gente consegue basicamente ter todas as informações que o prometheus subiu.

**[04:45]** Agora um ponto importante aqui que a gente vai dar uma olhada agora, é essa parte de graph. Essa parte de graph aqui basicamente é onde você consegue fazer as suas consultas usando o PromptQL. E ele vai trazer os resultados aqui pra gente no formato de tabela ou também no formato de gráfico. Você consegue adicionar apenas e você consegue meio que monitorar. De forma geral eu não conheço absolutamente nenhum ser nessa terra que fica utilizando isso aqui no dia a dia para monitorar realmente a informação. Normalmente todo mundo de forma geral utiliza o grafana, mas isso aqui é bem bacana porque ajuda a gente bastante. Então aqui a gente consegue fazer já as nossas experiências. Perceba que o autocomplete está ativado.

**[05:36]** Então eu posso colocar assim, prometheus. Por que eu estou colocando prometheus? Porque eu sei que provavelmente é o prefixo das métricas que ele está pegando. Então é prometheus underline e aqui a gente consegue pegar. Então olha aqui, requests total. Prometheus HTTP requests total. Eu vou dar um execute aqui pra gente e olha só o que ele trouxe aqui pra gente. Ele está trazendo todas as métricas que tem um request total, mas obviamente baseado nas suas labels. Então aqui por exemplo é código 200 nesse endpoint. Aqui é código 200 nesse outro endpoint. E aqui a gente sabe a quantidade, o valor total que foi acessado. Então esse cara aqui, por que que esse aqui está com mais que todo mundo? Porque o prometheus a cada cinco segundos acessa o barra métricas. Então toda vez esse cara vai aumentando.

**[06:35]** E se eu clicar aqui em graph, ele vai trazer aqui pra gente as linhas para fazer as comparações do cara. Esse verdão aqui obviamente é aquele prometheus barra métricas. Cadê esse camarada aqui? Barra métricas, o verde aqui. Então esse é o cara aqui que a gente está trabalhando. Se eu quiser, eu venho aqui, adiciono um painel, vou colocando várias consultas aqui, vou fazendo vários painéis aqui pra gente. Então essa aqui, de forma geral, aqui eu consigo colocar o tempo, eu consigo trabalhar aqui com os filtros, caso eu queira colocar qualquer tipo de filtro. Então eu posso colocar métricas total. Deixa eu ver se eu consigo pegar aqui.

**[07:23]** Handler é igual a barra métricas. Então eu consigo colocar Handler é igual a barra métricas. Prontinho. Então agora ele está trazendo apenas essa opção onde o Handler é barra métricas. Pode ver que ele não está fazendo mais nenhum outro cara. Está trazendo apenas esse cara e a quantidade, aqui o contador pra gente. Deixa eu remover esse painel aqui. Por quê? Porque eu estou conseguindo trabalhar aqui. Se eu não me engano, eu consigo colocar, por exemplo, o rate, e aqui ele não vai conseguir o rate, ele não vai conseguir trabalhar dessa forma. Deixa eu ver se ele vai conseguir mais o assunto.

**[08:13]** Aqui é a taxa nos últimos cinco minutos de acesso que teve esse barra métricas. Então se eu for em Graph aqui, você vai ver, ele começou num horário e depois a cada tanto e tanto tempo, ele se manteve estável aqui a taxa de acesso desse cara aqui. Então tudo isso aqui basicamente são informações e esse aqui é aquela famosa PROMQL. Então essa aqui é a grande sacada e tudo mais. Aqui alert, quando for trabalhar com alert, ele vai mostrar todos os alerts que estão criados e tudo mais.

**[09:00]** Show de bola, meu povo! Show de bola! Então essa aqui é a ideia geral de quando nós estamos vendo aqui o Prometheus. E isso aí vai nos ajudar muito, bastante, para que nós possamos fazer o monitoramento do que a gente precisa. Maravilha? Então, grande abraço pra você e até o nosso próximo vídeo.

---

← [Executando prometheus pela primeira vez](../m03-prometheus/f309-m03-a12-executando-prometheus-pela-primeira-vez.md) · [Utilizando cAdvisor](../m03-prometheus/f309-m03-a14-utilizando-cadvisor.md) →
