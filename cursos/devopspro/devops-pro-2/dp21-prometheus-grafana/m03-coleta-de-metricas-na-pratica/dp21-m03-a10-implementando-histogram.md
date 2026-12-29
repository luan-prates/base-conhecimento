---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 10
titulo: "Implementando Histogram"
duracao: "08:18"
status: transcrita
conteudo_id: 1310
video_id: "71b7c22c-555f-42bf-a9e4-a1ea27c698d1"
temas: []
---

# Implementando Histogram

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Histogram](../m03-coleta-de-metricas-na-pratica/dp21-m03-a09-histogram.md) · [Summary](../m03-coleta-de-metricas-na-pratica/dp21-m03-a11-summary.md) →

## Conteúdo

https://prometheus.github.io/client_python/instrumenting/histogram/

## Material complementar

### Material Complementar (2 – Lab de Instrumentação – Gabarito)


## Transcrição

**[00:00]** Então agora vamos implementar o histogram. Vamos voltar aqui para o nosso desafio, nosso caso de uso aqui. E eu preciso medir o tempo de resposta de HTTP, distribuído pelos ou seja, eu preciso medir o tempo de resposta das minhas requisições. Então, basicamente, o que eu vou fazer? Eu vou medir aqui nas minhas chamadas, nos meus endpoints, o início do processamento, aqui no topo, E aqui no final eu vou ter a diferença e eu vou setar no meu Instagram. Basicamente é isso. Então vamos lá, vamos fazer aqui o processo. Eu vou vir aqui no barra metrics e vou colocar o meu Instagram. Mas primeiro vamos vir aqui na documentação e ver como é que eu posso fazer para setar esses valores.

**[00:52]** Aqui ó, eu tenho a declaração do Instagram, a declaração básica do Instagram, e aí eu tenho aqui ó, o Prometheus Client, utilizando aqui o Instagram, e aí eu crio aqui o Instagram, na Request Lattice Seconds, e eu tenho aqui o Description aqui do Instagram, certo? E aí, eu trabalho aqui com o meu Instagram, passando ele aqui em cima no meu método. Então, é assim que eu vou fazer. Eu posso colocar aqui, ó, o Observe, certo? O valor aqui direto, ou eu posso colocar aqui dessa forma. eu vou trabalhar aqui dessa forma aqui, beleza? Essa primeira forma aqui. E aí, pra isso, eu vou pegar aqui o código, que eu tenho aqui que o código é bem grandinho também, e eu vou colocar aqui e explicar pra vocês direitinho, certo? Então aqui, vamos lá, vou botar aqui. E aí, esse meu código, ó, você vê aqui, opa, deixa eu tirar aqui, ó, esse meu código, eu vou adicionar aqui o import, certo? E aí eu vou criar, aqui eu tenho criado o meu histogram, eu botei aqui o e-commerce request duration seconds, defini aqui que é o tempo de resposta das minhas requisições HTTP, em segundos, E eu tenho aqui as labels, ó, method, endpoint e o status code. E aí aqui eu tenho os buckets, eu tenho aqui os intervalos que eu vou medir. Aqui, quando a gente coloca dessa forma aqui, simples e pura aqui, eu não tenho os intervalos, ele vai criar pra mim. E eu não quero, eu quero aqui definir os buckets eu mesmo. Então, nesse cenário aqui, nesse caso, eu tô medindo de 10 milissegundos até

**[02:38]** 10 segundos com vários intervalos aqui e aí dependendo do tempo ele vai entrar nessas métricas ou melhor nesses buckets aqui no caso do histograma e aí para implementar eu vou vir aqui no index certo e eu vou medir aqui do meu endpoint do meu barra deixa eu pegar aqui ó aqui do meu barra aqui ó eu vou medir o get all aqui do meu barra e aí eu vou fazer o seguinte eu vou trabalhar aqui definindo o start time que é o tempo pegando aqui o tempo exato que eu comecei a processar essa requisição e aí eu vou botar aqui ó time ponto time certo e aí no caso aqui eu tenho que importar eu vou importar aqui mesmo tá eu vou botar aqui ó import time depois eu depois eu arrumo aqui esse código disponibilizo para vocês e aí eu vou fazer o seguinte ó já até me dá aqui ó já até completou aqui para mim ó e eu vou processar aqui os dados vou listar os produtos E aí eu vou pegar o tempo atual, agora depois de processar aqui os meus produtos, pegar os produtos, eu vou subtrair com o start time, que é o tempo que eu comecei, e aí eu vou ter a duração. E aí aqui ó, eu adiciono as labels, deixa eu até importar esse cara aqui também, vou botar ele aqui em cima.

**[04:00]** aqui ó botei aqui e aí aqui ó eu vou ter a label adicionada que no caso é uma chamada get o endpoint barro o status code 200 e eu tô botando aqui ó o observe é a duração essa diferença aqui e aí putz se aqui for 10 milissegundos ou um segundo enfim não importa ele vai adicionar aqui como um registro certo e aí a gente vai ver aqui a bucket deixa eu subir aqui esse cara certo vamos lá e aí aqui ó ele vai criar novamente beleza e recriar ela foi e aí agora acessando aqui a minha aplicação deixar eu acessar aqui o barra beleza vamos ver aqui a métrica olha lá ele criou aqui a minha bucket certo as minhas buckets na do meu instagram inclusive aqui ó E com esse request duration seconds, tá me dando aqui o tempo de resposta. E aqui ó, olha só, ele vai mostrando cada bucket que eu coloquei ó, 10 milissegundos, 25 milissegundos e por aí vai, até bater aqui 10 segundos. E aí ele tá aqui ó, com 1 em tudo. Por que isso? Por que que ele tá com 1 em tudo?

**[05:13]** porque todas as requisições que eu fiz, no caso aqui uma só, está batendo aqui menos de 10 milissegundos. Como essa requisição durou menos de 10 milissegundos, as outras também vão entrar aqui com registro. Por quê? Porque se levou menos de 10 milissegundos, levou menos de 25 milissegundos, de 50 milissegundos e por aí vai. Então, o princípio é o mesmo. Quer dizer que eu fiz uma porrada de requisição? Não. Quer dizer que uma requisição, ela levou menos do que esse tempo aqui registrado na minha bucket. Então, se eu tenho uma requisição que durou menos de 10 milissegundos, todos eles aqui vão ter um registro também. Se eu chamar aqui de novo, vira aqui, ele vai ter dois também. Vamos fazer o seguinte? Eu vou gerar atraso randômico nesse método a gente vê aqui a coisa se comportando de uma forma diferente eu vou colocar aqui ó antes da chamada eu tenho que botar aqui né entre o start time e aqui também eu vou vir aqui e eu vou fazer o seguinte ó eu vou vir aqui dar um import random e vou executar aqui um time.sleep, ou seja, eu vou dar um sleep aqui na minha thread, e aí eu vou procurar aqui um random uniforme, para quê? Para ele aguardar aqui, eu vou botar de 01 até, qual foi o valor que eu coloquei lá no meu matrix? 10 segundos.

**[06:39]** Cara, 10 segundos talvez ele dê timeout. Eu vou fazer o seguinte, eu vou botar aqui, vai, 2 segundos. Pra ele intercalar ali 10 milissegundos até 2 segundos. Eu vou botar até aqui 0, vai. Vou botar aqui 0 pra ele não esperar nada e botar aqui também ou esperar 2 segundos. Vou executar aqui e aí ele vai novamente construir aqui, vai atualizar o meu código. Deixa ele terminar aqui. E aí a gente vai ver esse cara funcionando lá aqui a aplicação. Beleza? Deixa eu voltar. Olha lá, ele já demorou um pouco mais para carregar. Se a gente vir aqui, localhost 5000 barra metrics, vamos ver o que ele vai mostrar aqui. Olha lá, olha só que legal, como eu rodei de novo, ele zerou. Aqui ó, eu tenho uma requisição, ela durou menos de um segundo. Aí consequentemente, menos de dois segundos e meio, menos de cinco segundos e por aí vai. Se eu atualizar aqui de novo, vamos ver o que ele vai botar. Provavelmente foi um número aqui maior.

**[07:41]** Ah lá, levou menos de dois segundos e meio. Foi aqui no caso, sei lá, deve ter sido entre, quer dizer, deve ter sido, não, foi entre dois segundos e meio e um segundo. Se eu atualizar aqui de novo, ah lá, demorou. Ah lá, de novo, demorou mais e por aí vai. E aí a gente consegue vendo como os valores vão se alterando aqui e a gente vai vendo como é que está o tempo de resposta das minhas requisições, certo? Como é que eu vou implementar isso aqui em todos os endpoints? Você pode fazer aqui da mesma forma, colocando aqui todos os endpoints.

---

← [Histogram](../m03-coleta-de-metricas-na-pratica/dp21-m03-a09-histogram.md) · [Summary](../m03-coleta-de-metricas-na-pratica/dp21-m03-a11-summary.md) →
