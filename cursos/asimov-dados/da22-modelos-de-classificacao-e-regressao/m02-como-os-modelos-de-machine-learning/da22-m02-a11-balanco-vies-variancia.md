---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 11
titulo: "Balanço Viés-Variância"
duracao: "05:46"
status: transcrita
conteudo_id: 1349
video_id: "075c7881-27fa-4e00-b31e-9ff9ff5a5dd2"
temas: []
---

# Balanço Viés-Variância

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Quiz – Regressão Linear e Fundamentos](../m02-como-os-modelos-de-machine-learning/da22-m02-a10-quiz-regressao-linear-e-fundamentos.md) · [Ridge Regression](../m02-como-os-modelos-de-machine-learning/da22-m02-a12-ridge-regression.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Agora percebam que, nesse exemplo em específico, eu fui muito preciso. Eu gerei dados aleatórios que, na vida real, não teria esse processo. Eu simplesmente pegaria valores x e y e teria que eu entender qual que é a relação entre x e y, escolher o melhor modelo que se adeque lá e pedir para o modelo treinar e pegar esses resultados e comparar com dados que ele nunca viu. Esse seria o passo a passo normal. Só que, nesse caso em específico, eu já sabia que existia uma relação quadrática entre os dados. Então, eu fui preciso no tipo de modelo que eu deveria escolher para ajustar os dados. Só que, na vida real, isso não acontece. A gente vai ficar distante dessa relação e vai ter que inferir coisas. E, nesse processo de inferência, que vai muito do conhecimento do pesquisador e do entendimento dele sobre a estrutura dos dados e da matemática da coisa, podem haver problemas.

**[00:49]** E as principais variáveis que a gente tem que cuidar quando a gente vai montar modelos dizem respeito ao que a gente chama de balanço entre viés e variância. Vamos ver um pouco disso na prática. Então, eu tenho aqui esse conjunto de dados que eu já sabia que existia uma relação quadrática, mas vamos supor que a gente poderia errar e colocar modelos diferentes aqui. Eu vou copiar um trecho de código, que não se estressem muito com ele, ele tem na apostila, ele é só uma combinação de coisas que eu já fiz até agora, mas a essência dele seria o seguinte. Imagina que esses pontos verdes são o mesmo conjunto de pontos que a gente viu até agora. E eu tentei treinar aqui três modelos diferentes. O primeiro modelo vai ser o modelo em azul, que está aqui. Ele é uma simples reta, a gente parte do princípio que existe uma relação linear entre as variáveis, eu fitei uma reta usando um modelo polinomial de ordem 1, que é o que a gente treinou anteriormente, que seria uma regressão lideal padrão.

**[01:45]** A segunda curva que eu treinei aqui é uma curva laranja, que é a de ordem 2, que se adequa perfeitamente aos dados, mas percebam que existe uma curva muito estranha aqui, que é essa curva verde, e por coincidência, a curva verde passa precisamente nesses outros pontos, depois ela passa muito bem nesses outros pontos, ela vai fazendo uma curvinha muito certinha até que ela chega em alguns pontos aqui no final e passa muito próximo a eles. E reparem que ela passa exatamente no meio desse outro ponto e no meio desse outro ponto. Então, essa curva aqui, eu coloquei uma ordem 300, eu vou até reduzir para não ficar tão exagerado, mas, em essência, se eu aumentar muito a ordem do meu polinômio, o que acontece? Ele vai conseguir se adequar perfeitamente aos dados de treino, ou, pelo menos, muito bem aos dados de treino.

**[02:31]** Ele conseguiu passar perfeitamente por esses dois pontos, mas passou por aqui, passou por aqui, depois ele veio aqui embaixo, pegou um bolo de pontos que tinha aqui, passou mais ou menos no meio de outros, depois ele foi se ajustando para conseguir passar o mais perto possível de outros pontos. Qual é o problema disso? Nesse caso em específico, a curva verde montou um modelo que se adequa bem demais aos dados de treino, mas, muito provavelmente, vocês devem estar percebendo que ela não vai ser muito boa quando a gente tentar utilizar ela para prever valores que eu nunca vi. Imaginem, por exemplo, que eu coloque um valor, eu diga para ele aqui, "-2.5", seria aqui. Ela vai fazer uma presunção de 8. Ou se eu digo algum valor aqui, por exemplo, "-2.8", ela vai lá embaixo fazer a predição dela.

**[03:16]** Por que isso acontece? Porque a gente colocou um modelo complexo demais para dados que não precisariam dessa complexidade. Então, a curva azul e a curva verde representam dois opostos de erros de concepção de modelos que a gente tem que cuidar. Em cada um dos lados, a gente vai ter ou um viés ou uma variância errada. O que é o viés? É quando eu escolho um modelo simples demais para tentar capturar a dinâmica de um conjunto de dados que é mais complexa do que aquele modelo é capaz de prever. Então, o modelo nunca vai conseguir ser perfeito. Ele sempre vai ter um erro por conta da baixa complexidade dele. Aqui, a gente vai chamar de underfit. O modelo sempre vai ser inferior e não tem o que possa fazer, porque ele não tem as estruturas internas para conseguir representar essa baixa complexidade.

**[04:04]** Então, a gente está pecando pelo viés. Na curva verde, a gente tem o excesso. Peguei um modelo complexo demais que se adequou perfeitamente aos dados de treino, só que, para isso, ele ficou com uma variância excessiva. Ele oscila demais e ele, muito provavelmente, fora desse intervalo de dados aqui, ele vai começar a fazer projeções absurdas e erradas que a gente peca pelo excesso de fit nos nossos dados. Então, um conceito muito importante dentro dos modelos de machine learning é o modelo tem que ser capaz de generalizar o aprendizado. Ele tem que conseguir entender as nuances do problema como um todo, a especificidade geral dela, para fazer presunções no futuro que sejam boas, mas não precisas demais em relação aos dados de treino.

**[04:51]** É a mesma coisa que eu mostrar para um algoritmo fotos de cachorro e pedir que ele me diga quando é cachorro e quando é gato, e ele se apegue a detalhes muito curtos, muito específicos do conjunto de dados. Por exemplo, se nas fotos que eu passei de cachorro, os cachorros estão numa grama verde, ele vai dizer que, para ser cachorro, tem que ter grama verde embaixo, quando, na verdade, o mais importante da estrutura é entender os elementos sobre o tamanho do rabo, o formato da expressão facial de um cachorro, em geral, as cores do pelo, detalhes como esse que são mais importantes para quando eu começar a mostrar problemas que ele nunca viu e ele começar a acertar em relação a isso. Então, é isso que a gente tem que cuidar quando a gente está refletindo sobre a construção de um modelo, que é não colocar modelos simples demais, a gente vai pecar por um viés errado, ou não colocar modelos complexos demais, que eles vão se adequar muito bem aos dados de treino, mas vão performar muito mal em dados de teste.

**[05:42]** Esse é o balanço viés-variantes.

---

← [Quiz – Regressão Linear e Fundamentos](../m02-como-os-modelos-de-machine-learning/da22-m02-a10-quiz-regressao-linear-e-fundamentos.md) · [Ridge Regression](../m02-como-os-modelos-de-machine-learning/da22-m02-a12-ridge-regression.md) →
