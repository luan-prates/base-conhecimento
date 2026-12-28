---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 15
titulo: "O custo de uma regressão logística"
duracao: "04:56"
status: transcrita
conteudo_id: 1345
video_id: "3e639805-bfe6-4f04-8896-48df0a45b703"
temas: []
---

# O custo de uma regressão logística

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Regressão Logística](../m02-como-os-modelos-de-machine-learning/da22-m02-a14-regressao-logistica.md) · [Regressão logística na prática](../m02-como-os-modelos-de-machine-learning/da22-m02-a16-regressao-logistica-na-pratica.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Então, vamos lá. Como é que a gente faz para treinar esse modelo? Lembrem, esse é o nosso modelo. A gente vai aplicar o vetor x transposto vezes o θ dentro da função logística e isso aqui, como eu comentei para vocês, ele vai outputar algum valor entre 0 e 1 em função do x transposto θ e a gente quer que, dependendo do que a gente passe, ele prediga verdadeiro ou falso ou as probabilidades adequadas. Então, se percebeu que existe uma função custo que se adequa muito bem a esse tipo de problema. E a função custo é a função do θ e ela funciona assim. Ela vai ser menos o log da probabilidade se o valor real tivesse sido 1 ou menos o log de 1 menos a probabilidade se o valor real for igual a 0.

**[00:52]** O que eu quero dizer com isso? Vamos começar analisando essa função aqui. A função menos log de p. Se vocês colocarem no Python ou visualizarem os valores, vão perceber que essa função tem o seguinte cara. Ela tende a ficar muito grande quanto mais próximo do 0 a gente fica e quando a função se aproxima do 1, quando ela chega no 1, o valor final dessa função de menos log de p vai a 0. Ou seja, vamos supor, aqui nesse caso, que o meu modelo diga que a probabilidade é 1. Então, eu mando para ele algum valor, um valor, por exemplo, de um 5, mostro para ele uma imagem de um 5 e o modelo como um todo, essa combinação de parâmetros, ele diga, aqui eu acho que é 1.

**[01:41]** Se o valor for 1, o que vai acontecer? A probabilidade dele vai ter sido 1, a classe real vai ter sido 1 e isso aqui não vai gerar nenhum custo para o modelo. O modelo, naquele ponto, está correto. Se ele tiver previsto uma probabilidade muito baixa, por exemplo, por um valor que era 5, mas ele disse que não era 5, ou seja, a probabilidade que ele disse está aqui e o valor, na verdade, real ter sido 1, o custo dele vai ser muito alto, porque ele errou muito. Ele disse que não era 5, quando era 5, ele deu, sei lá, 10% de ser 5 e era 5 e o custo naquele valor específico, naquela classe específica, vai ser muito alto. A gente pode ver essa segundo caso aqui do contrário, porque basicamente é uma inversão. Vamos supor que o modelo diga que a classe pertence ao 5, só que, na verdade, ela não é, ela está aqui embaixo, é um 6 que eu mostrei para ele.

**[02:33]** Aí ele vai dizer 1, vou ter 1 menos 1 aqui, vai ser o log de 0 e o log de 0, nesse caso, vai infinito. Quando o modelo predisse 1 para uma classe 0, eu vou ter um custo muito grande. Então, reparem que para cada imagem que eu estou treinando, eu vou calculando um custo diferente. Eu vou associando todos esses custos e para cada parâmetro que eu tenho, eu vou ter que avaliar o custo médio, quanto ele errou em média, para cada uma das instâncias. E é esse custo que eu vou utilizar para ajustar os valores de teta, para minimizar esse erro total, porque cada vez ele fica mais próximo do problema. Então, essa é a intuição por trás dessa função de custo para um modelo de classificação do tipo regressão logística e a gente pode traduzir essa expressão aqui, que está, de certa forma, simplificada, numa expressão analítica mais correta, que seria a seguinte.

**[03:28]** J, que vai ser a minha função custo, vai ser a média dos custos observados para cada instância. Então, eu vou ter que fazer um somatório para cada instância de YI vezes log da probabilidade, mais 1 menos YI, vezes o log de 1 menos a probabilidade no ponto I. Se vocês calcularem isso aqui, vocês vão ter a média dos erros cometidos pelo modelo para cada uma das instâncias. E isso aqui é essa função que a gente vai se orientar para conseguir otimizar ele. No modelo de regressão linear, a gente tinha uma equação normal, onde a gente conseguia encontrar qual era o parâmetro teta, matematicamente, eu plugava os valores dentro de uma equação e eu tinha os valores que minimizavam essa equação aqui.

**[04:13]** Isso a gente chama de uma equação analítica. Nesse caso em específico aqui, que é essa equação um pouco mais complexa aqui, por mais que a derivação dela não tenha sido direta, dessa aqui, o princípio geral é o mesmo, essa equação não tem uma solução analítica, não tem como colocar esses valores dentro de uma equação, que era a equação normal, e ter uma resposta geral. Mas aqui a gente vai poder utilizar o gradient descent para encontrar a solução dessa equação usando aquele processo iterativo. Então, eu calculo essa derivada dessa função e é isso que o Scikit Learn vai fazer internamente para chegar ao melhor valor de teta e treinar o nosso modelo. Então, vamos para o código agora, ver esse conceito todo sendo executado em dados reais.

---

← [Regressão Logística](../m02-como-os-modelos-de-machine-learning/da22-m02-a14-regressao-logistica.md) · [Regressão logística na prática](../m02-como-os-modelos-de-machine-learning/da22-m02-a16-regressao-logistica-na-pratica.md) →
