---
tipo: aula
curso: "Analista de Dados"
disciplina: "Estatística para iniciantes - aprenda a pensar como um analista"
modulo: "Estatística descritiva"
aula: 1
titulo: "Média, Mediana e Moda"
duracao: "05:38"
status: transcrita
conteudo_id: 71476
video_id: "f4198077-3011-40fe-afa2-f066afb72a9d"
temas: []
---

# Média, Mediana e Moda

[Analista de Dados](../../00-analista-de-dados.md) › [Estatística para iniciantes - aprenda a pensar como um analista](../da11-estatistica-para-iniciantes-aprenda-a-pensar.md) › [Estatística descritiva](da11-m02-estatistica-descritiva.md)

← [Quiz – Introdução à estatística](../m01-introducao-a-estatistica/da11-m01-a07-quiz-introducao-a-estatistica.md) · [Medidas de dispersão](../m02-estatistica-descritiva/da11-m02-a02-medidas-de-dispersao.md) →

Material: <https://drive.google.com/file/d/1H0YGtej01-XPKnGZt8DFZ7jtWqGGgV3l/view?usp=sharing>

## Transcrição

**[00:00]** Fala, pessoal! Bem-vindos de volta, agora no módulo 2, onde a gente vai se aprofundar um pouco mais na parte de estatística descritiva. Nessa aula, eu quero abordar com vocês as medidas de tendência central, a média, a mediana e a moda. Elas são, a grosso modo, um valor único em torno do qual o restante dos dados está se agrupando. Ou seja, é um número que vai tentar representar e resumir todos os pontos dos dados, o que é muito útil na hora de fazer uma análise. Então, vamos começar pela mais tradicional das medidas centrais, a média. A média aritmética, ou também chamada só de média, ou então de média simples, é uma das medidas centrais mais utilizadas no contexto de dados. Isso porque ela é simples de se entender, rápida de se calcular e, dependendo do caso, tende a ser suficiente para resumir bem os dados. Então, a média aritmética, que na estatística a gente simboliza como x barra, ou x com um trecinho em cima, como ela vai ser calculada?

**[00:46]** A gente vai dizer que x barra, ou média, vai ser igual ao somatório de todos os nossos dados, então x1, x2, e vai sumando até a gente ter o total dos dados, dividido por n, que é o número de dados que a gente tem. Óbvio que no Python a gente já tem funções prontas para calcular ela, então não precisa fazer esse cálculo manualmente. E aí, eu posso usar a função .min do Pandas para calcular a média simples de qualquer variável dos meus dados. Então, o que eu posso fazer aqui é criar uma variável chamada média e eu vou dizer que ela vai ser igual a dados, que são os meus dados de veículos, eu vou escolher uma variável para calcular a média, pode ser a .5 cavalos, e eu vou colocar .min aqui, vou dar um Enter, vou pedir para printar a média, e aí eu vou dar um Shift Enter para rodar, e beleza.

**[01:31]** A gente teve aqui que a média da nossa potência em cavalos dos veículos que a gente tem no nosso dataset é de 188.9 cavalos de potência. Mas uma grande desvantagem da média simples é que ela é extremamente sensível a valores extremos dos nossos dados, principalmente quando a gente está falando de conjuntos de dados que são muito pequenos. Por exemplo, se eu tivesse um carro com 2.000 cavalos de potência que está ali no meio dos dados, independente do motivo, seja porque foi um erro de digitação ou então porque de fato é a potência dele, e calculasse a média, isso ia puxar minha média lá para cima, porque 2.000 é uma potência muito elevada se comparada com as outras potências dos outros veículos que eu tenho nos meus dados. Só que aí eu ia incluir esse 2.000 aqui no somatório do numerador e isso ia levar meu numerador lá para cima. Ao mesmo tempo, o meu denominador, que é a parte de baixo, ia ficar da mesma forma. Então, logicamente, a minha média ia subir muito.

**[02:18]** E o mesmo ia acontecer se eu tivesse um carro com 2 cavalos de potência colocado ali por engano, só que aí minha média ia ser puxada para baixo. Claro, quanto maior o conjunto de dados, menos impacto esse valor vai ter ali dentro, porque ele vai ficar diluído nos outros valores, mas ainda assim ia ter algum impacto. Isso faz com que a média deixe de ser representativa dos meus dados, porque dependendo do quanto ela for afetada, pode ser que meus outros valores nem cheguem próximos dela, e aí isso pode me levar a um engano na hora de analisar meus dados somente pela média. Nesses casos, a gente pode utilizar de outra medida central para fazer análise, que é a mediana. E para se obter a mediana é muito simples. O que a gente precisa fazer, primeiro, é ordenar todos os valores do dado que a gente quer obter a mediana em ordem crescente, e depois de ordenados, a gente vai buscar o valor que fica exatamente no meio deles. Mas claro que o Pandas já tem uma função que faz isso para a gente, que é a pontoMedia.

**[03:04]** Então, o que a gente pode fazer aqui é... Eu vou criar uma variável chamada mediana, e vou dizer que ela vai ser igual a dados. Vou escolher aqui uma variável, pode ser a mesma, potência em cavalos, e vou botar pontoMediana. Vou dar um Enter e vou pedir para printar. Printo o mediano e dou um Shift e Enter. Opa. Ah, não, coloquei o nome errado aqui. Aqui, pronto. Então, a gente obteve uma mediana de 190 cavalos. A vantagem da mediana em relação à média é justamente essa, ela não é afetada por valores extremos, que são os outliers. Não importa se eu tenho um valor gigantesco ou um valor minúsculo misturado nos dados, porque eu estou ordenando eles, e depois de ordenados, eu estou buscando o valor que está exatamente no meio.

**[03:49]** E para finalizar, a nossa última medida central, que é a moda. A moda é simplesmente o valor que mais aparece dentro do nosso conjunto de dados. E assim como a mediana, ela também não é afetada por valores extremos. Mas, via de regra, a moda não é muito utilizada para descrever dados, e quando ela é, geralmente em variáveis qualitativas. E para se obter ela usando o Pandas também é muito fácil, é só a gente usar a função pontoMode. Então, eu vou criar aqui uma variável chamada moda, e vou dizer aqui, dados, e vamos pegar a mesma variável. Na verdade, vamos pegar uma variável categórica. Vamos pegar o modelo dos carros e vamos botar o mode. E aí, eu vou dar um enter e vou pedir para ele pintar a moda. E vou rodar. Beleza.

**[04:34]** Então, ele retornou para a gente que a moda dos nossos dados na variável de modelo é a corola. Ou seja, corola é o modelo que mais aparece nos nossos dados. E agora, para fechar a aula, alguns detalhes importantes. Nem todo tipo de variável vai aceitar o cálculo dessas medidas centrais. Então, é importante que você saiba que tipos de variáveis você tem presentes nos seus dados. Se liga nesse quadro com um resuminho teórico que vai aparecer para você aí na sua tela. Você consegue calcular a média, a mediana ou a moda para variáveis que sejam quantitativas, sejam elas discretas ou contínuas. Já quando eu falo de variáveis qualitativas, se elas forem nominais, eu até posso extrair a moda dessas variáveis. Mas não tem como eu extrair nenhum tipo de média nem de mediana. Porque não faz nem sentido tentar extrair uma média de uma lista de nomes. Muito menos organizar eles de forma crescente para extrair uma mediana. Já se eu estou falando de qualitativas ordinais, eu até posso tentar extrair a mediana.

**[05:22]** Porque como elas têm uma hierarquia natural nos dados, eu até consigo organizá-las de forma crescente. Mas, via de regra, a gente não vai querer representar variáveis qualitativas com medidas de tendência central. A gente vai querer utilizar gráficos que são específicos para esses tipos de variáveis. Mas isso aí já é assunto para outra aula.

---

← [Quiz – Introdução à estatística](../m01-introducao-a-estatistica/da11-m01-a07-quiz-introducao-a-estatistica.md) · [Medidas de dispersão](../m02-estatistica-descritiva/da11-m02-a02-medidas-de-dispersao.md) →
