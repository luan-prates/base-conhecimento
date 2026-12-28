---
tipo: aula
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 5
titulo: "A lógica por trás da função custo"
duracao: "05:53"
status: transcrita
conteudo_id: 1823
video_id: "0cc07a45-72f0-47d9-9b15-1a9564601547"
temas: []
---

# A lógica por trás da função custo

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [Gini Impurity](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a04-gini-impurity.md) · [Overfitting em modelos de árvores](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a06-overfitting-em-modelos-de-arvores.md) →

Material: <https://drive.google.com/file/d/15fT5_1-4NzhHWbjGRiL7sx2yyPvn0MYY/view?usp=sharing>

## Transcrição

**[00:00]** E agora que vocês entenderam o Gini, deve ficar a pergunta, como criar uma função de custo que nos oriente para cada vez mais estratificar a nossa árvore? Então, vamos pensar num probleminha como esse. A gente tem aqui duas classes, estão distribuídas usando a variável x1 e x2. E eu quero perguntar para vocês, onde seria o melhor ponto para a gente começar a fazer a quebra dos dados? Onde vocês fariam? Vocês fariam aqui, por exemplo, aqui no meio, talvez ficasse uma misturinha de algumas duas classes ou a gente poderia criar uma outra curva que seria aqui. Vamos supor que essa aqui seja a curva número 1 ou a curva número 2. Ou a gente poderia criar uma terceira curva aqui, que seria a curva número 3, que a gente classifica aqui para baixo, a gente já tem uma pureza total desse valor e aqui para cima a gente ainda tem bagunça, por exemplo.

**[00:51]** Então, são três sugestões que a gente teria levando em consideração esse conceito que a gente estudou anteriormente, que é a impureza das classes restantes. Então, eu, se eu fosse criar um modelo na minha cabeça aqui intuitivamente, seguindo essa lógica da árvore de decisão, eu preferiria ou o 1 ou o 2, mas eu não preferiria esse 3 aqui. Por quê? Porque a gente conseguiu fazer uma quebra dos dados aqui, só que ainda assim ficaram muitos dados aqui em cima que não estão bem separados. E essa quebra aqui como sendo o 2 ou até o 1, por exemplo, elas são quebras melhores. Elas são quebras melhores, porque por mais que hajam alguns pontos aqui na divisa, todos esses pontos aqui, todos esses pontos restantes aqui já estão bem classificados. Então, reparem que a nossa equação de custo vai ter que levar em consideração duas coisas.

**[01:40]** A impureza das duas classes e a quantidade de classes de um lado e a quantidade de classes de um outro. Eu não quero conseguir um simples corte onde eu purifique todo mundo aqui embaixo e todo mundo aqui em cima siga com impurezas. Eu quero conseguir um ponto que maximize a pureza relativa nos dois lados. Então, levando esses dois conceitos em consideração, se criou a seguinte equação de custo que vai orientar a tomada de decisão na hora de a gente ir estratificando a nossa árvore. E a função de custo é o seguinte, a gente vai precisar de dois parâmetros, que é o T e o K. Eu já explico para vocês o que é isso. Então, a nossa função de custo se baseia em duas variáveis. Primeiro, a gente tem que conseguir escolher uma feature dentre todas as features que o nosso modelo vai ter.

**[02:25]** Nesse caso, eu tenho duas features, X1 e X2, mas eu poderia ter 10, 20, 100 features diferentes. E dentre essa feature escolhida, qual é o ponto nela, ou seja, onde vai passar uma variável de corte, na qual eu consiga minimizar a seguinte equação. A quantidade de valores de um lado em relação aos valores totais vezes o Gini desse lado, eu fiz uma setinha aqui para a esquerda e uma setinha para a esquerda, a gente vai ter aqui uma equação que é uma média ponderada dos Ginis restantes. Ou seja, se eu fiz um corte, eu calculo aqui o Gini do lado esquerdo, por isso essa setinha para a esquerda, e proporcionalmente quantos valores eu tenho aqui na esquerda frente ao total.

**[03:10]** E eu quero minimizar esse Gini médio entre esses dois valores. Então, reparem que eu tenho um conjunto de T, ou seja, posso escolher todas as minhas features e vários valores entre elas, mas eu quero encontrar a feature ótima e o ponto ótimo dentro dessa feature, na qual essa relação, essa média ponderada do Gini da esquerda e do Gini da direita, proporcional à quantidade de cada um dos elementos seja a mínima possível. Ou seja, reparem que nesse ponto aqui, eu teria um Gini zero aqui. Isso aqui é ótimo, só que eu tenho três pontos frente a todos os pontos aqui em cima. Se o meu T fosse a variável X2 e o meu K fosse esse valor aqui, esse valor arbitrário, vamos chamar de 1, por exemplo, eu teria um Gini muito bom para esses valores de baixo, ou seja, eu teria zero vezes, eu não sei aqui, 0,1%, 10% dos meus dados aqui embaixo, só que do restante eu teria um Gini muito alto aqui, algo em torno de, sei lá, 0,6 vezes 90% dos dados.

**[04:13]** Então, não compensa eu escolher esse valor aqui, X2, e esse ponto aqui por conta do valor restante. Então, todos os cortes que a gente for fazer na nossa árvore, eles têm que ser bons para os dois lados. Por isso que quando a gente faz um corte como esse ou um corte como esse, eu não sei dizer de cabeça qual é o melhor aqui, mas esses dois, os valores restantes aqui são muito bons. A gente tem um alto grau de pureza aqui, um alto grau de pureza aqui e grandes valores aqui nesse lado e aqui no outro. Então, essa é a nossa equação de custo, é isso aqui que o Scikit-Learn tenta minimizar quando ele vai criando as árvores. E para cada novo conjunto de dado restante, ele vai aplicar essa mesma função de custo para criar o segundo corte.

**[05:00]** Então, nesse nosso problema especificamente, o primeiro nó seria o seguinte, X1 menor do que, eu não sei, vamos supor que esse valor aqui seja 3, menor do que 3. Aí o que ele vai fazer? Ele vai pegar quando estiver do lado de cá, vai tentar criar algum outro corte para quebrar provavelmente esse conjuntinho de dados aqui ou quebrar algum valor aqui ou alguma coisa aqui. E vindo para o lado de cá, ele vai fazer as mesmas coisas para tentar separar esses valores aqui. E assim ele vai descendo sucessivamente até que ele consiga estratificar toda a árvore ou que ele pare em algum parâmetro, porque a gente pode bloquear e pedir que ele não vá até o fundo, por exemplo. Então, espero que tenham entendido esse conceito. Qualquer dúvida que tenha ficado em relação a ele, deixem aqui nos comentários, por favor.

**[05:46]** Na próxima aula, eu vou discutir com vocês qual é o principal problema dos modelos de árvore assim como eles são apresentados.

---

← [Gini Impurity](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a04-gini-impurity.md) · [Overfitting em modelos de árvores](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a06-overfitting-em-modelos-de-arvores.md) →
