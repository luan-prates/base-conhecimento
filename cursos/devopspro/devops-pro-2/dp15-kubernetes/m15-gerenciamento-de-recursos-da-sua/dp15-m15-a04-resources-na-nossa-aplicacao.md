---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciamento de Recursos da sua Aplicação e dos Ambientes"
aula: 4
titulo: "Resources na nossa Aplicação"
duracao: "03:58"
status: transcrita
conteudo_id: 120
video_id: "d50c54a1-ab2a-4923-85a8-ea20a15ca007"
temas: []
---

# Resources na nossa Aplicação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciamento de Recursos da sua Aplicação e dos Ambientes](dp15-m15-gerenciamento-de-recursos-da-sua.md)

← [Kubernetes Quality of Service (QoS)](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a03-kubernetes-quality-of-service-qos.md) · [LimitRange](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a05-limitrange.md) →

## Transcrição

**[00:00]** Na nossa aplicação, vou aqui fazer o deploy dela, deixa eu limpar aqui, kubectl, apply, botar aqui o fapi, não vou nem colocar aqui na raiz de novo com r, porque senão ele vai executar o deployment, o resource e o hpa, e eu vou colocar aqui também o mongodb beleza tá lá agora vou fazer aqui um kubectl top pods top pode só tá aqui com um tem um pego as metas pegar que um guete pode meter com um de réplicas aqui dois deixa eu ver aqui tá eu botei aqui um e aplicar novamente que eu só quero uma régua.

**[01:06]** Ok. Vou ver aqui. Agora ele pegou aqui a quantidade de recurso. Aqui ó, pra começar o Mongo tá pedindo 333 de cpu e 171 de memória a minha api 83 e 24 fazer aqui novamente é isso mesmo uma estabilizada aqui vou colocar aqui no meu mongodb, deixa eu colocar aqui, Vou botar 256 mb. E aqui no meu CPU, vou colocar 1 core.

**[02:17]** Deixa eu botar aqui. Lembrando que isso aqui é um valor que eu estou colocando deduzido nisso aqui. O certo é fazer monitoramento, fazer um teste de carga para poder pegar um valor mais exato. Nesse exemplo aqui eu vou colocar esses valores e está de boa. Mas tenho isso em mente. Deixa eu copiar aqui o request. Porque eu quero colocar um qos aqui alto quero botar ele garantido então eu vou colocar os valores aqui iguais deixa eu copiar aqui também eu agora eu vou para o deployment no deployment eu já vou botar aí como bustable não vou colocar ele como garantido não beleza deixa eu botar aqui mesmo show vou colocar aqui 83 aqui tem 83 vou colocar 100 e aqui 150 e aqui eu vou botar 500 de memória está com 24 eu vou botar aqui 32 e aqui 64 beleza vou executar beleza agora eu tenho aqui a minha aplicação já com resource request e o limits

---

← [Kubernetes Quality of Service (QoS)](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a03-kubernetes-quality-of-service-qos.md) · [LimitRange](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a05-limitrange.md) →
