---
tipo: aula
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 3
titulo: "Como funciona uma árvore de decisão"
duracao: "03:53"
status: transcrita
conteudo_id: 1826
video_id: "5d67000c-307b-4672-a85e-d2e805603726"
temas: []
---

# Como funciona uma árvore de decisão

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [O que é uma árvore de decisão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a02-o-que-e-uma-arvore-de-decisao.md) · [Gini Impurity](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a04-gini-impurity.md) →

Material: <https://drive.google.com/file/d/15fT5_1-4NzhHWbjGRiL7sx2yyPvn0MYY/view?usp=sharing>

## Transcrição

**[00:00]** Então, na última aula eu expliquei para vocês o funcionamento e a lógica do que é uma árvore de decisão. E antes de começar a entrar na matemática e refletir sobre como que ela faz para se criar, qual que é o algoritmo por trás da criação dela, eu queria discutir com vocês alguns pequenos conceitos dela. Só fiz uma alteração colocando as classes do nosso modelo que a gente fez anteriormente. Para isso eu só adicionei aqui no fim o ax1 scatter, a variável c igual a y, para que ele pintasse em cores diferentes as classes. E reparem que se a gente for analisar esse nosso modelo, toda vez que o x0, por exemplo, for menor do que 2.45, ele vai classificar como sendo esse valor aqui. 50 valores aqui dessa classe aqui da esquerda. Que eu sinceramente não sei o nome agora, mas é uma delas.

**[00:47]** E aí depois ele faz o seguinte teste. A variável x1, que no caso x1 é essa, e aqui a gente tem x2. Ela é menor do que 1.75, que dá mais ou menos para cá. Então, se for menor, ele vem para esse lado aqui. Porque aqui a gente está vendo os verdadeiros. Se for falso, ele vem para cá. Mesmo caso que aconteceu anteriormente ali. Então, por exemplo, depois que ele encontrou esse valor menor do que 1.75, x for menor do que 4.95, ou seja, esse valor para cá, muito provavelmente ele está conseguindo chegar num corte desses valores aqui. Mais um pouquinho, vocês vão reparar que ele vai classificar praticamente quase todo mundo. Tem 47 valores nesse lado do nó aqui que pertencem a essa classe aqui.

**[01:35]** E se vocês com calma forem seguindo essa mesma lógica e olhando, vocês vão reparar que até aqui ele quase todo classifica como a terceira classe, que seria a classe em azul. De novo, é assim que o modelo funciona. Essa é a lógica. Só tentei demonstrar com um pouquinho mais de clareza e calma o que ele estava fazendo. Eu apaguei aqui o conceito e eu queria só falar umas outras coisinhas. No processo de treinamento, vocês vão reparar que se eu colocar muitas classes, a árvore tem potencial de crescer cada vez maior. Porque nesse conjunto de dados específicos, se vocês forem ver, está tudo muito bonitinho. Está tudo muito claro aqui. Basta eu fazer uma simples divisão aqui e eu saberia que aqui eu tenho um conjunto de dados específicos. Aqui eu tenho uma divisão entre os outros dois, mas eles também são muito próximos. Na prática, quando a gente pegar problemas muito mais complexos que isso, a gente não vai ter essa mesma facilidade e a árvore pode começar a crescer muito grande.

**[02:26]** Então, o parâmetro que controla o tamanho máximo da árvore, aqui a gente é chamado de Depth ou Max Depth. Qual é a profundidade da nossa árvore. A gente também tem cada uma dessas caixinhas aqui sendo chamado de nó. Ou também a gente tem gente que chama de folha da árvore. Isso também é um parâmetro importante que a gente pode, ao longo do processo de treinamento, regular o tamanho desse nó. E eu vou discutir com vocês nas próximas aulas por que não é muito bom a gente permitir que a nossa árvore cresça demais. Vocês devem ter uma ideia por cima aí que muito provavelmente isso vai estar ligado ao overfitting. É o nosso modelo aprendendo demais com dados de treino, só que ficando com excesso de variância e não ficando tão inteligente para prever dados que ele nunca viu.

**[03:14]** Então é isso, só para vocês entenderem esses dois conceitos. A gente tem a profundidade da árvore e o nó. Um outro detalhe importante é que o Scikit Learn, que é a biblioteca que a gente instanciou para fazer esse modelo de classificação, ele usa o que a gente chama de um modelo chamado Cart. E o Cart, que a gente vai entrar em detalhes daqui a pouquinho, ele sempre faz cortes bilaterais, ele sempre divide nossos dados em dois. Isso é uma peculiaridade do modelo. Existem outras formas de se criar árvores que permitem criar múltiplas classes, mas essa aqui tem uma complexidade computacional bem baixa e chega a resultados muito bons.

---

← [O que é uma árvore de decisão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a02-o-que-e-uma-arvore-de-decisao.md) · [Gini Impurity](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a04-gini-impurity.md) →
