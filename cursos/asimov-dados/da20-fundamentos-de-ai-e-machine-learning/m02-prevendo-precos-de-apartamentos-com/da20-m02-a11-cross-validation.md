---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de AI e Machine Learning"
modulo: "Prevendo preços de apartamentos com Machine Learning"
aula: 11
titulo: "Cross-Validation"
duracao: "02:41"
status: transcrita
conteudo_id: 1908
video_id: "6b6421c1-29ec-4d64-9896-5b849b174ea4"
temas: []
---

# Cross-Validation

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de AI e Machine Learning](../da20-fundamentos-de-ai-e-machine-learning.md) › [Prevendo preços de apartamentos com Machine Learning](da20-m02-prevendo-precos-de-apartamentos-com.md)

← [Treinando os primeiros modelos](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a10-treinando-os-primeiros-modelos.md) · [Comparando modelos](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a12-comparando-modelos.md) →

Material: <https://drive.google.com/file/d/1-8weX1aN-ua3VGBGLWjNuFamtkFwv7aK/view?usp=sharing>

## Transcrição

**[00:00]** Então, como eu comentei anteriormente, agora eu vou apresentar para vocês um método que usa melhor os dados de treino para a gente poder avaliar o desempenho real de como o nosso modelo se comportou nos dados de treino. Então, a cross-validation é uma técnica que a gente consegue executar muito facilmente dentro do scikit-learn. E o que acontece? Lembra que a gente tinha aqui no canto os dados de teste, que seriam 30% dos nossos dados, e aqui a gente tem 70% dos nossos dados. Essa técnica de cross-validation só usa os dados de treino. O que ela faz? Antes, o que a gente tinha feito? A gente tinha passado o conjunto de treino inteiro para o nosso modelo, ele tinha se adaptado, treinado o máximo que ele podia, depois eu só comparava e jogava para ele e dizia, o que tu acha disso?

**[00:46]** Se o modelo consegue entender se ele tem uma complexidade suficiente para conseguir se adaptar aos dados de treino, ele vai acertar tudo, como foi o caso do Decision Tree. O Decision Tree treinou com 5 mil dados, quando eu mostrei algum apartamento daqueles 5 mil dados, ela conseguiu precisamente me dizer o valor dele, tanto que a média geral de erro dela foi R$34. Ela foi muito precisa em acertar as especificidades daquele dado. O cross-validation funciona da seguinte forma, o que ele faz? Ele é um método de avaliação do meu modelo. Então, em vez de treinar com todos os dados e avaliar usando um dado na qual ele foi treinado, o cross-validation faz o seguinte, ele pega os nossos dados, divide ele em K tamanhos. Nesse caso aqui tem 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, então ele dividiu em 10 e ele pegou 9 partes dele, treinou o modelo em 9 e perguntou para o modelo o que ele acha desse último cara.

**[01:43]** Ele vai calcular um erro, vai colocar o erro aqui. Depois ele treina nas outras 9, deixa esse cara de fora e treina junto com esse aqui. Aí vai perguntar para o modelo, tá, tu aprendeu nesses caras daqui, o que tu acha, quanto vale o apartamento aqui? Aí ele vai dizer um valor, vai dizer valores no caso, tem vários apartamentos aqui, vai calcular um erro. Ele repete esse processo por várias vezes, por 10 vezes no caso, passa por todos os que a gente chama de test folds, e aqui são os training folds branquinhos, test fold é o azul, pega esses valores aqui, calcula uma média. Então ele vai calcular qual que é a média dos erros dos nossos modelos quando ele está sendo comparado com dados que ele não treinou. E isso vocês vão ver que é uma medida muito melhor do que simplesmente perguntar para ele o que ele acha de um apartamento na qual ele já viu, na qual ele já treinou, e vai ser mais útil para a gente dizer se o nosso modelo é bom ou é ruim.

---

← [Treinando os primeiros modelos](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a10-treinando-os-primeiros-modelos.md) · [Comparando modelos](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a12-comparando-modelos.md) →
