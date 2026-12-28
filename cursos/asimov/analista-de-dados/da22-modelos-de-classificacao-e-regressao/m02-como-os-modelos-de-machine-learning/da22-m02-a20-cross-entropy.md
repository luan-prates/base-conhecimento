---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 20
titulo: "Cross Entropy"
duracao: "04:07"
status: transcrita
conteudo_id: 1339
video_id: "e48712c3-40dd-4835-bec8-1b7e90fd638e"
temas: []
---

# Cross Entropy

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Entropia](../m02-como-os-modelos-de-machine-learning/da22-m02-a19-entropia.md) · [Treinando Modelo de Cross Entropy](../m02-como-os-modelos-de-machine-learning/da22-m02-a21-treinando-modelo-de-cross-entropy.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** E agora que vocês já entenderam o conceito de entropia, a gente está quase pronto para entender como que o nosso modelo de Machine Learning vai utilizar essa entropia no que a gente chama de entropia cruzada, Cross Entropy. E para chegar lá, eu preciso explicar um último conceito, que vai ser bem útil, que é o chamado Divergência de Callback Labeler, ou DKL. O DKL é uma métrica que, de certa forma, se baseia no conceito de entropia, e como eu disse anteriormente, eu gosto de ver a entropia baseada no conceito de surpresa, eu acho mais fácil compreender ela, mas, em essência, toda a matemática por trás da definição do conceito de entropia vem da teoria da informação. Ele fala um pouco sobre como que a gente faz, qual que é a quantidade média de informação que eu precisaria usar para mandar uma mensagem mínima.

**[00:48]** Tem uma matemática toda por trás disso, eu não domino muito bem, para ser sincero, por isso que eu optei por esse conceito. E a Divergência de Callback Labeler, ela deriva da teoria da informação, mas a gente também pode utilizar o conceito de surpresa para entender ela. E ela fala o seguinte, de certa forma, é uma medida que vai me dar a diferença entre duas funções de probabilidade. A definição correta dela é quanto de informação a mais eu estou tendo que gastar para poder mandar uma informação, partindo do princípio que a distribuição dessa informação segue um modelo, mas, na verdade, ele segue outro. Sei que pode parecer um pouco confuso, mas vamos imaginar o nosso modelo de antes aqui. Lembra que a gente fez um modelinho para predizer triângulo, bolinhas e quadrados, e a gente passou um triângulo para ele, e ele deu essa distribuição de probabilidade.

**[01:37]** Ele acha que é tal percentual de chance de ser bolinha, tal percentual de chance de ser triângulo e tal percentual de chance de ser quadrado. Se a gente tivesse passado um triângulo, a gente espera que o resultado fosse 100% triângulo e zero com os outros dois. Então, a gente pode utilizar essa equação aqui de cima para calcular a diferença entre essas duas distribuições. Aqui, eu vou chamar a distribuição verde de P e a distribuição azul aqui de Q. Então, eu poderia aplicar dentro dessa equação e, para cada uma das probabilidades, eu calcularia o que a gente chama da divergência entre as duas. Do ponto de vista da surpresa, isso aqui significa o quão surpreso eu fico ao tentar modelar a distribuição Q usando a distribuição P.

**[02:23]** Então, essa é a divergência que vai ser importante para aplicar o conceito de cross entropia, que é toda a base da nossa função de custo. Então, agora a gente já está pronto para aprender ela. Então, a função de custo que a gente vai utilizar, que é a chamada cross entropy, eu vou usar aqui a letra H e ela é P com Q, onde P é a função de probabilidade que eu tenho no momento, ou seja, o que o meu modelo está outputando, o que ele está dizendo, e Q é onde ele quer chegar. E essa função de custo vai ser a entropia de P mais a divergência de callback labor entre P e Q. Essa é a minha função de entropia cruzada, isso que eu vou utilizar para otimizar o meu modelo de softmax, inclusive modelos mais complexos de classificação daqui para frente.

**[03:17]** E reparem uma coisa, aqui dentro a gente tem o seguinte termo, probabilidade do evento I vezes o log de Q sobre P. Se porventura o P e o Q forem iguais, a gente vai ter 1 sobre 1 e o log de 1 é 0. Então, esse termo aqui se cancela quando as duas são iguais, e nesse caso, esse termo aqui se cancelaria quando as duas distribuições forem iguais e a cross entropia entre as duas distribuições resultaria apenas na entropia da primeira distribuição. Então, nosso todo objetivo é fazer com que a distribuição do nosso modelo se aproxime cada vez mais da distribuição real. Aos poucos, a gente vai dando uns passos no gradient descent, e cada vez mais os chutes aleatórios que ele vai dando vai se convergindo para a distribuição que a gente quer.

**[04:03]** Vamos para o código agora ver como é que isso aqui funciona em ação.

---

← [Entropia](../m02-como-os-modelos-de-machine-learning/da22-m02-a19-entropia.md) · [Treinando Modelo de Cross Entropy](../m02-como-os-modelos-de-machine-learning/da22-m02-a21-treinando-modelo-de-cross-entropy.md) →
