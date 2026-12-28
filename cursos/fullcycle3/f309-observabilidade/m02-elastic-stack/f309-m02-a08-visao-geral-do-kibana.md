---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Elastic Stack"
aula: 8
titulo: "Visão geral do Kibana"
duracao: "06:36"
status: transcrita
conteudo_id: 7127
video_id: "76bbf200-3e65-4173-baac-0a3499c735aa"
temas: []
---

# Visão geral do Kibana

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Elastic Stack](f309-m02-elastic-stack.md)

← [Para usuários Linux](../m02-elastic-stack/f309-m02-a07-para-usuarios-linux.md) · [Metricbeat](../m02-elastic-stack/f309-m02-a09-metricbeat.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar a explorar um pouquinho melhor aqui o Kibana para que a gente consiga se ambientar aqui no que a gente vai trabalhar focado fundamentalmente na parte de observabilidade. Maravilha? Então vamos lá aqui da onde que a gente parou para a gente falar do Kibana. Legal? Então o que acontece pessoal? Quando a gente está falando do Kibana, ele vai trazer já para a gente seções específicas para tratar da gente com observabilidade. Então o que acontece? Na parte de observabilidade ele tem a parte de logs, métricas, APM aqui é referente a parte de Tracing.

**[00:45]** APM o que significa? Application Performance Monitoring. Legal? Basicamente ele consegue fazer e trabalhar com Tracing e eu vou mostrar isso bem na prática inclusive para vocês. E ele tem um outro recurso bem bacana aqui para a gente trabalhar também que é a parte de Uptime. É isso mesmo. O que o Uptime faz no final das contas? A gente coloca todos os serviços que a gente quer monitorar e ele vai ficar fazendo ali HTTP Request para esse serviço, ele vai ficar dando ping nos serviços para verificar se aquela parada está online. E se essa parada não estiver online a gente consegue colocar alguns alertas e coisas desse tipo. Legal? Um outro ponto importante, nesse momento que a gente está trabalhando, o Kibana já começa a mostrar aqui para a gente um camarada chamado de Fleet.

**[01:37]** O Fleet basicamente pelo que a gente consegue entender está em beta ainda, não é para utilizar em produção, é a ideia principal de com um único bit, entre aspas, a gente conseguir fazer tudo. Lembra que eu falei para vocês que a Elastic está trabalhando nessa solução? No momento que a gente está trabalhando aqui, que a gente está gravando, eles estão em beta nesse processo. Mas isso nem de longe deixa os bits para trás. Inclusive esse cara não tem um monte de suporte ainda, então é bem cedo na minha opinião ainda para a gente brincar com esse camarada. Maravilha? Então ele fala assim, bora começar aqui com a parte de observabilidade. Então se você aparece aqui e começa a olhar, ele fala, olha, se você quiser trabalhar aqui com observabilidade, eu tenho área de logs e a parte de logs eu consigo me conectar com todos esses caras aqui por padrão.

**[02:30]** Eu consigo utilizar, ver os logs até do próprio Elasticsearch, do MongoDB, do Indinex, Amazon, Apache, etc. RabbitMQ, Redis, Postgres, MySQL, Kafka, Azure, etc. Então a gente consegue ter acesso a parte de métricas, a mesma coisa, ele vai trazer aqui bastante opções que a gente consegue metrificar. A parte de segurança também, inclusive a parte de audit, que ele trabalha aqui também com bits e tudo mais. O nosso grande ponto é que eu quero começar aqui com a gente, com a parte de métricas. Então antes de a gente ir especificamente para métricas, vamos dar mais uma explorada aqui no Kibana, somente para você entender alguns pontos.

**[03:18]** O Kibana, por padrão, ele tem essas áreas aqui, analytics, enterprise search, observabilidade e a parte de segurança. Agora uma coisa que você vai entender é o seguinte, todas as vezes, independente de qualquer coisa, todas as vezes, se você quiser saber se existe algum dado ou se está caindo algum dado no Elasticsearch, você vai nessa parte de discover do analytics. E aqui nessa parte do discover, o que ele vai fazer? Ele vai trazer aqui as informações que vão trabalhar. A gente vai ver isso com mais calma, inclusive. O grande ponto é que quando a gente vai nessa parte de discover, como é que funciona a ideia, como o Kibana vai se organizar?

**[04:05]** O que acontece é o seguinte, o Elasticsearch trabalha com índices. Então o que acontece? E você pode ter vários índices. E esses índices, principalmente quando a gente está falando de métricas, de APN, de filebit, eles vão gerando vários arquivos. Então o Kibana, por padrão, para que ele consiga varrer todos esses arquivos, a gente pode criar algo que a gente chama de index patterns. Ou seja, são padrões de índices. O que isso significa? Que eu falo assim, olha, pega tudo que está escrito APN e traça o asterisco. Então todos os índices em relação daquilo é o que o Kibana vai utilizar para consultar. Então é muito comum, principalmente se você está trabalhando com o Elasticsearch e quer fazer alguma consulta em algum índice, aqui você vai em index patterns para adicionar aqui para a gente.

**[04:55]** A gente não vai adicionar agora porque você vai perceber que as próprias bits aqui, que a gente vai trabalhar com métricas e tudo mais, vai fazer isso para a gente. Então isso aqui é um ponto importante. E para você saber os índices que ele tem no momento, você vai em index management e ele vai trazer os índices aqui para a gente. A gente consegue ver aqui nesse caso que os nossos próximos, a gente não tem índice, está zerado aqui a nossa aplicação. Então todas as vezes que você quiser ver se tem informação nova, aqui você vai em discover, aqui vai pegar a informação de tudo contemplado e você pode selecionar quais são os patterns de índices que você vai poder buscar. Mas no nosso caso, no contexto que a gente está trabalhando, a gente vai focar nessa parte aqui de observabilidade, onde a gente vai poder pegar os logs que estão caindo aqui para a gente.

**[05:47]** Ele tem streaming, ou seja, você consegue pegar os dados em tempo real. Ele tem a parte de anomalias inclusive, normalmente isso é integrado com a área de machine learning e tudo mais. Mas a grande sacada aqui é que a gente vai ficar basicamente nesse lado aqui para a gente trabalhar. E tem uma parte de user experience aqui que eu vou mostrar também para vocês. Agora que deu para a gente dar uma navegadinha aqui no Kibana, o que nós vamos fazer? No nosso próximo vídeo, a gente vai botar para funcionar essa parte aqui, essa parte de métricas. E a gente vai ver como que a gente faz para configurar e botar essa parada para funcionar. Maravilha? Então um grande abraço para você e até o nosso próximo vídeo.

---

← [Para usuários Linux](../m02-elastic-stack/f309-m02-a07-para-usuarios-linux.md) · [Metricbeat](../m02-elastic-stack/f309-m02-a09-metricbeat.md) →
