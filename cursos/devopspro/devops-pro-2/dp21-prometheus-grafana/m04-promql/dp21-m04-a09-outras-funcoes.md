---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "PromQL"
aula: 9
titulo: "Outras Funções"
duracao: "04:31"
status: transcrita
conteudo_id: 1386
video_id: "1017973f-f58a-49d2-b699-532272641443"
temas: []
---

# Outras Funções

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [PromQL](dp21-m04-promql.md)

← [Funções de Agregação](../m04-promql/dp21-m04-a08-funcoes-de-agregacao.md) · [Material Complementar](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a01-material-complementar.md) →

## Transcrição

**[00:00]** Vamos ver aqui algumas outras funções bem importantes no PromQR. A primeira, eu acabei já soltando aqui um spoiler dele em outros vídeos, que é o rate. O rate, ele é utilizado para você obter a taxa por segundo de um range vector. Então, por exemplo, Eu tenho aqui o Flask HTTP Request Duration Seconds Count, que vai me dar a quantidade de requisições que está sendo feita aqui pela aplicação, pela instância, pelo job, baseado aqui no GET, também namespace e por aí vai. E aí, eu tenho essa métrica atual, mas essa métrica atual, ela acaba não me dizendo muita coisa. eu quero obter aqui agora uma amostragem dela. Então, eu vou botar aqui, por exemplo, para ele me dar aqui uma amostragem baseada nos últimos cinco minutos, certo? E aí, com essa amostragem, você consegue ver que eu tenho uma variação aqui das métricas nesse período. E aí, putz, cara, eu quero saber a quantidade de requisições por segundo que eu estou fazendo aqui em cada métrica. E aí, eu posso colocar aqui, ó, rate, e aí...

**[01:07]** Fecho aqui e ele vai me dar a quantidade de requisições por segundo baseado ali naquele range de tempo, naquele range vector. E aí, putz, legal. Começa a ter aqui alguns dados interessantes. Eu consigo ver a quantidade de requisições. Mas, pô, legal. Eu estou conseguindo enxergar isso baseado aqui em vários dados. Na instância, no endpoint, no pod, no ambiente e por aí vai. Cara, eu quero agrupar esse cara pra ter uma visualização melhor. E aqui é que eu começo a ver o poder que a combinação de funções começa a me dar. Por quê? Junto aqui com o rate, a quantidade de requisições que eu tenho por segundo, Nessas métricas aqui, eu posso combinar aqui com a função de agregação sum para somar aqui, e aí eu vou ter a quantidade de requisições por segundo total de todos os meus endpoints. Aí eu tenho aqui, próximo de 5 requisições por segundo. Mas eu posso também fazer um agrupamento, botando aqui o ByPath para saber quantas requisições eu estou tendo por segundo baseada em cada endpoint. Então, por exemplo, eu sei que aqui o Carro SL está tendo uma taxa por segundo de 0.17. Eu sei que aqui o Barra está tendo 0.18. E por aí vai, eu consigo ver essa quantidade de requisições por segundo. Então, o Hatcher você vai utilizar muito, muito no seu dia a dia quando estiver montando aqui as suas quags. E é importante você ter em mente que, eu já acabei falando antes em outros vídeos,

**[02:51]** Rate é diferente de média. A média vai pegar os valores e vai criar a média. Aqui eu estou vendo a quantidade por segundo. O rate é bem diferente da média, mas você também pode utilizar a média em outros casos e combinar com outras funções de agregação. Eu tenho também aqui uma outra função que é o increase. O INCREASE é utilizado para obter o crescimento por um período. Então, por exemplo, eu quero ver aqui o crescimento das minhas requisições. Então, eu vou colocar INCREASE FLASH HTTP REQUEST TOTAL, vou botar aqui uma hora. e aí eu executo e ele vai me dar aqui ó a taxa de crescimento ele vai me mostrar aqui o incremento aqui total em um determinado período ele vai me mostrando aqui esse valor certo então esse aqui você vai utilizar bastante também beleza bom aqui foi uma palhinha das principais funções das principais funcionalidades que você pode utilizar com o Prom Care, eu vou fazer o seguinte, eu vou deixar disponível aí embaixo, junto na plataforma, uma apostila com as principais funções, com os principais recursos que você pode utilizar do Prom Care, baseado no exemplo aqui pra você utilizar, e eu recomendo também fortemente que você acesse lá o site do Prometheus, a documentação, para você ver aí todas as funções, todos os recursos do PromQL. Fechou? Então agora vamos avançar aqui no Prometheus.

---

← [Funções de Agregação](../m04-promql/dp21-m04-a08-funcoes-de-agregacao.md) · [Material Complementar](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a01-material-complementar.md) →
