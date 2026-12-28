---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Modelos de classificação"
aula: 5
titulo: "Medindo a acurácia de um modelo binário"
duracao: "04:39"
status: transcrita
conteudo_id: 1438
video_id: "967e9d3b-d394-4564-be84-99e97b572cc9"
temas: []
---

# Medindo a acurácia de um modelo binário

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Modelos de classificação](da22-m01-modelos-de-classificacao.md)

← [O classificador binário](../m01-modelos-de-classificacao/da22-m01-a04-o-classificador-binario.md) · [Métricas essenciais para modelos de classificação](../m01-modelos-de-classificacao/da22-m01-a06-metricas-essenciais-para-modelos-de-classificacao.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** No primeiro curso, eu comentei que uma das formas que a gente tem de avaliar o desempenho de um modelo, a gente poderia simplesmente avaliar os dados que eu passei para ele aprender e ver se ele aprendeu aquilo especificamente, ou seja, olha esses dados, esses dados aqui têm essas respostas. Aí depois eu digo, qual a resposta desse valor aqui, ou de algum valor que está presente onde ele já viu a resposta. Na grande maioria dos modelos, ele conseguiria de cara já olhar um desses valores e dizer a resposta porque ele foi treinado em cima disso. Uma outra possibilidade é a gente pegar e fazer o cross-validation, que é aquilo da gente pegar o nosso conjunto de dados, treinar numa parte e comparar com a outra parte. Aí depois treinar numa outra parte de fora e pedir para ele avaliar uma parte que ele não viu.

**[00:48]** E a gente ficar pegando pedacinhos dos dados e sempre treinando no restante e avaliando em cada um desses pedacinhos. Isso seria o cross-validation. Dá para fazer isso também nos modelos de classificação. O processo é o mesmo e eu vou mostrar para vocês aqui agora. Então, de novo, eu vou vir aqui, vou usar from scikit-learn.modelSelection e eu vou importar o cross-validation score, que seria essa função que calcula e faz isso para a gente. Como que a gente faz para usar ela? Eu passo o nosso modelo, nesse caso é o SGD, underline CLF, vou passar o nosso X de treino, o mesmo que foi usado aqui no fit, e eu vou passar o nosso Y de treino.

**[01:34]** Vou passar quantos folds ele vai fazer, quantas vezes ele vai quebrar meus dados. Dessa vez eu vou jogar 3, porque essa função aqui, vocês viram que demorou um pouquinho para treinar. Não posso passar por 10, não vou ficar por muito tempo, até porque também são muitos dados. Se vocês param para pensar, cada conjunto de dados aqui tem 700 features, cada pixel é uma feature diferente, e eu fiz isso por 50 mil vezes, então por isso que demorou tanto, não é uma função computacionalmente fácil. E nessa variável eu vou passar o que a gente chama de acurácia, ou accuracy, e vou botar para rodar. E aqui reparem que a minha acurácia do meu modelo, ela ficou em 95, 96%, ou seja, para cada 100 imagens que eu passo para ele, ele consegue prever se é 5 ou se não é, em 95 ou 96% das vezes.

**[02:21]** Aí vocês devem olhar assim, porra, com duas, três linhas de código, num modelo relativamente complexo, que é prever imagens, ele já conseguiu ter essa precisão. Parece bom, né? Só que na verdade não, porque imaginem que o nosso conjunto de dados, ele já tem essa distribuição por si só. Eu vou mostrar para vocês um modelo super burro, que ele simplesmente acha, ele diz que nenhum dos valores é 5, ele diz que tudo é falso. Vamos ver a acurácia desse modelo. Então como é que a gente faria? Eu criei aqui uma classezinha bem simples, puxando do scikit-learn.base, o scikit-learn tem um módulo interno, que é o Base Estimator, que eu posso utilizar para instanciar uma classe minha, e ele vai ter todas as funções e todos os métodos para eu poder chamar isso aqui de um modelo de Machine Learning, mesmo que ele não faça nada.

**[03:07]** E aí aqui eu coloquei uma função fit, que ela não faz nada, ou seja, não aprende com os meus dados, e uma função predict, que automaticamente ela vai retornar falso para todo mundo, que é a nossa intenção, porque eu estou fazendo aqui uma matriz de zeros. Eu vou executar isso aqui e eu vou fazer a mesma coisa que eu fiz aqui em cima. Eu vou instanciar, never 5 classifier, porque ele nunca classifica como 5, e eu vou medir a acurácia dele. Olha o que acontece, um modelo burro desse ele tem uma precisão de 90%. Então não necessariamente isso aqui quer dizer que é um bom valor. E aqui tem uma primeira coisa que a gente tem que entender sobre os modelos de classificação, que é muitas vezes a proporção dos valores nas classes, elas não são iguais.

**[03:53]** Eu não tenho dentro do meu conjunto de dados uma precisão, uma proporção de 5 iguais ao do que não é 5. Eu tenho 10% de valores que são 5, comparado com 90% de valores que não são 5. Então é importante que na hora da gente medir a acurácia e refletir sobre a acurácia, a gente tenha uma noção dessa distribuição das classes e o que a gente quer prever. Eu posso ter falado algumas vezes do termo acurácia, mas eu não defini ele matematicamente ainda. Eu não defini outras estratégias e como a gente faz para abordar isso melhor, que é o que eu vou fazer agora no tablet na próxima aula, com mais calma, entrando um pouquinho na matemática da coisa. Na verdade não na matemática, mas num conceito mais superficial. Então vamos lá.

---

← [O classificador binário](../m01-modelos-de-classificacao/da22-m01-a04-o-classificador-binario.md) · [Métricas essenciais para modelos de classificação](../m01-modelos-de-classificacao/da22-m01-a06-metricas-essenciais-para-modelos-de-classificacao.md) →
