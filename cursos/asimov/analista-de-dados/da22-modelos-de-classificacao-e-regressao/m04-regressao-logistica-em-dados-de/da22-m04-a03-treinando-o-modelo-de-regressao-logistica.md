---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Regressão Logística em dados de publicidade"
aula: 3
titulo: "Treinando o modelo de regressão logística"
duracao: "06:05"
status: transcrita
conteudo_id: 1427
video_id: "7436a7eb-7af7-40e7-af15-8a41fc2b0764"
temas: []
---

# Treinando o modelo de regressão logística

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Regressão Logística em dados de publicidade](da22-m04-regressao-logistica-em-dados-de.md)

← [Análise exploratória dos dados de publicidade](../m04-regressao-logistica-em-dados-de/da22-m04-a02-analise-exploratoria-dos-dados-de-publicidade.md)

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Beleza, agora que a gente já visualizou as relações e entendemos melhor os dados, é hora de criar o modelinho de machine learning em cima dele. Então, a primeira coisa que ele pede é... Divido o conjunto de dados em treinamento e teste, usando o nosso já conhecido train-test-split. E eu também preciso escolher as colunas que eu quero treinar, porque tem muitas colunas possíveis aqui. Eu vou utilizar todas essas numéricas, porque eu acho que já existe uma boa relação, talvez já tenha uma boa separabilidade no conjunto de dados. Eu não vou usar, nesse caso, a variável de horas, porque ela não é tão simples de ser utilizada. E eu acho que complicaria bastante eu mostrar para vocês como utilizar ela, eu teria que fazer algumas transformações matemáticas em cima. E as outras variáveis não me chamaram muito a atenção.

**[00:46]** Eu acho que, por enquanto, o modelo já conseguiria se virar bem. E vamos deixar, por enquanto, só essas numéricas. Então, quais são elas? Eu vou começar colocando o tempo gasto no site, a quantidade, a área de internet usage, e vou colocar uma mais aqui, que também tem uma boa separação que eu não comentei, que é o sexo da pessoa, male. E o nosso Y é, claro, o click on that. E aqui eu vou fazer o nosso já conhecido train-test-split. Então, vou colocar aqui embaixo que eu já fiz o import dele. Eu vou usar a mesma coisa que eu fiz no nosso modelo de regressão linear lá em cima, que é X de treino, X de teste. Y de treino, Y de teste vai ser igual a train-test-split, X e Y, test-size 30%, random state 42. E agora ele pede para que a gente treine um modelo de regressão logística no nosso conjunto de treinamento, que é o básico que todos os modelos de machine learning vão ter.

**[01:39]** Então, para isso, eu vou fazer a importação do nosso logistic regression, ele fica dentro de modelos lineares. E aqui eu vou instanciar o log model como sendo logistic regression, abrir e fechar parênteses, e eu vou pegar esse nosso log model e eu vou dar um ponto fit, o nosso X de treino, aqui no caso X maiúsculo, e o Y de treino. Então, executar nosso modelo já foi feito. Então, essa é a parte mais legal do machine learning, que é toda uma explicação, toda uma matemática, todo um entendimento de dados para que, no fim, o treinamento seja duas linhas de código. Isso aqui acontece porque é importante que a gente saiba que modelo utilizar. Toda a parte de pré-processamento de dados é muito importante para que ele consiga chegar nessa uma linha de código e aprender corretamente o que tem que ser feito.

**[02:33]** Então, vamos lá. Vamos pegar agora as predições no modelo. Então, preveja os valores para os dados de teste. Aqui o procedimento é bem simples, é pegar o modelo, dar um ponto predict e passar só os X de teste que ele não viu. E eu vou salvar isso aqui nas predições. E agora, crie um relatório de classificação em cima desses dados e vamos ver como ele está se comportando. Então, eu vou pegar, importar ele aqui, é scikit-learn.metrics, import classification report. E o nosso classification report, eu instancio ele utilizando o nosso Y de teste, predictions. Vou passar isso aqui. Ficou bem feio aqui. Então, a galera sempre usa o print em volta disso para que ele fique formatado. E para finalizar, eu vou dar um pequeno zoom aqui e vamos interpretar esses valores.

**[03:21]** O que a gente tem aqui, pessoal? A gente tem uma série de coisas. Eu vou até puxar mais um outro valor que não foi pedido, que é o confusion matrix. E vou passar o confusion matrix da mesma forma que o classification report aqui embaixo. E depois eu explico ele. O que ele está me dizendo? Aliás, eu vou até fazer o seguinte, eu vou começar com a matriz de confusão. Matriz de confusão, se vocês lembrarem, a gente sempre compara o que o modelo disse das suas duas classes e qual era o valor real aqui. Então, colunas vão ser o que o modelo disse, linhas vão ser o valor real. Então, por exemplo, a gente tem aqui na linha zero, coluna zero, o que o modelo disse em relação à classe de índice zero. Ou seja, se a pessoa não clicou no anúncio. Ele teve 156 tentativas que ele disse que a pessoa não clicou no anúncio, porque as classes sempre são zero aqui e um aqui.

**[04:16]** Então, ele disse 156 vezes a pessoa, ele disse que a pessoa não clicou e realmente a pessoa não tinha clicado, essas predições que ele fez. E apenas 25 vezes ele disse que a pessoa não clicou e a pessoa havia clicado. E aqui a gente tem o inverso, que é, ele esqueceu de dizer, ele disse que a pessoa clicou, que é quando a pessoa não tinha clicado apenas seis vezes, e acertou 143 vezes. Então, pessoal, esse conjunto de dados aqui treinou super bem, ele aprendeu muito bem padrões aqui, ele está excelente. Claro que a gente poderia ir além, poderia colocar, de repente, mais outras variáveis, pré-processar e fazer alguns ajustes para que aumente mais a precisão. Mas, no geral, ele teve uma precisão nas duas classes de 86%, aqui e aqui.

**[05:04]** Um recall de 96%, 85% e um F1 score, que é a média harmônica entre esses dois, muito bom. Então, acurar-se a média do modelo foi de 91%. Então, o nosso modelo, ele conseguiu entender bem, a gente conseguiria tranquilamente fazer predições boas sobre se a pessoa vai ou não vai clicar em algum anúncio nesse site. E se a gente abrisse esse modelo e tentasse entender o que tem por dentro dele, também poderia ser utilizado para poder refinar algumas coisas. Então, é isso, espero que tenham principalmente entendido a parte de análise exploratória de dados, que eu possa ter passado para vocês algumas ideias de o que é útil e o que não é útil. E essa parte final aqui de avaliação de modelos de classificação é super importante de entender. Matriz de confusão e classification report.

**[05:51]** Fique com isso aqui em mente, porque isso aqui vai ser muito útil quando vocês tentarem implementar outros modelos de classificação daqui para frente. Espero que tenham gostado do projeto. Forte abraço e até a próxima aula.

---

← [Análise exploratória dos dados de publicidade](../m04-regressao-logistica-em-dados-de/da22-m04-a02-analise-exploratoria-dos-dados-de-publicidade.md)
