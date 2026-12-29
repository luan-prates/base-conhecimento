---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 7
titulo: "Gauge"
duracao: "02:10"
status: transcrita
conteudo_id: 1307
video_id: "fe352b7a-13a4-4149-8b42-15cfdf513c2b"
temas: []
---

# Gauge

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Implementando Counter](../m03-coleta-de-metricas-na-pratica/dp21-m03-a06-implementando-counter.md) · [Implementando Gauge](../m03-coleta-de-metricas-na-pratica/dp21-m03-a08-implementando-gauge.md) →

## Transcrição

**[00:00]** Agora que você entendeu o Counter, vamos para o Gauge. O Gauge também é um tipo de métrica numérica, na verdade todos são basicamente, mas diferente do Counter, ele incrementa e decrementa. Ou seja, o valor pode subir ou pode descer ao longo do tempo. Você pode utilizar o Gauge sempre que quiser saber o estado atual de um recurso, ou o parâmetro do sistema ou do seu ambiente. Voltando lá pro exemplo do carro, um velocímetro é um ótimo exemplo de gauge. Ele sempre vai aumentar ou diminuir conforme eu vou acelerando ou freando. Eu não contabilizo ali quantas vezes eu pisei no acelerador. Eu vou verificar a velocidade atual do carro. Eu vou ver se eu estou a 80, 90, 100, enfim, qual for a velocidade do carro. E onde a gente pode utilizar o Gauge em aplicações? Eu posso utilizar para medir quanto de memória a minha aplicação está consumindo, eu posso ver quanto de CPU a minha aplicação está consumindo, quantos usuários estão conectados ali naquele exato momento na minha aplicação, quantas conexões de banco eu estou utilizando ali, estão ativas nesse momento, Qual é o tamanho atual da fila de mensagens que eu estou processando? Tudo isso são valores que vão aumentar e diminuir. Esse valor aí vai sempre mudar. Eu posso, por exemplo, ver que o consumo de CPU está em 40%. Daqui a, sei lá, um minuto, pode estar em 30%. E depois vai subir para 80% e por aí vai. No Gauss, ele sempre mostra o valor mais recente.

**[01:37]** E é claro que esses dados eles vão ficar armazenados em histórico para que eu possa ir consultando depois da mesma forma que é com o counter. Na tela aqui você vai ver alguns exemplos de gráficos que eu utilizo o GAUD. Mas como eu já falei antes, a gente vai ver isso depois na prática quando a gente falar sobre o PromQL e também o Grafana. Mas é legal aí você já ver. Então agora que você entendeu qual é o tipo de métrica do Gauss, vamos implementar com o Prometheus.

---

← [Implementando Counter](../m03-coleta-de-metricas-na-pratica/dp21-m03-a06-implementando-counter.md) · [Implementando Gauge](../m03-coleta-de-metricas-na-pratica/dp21-m03-a08-implementando-gauge.md) →
