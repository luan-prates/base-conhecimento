---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 18
titulo: "Como treinar um modelo de Softmax?"
duracao: "03:53"
status: transcrita
conteudo_id: 1341
video_id: "b95fad8e-3e3a-4c64-802c-9aebc10a32e0"
temas: []
---

# Como treinar um modelo de Softmax?

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Regressão Softmax](../m02-como-os-modelos-de-machine-learning/da22-m02-a17-regressao-softmax.md) · [Entropia](../m02-como-os-modelos-de-machine-learning/da22-m02-a19-entropia.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Para poder explicar para vocês como que a gente treina um modelo de regressão Softmax, eu queria só analisar um pouco o problema, refletir um pouco com vocês, porque o método criado para otimizar esse tipo de problema é muito importante. Eu acho que é um dos mais importantes dentro de todo esse curso aqui, que a gente conseguir entender o conceito de cross entropy. E para entender o conceito de cross entropy, a gente tem que entender a entropia das coisas. Então, guardem essas informações, vamos pensar um pouquinho no problema. Vamos supor aqui que a gente está criando um modelo de Machine Learning, onde eu quero conseguir passar uma imagem para ele, e ele tem que classificar se essa imagem é um triângulo, é um círculo ou é um quadrado. Esse é o problema final, ele tem que me dar a probabilidade de cada uma dessas três classes.

**[00:47]** E a gente optou por fazer um modelo de regressão Softmax aqui, que vai ter alguns parâmetros θ. Lembrem, a gente vai ter um conjunto de parâmetros θ que se encaixa na quantidade correta de features que a gente está passando aqui, e na quantidade de classes que a gente está testando. Então, se eu tiver m features e k classes, o nosso vetor aqui vai ser m por k. Só guardem essa informação. Vamos supor que a gente jogue esse triângulo aqui dentro do modelo, a gente inicializou ele com θ qualquer, a gente não sabe com que valor inicialmente trabalhar, e depois de fazer todas as operações que eu apresentei anteriormente, que é calcular o k para cada uma dessas classes, dado essas features iniciais, e depois normalizar tudo isso, a gente chega a uma distribuição de probabilidade de 30% de ser triângulo, 30% de ser círculo e 40% de ser quadrado.

**[01:42]** Essas são as probabilidades estimadas do nosso modelo. Só que na vida real a gente sabe que é 100% triângulo, 0 círculo e 0 quadrado. Então, a gente tem aqui uma certa diferença entre esses valores. Nos modelos que a gente treinou anteriormente, como os de regressão, tanto o linear quanto o polinomial, a gente calculava a diferença numérica entre o ponto que ele previu e onde deveria ser, existe uma medida bem fácil. Só que nesse caso aqui a gente não tem uma medida exata, porque a gente está falando de probabilidades. Como é que eu faço para esse modelo sair de 0.3 e chegar até 1? Então, a ideia do que a gente tem seria assim, a probabilidade aqui de ser triângulo ou de ser quadrado ou de ser bolinha, por exemplo. E o nosso modelo começou prevendo 30% de ser triângulo, depois 40% de ser quadrado e 30% de ser círculo.

**[02:31]** E a gente quer que ele se aproxime disso aqui, 100% aqui e 0,0. Então, a gente precisa entender como que a gente faz para calcular a diferença entre essas duas funções. E uma coisa muito importante na matemática, na teoria de probabilidade, que é a gente consegue calcular a diferença entre duas distribuições de probabilidades, porque é o que isso aqui é, usando o conceito de cross entropy. Existe esse método matemático, essa fórmula que a gente vai aplicar dentro dessa função e ele vai nos dar um número que representa o quão diferente, o quão distinta são essas duas funções de probabilidades. E essa distinção vai ser utilizada pelo nosso modelo, utilizando o gradient descent, para poder atualizar os parâmetros θ aqui em cima e a gente conseguir convergir para esse modelo aqui no final.

**[03:24]** Na próxima aula, eu vou começar explicando um pouco do conceito de entropia, o que é uma entropia. E reparem, ele não necessariamente vai se aplicar só ao conceito de SOP MAX. Eu vou sair um pouquinho dessa discussão, a gente vai discutir entropia por fora. Depois eu vou ensinar como que ela se adequa ao conceito de cross entropia e como isso é utilizado para treinar o modelo de SOP MAX. Então, a próxima aula de novo, prestem bastante atenção, porque é uma das mais importantes que a gente tem ao longo desse curso aqui.

---

← [Regressão Softmax](../m02-como-os-modelos-de-machine-learning/da22-m02-a17-regressao-softmax.md) · [Entropia](../m02-como-os-modelos-de-machine-learning/da22-m02-a19-entropia.md) →
