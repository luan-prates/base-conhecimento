---
tipo: aula
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 4
titulo: "Gini Impurity"
duracao: "04:58"
status: transcrita
conteudo_id: 1825
video_id: "5a789f6c-e7a8-40df-929b-0a9ee115ded1"
temas: []
---

# Gini Impurity

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [Como funciona uma árvore de decisão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a03-como-funciona-uma-arvore-de-decisao.md) · [A lógica por trás da função custo](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a05-a-logica-por-tras-da-funcao-custo.md) →

Material: <https://drive.google.com/file/d/15fT5_1-4NzhHWbjGRiL7sx2yyPvn0MYY/view?usp=sharing>

## Transcrição

**[00:00]** Agora que vocês já entenderam a lógica por trás de um algoritmo de árvore de decisão, eu queria apresentar para vocês o conceito da lógica de construção desses algoritmos e a fundamentação matemática que a gente e o Scikit-learn vão utilizar para construir as nossas árvores. Então, antes eu queria refletir com vocês num probleminha bem simples para a gente entender o conceito de pureza de classe. Imagina que a gente está construindo um modelo para prever chuva. Então, eu fiz aqui o variável y, ela pode ser 1 ou 0, aonde 1 seria dias de chuva e o 0, ou vice-versa, poderia ser dias de sol. E a gente decide construir esse modelo usando duas variáveis, x1 e x2, que não vem o caso aqui. x2 poderia ser a umidade do ar e x1 poderia ser a hora do dia ou algo do tipo.

**[00:45]** Essa variável aqui, se for a hora do dia, em geral ela não tem tanto poder de previsão sobre chuva ou não. Já a umidade do ar, algumas horas antes, ela tem, a gente sabe que ela pode indicar se vai ou não vai chover. Então, se a gente colocasse eles num gráfico, a gente teria um comportamento muito semelhante a esse. O que a gente tem aqui? Eu coloquei a variável de horas do dia aqui e vocês reparem que os nossos dados estão, basicamente, todos eles dispostos de uma forma meio parecida aqui no eixo x1. Eu tenho esse valor aqui, sóis, aqui, ou seja, estão marcando esses pontos, e chuvas aqui, ou seja, não tem muita separabilidade. Do contrário, o meu x2, a gente consegue claramente encontrar um ponto aqui, que seria esse valor, a gente aumenta a separabilidade da classe.

**[01:36]** O que a gente diz que a gente está fazendo quando a gente consegue encontrar uma variável x2 em algum ponto dessa variável x2 que aumenta a separabilidade das minhas classes? Eu estou tornando as classes restantes desses pontos puras, ou muito próximo à pureza. Eu tenho apenas instâncias de uma classe acima ou de uma classe abaixo. E o nosso algoritmo de árvore de decisão vai fazendo isso várias vezes até que ele consiga deixar o mais puro possível todos os subsets restantes. Então, nesse caso em específico, se não existisse a variável x2, por exemplo, o nosso conjunto de dados seria simples assim. A gente não teria separabilidade dentro das classes, porque x2 não existiria. Então, teriam todas as variáveis dispostas em cima de x1, e a gente não ia conseguir encontrar uma forma de classificar os dados usando ela.

**[02:28]** Como que a gente faz para matematicamente definir essa impureza? Aqui vão entrar dois conceitos. Um deles a gente já estudou, que é o conceito de entropia. Mas nas árvores de decisão, o scikit-learn começa utilizando como padrão um outro conceito chamado impureza de Gini. A impureza de Gini é uma forma bem simples que a gente tem de metrificar quão puras estão as classes dentro de algum ambiente. Então, vamos supor que eu tenha uma simples caixa, por exemplo, contendo quatro bolas. Sendo que dessas bolas, três delas são azuis e uma delas é vermelha. Matematicamente, a gente pode definir essa variável chamada impureza de Gini como sendo 1 menos o somatório da proporção ao quadrado de todas as classes.

**[03:17]** Vamos começar com esse exemplo aqui. A gente tem k, que vão ser a quantidade de classes, igual a 2. O Gini, então, vai ser igual a 1 menos... Eu vou abrir um colchetes aqui e um parênteses para cada classe. E eu vou começar a aplicar essa equaçãozinha classe a classe. A classe azul é 3 bolinhas sobre 4. Então, a gente tem 3 quartos ao quadrado. E eu vou somar com a outra classe restante, que daria 1 quarto ao quadrado. Se vocês colocarem esses valores na calculadora e resolverem, vocês vão ter que a impureza desse nosso modelo vai ser 1 menos 0,58, que vai dar aproximadamente 0,42. A gente, matematicamente, conseguiu calcular quão impuro está alguma subdivisão que a gente fez no nosso sistema.

**[04:05]** Se a gente voltasse ao nosso problema anterior, antes de eu ter feito essa quebra nos dados x2 aqui, a gente conseguia duas classes onde a impureza das duas era mínima. Por quê? Porque se você substituir em a proporção de uma classe, um exemplo como esse, onde eu tenho 4 bolinhas da mesma cor, o Gini disso aqui vai ser 0, porque G vai ser igual a 1 menos 1 ao quadrado. 1 ao quadrado é 1, 1 menos 1 é 0. Então, esse conceito aqui, ele tem impureza 0. Então, vocês devem estar percebendo que esse Gini é uma técnica super simples de a gente quantificar quão impuro estão as classes. E é isso aqui que vai ser utilizado pelo Decision Tree para tomar as decisões de onde fazer as suas quebras e vai ser a sua função de custo.

**[04:50]** Então, na próxima aula eu vou discutir com vocês como que o Scikit-Learn usa o Gini como função de custo para poder fazer as quebras dos dados.

---

← [Como funciona uma árvore de decisão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a03-como-funciona-uma-arvore-de-decisao.md) · [A lógica por trás da função custo](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a05-a-logica-por-tras-da-funcao-custo.md) →
