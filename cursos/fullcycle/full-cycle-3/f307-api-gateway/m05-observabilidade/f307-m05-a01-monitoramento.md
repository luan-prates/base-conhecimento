---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Observabilidade"
aula: 1
titulo: "Monitoramento"
duracao: "11:43"
status: transcrita
conteudo_id: 8403
video_id: "13014162-002b-4d23-bd26-6c463764cab8"
temas: []
---

# Monitoramento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Observabilidade](f307-m05-observabilidade.md)

← [Desenho equipes](../m04-decisoes-na-escolha-do-api-gateway/f307-m04-a02-desenho-equipes.md) · [Logging](../m05-observabilidade/f307-m05-a02-logging.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente viu configurações de plugins, a gente já viu rotas, a gente já viu serviços, agora a gente precisa entender um pouco como olhar isso e ver como isso está funcionando. Nesse capítulo a gente vai ver alguns detalhes de como funciona monitoramento, observabilidade, plugins relacionados ao monitoramento e observabilidade no Congue API Gateway. O primeiro ponto quando a gente pensa em monitoramento e observabilidade são as métricas. As métricas são aquelas ali que é o primeiro ponto de troubleshooting, quando você pode ter problemas para identificar problemas na sua API.

**[00:52]** No primeiro momento o que você vai fazer é ver a métrica ali, ver se tudo está certo para depois você começar a se aprofundar, olhando o trecho distribuído, olhando o log, enfim, tudo mais. Primeiro o Congue suporta a configuração de plugins para métricas. No caso o Congue suporta métricas no formato Prometheus, que não é um padrão, mas é amplamente usado no mercado e o Congue tem suporte a métricas do Prometheus. Primeiro vamos dar uma olhada lá, a gente fez uma pequena alteração no Docker Compose para colocar a estética de monitoramento, então a primeira ferramenta que a gente colocou é o Grafana, que é onde a gente vai conseguir olhar as métricas, a parte, vamos dizer assim, visual das métricas.

**[01:48]** O NodeExporter aqui do Prometheus, que é para coletar algumas métricas do ecossistema. E por último aqui, o Prometheus deve estar por aqui, não, na verdade ele já está aqui. O Prometheus está aqui, expondo portas e com arquivos de configuração. Então aqui você pode ver que tem uma partinha de prompt.conf e tem a configuração para ele buscar as métricas. Então lembrando do jeito que basicamente funciona de Prometheus, o Prometheus vai ficar batendo no Congue de tempos em tempos para buscar essas métricas. E eu configurei aqui de uma maneira estática o Congue, a porta de miúda administrativa.

**[02:36]** Então, essas basicamente são as modificações que a gente fez no nosso stack para suportar a estética de monitoramento. Então, colocando o Prometheus, colocando o Grafana, colocando o NodeExporter e fazendo uma pequena configuração para o Prometheus conseguir fazer a scraping das métricas do Congue. Então, por isso, isso é suficiente. Se você estiver rodando no Kubernetes, isso ainda é mais fácil. Então, fazendo essas pequenas configurações e agora a gente vai habilitar o plugin. Então, nesse momento a gente vai optar por colocar global, ou seja, qualquer rota de API eu gostaria de colocar a métrica dela. Então, eu vou aqui em plugins, eu cliquei aqui em plugins, coloquei acionar plugins globais aqui.

**[03:24]** E eu quero analisar esse monitoramento, eu quero fazer análise. Eu vou colocar o plugin de Prometheus. Aqui, basicamente, eu não preciso colocar muitas informações. Se eu quiser fazer para o consumer, mas não precisa no caso, eu vou colocar LPlugin. E pronto, adicionei. É isso que eu preciso para fazer a configuração do Prometheus. Só para mostrar um pouco o que está acontecendo aqui. Nesse momento, eu disparei uma requisição de tempos em tempos para a gente poder coletar métricas lá. Então, o meu sistema aqui está mandando requisições. Configurei, a stack do Prometheus está configurada.

**[04:09]** E agora a gente vai lá no dashboard oficial do Congue. Só para esse dashboard, você pode importar ele diretamente. Ele é mantido pela Congue Inc. É um dashboard já pré-configurado com algumas coisas importantes do Congue. Então, se você vir aqui no Google e colocar lá Congue Dashboard Grafana, você vai encontrar o Congue Official para o Grafana. Então, você pode usar ele já. O ID dele é 724. Você pode importar lá no seu Grafana. Então, ele tem algumas seçõezinhas aqui.

**[04:55]** Por exemplo, request rate, latency, uso de banda, cache, upstream e nginx. A gente vai ver aqui a taxa de requests por segundo. Se vocês perceberem, eu vou colocar aqui last 3 hours. Eu tinha feito um teste um pouco antes de subir a stack. E agora eu habilitei o plugin de Prometheus. Vocês estão vendo que a stack começou a fazer a coleta novamente. Ela estava fazendo aqui, agora ela está fazendo a coleta. E eu estou com aproximadamente uma chamada por segundo. Beleza? Então, aqui eu estou olhando o total de requests do Congue.

**[05:41]** Beleza? Mas só um pouco. Eu gostaria de ver se fica por rota. Beleza. Eu estou fazendo a chamada de criar aposta. Aqui eu tenho também quase um request por segundo na rota de criar aposta. Então, esse primeiro ele fala global. Esse segundo ele fala por rota, criar aposta. E aqui ele faz uma métrica de rota de serviço por status code. No meu caso, está tudo dando certinho. Então, estou 201. Então, se a gente olhar aqui, deixa eu colocar aqui para fazer refresh de 10 em 10 segundos. Enquanto a gente vai coletando início de métrica aqui. Então, se vocês olharem esse gráfico aqui. Ele já fala assim, requests por segundo, por rota, serviço e status code.

**[06:32]** Aqui no caso 201. Então, pode ver aqui como o sistema lá, o Postman está mandando do tempo exato. Então, a gente tem um request por segundo quase. Então, esse primeiro painel aqui é sobre taxa de requests por segundo do Cong, por serviço e por rota e status code. Esse cara aqui vai te ajudar muito. Se você ver muito 500, significa que seu sistema não está muito bom. Então, é o primeiro momento que você vai atuar. Então, lembra que quando a gente está falando de observabilidade de monitoramento. Monitoramento é um subset de observabilidade. Então, quando a gente está falando de monitoramento, a primeira coisa que a gente vai olhar é aqui para ver se está tudo correto. Aqui embaixo tem uma coisa legal, que são os tempos.

**[07:19]** Então, se você ver, tem basicamente três linhas aqui. Três linhas aqui. Cong, o tempo do Proxy, ou seja, o tempo só que o Cong está consumindo. Então, se a gente for ver, os nossos plugins ali, todos os nossos plugins que a gente habilitou. Eles estão demorando em torno de 4.46 milissegundos. Ou seja, toda aquela configuração de plugin, de autenticação, de métrica e dos plugins que a gente colocou. Estão demorando aproximadamente 4 milissegundos no P99 do Prometheus. O que é bem interessante.

**[08:05]** É um tempo bem baixo. Então, aqui, essa segunda linha, ela considera o tempo do Cong mais o tempo do Upstream, que é o meu back-end da minha API. Então, a minha API está demorando mais ou menos 4.73 milissegundos. E o meu back-end aqui embaixo, o meu Upstream, ele está demorando por volta de 3.35 milissegundos. O meu back-end é o back-end dummy, que ele sempre responde o mesmo JSON. Então, por isso o tempo está baixo. Então, se você ver, eu tenho aqui, eu posso aqui analisar o comportamento do Cong nessas três, nessa primeira linha. Aqui falando de todos os serviços, aqui falando por serviço e aqui falando por rota.

**[08:57]** Então, a linha é sempre separada. Por todos os serviços, essa coluna. Todos os serviços, essa coluna por serviço e essa coluna por rota. Então, por aqui eu já consigo enxergar alguns detalhes bem importantes do meu monitoramento. Outra parte importante é o consumo de banda. Quantos IPs por segundo o meu Cong está servindo de entrada e de saída. Então, se eu quiser ver aqui, eu tenho todas essas métricas. Aqui o caching, no caso, se você estiver usando o Cong Plus, é importante para você ver o caching do nó em si. Quanto eu estou utilizando aqui de caching. E aqui, algumas métricas. No meu caso, eu não estou utilizando upstream. Eu fiz a configuração direto no serviço, então não tem. E aqui, algumas informações de conexão do Nginx.

**[09:47]** Perceba que com uma simples configuração, lembra? A gente só veio aqui, adicionou o plugin de Prometheus. Lógico que a gente teve que fazer um docker compose ali. As nossas métricas. Configurar, né? Mas uma simples configuração global, eu já tenho uma série de métricas importantes para entender o comportamento. Lembra? A gente fez o deploy da nossa API. A gente colocou a produção. A gente tem que monitorar. Isso é vital. Isso é importantíssimo, né? Que a gente faça esse trabalho, né? Então, o Cong tem suporte com Prometheus, como a gente viu. De maneira bem simples. A gente importou o gráfico aqui. A gente configurou o plugin. A gente subiu a nossa stack. E eu já tenho uma métrica bastante razoável, né? E eu tenho um montamento bastante razoável.

**[10:34]** Logo que aqui você pode colocar alertas. Quem conhece o Prometheus, você pode usar o alertman para disparar alertas. Baseado nas métricas, com dados nas métricas. Você pode fazer esse tipo de configuração. Aqui a gente só mostrou os gráficos. Mas você pode evoluir isso para monitoramento ativo. Então, veja como a gente fez um negócio bastante simples. Funcionou para todo mundo. E agora eu tenho métrica, né? E eu já consigo, em um ambiente produtivo, ter um monitoramento bastante razoável do meu Cong API Gateway. Então, é isso. É assim que a gente configura o plugin do Prometheus. Lembrando que o plugin do Prometheus você pode também configurar na granularidade que você queira.

**[11:22]** No nosso caso, a gente colocou global. Mas você poderia colocar em serviço, rota e consumidor. Veja, foi simples, foi tranquilo. E a gente já tem o monitoramento. Então, no próximo vídeo, a gente vai ver login. A gente vai ver como a gente pode coletar login no Cong API Gateway usando o plugin. Até lá, pessoal.

---

← [Desenho equipes](../m04-decisoes-na-escolha-do-api-gateway/f307-m04-a02-desenho-equipes.md) · [Logging](../m05-observabilidade/f307-m05-a02-logging.md) →
