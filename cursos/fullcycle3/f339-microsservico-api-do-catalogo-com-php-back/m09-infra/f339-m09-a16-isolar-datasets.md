---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 16
titulo: "Isolar datasets"
duracao: "01:29"
status: transcrita
conteudo_id: 11157
video_id: "0f22bc15-5869-4949-b3c0-6ae4fdf0104a"
temas: []
---

# Isolar datasets

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Trabalhar com datasets](../m09-infra/f339-m09-a15-trabalhar-com-datasets.md) · [Teste de integração do caso de uso de recuperar categoria](../m09-infra/f339-m09-a17-teste-de-integracao-do-caso-de-uso-de-recuperar.md) →

## Transcrição

**[00:00]** Algo que a gente pode fazer para refatorar esse nosso teste aqui, é remover esse dataset daqui. É algo que o Prest permite. Por que? Veja que conforme a gente coloca mais possibilidades de testes, esse arquivo vai ficando gigante, já que são dados que estão indo do Elasticsearch. Isso aqui vai ficando gigante e vai ficando inviável deixar aqui. Uma dinâmica interessante que permite, é eu criar aqui um dataset embaixo e jogar pra lá, mas estaria no mesmo arquivo. Mas o que eu acho interessante dele, é eu pegar esse mesmo pf aqui, onde está isso, criar aqui uma class, um arquivo chamado dataset.php e aqui a gente pega um dataset, dá o nome pra ele, chamar ele por exemplo ElasticSeira e nesse carinha aqui a gente vai retornar a função de callback com esses valores.

**[00:55]** Então o que a gente faz aqui? Eu pego todos esses dados aqui, vou diminuir aqui pra ficar melhor essa visão, dou um CTRL B, pego todos esses dados aqui que a gente está passando, deixo o if, dou um CTRL X em tudo isso, joga isso pra cá, beleza, e a gente utiliza isso aqui, que nós definimos aqui e passa. Perfeito, só isso. Vamos ver se vai dar certo. Está tudo ok, bota aqui e passou. Então funcionou certinho.

---

← [Trabalhar com datasets](../m09-infra/f339-m09-a15-trabalhar-com-datasets.md) · [Teste de integração do caso de uso de recuperar categoria](../m09-infra/f339-m09-a17-teste-de-integracao-do-caso-de-uso-de-recuperar.md) →
