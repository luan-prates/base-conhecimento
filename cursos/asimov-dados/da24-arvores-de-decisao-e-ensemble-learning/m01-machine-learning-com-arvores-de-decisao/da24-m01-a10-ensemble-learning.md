---
tipo: aula
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 10
titulo: "Ensemble Learning"
duracao: "02:33"
status: transcrita
conteudo_id: 1803
video_id: "4d2e52c0-72fb-41ab-afe2-692ba99440b6"
temas: []
---

# Ensemble Learning

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [Função custo dos modelos de regressão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a09-funcao-custo-dos-modelos-de-regressao.md) · [Ensemble Learning na prática](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a11-ensemble-learning-na-pratica.md) →

Material: <https://drive.google.com/file/d/15fT5_1-4NzhHWbjGRiL7sx2yyPvn0MYY/view?usp=sharing>

## Transcrição

**[00:00]** Bom, de tudo o que a gente falou até agora, espero que tenha ficado claro para vocês que o principal problema dos modelos de árvore são o chamado excesso de overfitting dele quando a gente apresenta para conjuntos de teste muito grande e deixa o modelo livre para aprender o que ele quiser. A principal virtude que um modelo de Machine Learning tem que ter, ele tem que ter um balanço muito bom entre viés e variança, ele tem que conseguir ter uma capacidade de entender as dinâmicas dos dados, mas sem gerar excesso de variança. E esse excesso de variança ele consegue controlar quando ele consegue, de certa forma, generalizar o conhecimento importante que tem aqui dentro. E aí para conseguir dar passos melhores com o nosso modelo, para poder entender quais são os outros avanços que foram feitos em relação a ele, eu preciso apresentar para vocês um conceito novo que talvez ele seja um pouco intuitivo, se vocês pararem para pensar ou tentarem usar o que a gente aprendeu até agora na prática, talvez em algum momento esse conceito viesse na mente de vocês, mas que aqui ele leva o nome de Ensemble Learning.

**[00:56]** O que é isso? Imaginem que vocês têm um problema e decidam treinar um modelo para resolver esse problema. Vocês trabalham com o tempo, aqui poderia ser um modelo de regressão linear, ou de regressão logística, ou de Softmax, e vocês têm lá os outputs de vocês ao longo do tempo. E aí vocês têm a brilhante ideia de, cara, por que eu invés de usar só esse modelo de regressão linear, ou só usar o modelo de Softmax, ou só usar o modelo de Tree? Por que eu não combino o output desses três modelos e eu crio um novo modelo que ele vai ser a combinação de cada um deles? Será que isso aqui é melhor do que os três individualmentes, ou do que o melhor deles? E essa técnica, quando a gente combina múltiplos modelos dentro de um grande modelo, aqui que eu chamei de ABC, para produzir um output que poderia ser a média dos valores, se a gente estivesse falando de regressão, ou a maioria dos votos, se a gente estivesse falando de classificação, é essa técnica que leva esse nome, Ensemble Learning.

**[01:53]** E se percebeu que quando a gente começa a juntar muitos modelos em paralelo, que daqui a pouco cada um deles tem performance não tão boa, mas se eles não forem correlacionados, se cada um deles conseguir pegar alguma feature, algum padrão que o outro não conseguiu ver, se percebeu que a junção desses modelos, na maioria das vezes, é melhor do que o melhor desses modelos. Então é essa técnica que vai balizar tudo que a gente vai aprender agora nessa segunda parte, que seria a parte de florestas aleatórias, e que está por dentro das grandes melhorias, dos grandes resultados que muitos outros modelos vieram utilizando esse conceito depois.

---

← [Função custo dos modelos de regressão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a09-funcao-custo-dos-modelos-de-regressao.md) · [Ensemble Learning na prática](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a11-ensemble-learning-na-pratica.md) →
