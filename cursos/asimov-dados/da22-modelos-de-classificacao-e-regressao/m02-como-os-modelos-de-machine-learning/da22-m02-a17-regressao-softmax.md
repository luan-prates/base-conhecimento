---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 17
titulo: "Regressão Softmax"
duracao: "05:26"
status: transcrita
conteudo_id: 1342
video_id: "103dc0a4-01f2-4d57-8529-1af51546d1eb"
temas: []
---

# Regressão Softmax

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Regressão logística na prática](../m02-como-os-modelos-de-machine-learning/da22-m02-a16-regressao-logistica-na-pratica.md) · [Como treinar um modelo de Softmax?](../m02-como-os-modelos-de-machine-learning/da22-m02-a18-como-treinar-um-modelo-de-softmax.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** E agora que a gente já estudou a regressão logística e viu como um classificador binário funciona, que é, a gente vai jogar valores nele e ele vai nos dizer qual a probabilidade daquele dado de treino ser ou não de uma classe, eu quero apresentar para vocês um modelo um pouquinho mais complexo, que não só vai dizer a probabilidade de ser ou não de uma classe, mas ele vai servir para múltiplas classes. Ele vai ser capaz de autiputar a probabilidade daquele valor específico ser cada uma das classes. Então, por exemplo, no nosso problema de classificação de dígitos, se eu passasse para ele o número 5, eu poderia pegar, jogar nesse novo modelo, que é chamado Regressão Softmax, e ele vai dizer, eu acho que existe 10% de chance disso aqui ser um, 15% de chance disso aqui ser um 2, e assim por diante, e 50% de chance disso aqui ser um 5.

**[00:50]** A gente vai olhar para todas as previsões que ele fez, vamos pegar que tem a maior probabilidade e vamos terminar classificando aquele 5 como o valor com maior probabilidade, que no caso também vai ser um 5. Então, isso é o que a gente quer atingir com o nosso modelo, e toda a essência do modelo se baseia no que a gente chama de uma pontuação Softmax, que eu defini aqui como essa equação. O que isso aqui vai ser? A gente vai pegar um conjunto de dados de treino, nesse caso, vamos supor que a gente pegue apenas um dígito, e a gente vai multiplicar esse dígito por um conjunto de parâmetros, e vai existir um conjunto de parâmetros para cada classe diferente, por isso que eu delimitei aqui a letra K, esse índice K, porque para a classe número 1, a gente vai treinar um conjunto de parâmetros, para a classe número 2, outro conjunto de parâmetros, e assim por diante.

**[01:37]** Então, eu vou mostrar um exemplo para vocês aqui embaixo. Vamos supor que a gente volte, por exemplo, das flores. Eu pego uma flor lá, meço x1, x2, x3, x4, que cada um desses vai ser dimensões das sépalas e da pétala, então, largura da sépala, altura da sépala, largura da pétala e, enfim, altura da pétala no final. Isso aqui a gente representaria por 4 por 1, ou seja, seria uma flor que a gente está avaliando por 4 parâmetros, e eu multiplicaria isso aqui por um vetor K, que ele seria 4 por 1. Por que é 4 por 1? Porque tem que ter um parâmetro para multiplicar cada uma das features aqui, e esse conjunto de parâmetros aqui, quando eu fizer a matemática, além disso aqui, que eu vou explicar depois para vocês como é, mas ele se baseia nessa pontuação softmax aqui em cima, quando a gente fizer essa operação matemática, a gente vai chegar num resultado que é um softmax score de quanto ele acha que essa flor pertence a essa classe.

**[02:40]** Quanto maior for essa pontuação aqui, mais probabilidade o nosso modelo vai estar dando deles pertencerem a essa classe. E por que aqui a gente tem esse x transposto? Porque simplesmente é muito comum a gente representar vetores de instâncias nesse formato, de 4 por 1, colocando eles no formato vetor mesmo, só que para poder fazer uma multiplicação matricial, lembrem, eu preciso que as colunas do valor da esquerda sejam idênticas às linhas do valor da direita. Por isso que a gente faz um transposto aqui, a gente inverte esse vetor aqui, faço com que ele seja lateralizado para que eu consiga fazer uma operação e o resultado da multiplicação de um vetor 1 por 4 e um 4 por 1 é um vetor 1 por 1. Esses dois valores aqui têm que bater e o resultado final vai ser linhas por colunas.

**[03:28]** Então, é simplesmente dessa forma. Então, o que vai acontecer? Se eu for treinar um modelo onde k for igual a 3, se eu tiver 3 classes, aliás, eu vou precisar replicar essa operação, vou só copiar aqui, eu vou precisar replicar essa operação aqui outras duas vezes, porque eu vou precisar de um softmax score 1, softmax score 2 e um softmax score 3 aqui. E o que eu faço depois que eu tenho todos esses softmax score? Eu venho aqui embaixo e calculo a seguinte equação. A probabilidade por classe vai ser o exponencial da pontuação softmax para aquela classe dividido por todos os somatórios de todos os softmax scores associados a esse problema.

**[04:13]** Então, essa concepção aqui, essa funçãozinha aqui, ela vai ter uma peculiaridade bem interessante, que ela vai fazer com que, no total, ele nunca vai autiputar o somatório dos três valores disso aqui, sempre vai ficar dentro de um, porque eu estou aplicando esse termo aqui embaixo, que é um termo de normalização. Então, eu calculo todos os exponenciais de cada um dos valores, depois eu divido pelo somatório de todos, e todos os valores que antes eram muito grandes, no fim, agora vão ficar no intervalo 0 e 1. E isso é uma característica muito importante para que essa função aqui tenha a cara que a gente quer que ela tenha, que é uma função de distribuição de probabilidade. Então, no fim, a gente pode interpretar esse problema aqui como um problema de análise de probabilidade, de quanto o nosso modelo acha que cada uma dessas instâncias pertence a cada uma dessas classes.

**[05:05]** Essa é a essência por trás do Softmax Score. Ele, além de ser um modelo de regressão, como a gente já está vendo, ele também vai ser muito utilizado em outros modelos daqui para frente. Então, por isso que é muito importante entender bem esse conceito aqui, e principalmente a forma como ele é treinado, que eu vou apresentar na próxima aula.

---

← [Regressão logística na prática](../m02-como-os-modelos-de-machine-learning/da22-m02-a16-regressao-logistica-na-pratica.md) · [Como treinar um modelo de Softmax?](../m02-como-os-modelos-de-machine-learning/da22-m02-a18-como-treinar-um-modelo-de-softmax.md) →
