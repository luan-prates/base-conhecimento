---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 9
titulo: "Histogram"
duracao: "03:07"
status: transcrita
conteudo_id: 1309
video_id: "81d25e34-1761-4068-8f7c-b73574e5cb7e"
temas: []
---

# Histogram

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Implementando Gauge](../m03-coleta-de-metricas-na-pratica/dp21-m03-a08-implementando-gauge.md) · [Implementando Histogram](../m03-coleta-de-metricas-na-pratica/dp21-m03-a10-implementando-histogram.md) →

## Transcrição

**[00:00]** Agora vamos para o histogram. O histogram normalmente gera algumas dúvidas aqui, mas você vai ver que é tranquilo de entender. O histogram é um tipo de métrica que trabalha com distribuições de valores ao longo do tempo. Pô, Fabrício, espera aí. Distribuições de valores ao longo do tempo. Calma que eu vou explicar melhor. Parece complicado, mas não é. O Instagram não trabalha com valores exatos. Eu não vou te dar um valor, sei lá, 10, 9, nada disso. Ele agrupa os valores em faixas, que nós chamamos também de buckets. São faixas, são intervalos, são buckets. Ou seja, ele é organizado, ele trabalha com organização de dados baseado em ranges de valores. Por exemplo, se você quiser medir o tempo de resposta de uma API, o histogram pode te mostrar quantas requisições foram respondidas em até 1 segundo, quantas demoraram entre 1 e 2 segundos, quantas passaram de 5 segundos.

**[01:01]** Com isso, você não fica só com a média. Você entende o comportamento real da aplicação. Pensa no exemplo aqui da prova de escola. O professor não quer apenas medir a média da turma. Ele quer saber a distribuição das notas. Quantos alunos tiraram abaixo de 5? Quantos ficaram entre 5 e 7? Quantos tiraram 10? Isso dá uma visão muito mais clara do desempenho da turma. Agora, trazendo aqui para aplicações, imagina uma API de produto em um e-commerce. Eu quero avaliar a performance desse endpoint. Então eu vou verificar quantas requisições responderam em até um segundo. Quantas ficaram entre um e dois segundos? E quantas demoraram mais de cinco segundos? Esse tipo de métrica é essencial quando eu preciso avaliar o meu SLO, meu Service Level Objective, ou seja, o meu objetivo de nível de serviço. E talvez aí você pense, pô, mas não dá para usar aqui uma média, por exemplo? O problema da média é que ela pode te enganar. Imagina o seguinte, A sua API respondeu 90 requisições em 1 segundo, mas as outras 10 demoraram 10 segundos. Se você faz a média, o resultado vai ser em torno de, sei lá, 1,9 segundos. Aí você pensa, tá tranquilo, o tempo médio ali é de 2 segundos, tá de boa. Só que não tá. Por quê? Porque 10 pessoas tiveram uma experiência, putz, horrível utilizando a aplicação, esperando 10 segundos pela resposta, e isso a média não vai te mostrar. Então o Instagram, por outro lado, ele registra exatamente em qual bucket cada métrica caiu. E aí quando você vê isso em um gráfico, parecido com o que vai estar aparecendo aí na tela, você passa a ter uma visão muito

**[02:54]** clara do comportamento da aplicação. Você não vai ser enganado pela média, certo? Então vamos lá, vamos ver aqui como implementar um Instagram utilizando o Prometheus.

---

← [Implementando Gauge](../m03-coleta-de-metricas-na-pratica/dp21-m03-a08-implementando-gauge.md) · [Implementando Histogram](../m03-coleta-de-metricas-na-pratica/dp21-m03-a10-implementando-histogram.md) →
