---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Modelos de classificação"
aula: 2
titulo: "MNIST"
duracao: "02:07"
status: transcrita
conteudo_id: 1444
video_id: "ee5ae301-327a-4d6a-a6db-fd820eba8a3a"
temas: []
---

# MNIST

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Modelos de classificação](da22-m01-modelos-de-classificacao.md)

← [Apresentação do curso – Modelos de Classificação](../m01-modelos-de-classificacao/da22-m01-a01-apresentacao-do-curso-modelos-de-classificacao.md) · [Explorando o dataset](../m01-modelos-de-classificacao/da22-m01-a03-explorando-o-dataset.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** No mundo do machine learning e da inteligência artificial existe um problema, que é um problema muito básico, que é tido como uma porta de entrada para esse universo, chamado conjunto de dados MNIST. O conjunto de dados MNIST nada mais são do que uma série de números escritos à mão, é um conjunto bem grande, existem aqui centenas, acho que milhares de números desses, de dígitos escritos à mão, e o objetivo aqui do pesquisador é tentar encontrar algum algoritmo que consiga prever e dizer que número é qual da melhor forma possível. Então, é isso que a gente vai tentar fazer agora, e reparem, esse problema aqui é um problema de classificação. Diferentemente do que a gente tinha no nosso curso anterior, onde eu tentava dizer quanto valia o valor exato de um aluguel do estado de São Paulo, aqui eu vou pegar uma imagem, que ela possui 28 por 28 pixels, e eu vou tentar passar para dentro de um modelo, e ele vai me dizer, essa imagem aqui é tal coisa, no caso, letra número 1, ou número 2, número 3.

**[01:03]** E aí vai ser este problema que eu vou utilizar para ir explicando para vocês os conceitos gerais que regem tudo e qualquer problema do tipo de classificação. Então, vocês devem perceber ou notar no dia a dia de vocês que existem centenas de algoritmos de classificação que a gente lida o tempo inteiro. O mais comum aqui, o meu celular, por exemplo, ele possui um sistema de desbloqueio de tela, de reconhecimento, onde eu olho para ele, e ele simplesmente, olhando para mim, ele desbloqueia. Naturalmente, isso é um algoritmo de classificação. Ele vai pegar a minha cara, olhar os meus pixels e detectar é ou não é o Rodrigo, é ou não é o dono desse celular. Isso é um algoritmo de classificação, e existem centenas de outros. E todos esses algoritmos possuem algumas formas da gente medir o desempenho deles, uma forma da gente otimizar esses algoritmos, e independente da gente entender o modelo em si que a gente está usando, todos os modelos compartilham da mesma essência.

**[02:02]** E é isso que a gente vai estudar aqui agora.

---

← [Apresentação do curso – Modelos de Classificação](../m01-modelos-de-classificacao/da22-m01-a01-apresentacao-do-curso-modelos-de-classificacao.md) · [Explorando o dataset](../m01-modelos-de-classificacao/da22-m01-a03-explorando-o-dataset.md) →
