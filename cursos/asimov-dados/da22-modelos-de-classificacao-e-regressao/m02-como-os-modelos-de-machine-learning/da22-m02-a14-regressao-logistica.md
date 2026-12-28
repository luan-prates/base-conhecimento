---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 14
titulo: "Regressão Logística"
duracao: "04:41"
status: transcrita
conteudo_id: 1346
video_id: "896fbe3d-3785-4dd9-a2e1-3250daaa0f6a"
temas: []
---

# Regressão Logística

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Ridge Regression na Prática](../m02-como-os-modelos-de-machine-learning/da22-m02-a13-ridge-regression-na-pratica.md) · [O custo de uma regressão logística](../m02-como-os-modelos-de-machine-learning/da22-m02-a15-o-custo-de-uma-regressao-logistica.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** E agora que a gente já estudou os modelos de regressão linear e regressão polinomial, vamos avançar um pouquinho na complexidade dos modelos e eu quero explicar para vocês um modelo que a gente já utilizou para fazer classificação de dígitos, que é a chamada regressão logística. A regressão logística é um modelo utilizado para fazer classificação de classes. A gente não vai utilizar para fazer regressão. Lembrem, regressão é quando a gente tenta montar um modelo que prevê um número exato. Aqui a gente quer prever se alguma coisa pertence ou não pertence a alguma classe. Nesse caso, esse modelo, como vocês vão ver, ele só consegue fazer previsão de duas classes ao mesmo tempo, se ela pertence ou não pertence a uma classe específica.

**[00:45]** No nosso caso dos nossos dígitos anteriormente, a gente usou ele para prever se ele era ou não era 5. Eu não consegui utilizar esse modelo para fazer previsão de que classe ele pertence. Problemas multiclasse. Então vamos lá. Qual que é a essência da regressão logística? A regressão logística se baseia na função logística. A função logística tem essa cara, 1 dividido por 1 mais e na menos t. E se vocês pegarem esses valores aqui no Python, criarem uma variável t, chutarem vários valores e colocarem dentro dessa função e chamarem isso aqui de y e plotarem x por y, nesse caso t por y, vocês vão ter o seguinte resultado. Y, ele vai ficar sempre dentro do intervalo 0 e 1 e quando meu t está em menos infinito, essa função vem de quase 0, ela aumenta aqui, corta o ponto y igual a 0.5 no instante onde t for igual a 0 e depois ela aumenta e fica sem 1.

**[01:45]** Então reparem, a cara dessa função faz com que ela fique presa no intervalo 0 e 1. Isso aqui faz muito sentido com probabilidade que eu poderia utilizar essa função ajustada, modificar os parâmetros dela para que ela se adeque e me diga a probabilidade de um certo conjunto de valores t, aqui embaixo, pertencer ou não pertencer a alguma classe. Então lembrem do nosso problema de classificação de imagens, que o nosso vetor x era x0, x1, x2 e assim por diante. Aqui a gente tinha 700 e eu não lembro exatamente quantos, 768 pixels, cada um desses x representavam um pixel e na essência a gente utilizou um modelo de regressão logística, onde eu encontrei também um vetor θ que multiplicava cada um desses termos aqui e esse produto, entre esses dois valores aqui, que eu nesse caso aqui vou chamar de x transposto θ, isso aqui é aplicado dentro de uma função logística. Então dependendo dos valores que eu alterava o meu θ, essa função logística aqui ela tinha uma cara diferente. Ela poderia ficar para dizer se era ou não era 5 em função de certos pesos no x e no θ aqui do lado. Então lembrem, a essência de um modelo de machine learning, que eu já falei várias vezes, é a gente tentar encontrar um vetor θ que faça com que eu consiga predizer o meu y. Nesse tipo de problema em específico, por classificação binária, o meu y ele vai ser a probabilidade desse vetor θ aqui ser ou não ser uma classe em específico. Então essa é a essência de uma regressão logística, é a gente calcular um modelo linear aqui dentro, xθ vezes θ0, porque lembrem, isso aqui vai ter a seguinte cara, se eu abrir esse valor aqui, x transposto vezes θ0 vezes θ, isso aqui vai ter a cara de x1 vezes θ1 mais x2 vezes θ2 e assim por diante. E esse valor aqui é o que eu vou plugar dentro da função logística e ele vai me devolver a esse conjunto aqui, nesse caso, é ou não é o número 5 e assim por diante. Então essa é a essência do modelo de regressão logística e o classificador dele, ele sai de forma muito natural. A gente poderia prever se ele pertence ou não pertence a uma classe, por exemplo, da

**[04:05]** mesma forma, y chapéu vai ser igual a 1 se a função logística for maior que 0.5. Do contrário, ele poderia ser 0 se a função logística for menor ou igual a 0.5. Ou seja, se a probabilidade que a minha função dá for maior do que 0.5, ele diz, olha, eu acho que pertence àquela classe. Do contrário, não. Então, em suma, é isso. Na próxima aula, eu vou explicar para vocês como que a gente faz para treinar esse vetor θ, e como que a gente faria para implementar isso aqui no Python para o nosso problema.

---

← [Ridge Regression na Prática](../m02-como-os-modelos-de-machine-learning/da22-m02-a13-ridge-regression-na-pratica.md) · [O custo de uma regressão logística](../m02-como-os-modelos-de-machine-learning/da22-m02-a15-o-custo-de-uma-regressao-logistica.md) →
