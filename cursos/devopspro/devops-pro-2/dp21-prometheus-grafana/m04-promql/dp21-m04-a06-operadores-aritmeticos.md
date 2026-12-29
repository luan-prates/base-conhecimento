---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "PromQL"
aula: 6
titulo: "Operadores Aritméticos"
duracao: "04:47"
status: transcrita
conteudo_id: 1383
video_id: "f0e96b99-a00c-4f13-a6af-59907127a425"
temas: []
---

# Operadores Aritméticos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [PromQL](dp21-m04-promql.md)

← [Manipulação Temporal](../m04-promql/dp21-m04-a05-manipulacao-temporal.md) · [Operadores de Comparação](../m04-promql/dp21-m04-a07-operadores-de-comparacao.md) →

## Transcrição

**[00:00]** Bom, agora vamos falar aqui sobre um outro recurso do Prom Care, que eu já acabei soltando uma palhinha no vídeo anterior, que são os operadores aritméticos. Muitas vezes eu quero manipular, fazer cálculo matemático com os dados de métricas, seja para converter a minha métrica, seja para obter uma porcentagem, enfim, qualquer operação aritmética. E aí, eu tenho todos os operadores aritméticos aqui disponíveis. Mais, menos não, né? Adição, subtração, multiplicação, divisão, módulo, escalar, tudo isso eu consigo utilizar aqui no PromQR. E eu separei aqui alguns exemplos, é claro, pra mostrar aqui pra você. De novo, todas essas queries vão estar disponíveis aí pra você aí embaixo no vídeo, certo? Então, deixa eu compartilhar aqui a minha tela de novo. E aí, digamos o seguinte, eu tenho aqui a minha métrica, o pgDatabaseSizeBytes. Essa query, ela vai retornar aqui pra mim o tamanho aqui do meu banco de dados, mas ele tá em bytes, certo?

**[01:11]** E bytes não é a melhor forma de visualização. Então digamos que eu queira converter para megabytes. Para fazer isso, eu teria que converter ele de bytes para kbytes e depois para megabytes. Então, eu posso fazer aqui, ó, o seguinte, utilizando o operador aritmético, eu posso dividir aqui, ó, por 1.024, aí aqui eu tô conseguindo já trabalhar com o Kbyte, e eu posso depois vir aqui e dividir por 1.024 de novo, e aí eu tenho aqui quantos megas eu tenho em cada database, né? Esse database, ele vai ser utilizado ali de armazenamento, ó, no caso aqui, 7 MB, o outro aqui também, mais ou menos 7 MB. É um banco pequeno, não tem ali quase nenhum registro. Então, eu consigo fazer aqui essas operações aritméticas. Agora, vamos fazer aqui um outro cálculo aritmético, só que mais complexo. Eu quero obter a taxa de acerto aqui do meu cache. Eu quero, na verdade, calcular o percentual de leituras do meu banco de dados, aqui no caso o e-commerce, e verificar quais foram atendidas pela memória do meu banco de dados aqui pelo cache o dado tá ali em memória e eu não fui ali diretamente no banco de dados esse cálculo ele é importante para definir a eficiência do meu cache do Postgre. Quanto mais vezes eu estou acessando o dado no cache, não indo ali no disco, mais performance eu tenho. Então eu quero fazer aqui esse cálculo. Então eu já tenho aqui a fórmula disponível, eu vou disponibilizar aí para vocês, que é essa aqui. E a fórmula é basicamente utilizando aqui ó,

**[03:03]** duas métricas e fazendo aqui o cálculo matemático eu pego aqui ó o pg-stat-database-blks-heat que é o número acumulado de blocos de dados que foram encontrados ali e lidos diretamente na memória cache no caso aqui, a memória mais rápida, a operação mais rápida no Postgre, e eu tenho aqui o BLKSREAD, que é o número acumulado de bloco de dados que utilizou o disco, que teve acesso via disco, que é uma operação mais lenta. Então eu estou pegando aqui o número de acessos utilizando a memória e eu estou dividindo aqui pela soma. da memória e também do disco, né? Eu tô somando aqui o que foi utilizado no total e multiplicando aqui por 100 pra pegar a porcentagem. Então eu tô pegando aqui, ó, o número total de consultas, memória e disco, pra poder dividir aqui só pela memória, pra obter essa porcentagem. Se eu executar aqui, ó, 99,96%.

**[04:10]** Como é um banco pequeno, eu estou fazendo várias operações de leitura. Esses dados não estão sendo atualizados com frequência. Acaba que é realmente um número muito grande de operações sendo feitas em memória. Então, percebe que utilizando esses operadores aritméticos, você consegue pegar as métricas e fazer cálculos caso seja necessário, fazendo adição, subtração, multiplicação e também a divisão, certo? Então, agora, vamos aqui para os próximos operadores.

---

← [Manipulação Temporal](../m04-promql/dp21-m04-a05-manipulacao-temporal.md) · [Operadores de Comparação](../m04-promql/dp21-m04-a07-operadores-de-comparacao.md) →
