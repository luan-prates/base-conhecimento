---
tipo: aula
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 14
titulo: "Feature Importance"
duracao: "05:32"
status: transcrita
conteudo_id: 1785
video_id: "8a021d8c-8a0a-4673-a660-3d49ad3b692e"
temas: []
---

# Feature Importance

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [Random Forests](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a13-random-forests.md) · [Quiz 2 – Ensemble Learning e Random Forests](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a15-quiz-2-ensemble-learning-e-random-forests.md) →

Material: <https://drive.google.com/file/d/15fT5_1-4NzhHWbjGRiL7sx2yyPvn0MYY/view?usp=sharing>

## Transcrição

**[00:00]** Agora que a gente entendeu que florestas aleatórias são uma junção de múltiplas pequenas árvores de decisões, vocês devem ter visto que antes, quando a gente trabalhava com modelos mais simples, como as árvores de decisões ou mesmo regressões lineares, a gente conseguia entender facilmente como o modelo tomava as decisões que tomava. A gente conseguia plotar num gráfico ou, muitas vezes, abrir a árvore e ver, entender como ele fez o que ele fez. Só que nas florestas aleatórias, e cada vez mais isso vai se repetir, a complexidade dos modelos vai crescer. Porque uma floresta aleatória, na verdade, são centenas, às vezes milhares de pequenas árvores. E entender como, em certo ponto, uma floresta aleatória tomou a decisão que tomou, é um processo difícil, porque a gente teria que entender todas aquelas árvores ao mesmo tempo.

**[00:47]** E ver o comportamento geral delas. Então, tem um cérebro por trás ali, que são todas aquelas pequenas árvores, que na maioria tomaram aquelas decisões, que é difícil a gente olhar para o modelo e entender a mecânica dele, como ele está fazendo aquilo. Eu conseguia plotar para vocês aqui, quando a gente tinha duas dimensões. No mesmo problema que a gente abordou ali, de câncer de pulmão, quando eu coloquei todos os parâmetros para dentro, vocês perceberam que o modelo aumentou a performance dele, ele chegou até 95%, só que não era mais capaz da gente facilmente conseguir interpretar o modelo. E aqui vem um conceito interessante, que é, quando o modelo é muito simples, em geral, é fácil da gente conseguir compreender. Em geral, eles são chamados de modelos white box, caixa branca, a gente consegue abrir essa caixa.

**[01:32]** Só que modelos como os das florestas aleatórias, são caixas pretas, porque é difícil a gente conseguir entender todo o conhecimento que ele tem ali dentro. Eu vou mostrar para vocês uma técnica que esse modelo nos permite, chamado Feature Importance. Vai ter um curso aqui da Zimove Academy no futuro, falando sobre interpretabilidade de diferentes modelos de Machine Learning, porque cada um pede um tipo de técnica diferente. Eu já adianto que não é uma tarefa fácil, e na grande maioria das vezes, nem faz tanto sentido a gente querer aprender o que o modelo tem. Não é tão necessário, porque o simples desempenho dele acertando na vida real, e a gente sabendo manipular ele já é o certo. Então aqui, no Jupyter, eu vou treinar de novo o nosso modelo, na mesma forma como eu fiz anteriormente, vou carregar os dados de câncer, eu vou puxar aqui os dados e o target na variável x e y, e eu vou splitar o nosso conjunto de dados.

**[02:24]** Vou importar o RhinoForest, vou treinar ela com 1.000 estimadores, e a quantidade máxima de nós eu coloquei como 16, e eu vou executar um treinamento. Se vocês lembrarem, cada uma das nossas árvores, ela era criada utilizando o Gini, que era uma medição para a gente medir a impureza das classes restantes. Para cada classe, a gente visse qual foi a feature que mais foi utilizada para fazer cortes nos nossos dados, que introduziram a maior separabilidade. A gente poderia ver quantas dessas features foram utilizadas em quantas dessas nossas árvores, e ver o comportamento geral. Quando a gente olha isso, ou seja, uma métrica para ver a quantidade de vezes que uma feature foi utilizada, ponderado por quantas cortes ele fez, a gente teria, em tese, uma informação que nos ajudaria a entender o que a gente chama de importância da feature.

**[03:17]** Se uma feature foi usada por muitas árvores ao mesmo tempo para fazer cortes, talvez aquela feature tenha mais a dizer do nosso dado objetivo do que as outras. E é isso que a gente vê através do feature importance do Random Forest. A gente pode importar isso depois do modelo treinado, usando aqui o feature importance. Inclusive, existem várias formas diferentes da gente medir a importância das features. Então, da forma como elas foram apresentadas, ele calculou um percentual aqui de contribuição de cada feature. E nesse caso aqui, elas estão associadas na mesma ordem dos que foram apresentados aqui embaixo. Então, eu vou só criar um gráfico bem simples, que eu vou criar um barplot, para a gente ver como essas features são relacionadas.

**[04:07]** Então, para isso, eu crio um DataFrame, passo o feature importance da minha classe, passo o índice correspondente aqui, e vou ordenar por ordem de importância. No fim, eu vou criar uma figura e vou plotar. Então, nesse problema específico, eu tenho aqui uma forma de visualizar quais das features foram mais importantes para a tomada de decisão. Isso aqui não é uma medida muito exata, muito precisa, não está me dizendo a intensidade. Por exemplo, essa aqui, ela foi usada para quê? Quanto maior ele tende a impactar, se é um câncer maligno ou benigno, aqui não está muito claro. Ele só diz que essas informações aqui foram mais úteis para o modelo. Para poder explicar como a SKA precisaria de um curso inteiro mais complexo sobre isso. Mas essa aqui é uma pequena pincelada que a gente tem sobre interpretabilidade de modelos de Machine Learning.

**[04:56]** Então, eu espero que esse curso de modelos de árvore possa ter sido útil para vocês e que os conceitos apresentados aqui tenham ficado claros. Eu acho que já dá para vocês utilizarem o modelo de árvore para entender as relações que os datasets na vida mesmo de vocês possuem, porque é um modelo muito forte. Não se apeguem tanto aos modelos de árvore de decisões, eles são possíveis, mas eles são, eu diria, simplistas demais e tem aquele sério problema de overfitting que dificulta que eles sejam aplicados na prática. Qualquer dúvida que tenha ficado nesse curso até agora, deixe nos comentários abaixo. Espero que tenham gostado e um forte abraço a todos.

---

← [Random Forests](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a13-random-forests.md) · [Quiz 2 – Ensemble Learning e Random Forests](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a15-quiz-2-ensemble-learning-e-random-forests.md) →
