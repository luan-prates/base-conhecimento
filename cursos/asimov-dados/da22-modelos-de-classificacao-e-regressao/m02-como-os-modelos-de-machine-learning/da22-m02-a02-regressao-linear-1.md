---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 2
titulo: "Regressão Linear 1"
duracao: "02:56"
status: transcrita
conteudo_id: 1357
video_id: "be11ee29-eaf5-4c71-a63c-4feae2d50215"
temas: []
---

# Regressão Linear 1

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Apresentação do módulo](../m02-como-os-modelos-de-machine-learning/da22-m02-a01-apresentacao-do-modulo.md) · [Regressão Linear 2](../m02-como-os-modelos-de-machine-learning/da22-m02-a03-regressao-linear-2.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Então, já vamos começar esse curso indo para o código para a gente já começar a sentir o problema. Eu abri o meu Jupyter e importei três bibliotecas. A biblioteca numpy, para a gente trabalhar com vetores. E um pouquinho da biblioteca de visualização de dados, o matplotlib, como pyplot, como plt. E importei também o matplotlib para poder utilizar esse estilo aqui. Só para a gente ter um gráfico um pouquinho diferente, nada muito relevante. O que a gente vai fazer aqui? Eu importei esse código. É um código bem simples, só para a gente criar alguns dados, nada muito relevante. E aqui eu usei essa distribuição do próprio numpy para criar cem números aleatórios, entre zero e um. E eu multipliquei eles por dois. Esse aqui, vamos supor que vai ser uma primeira variável.

**[00:46]** E eu criei uma relação aqui fictícia, onde eu criei uma função matemática, que ela vai ser 4 mais três vezes esse valor, mais um componente aleatório. O que vai acontecer quando eu plotar isso aqui? Se vocês repararem aqui, essa função y aqui em cima, ela tem uma relação linear com essa função x aqui. Ou seja, aqui a gente tem um componente, 3 vezes x. Eu somei uma pequena constante e depois eu adicionei um pequeno valor para causar algum ruído. Ou seja, se eu não tivesse esse ruído aqui, a minha função seria totalmente reta, porque eu simplesmente pegaria o valor de x e colocaria o valor de y aqui. Vou até mostrar para vocês como é que ficaria caso eu não tivesse isso.

**[01:31]** Então, por que eu coloquei esse termo aqui? Porque na vida real, quando a gente começa a trabalhar com problemas, os dados nunca seguem uma relação perfeita. Então, vamos imaginar que esse conjunto de dados aqui é muito parecido com o que a gente já desenvolveu lá no curso 1. Ele poderia ser qualquer coisa, mas vamos supor aqui que eles sejam duas informações. Aqui eu tenho uma medida, por exemplo, de tamanho de um apartamento. E aqui eu tenho o valor do aluguel desses apartamentos no estado de São Paulo, como foi feito no primeiro curso. Então, claro que aqui os valores não estão muito exatos, mas eu quero que vocês só imaginem que sejam, porque a relação linear que esses dados têm é o que nos importa aqui. O que acontece? A gente vê que quando a metragem do apartamento tende a crescer, a gente tem um aumento aqui no aluguel na direita.

**[02:18]** Então, o primeiro modelo que a gente vai trabalhar é um modelo chamado modelo de regressão linear. Ou seja, a gente vai tentar encontrar qual é a relação que essas variáveis têm entre si. A gente já fez isso anteriormente no primeiro modo do curso, mas eu quero começar com esse modelo, porque ele é a porta de entrada no universo de Machine Learning, que é o modelo mais básico de todos, é o mais simples. Eu acho que ele, inclusive, é ensinado na escola, em algumas escolas. Eu acho que eu tive isso no ensino fundamental ou no começo da faculdade. E eu nem sabia que isso, de certa forma, já era um modelo de Machine Learning por si só. Então, vamos para o tablet agora. Eu quero explicar um pouco do conceito matemático por trás dele.

---

← [Apresentação do módulo](../m02-como-os-modelos-de-machine-learning/da22-m02-a01-apresentacao-do-modulo.md) · [Regressão Linear 2](../m02-como-os-modelos-de-machine-learning/da22-m02-a03-regressao-linear-2.md) →
