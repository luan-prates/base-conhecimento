---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Modelos de classificação"
aula: 9
titulo: "Classificação Multilabel"
duracao: "04:19"
status: transcrita
conteudo_id: 1375
video_id: "5a3be635-a308-4254-86c6-979bfa6d1a9b"
temas: []
---

# Classificação Multilabel

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Modelos de classificação](da22-m01-modelos-de-classificacao.md)

← [Classificação Multiclasse](../m01-modelos-de-classificacao/da22-m01-a08-classificacao-multiclasse.md) · [Quiz – Modelos de Classificação](../m01-modelos-de-classificacao/da22-m01-a10-quiz-modelos-de-classificacao.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** E o último tipo de problema dentro do universo dos algoritmos de classificação que eu quero apresentar para vocês é é possível a gente fazer um modelo, dado uma informação, dizer muitas coisas sobre ele? Então eu vou pegar esse meu mesmo dataset que eu utilizei de dígitos e eu vou tentar fazer um modelo que me diga se o número é ímpar e se ele também é maior do que 7, por exemplo. Será que eu consigo fazer um algoritmo que diga duas ou três coisas sobre o mesmo conjunto de dados? Então isso aqui leva o nome de multilabel output. Ou seja, a gente começou com outputs binários, que eles nos dizem ou é uma coisa ou é outra. Depois eu parti para um algoritmo que me diz que classe que esse algoritmo pertence, dentre N classes.

**[00:47]** E agora eu posso pedir para um algoritmo me dizer N coisas diferentes sobre cada uma das classes. Eu vou mostrar de forma bem simples aqui. Eu nunca utilizei isso na prática, para ser sincero. Até me surpreendi quando fui atrás desse conceito que eu achei interessante. Por isso que eu resolvi colocar ele no curso. Então eu vou importar um outro modelo de Machine Learning, que a gente não vai discutir ainda. Vocês devem estar ansiosos. Pô, a gente só usa modelo aqui sem entender o que eles estão fazendo. Não se estressem, isso aqui vai chegar a hora. Mas eu vou utilizar um K-Nearest Neighbors, que seria um classificador também. É um outro cara. Dessa vez eu vou fazer o seguinte. Eu vou criar em cima do nosso Y-train, outros dois tipos de Y. Seria o Y-train large, que vai ser uma variável true ou false quando ele for maior do que 7.

**[01:33]** Maior ou igual a 7. Então isso aqui só vai retornar true se ele for grande, ou seja, 7, 8 ou 9. E essa segunda aqui é se o número for ímpar. Como é que eu sei isso? Porque o resto da divisão desse número por 2, for igual a 1. Lembrem, para detectar se ele é par, o resto da divisão tem que ser 0. Para detectar se ele é ímpar, o resto da divisão tem que ser igual a 1. E eu vou criar aqui um Y que eu vou chamar de multilabel, que vai ser simplesmente a junção desses dois caras. E olha que simples é fazer um algoritmo multilabel. Eu vou de novo só instanciar a minha classe e usar o .fit nesta nova classe, nesse novo vetor aqui que é multilabel, que tem duas labels paralelas. Eu vou executar. Esse algoritmo aqui, ele é muito mais rápido do que o algoritmo de stochastic gradient descent.

**[02:22]** Na hora certa, a gente vai aprender o porquê que ele é mais rápido, qual que é a lógica computacional que ele usa para ter essa eficácia. E vamos pegar aqui um mesmo dígito qualquer, por exemplo, esse 5 aqui. E eu vou pedir para o meu modelo me dizer o que ele acha disso. Então eu vou usar o .predict, vou passar o dígito. Aqui eu preciso passar no formato lista. E aí está lá. Lembrem, a primeira classe, ele estava dizendo se era maior ou igual a 7. Então, no caso, se o número é ou 7, ou 8, ou 9. E ele disse que é falso. Depois eu perguntei para ele se o número é ímpar. Ele disse que é true. Vamos ver um outro exemplo aqui, porque o modelo já acertou. Eu tenho 3, é falso e é ímpar também. Vamos ver aqui o 60, é um número 5.

**[03:07]** Ele disse que é falso e é true. Então é assim que a gente faz para criar modelos multilabel. Eu nunca utilizei esse conceito na prática para criar outros modelos. Mas eu sei que tem projetos que usam e talvez aí... Espero que sobre a mente de vocês, para que vocês também consigam ver aplicações sobre isso. Espero que tenha ficado claro todos os conceitos apresentados aqui nesse curso. É um curso de referência que eu quero que vocês sempre voltem a ver as aulas dele quando forem trabalhar com modelos de classificação para fixar todos esses conceitos. E lembrem, machine learning é feito, pelo menos da forma como é feito hoje em dia, sempre usando o poder computacional e as técnicas matemáticas aliado à interpretação e o bom senso do programador, que no caso é vocês. Então saibam interpretar os modelos, saibam interpretar o que eles querem dizer para vocês e os números, porque os números vão guiar vocês para poder encontrar melhores modelos e atingir os objetivos que vocês querem.

**[04:04]** Um forte abraço. Espero que vocês tenham gostado desse curso. E qualquer dúvida de novo, entre em contato comigo ou qualquer outro membro aqui da Zemove Academy. Até a próxima.

---

← [Classificação Multiclasse](../m01-modelos-de-classificacao/da22-m01-a08-classificacao-multiclasse.md) · [Quiz – Modelos de Classificação](../m01-modelos-de-classificacao/da22-m01-a10-quiz-modelos-de-classificacao.md) →
