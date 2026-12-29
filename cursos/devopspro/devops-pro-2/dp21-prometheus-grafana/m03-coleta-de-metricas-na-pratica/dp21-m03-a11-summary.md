---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 11
titulo: "Summary"
duracao: "01:51"
status: transcrita
conteudo_id: 1311
video_id: "895ef02e-545c-4e56-9646-e777ca933511"
temas: []
---

# Summary

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Implementando Histogram](../m03-coleta-de-metricas-na-pratica/dp21-m03-a10-implementando-histogram.md) · [Implementando o PostgreSQL Exporter](../m03-coleta-de-metricas-na-pratica/dp21-m03-a12-implementando-o-postgresql-exporter.md) →

## Transcrição

**[00:00]** Agora vamos falar um pouquinho sobre o Sumari. O Sumari trabalha de uma forma parecida com o Instagram, só que ao invés de trabalhar com um range de valores, os buckets, ele já me entrega os valores calculados automaticamente. Então com o Sumari eu consigo o tempo médio de resposta, a soma total e também os quantis, aqueles P95, P99, que você já deve ter visto em alguns diagramas. Mas o que significa esse P95 e esse P99? Enquanto o histogram organiza os dados em buckets, o Sumari trabalha com percentuais. Então, por exemplo, Digamos que eu quero saber em quanto tempo 95% das requisições foram respondidas. Se o resultado mostrar que o P95 é 1 segundo, significa que 95% das requisições foram respondidas em até 1 segundo.

**[00:55]** O Sumari é útil quando você já sabe quais métricas específicas você quer calcular diretamente na aplicação. Mas tem um detalhe muito importante. Com ele, você pode onerar a aplicação, porque é ela que vai precisar fazer esse cálculo de valores. Ah, Fabrício, mas eu posso usar os dados do histograma para calcular os quantis como o P95 e o P99. Não posso? Pode, sem problema nenhum. Aliás, muitas vezes, é até melhor porque o Instagram você também mantém o dado bruto. Então você pode manipular isso na sua ferramenta de métricas, como o Prometheus ou o Grafana, ao invés de sobrecarregar a sua aplicação calculando esses valores o tempo todo. Então resumindo aqui, o Sumari é útil, mas em muitos cenários o Instagram acaba sendo mais flexível e mais interessante para fazer a análise.

---

← [Implementando Histogram](../m03-coleta-de-metricas-na-pratica/dp21-m03-a10-implementando-histogram.md) · [Implementando o PostgreSQL Exporter](../m03-coleta-de-metricas-na-pratica/dp21-m03-a12-implementando-o-postgresql-exporter.md) →
