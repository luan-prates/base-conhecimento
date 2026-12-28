---
tipo: aula
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 7
titulo: "Decision Trees em problemas de regressão"
duracao: "05:06"
status: transcrita
conteudo_id: 1813
video_id: "c9344861-b3e8-490e-b895-b05a5c939f55"
temas: []
---

# Decision Trees em problemas de regressão

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [Overfitting em modelos de árvores](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a06-overfitting-em-modelos-de-arvores.md) · [Quiz 1 – Fundamentos de Árvores de Decisão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a08-quiz-1-fundamentos-de-arvores-de-decisao.md) →

Material: <https://drive.google.com/file/d/15fT5_1-4NzhHWbjGRiL7sx2yyPvn0MYY/view?usp=sharing>

## Transcrição

**[00:00]** E a última coisa que eu queria comentar com vocês sobre esses modelos de árvores é que a gente também pode utilizar eles para fazer regressão. Diferente de outros modelos que são específicos ou são melhores para fazerem classificação ou regressão, por exemplo, regressões lineares são muito boas para fazer regressões, regressões logísticas para classificações. Aqui nos modelos de árvores a gente consegue fazer os dois de uma forma muito simples e eu vou mostrar para vocês como. Aqui eu vou importar o Decision Tree Regressor e aqui eu criei um conjuntinho de dados forjados, não se atenham muito a ele. Ele vai ter a seguinte cara, x e y, eu criei uma relação senoidal entre x e y, que tem esse comportamento oscilatório, só que em alguns pontos aqui de 5 em 5 eu atribuí algum ruído. E é esse modelinho simples aqui que eu quero tentar rodar um modelo de regressão de árvore.

**[00:48]** Então, aqui eu vou executar da mesma forma como eu sempre executei. Então, aqui em cima reparem que a gente fez um import do Decision Tree Regressor, é diferente do Decision Tree Classificator. E aqui eu vou fazer um treinamento da mesma forma como a gente sempre fez até agora. Eu vou passar Decision Tree Regressor e eu vou criar dois modelos diferentes, um com profundidade máxima 2 e um com profundidade máxima 5, só para a gente também ver o impacto daquilo que eu comentei na última aula, que é o overfitting que esse nosso modelo nos dão. Então, eu vou treinar estes dois, se eu pedir para visualizar uma dessas árvores, reparem que agora, em vez da gente ir aqui embaixo na parte de classes, a gente tem o que o modelo acha, qual é a classe que ele acha que prediz.

**[01:36]** Nesse caso em específico, ele vai descendo e quando ele chega no fim, ou seja, no nó final, ele outputa um valor, ele diz, ah, eu acho que isso chegou até aqui, o valor é isso. Como que fica esse modelo aqui aplicado aos nossos dados? Como é que a gente visualiza isso? Então, para visualizar esses dados, eu vou criar uma variável x de teste, ele vai ser simplesmente um np.arrange de 0.1 em 0.1, eu vou abrir aqui colchetes e vou criar um novo eixo, usando o método newAxis. O meu y1 vai ser esse modelo que eu treinei aqui, regression1.predict no meu x de teste, ou seja, eu criei vários valores e quero que ele vá predizendo o que ele acha que cada um desses valores é.

**[02:27]** Isso aqui é importante, esse fimzinho aqui, só para encaixar dentro do formato que o preditor pede. E meu y2 vai ser a regressão número 2. Feito essas predições, eu só vou colar uma formatação que eu fiz em matplotlib para a gente mostrar esses dados e colocar alguns textos e algumas cores nele. Então, olha o que acontece. Em laranja, a gente tem os nossos pontos originais. Eu só vou dar uma largada nesse gráfico, só um segundinho. Então, em laranja, a gente tem o nosso gráfico original, a nossa função senoidal com aqueles pontos fora da curva. Em azul, a gente tem o nosso modelo de árvore com regressão de profundidade 2. E aqui, a gente tem o nosso modelo de gine, que é o nosso modelo de gine, que é um modelo mais simples.

**[03:12]** E percebam, aqui ele está fazendo um corte nos dados, seguindo a lógica de gine, que eu vou explicar na próxima aula matemática por trás disso, que é a alteração que a gente tem que fazer na nossa função de perda para conseguir treinar o modelo de regressão. Mas, em essência, é isso que ele faz. Ele cria os nossos cortes e para cada um desses cortes, ele altiputa algum valor diferente. Ah, eu acho que esse modelo, nesse ponto aqui, a regressão dele é isso, depois a regressão dele é isso e a regressão dele para a terceira zona aqui seria essa. Reparem que é um modelo bem simples, porque é um modelo de escada. Se eu tirasse aqui o plot2, olha como ele ficaria sozinho. Ele ficaria dessa forma. É bem simples, mas, de certa forma, ele conseguiu pegar um pouquinho da essência de como é que esses dados estão dispostos. Agora, se eu mostrar para vocês o modelo mais complexo, percebam uma coisa.

**[04:01]** Ele consegue se adaptar melhor ao conjunto de dados, mas a gente tem uma certa variância aparecendo aqui. Em alguns momentos, ele vê até que em cima ele fez um super deslocamento nele mesmo e ele não conseguiu perceber que isso aqui era uma volatilidade natural dos dados, que os dados deveriam seguir essa tendência aqui e ele deveria ignorar isso aqui. Isso aqui é, na prática, aquilo que eu expliquei anteriormente do balanço viés variância. O modelo de árvore de regressão aqui com o parâmetro maxdepth igual a 2, vocês percebam que ele não teve, o modelo em si, toda a complexidade necessária para conseguir se adaptar perfeitamente a esse conjunto de dados. Do contrário, o modelo de árvore de tamanho 5, ele até conseguiu pegar um pouco da essência dos dados, não muito bem, mas, mesmo assim, ele pegou uma variância excessiva aqui do lado, que isso aqui muito provavelmente vai prejudicar o desempenho do modelo quando ele for apresentado a dados reais.

**[04:56]** Então, vamos ver no tablet agora o que eu preciso alterar na nossa função custo para conseguir fazer com que o modelo de árvore seja treinado do ponto de vista de regressão.

---

← [Overfitting em modelos de árvores](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a06-overfitting-em-modelos-de-arvores.md) · [Quiz 1 – Fundamentos de Árvores de Decisão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a08-quiz-1-fundamentos-de-arvores-de-decisao.md) →
