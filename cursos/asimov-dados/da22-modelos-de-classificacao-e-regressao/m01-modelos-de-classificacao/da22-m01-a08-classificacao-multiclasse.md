---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Modelos de classificação"
aula: 8
titulo: "Classificação Multiclasse"
duracao: "08:58"
status: transcrita
conteudo_id: 1376
video_id: "a96ce78c-43c3-4f9c-9b55-4ebb5512725b"
temas: []
---

# Classificação Multiclasse

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Modelos de classificação](da22-m01-modelos-de-classificacao.md)

← [Métricas de classificação no Python](../m01-modelos-de-classificacao/da22-m01-a07-metricas-de-classificacao-no-python.md) · [Classificação Multilabel](../m01-modelos-de-classificacao/da22-m01-a09-classificacao-multilabel.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Agora que a gente discutiu bem como criar um modelo binário, o que é um modelo binário e as métricas, eu quero estender, aumentar um pouquinho a complexidade desse problema para a gente trabalhar com modelos multiclasse. O que são modelos multiclasse? Nos modelos binários, a gente previa duas classes, verdadeira ou falsa. No multiclasse, eu posso prever quantas classes eu quiser. No nosso caso, deste problema em específico, será possível criar um modelo que prediga para mim que número que é? Sim, vou mostrar como. Então, lembrando aqui, a gente tem o nosso X-train, que ele nada mais é do que 49 mil linhas, se não me engano, com números diferentes, sendo que cada uma dessas linhas é um vetor de 728 pixels, que representa um número. E o nosso Y-train original, ele tinha as classes desses números.

**[00:48]** Então, tem aqui 9, 9, 4 e assim por diante. Isso aqui seria um 9, isso aqui seria um 4, que nem a gente pintou anteriormente. Como que eu faço agora para o modelo pintar para mim que classe é? Bom, isso aqui é bem fácil. Vocês vão ver aqui que, na verdade, o procedimento é o mesmo. Eu vou usar o mesmo modelo de antes, ou seja, o SDG classifier. Vou dar um fit, só que dessa vez, em vez de tentar prever aquele outro Y-train 5 que a gente tinha feito, eu vou prever direto esse valor aqui. Eu vou executar, vai demorar um pouquinho. Então, executou aqui. No meu caso, demorou bastante. Eu acho que demorou quase uns 3, 4 minutos para rodar. E, bom, vamos ver agora os resultados deles. Então, eu vou criar aqui um dígito, pegar um dígito qualquer do meu X-train. Vou printar ele.

**[01:35]** Eu errei aqui. Ah, eu tenho que dar um reshape, só para a gente poder visualizar o que ele vai dizer. Então, vou dar um reshape de 28 por 28 padrão. Eu tenho aqui um 9. Eu vou pedir para o meu modelo, que é o SGD.deline.clf, para ele dar um predict e me dizer o que ele acha que esse dígito é, que é o mesmo dígito que eu selecionei e printei aqui com vocês. E ele acha que é um 4. Vamos começar, vamos pegar um outro aqui agora. Vamos ver o número 2, que é um 4. Ele acha também que é 4, pelo menos isso. Pegar um 3, que é um 2, a gente pode ver. Ele acha que é um 2. Vamos pegar o número 4, que na verdade é um 5. Ele acha que é um 5. Então, ele errou primeiro o valor. Por enquanto, pelo que a gente viu por cima aqui, o resultado dele está bom.

**[02:22]** E notem, a diferença dele é que ele não prevê mais falso ou true. Ele está dizendo o que ele acha que é. Eu acho que é um 5, eu acho que é um 4, eu acho que é um 2. Todos esses valores que ele está executando aqui, na verdade, foram os mesmos na qual ele treinou. Então, o algoritmo foi otimizado para prever esses aqui. Não tem nada de valor de teste aqui. Lembrem, eu sempre pego o meu conjunto de dados, separo em dois, guardo esse aqui, que eu chamo de X de teste, que eu nem utilizei ainda. Eu nem toquei neles desde que a gente começou esse projeto. E estou trabalhando só com o X de treino. Vamos ver como é que saiu a matriz de confusão desse nosso modelo, utilizando o que a gente chama de cross-validation predict. Então, cross-validation predict, diferente do cross-validation score, a gente treina o modelo em conjuntos de dados e faz uma previsão aqui do meio.

**[03:10]** Aí, depois, eu pego o restante dos dados, tiro fora, treino no restante e prevejo aqui do meio. Então, vou treinando vários modelos e sempre testando nesses dados do meio, até que eu tenha passado por todos os meus dados e guardo essas predições. Seria uma predição não viciada, porque ele não utilizou aquele dado que ele vai testar para fazer a predição. Então, vou fazer o mesmo procedimento que eu fiz anteriormente e eu vou tirar aqui um Y-train predict. Vou executar. Aqui, eu preciso importar o cross-validation predict. Ele fica dentro de from sklearn.modelSelection, import cross-validation predict. E aí, eu vou executar. Vai demorar bastante de novo, a gente vai esperar.

**[03:57]** Então, foi aqui. O meu demorou bastante de novo. Tem um agravante também, que eu estou gravando a minha tela e isso faz com que o meu computador fique um pouquinho mais pesado e ele tenha menos processadores para poder fazer essas contas. Porque, como eu comentei para vocês, dependendo do modelo de machine learning, essa operação pode demorar bastante, pode ser bem complexa. E como o nosso conjunto de dados é bem grande, isso aqui se torna computacionalmente bem difícil. Mas vamos lá. Está feita as previsões. Como é que a gente pode ver agora? Então, o que eu fiz? Eu peguei agora de novo, só que eu peguei o código lá de cima da matriz de confusão destes valores aqui, calculei o Y-predict. Vamos ver como é que isso aqui se comportou. Então, a nossa matriz de confusão agora está bem difícil de ver. Ela tem a mesma lógica que a gente tinha anteriormente. Lembrem, linhas é o valor real, colunas é o que o modelo achou.

**[04:43]** Por cima, dá para ter uma ideia que nas diagonais o modelo está acertando, ou seja, ele está batendo o valor exato com o valor que ele acha que é. Tem alguns casos aqui que está um pouco maior, mas mesmo assim ainda é difícil de ver o comportamento geral do modelo dessa forma. E aqui a gente também tem as estatísticas de precisão e recall para cada classe. Então, reparem, ele tem uma boa precisão. É um modelo que ele está conseguindo distinguir que valor é qual. Eu poderia ver um pouquinho melhor essa matriz de confusão através de um hitmap. Eu vou fazer isso usando seabor.hitmap e eu vou passar aqui o annot igual a true. Então, ficou pequeno. Eu vou só aumentar esse hitmap usando figure, a x igual a plt.subplots.

**[05:30]** O meu fig.size vai ser 25 por 8. E eu vou só dar uma formatada nesse dado usando o .0f. Então, aqui. Agora a gente tem um hitmap melhor. Essa é a nossa matriz de confusão. E olhem, aqui no meio seria a precisão do modelo. Então, o modelo está bem bom. A gente conseguiu já prever que dígito é qual. Esse é o que é chamado o Hello World do mundo do machine learning para classificação de imagens e até para modelos de classificação no geral, que é a gente tentar prever esses dígitos. E reparem que isso já é utilizado em vários algoritmos. Eu tenho meu tablet aqui, que ele tem um reconhecimento de imagem. Tem aplicativos que já fazem esse reconhecimento à mão. Isso é bem tranquilo, bem fácil de fazer com as tecnologias de hoje em dia.

**[06:17]** Então, vou mostrar para vocês agora como é que a gente faz para ter uma visão um pouquinho melhor do desempenho do modelo. Porque por aqui dá para ver que ele está bom. Mas o que a gente teria que focar aqui dentro? Como é que eu sei qual é o ponto de foco para melhorar o desempenho dele? Então, a gente teria uma outra forma de trabalhar essa matriz de confusão, que é tentar extrair os erros dele, calcular percentualmente como é que foi o desempenho por letra e, por ventura no futuro, tentar refinar o modelo ou fazer algum tipo de trabalho em cima disso. Então, como é que eu faço isso? Primeiro, vou começar calculando o percentual de acerto e depois eu vou zerar a minha diagonal, para eu ficar só com o percentual dos outros valores para que eles ressaltem quando eu calculo um mapa de calor. Então, vamos lá. Eu vou chamar aqui de somatório de linhas.

**[07:04]** Vai ser igual à minha matriz de confusão. Eu vou somar no eixo 1, que é as minhas linhas, e eu vou manter as dimensões. E a matriz de confusão normalizada vai ser igual à matriz de confusão dividido pelo somatório. Aí, depois eu venho aqui e vou aplicar uma função do NumPy chamada Fill Diagonal, que eu vou preencher os valores da minha diagonal com zeros e eu vou printar da mesma forma como eu printei anteriormente. Então, ao printar aqui agora, reparem que eu tirei os valores zeros aqui e eu quis ver percentualmente onde é que estão os erros. Não está muito claro, a gente pode ver aqui que tem alguns erros nos números 3, 4, 5, alguns no erro número 8.

**[07:53]** Para ser sincero, o 0, 1 e 2 estão melhores, no meu ponto de vista. Só que assim, como um comportamento geral, esse modelo performou muito bem. A gente já conseguiu utilizar ele, vai fazer alguns erros meio bobos, mas mesmo assim já está com um desempenho legal. Poxa, para números descritos, a mão. Eu colocar a mão, cada pessoa com uma caligrafia diferente. E se vocês começarem a brincar com esse conjunto de dados, vão ver que as caligrafias são bem diferentes entre si. Mesmo assim, a gente conseguiu fazer um modelo inteligente o suficiente para distinguir com 80, 90% de precisão números diferentes. Então, aqui eu espero ter passado os conceitos principais de modelos de classificação multilabel, que são, na grande maioria das vezes, os principais modelos que vocês vão trabalhar. E espero que tenha ficado claro o passo que a gente deu de matriz de confusão de duas dimensões para de N dimensões.

**[08:44]** Que vocês possam ter entendido esse passo aqui. E, de novo, qualquer dúvida em relação a essa aula, deixe nos comentários ou nos fóruns aqui das Emove Academy. Forte abraço e até a próxima aula.

---

← [Métricas de classificação no Python](../m01-modelos-de-classificacao/da22-m01-a07-metricas-de-classificacao-no-python.md) · [Classificação Multilabel](../m01-modelos-de-classificacao/da22-m01-a09-classificacao-multilabel.md) →
