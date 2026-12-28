---
tipo: aula
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 12
titulo: "Bagging"
duracao: "03:31"
status: transcrita
conteudo_id: 1792
video_id: "54d586d2-fe96-48af-b829-2f4d2c838d2a"
temas: []
---

# Bagging

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [Ensemble Learning na prática](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a11-ensemble-learning-na-pratica.md) · [Random Forests](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a13-random-forests.md) →

Material: <https://drive.google.com/file/d/15fT5_1-4NzhHWbjGRiL7sx2yyPvn0MYY/view?usp=sharing>

## Transcrição

**[00:00]** E a técnica do Ensemble, que a gente acabou de aprender a como implementar no Scikit-Learn, é muito poderosa quando a gente usa em Árvores de Decisões, porque se notou que é muito melhor, do ponto de vista das Árvores de Decisões, a gente criar uma super árvore, super profunda, que consiga performar muito bem em dados de treino. Então, passei aqui um conjunto de treino para ela. Ela se adaptou e criou ramificações gigantescas aqui embaixo. Só que quando eu pego conjuntos que ela nunca viu, ela tem performance ruim, porque esses dados aqui foram muito específicos aos dados de treino. Se notou que se utilizar Ensemble, a técnica de Ensemble em Árvores de Decisões, eu tenho resultados muito melhores criando pequenos modelos e fazendo eles juntos tomarem decisões, do que um grande modelo tentando tomar as decisões por si só.

**[00:52]** Então, aqui se aplica a técnica de Ensemble. E para a gente chegar, efetivamente, na Florestas Aleatórias, que é o grande modelo que eu queria apresentar para vocês, eu preciso apresentar ainda a técnica do Bagging. Então, o que é o Bagging? Imaginem que quando a gente vai treinar o nosso conjunto de dados, eu representei aqui como pontinhos vermelhos e pontinhos azuis, todo o nosso conjunto de dados que a gente tem para treino. Pontinhos vermelhos seriam o nosso Test Set, ou seja, o nosso Test Data, que seriam mais ou menos 30% dos dados, que é o que a gente vem utilizando até agora, e os outros 70% para o modelo treinar seriam os pontinhos azuis. Em geral, o que a gente está fazendo? A gente está pegando todo o Training Set e mandando o modelo aprender, esse grande modelo em cima desse conjunto de treino.

**[01:39]** Só que a gente poderia aplicar uma outra estratégia utilizando junto com o Ensemble, que é o seguinte. Imaginem que eu pegaria esse meu conjunto de dados aqui, e em vez de eu passar e criar cada pequeno modelo que seria utilizado com o Ensemble, lendo o mesmo conjunto de dados, ou seja, passo para um modelo de regressão esse conjunto, passo para o modelo de SVM esse mesmo conjunto, passo para o modelo de Softmax esse mesmo conjunto. Eu poderia pegar e apresentar para cada um desses modelos partes diferentes desse conjunto de dados. E a expectativa disso é que cada modelo se foque em tentar entender uma pequena especificidade do dado.

**[02:25]** Então, em vez de eu construir uma super árvore que está vendo todo o dado, eu crio pequenas arvorezinhas onde cada uma dessas arvorezinhas aprendeu um pedacinho diferente dos dados. E se percebeu que ao fazer isso dessa forma, a gente tem resultados aqui na direita, com muitas dessas árvores simples, muito melhor do que uma árvore grande aqui. E essa é a técnica do bagging. É a gente pegar o nosso dataset, quebrar ele em pequenas partes e ir apresentando para cada um desses nossos weak learners, que são modelos mais simplificados, versões diferentes desse conjunto de dados. E cada um deles vai aprender uma coisa nova que o outro não sabe. E quando a gente somar os três modelos, a performance geral dele vai ser muito melhor do que uma única árvore.

**[03:16]** É por isso que a gente chama esse novo modelo que eu vou apresentar de florestas aleatórias. Florestas porque são muitas árvores e aleatórias porque elas são treinadas em subsets aleatórios tirados do nosso grande dataset.

---

← [Ensemble Learning na prática](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a11-ensemble-learning-na-pratica.md) · [Random Forests](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a13-random-forests.md) →
