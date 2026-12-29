---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Grafana - Visualização e Dashboards"
aula: 7
titulo: "Construindo o Painel de Tráfego"
duracao: "04:07"
status: transcrita
conteudo_id: 1430
video_id: "529feb81-2f6f-4f5a-be02-93598f1c3bc8"
temas: []
---

# Construindo o Painel de Tráfego

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Grafana - Visualização e Dashboards](dp21-m05-grafana-visualizacao-e-dashboards.md)

← [Construindo o Painel de Latência](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a06-construindo-o-painel-de-latencia.md) · [Construindo o Painel de Erros](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a08-construindo-o-painel-de-erros.md) →

## Transcrição

**[00:00]** Bom, então agora vamos para a construção do painel de tráfego, que vai verificar a quantidade de chamadas que vão ser feitas nos endpoints da minha aplicação. A quantidade de chamadas que eu vou ter na minha aplicação. A query que eu vou utilizar vai ser essa aqui. onde eu vou verificar a quantidade total de requests, trabalhando aqui sempre com um período de 5 minutos, e, óbvio, vou agrupar aqui pelo status. Mas vamos entender melhor essa query. A primeira query vai ser o nome da minha métrica, que é a quantidade total de requisições, agrupando aqui por 5 minutos, utilizando o rate para pegar a quantidade de requisições por segundo, E aqui o agrupamento por status, onde eu posso ter aqui 200, 400, 500 e por aí vai. Importante aqui para essa query. Deixa eu só acertar aqui, para ficar melhor da gente visualizar. Esse material vai ficar disponível para vocês aí depois, mas vamos lá. Importante, o rate vai transformar aqui os counts.

**[01:04]** Esse cara aqui é um counter, o rate ele vai transformar ele aqui em taxa por segundos, que ele vai trabalhar com a mostragem no período de tempo, naqueles 5 minutos, que é o padrão que eu tô colocando aqui no dashboard. O status ele vai criar a série separada. pelos status HTTP, então eu vou saber a quantidade de requisições que retornam status 200, a quantidade de 404 e a quantidade aqui por 500, status 500, certo? E aí eu vou ter múltiplas linhas ali no meu gráfico. Vamos ver isso aqui na prática. Deixa eu voltar aqui para o grafana. E aí, eu vou criar um novo dashboard para isso? Não, porque esse daqui vai ser o meu dashboard dos quatro sinais de ouro. Eu vou criar aqui mais um painel. Então, vem aqui, visualização. Eu vou adicionar aqui uma visualização, que vai ser o meu painel. E aí, eu vou pegar aqui aquela query. Deixa eu pegar ela aqui, certo? Beleza. Coloca ela aqui e aí executo.

**[02:03]** Beleza, eu vou ter aqui as requisições, a quantidade de requisições aqui por segundo, e aqui baseado nos status HTTP, 200, 304, 404. No caso, não tem nem aqui o 500, mas se tivesse algum 500, ele iria aparecer aqui. Qualquer status HTTP que apareça, ele vai vir para cá. E aí, eu vou botar aqui tráfego, Certo? E vou fazer aqui o mesmo setup que eu fiz lá no anterior. Eu vou definir aqui a unidade. Cadê a unidade? Aqui, unidade. E aí eu vou botar requests. Cadê requests por segundo? rps certo que vai ser aqui a minha quantidade de requisições o segundo aqui o resto eu vou deixar da mesma forma que tá outro ponto que eu vou mudar aqui também é na legenda aqui ele tá em automático eu vou fazer o seguinte eu vou botar custom certo e eu vou botar aqui ó status beleza e aí olha só que interessante quando eu mexi aqui na legenda ele só apareceu status porque aqui quando eu coloco duas chaves abrindo e fechando ele espera um valor aqui que faça parte da minha query, uma label, um valor que ele retorna aqui. No caso, ele retorna o quê? O meu status, que é o que eu estou utilizando aqui, o status. Então, eu vou colocar aqui, pá.

**[03:32]** Opa, vou colocar aqui o status. Ele sempre vai esperar, entre chaves aqui, uma label para eu pegar aqui e ele vai utilizar como valor. E aí fica dessa forma aqui, status 200, status 304 e status 404. Beleza? Então, tem aqui. Salvei. Ok. Tem aqui agora a latência e eu tenho aqui também o tráfego. Posso dimensionar. Vou até botar aqui um pouquinho melhor. Dessa forma aqui. Fechado? Bom, então agora a gente vai utilizar aqui o Grafana para montar o painel da taxa de erro.

---

← [Construindo o Painel de Latência](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a06-construindo-o-painel-de-latencia.md) · [Construindo o Painel de Erros](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a08-construindo-o-painel-de-erros.md) →
