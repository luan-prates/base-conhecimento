---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "PromQL"
aula: 7
titulo: "Operadores de Comparação"
duracao: "05:59"
status: transcrita
conteudo_id: 1384
video_id: "71222d17-0f3e-4484-aeea-6174691fe7c8"
temas: []
---

# Operadores de Comparação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [PromQL](dp21-m04-promql.md)

← [Operadores Aritméticos](../m04-promql/dp21-m04-a06-operadores-aritmeticos.md) · [Funções de Agregação](../m04-promql/dp21-m04-a08-funcoes-de-agregacao.md) →

## Transcrição

**[00:00]** Depois dos operadores aritméticos de adição, subtração e por aí vai, eu também tenho os operadores de comparação, quando eu quero comparar a minha métrica com outro determinado valor. Então, eu tenho aqui os operadores de igualdade, de diferença, maior, menor, menor, maior, menor e maior, igual, certo? Então, esses operadores, eles vão ser utilizados para fazer comparativos de valor. Por exemplo, eu tenho aqui uma query, deixa eu mostrar aqui para você. Eu tenho aqui, ó, uma query para um QR que vai retornar para mim os bancos de dados que têm um armazenamento maior que mil megas. Então, eu vou botar aqui, ó, ele não vai retornar nada. Se eu não me engano, a gente colocou lá eram 7 megas né então por exemplo vamos botar aqui 6 eu vou executar aqui ó ele retorna aqui no caso ó as métricas que são maiores que 6 megas que no caso aqui ó 7.57 7.30 e por aí vai eu tenho dois aqui que são menores que 7.30 então vamos colocar aqui 7.30 e ver o que que vai acontecer a lá ó ele já vai retornar aqui uma outra métrica na verdade esse aqui é maior que 7.30 né vamos botar 7.31 e aí se eu colocar a lá ó ele vai passar aqui o registro só o 7.57 o 7.37 no caso aqui se eu botar ponto 30 esse cara ele acaba sendo né maior do que 30 então Utilizando aqui os operadores de comparação, eu consigo fazer aqui uma seleção das minhas métricas. Se eu colocar aqui, por exemplo, também invertido, botar aqui menor que 7.30, a gente vai pegar aqui, ó.

**[01:53]** o 7.15, o banco, qual é o nome do banco aqui? É o template 0. Nem é o que eu estou utilizando, são os bancos ali do próprio Postgre. Então esses operadores, eles vão me ajudar a fazer a seleção das métricas que eu preciso. Eu posso pegar aqui um outro exemplo aqui. para selecionar aqui os bancos de dados que têm aqui o dado diferente de zero, ou seja, os bancos que estão ativos. Aí vai me retornar aqui todos, vai me retornar a todos os bancos. Mas digamos que eu queira ver algum banco que esteja inativo, não tem nenhuma persistência. Ele vai retornar aqui vazio, certo? Então, utilizando esses operadores de comparação, eu consigo selecionar as minhas métricas.

**[02:41]** Deixa eu pegar aqui um outro exemplo. Esse exemplo aqui é uma query que vai retornar pra mim, no caso aqui eu tô utilizando o mesmo princípio anterior, que tem ali o hit rate, que tá utilizando aqui a memória como cache, Eu quero pegar aqui os bancos de dados que estão utilizando menos de 90% de uso de cache, de memória. Ele não retorna aqui nenhum valor, nenhum registro de métrica, porque todos estão acima de 90. No caso, o e-commerce está acima de 90. A gente viu que ele estava utilizando 99,96. Então... Dessa forma, eu consigo selecionar as métricas que obedecem algum critério de comparação, e aí ele vai trazer para mim só as métricas que obedecem esse critério. Eu não preciso dizer que é claro que você consegue utilizar os operadores aritméticos juntos, para você fazer algum cálculo preliminar e depois fazer uma comparação. O legal dessa query é que quando você trabalha com esses operadores de comparação, é que você vai utilizar principalmente quando for definir os seus alertas no Prometheus, quando estiver trabalhando com o Alert Manager. A gente vai ver isso depois na prática.

**[04:00]** E junto aqui com os operadores de comparação, eu posso utilizar, é claro, os operadores lógicos, que vão pegar aqui a combinação de métricas e trabalhar junto com a comparação. Então, por exemplo, digamos que eu queira pegar aqui dois critérios de seleção. Eu quero pegar aqui o banco que for maior que 500 MB e com um cash hit ratio abaixo de 90% a gente já sabe que não vai ter nenhum porque cara a gente tem ali aproximadamente ali 7 megas e utilizando ali um cache hit ratio de 90% então eu vou mudar esse cara aqui ó eu quero pegar acima de 7 megas certo e eu vou utilizar aqui o operador lógico eu posso utilizar o n or ou unless e no caso aqui ele vai comparar que ele tenha um tamanho maior que 7 megas e esteja com o cash hit ratio abaixo de 90 se eu executar não retorna nenhum porque o meu banco ele tá utilizando 99.96 se a gente vir aqui e alterar executar Opa, pegar aqui o AND, se ele tiver maior que 7, maior que 90, se eu executar, ele não está retornando. Por que você não está retornando? Deixa eu ver aqui.

**[05:29]** Deixa eu só conferir aqui o meu bloco. Beleza. Aqui o meu bloquinho está ok. Esse aqui está ok também. Deixa eu botar aqui o OR para a gente dar uma olhada. Certo. Aqui está certo. Que beleza. Ok. Show de bola, né? Você está vendo o quanto você está evoluindo na construção de Queries com o PromQR. Mas vamos agora avançar mais ainda e entender como utilizar funções do PromQR.

---

← [Operadores Aritméticos](../m04-promql/dp21-m04-a06-operadores-aritmeticos.md) · [Funções de Agregação](../m04-promql/dp21-m04-a08-funcoes-de-agregacao.md) →
