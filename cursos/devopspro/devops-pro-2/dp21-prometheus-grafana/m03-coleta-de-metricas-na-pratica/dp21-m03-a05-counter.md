---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 5
titulo: "Counter"
duracao: "02:58"
status: transcrita
conteudo_id: 1305
video_id: "2912d607-cc26-49d9-ba52-fc5376372a50"
temas: []
---

# Counter

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Projeto e o Prometheus Client](../m03-coleta-de-metricas-na-pratica/dp21-m03-a04-projeto-e-o-prometheus-client.md) · [Implementando Counter](../m03-coleta-de-metricas-na-pratica/dp21-m03-a06-implementando-counter.md) →

## Conteúdo

#### Implementando Counter

[https://prometheus.github.io/client_python/instrumenting/counter/](https://prometheus.github.io/client_python/instrumenting/counter/)

## Transcrição

**[00:00]** Bom, vou falar aqui sobre a primeira métrica que é o counter. Ele é um tipo de métrica bem simples, mas não significa que ele não seja útil. Na verdade, ele é um dos mais utilizados. O counter é uma métrica acumulativa, ou seja, ele é um contador que só cresce. Toda vez que eu altero uma métrica que utiliza um counter, eu vou incrementando um valor nesse contador. Então, um exemplo bem simples. O placar de um jogo. Toda vez que eu estou jogando uma partida, seja de futebol, basquete, não importa. Eu vou botar ali o meu placar e eu vou incrementando os valores no meu placar. Eu não retiro pontuação. Se eu faço um gol, eu somo um ponto para o meu time. Se o time adversário faz um gol, o placar deles também é incrementado e por aí vai, sempre acumulando valores. No outro exemplo, é o odômetro de um carro. Toda vez que eu rodo ali o meu carro, o veículo, ele vai incrementando os quilômetros que vão percorrendo. E assim eu tenho uma ideia de quanto esse carro já foi rodado. Tem lá 100 mil quilômetros, 50 mil quilômetros, enfim. Então o valor do odômetro, ele sempre acumula. Ele nunca decrementa. Bom, pelo menos não deveria decrementar. Mas agora, trazendo isso aqui para o nosso contexto de aplicação, eu posso usar um counter para medir, por exemplo, quantidade de requisições HTTP da minha aplicação, eu tenho a quantidade de erros que foram retornados, quantos usuários fizeram login, quantas mensagens foram processadas em um worker, tudo isso são métricas que eu posso utilizar. Imagina aqui também um cenário bem prático.

**[01:43]** um endpoint de checkout. Toda vez que alguém finaliza uma compra, eu incremento o valor do contador. E aí, depois de uma hora, eu posso olhar quantas vezes foram concluídos ali os checkouts. Eu posso ver que, sei lá, tiveram mil checkouts feitos, ou seja, foram mil requisições processadas. E quando eu cruzo esses dados com horário, dia da semana, ou até ali o tipo do cliente, eu consigo extrair as métricas bem específicas para um período de tempo. Mais para frente, quando falarmos sobre o Prom Care, você vai ver como filtrar e consultar esses valores. Mas, por enquanto, você só precisa entender que o counter nunca diminui, ele só é incrementado. E para visualizar essas informações, normalmente a gente usa gráficos de barra, gráficos de linha do tempo, que são os mais adequados. Mas essa parte também de exibição, eu vou mostrar no Prom Query também quando a gente falar sobre o Grafana. A gente vai ver isso com muito mais calma, certo? Então agora, vamos ver na prática como incrementar o counter utilizando o cliente do Prometheus.

---

← [Projeto e o Prometheus Client](../m03-coleta-de-metricas-na-pratica/dp21-m03-a04-projeto-e-o-prometheus-client.md) · [Implementando Counter](../m03-coleta-de-metricas-na-pratica/dp21-m03-a06-implementando-counter.md) →
