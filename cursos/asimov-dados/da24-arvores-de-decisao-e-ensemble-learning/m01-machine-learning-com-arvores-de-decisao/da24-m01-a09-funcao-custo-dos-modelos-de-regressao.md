---
tipo: aula
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 9
titulo: "Função custo dos modelos de regressão"
duracao: "03:28"
status: transcrita
conteudo_id: 1809
video_id: "46e7cb8b-4a57-48a4-b366-57a9dbee775e"
temas: []
---

# Função custo dos modelos de regressão

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [Quiz 1 – Fundamentos de Árvores de Decisão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a08-quiz-1-fundamentos-de-arvores-de-decisao.md) · [Ensemble Learning](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a10-ensemble-learning.md) →

Material: <https://drive.google.com/file/d/15fT5_1-4NzhHWbjGRiL7sx2yyPvn0MYY/view?usp=sharing>

## Transcrição

**[00:00]** Então, o que a gente precisa fazer no nosso modelo de custo para transformar um modelo de árvore no formato classificação em um modelo de regressão? Então, eu parti aqui direto das duas equações. Essa de cima eu vou explicar agora. Essa aqui de baixo é a que a gente já conhecia anteriormente. Então, vamos supor que a gente tem lá um certo conjunto de dados com dois parâmetros, x1 e x2, e a gente tem as classes aqui distribuídas de uma certa forma, por exemplo. Lembrem, a gente tinha que encontrar um ponto e um parâmetro que melhor separasse e conseguisse minimizar o Gini das duas classes restantes. Então, a gente teria aqui a quantidade de valores na classe da esquerda dividido pelos valores totais, pela quantidade de pontos totais, vezes o Gini total, mais a quantidade de pontos na direita dividido por todos os pontos, vezes o Gini na direita.

**[00:51]** Isso aqui era a média ponderada dos Ginis restantes. A gente estava minimizando isso, a impureza das classes. Quando a gente trata de um problema de classificação, a gente olha a impureza. Quando a gente olha do ponto de vista do modelo de regressão, a lógica é a mesma. Se vocês prepararem essa equação aqui de cima, ela é exatamente igual, tem a mesma estrutura. A gente precisa escolher aqui o nosso conjunto feature e valor de corte. Só que, em vez do Gini, a gente vai utilizar o nosso já conhecido Mean Square Error, ou seja, erro médio quadrado. Então, substitui isso aqui e eu vou encontrar um ponto onde eu consiga minimizar o erro médio quadrado de cada um dos lados. E como é que a gente faz isso? O médio erro quadrado do nó, no caso, isso aqui sobrou um nó, isso aqui seria um nó se a gente quebrasse, por exemplo, aqui o conjunto de dados, esse conjunto de pontos e esse seriam tratados de forma diferente.

**[01:44]** Para esse conjunto de pontos, a gente calcularia o Y do nó e faria menos o Y individual de cada ponto. Então, por exemplo, todos esses pontos aqui, eu teria que calcular, todos eles seriam associados a um único Y do nó, tudo seria o mesmo valor e eu teria que encontrar um Y do nó aqui na qual ele seja o mínimo possível em relação a cada um desses pontos. Então, vamos supor que o meu Y do nó passe aqui, eu faria o somatório de todas as diferenças entre cada ponto real, ou seja, os pontos aqui são os pontos reais e o Y do nó passaria naquele valor. Então, é isso que a gente faz aqui, a gente calcula a média de todos esses Y do nó, subtrai do Y médio e tenta minimizar isso e o mesmo vale para cá. Por isso que vocês vão ver que quando a gente vai descendo dentro da árvore, a árvore e a regressão dela não fica, por exemplo, como a gente fez a polinomial ou a regressão linear, ela fica uma coisa mais ou menos assim.

**[02:40]** Porque se eu tiver feito esse corte, o corte nesse caso aqui teria sido passado nessa curva verde, os pontos restantes teriam essas previsões. E à medida que eu for colocando mais pontos dentro do meu gráfico, ele vai conseguindo se adaptando cada vez mais ao conjunto de dados. Então, essa aqui é a lógica por trás do modelo de regressão, especificamente da Decision Tree, o que a gente tem que alterar na função custo de antes para conseguir fazer regressão dele. E espero que tenham entendido. Então, na próxima aula agora a gente vai entrar de fato em como fazer, como combinar essas árvores de decisões e o que a gente precisa alterar nela para que ela deixe de ser um modelo tão problemático que ela é, quando a gente trabalha com dados que a gente nunca viu, para um dos modelos mais poderosos de hoje em dia, que são as florestas aleatórias.

---

← [Quiz 1 – Fundamentos de Árvores de Decisão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a08-quiz-1-fundamentos-de-arvores-de-decisao.md) · [Ensemble Learning](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a10-ensemble-learning.md) →
