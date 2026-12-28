---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Modelos de classificação"
aula: 6
titulo: "Métricas essenciais para modelos de classificação"
duracao: "08:50"
status: transcrita
conteudo_id: 1435
video_id: "f0e41e17-205b-4f65-b313-5ff97c5197c0"
temas: []
---

# Métricas essenciais para modelos de classificação

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Modelos de classificação](da22-m01-modelos-de-classificacao.md)

← [Medindo a acurácia de um modelo binário](../m01-modelos-de-classificacao/da22-m01-a05-medindo-a-acuracia-de-um-modelo-binario.md) · [Métricas de classificação no Python](../m01-modelos-de-classificacao/da22-m01-a07-metricas-de-classificacao-no-python.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Então, para começarmos a discutir a qualidade de um modelo de classificação, eu optei por começar por um modelo binário, porque eu acho que fica mais fácil explicar os conceitos de uma matriz de confusão, de acurácia e de uns outros terminhos que eu vou explicar para vocês agora. Existe uma forma muito básica de medir a qualidade de um modelo de classificação, que é a chamada matriz de confusão. Então, imaginem o seguinte, a gente vai criar uma grande matriz que vai conter aqui todas as previsões que o nosso modelo fez. Essa matriz vai ter para um modelo binário, então esse formato aqui é especificamente para binário, vocês vão entender com mais calma isso depois, quando a gente começar a ver modelos que não são necessariamente binários, mas podem prever N classes.

**[00:47]** E aqui a gente vai fazer o seguinte, nas linhas eu vou prever, eu vou colocar os valores reais que o nosso modelo deveria ter colocado, e nas colunas eu vou colocar os valores previstos. Então, por exemplo, vamos começar a popular esse nosso gráfico aqui com algumas ideias. Vamos supor que o nosso modelo preveja que este número aqui, que a gente sabe que é falso, ele não é 5, ele preveja como falso. Então, ele cairia nesse primeiro quadrante aqui, esse canto superior esquerdo. O modelo diz que não é e realmente não é. Aqui poderiam ter números, por exemplo, como 6, como 1, como 4, como 3, todos os valores que o nosso modelo achou que não é e realmente não são. Tudo que está aqui, a gente vai chamar de true negative, ou negativo verdadeiro.

**[01:40]** Seriam tudo que o nosso modelo achou que é negativo e realmente é negativo. Isso aqui é uma informação bem importante para a gente cuidar, porque ele no futuro ainda vai servir para a gente destacar e conseguir entender que tipo de erro o nosso modelo está fazendo e se é problemático para o nosso problema ou não. Podem haver alguns casos de valores que são 5 e o nosso modelo achou que é falso. Por exemplo, esses valores aqui, se o nosso modelo achar que eles não são 5, a gente está vendo que eles são. Por isso que eles estão nesse quadrante aqui, onde a gente tem o true aqui na esquerda. Só que o nosso modelo achou que não são. Todos os valores que estão aqui são chamados de falso negativo. Por quê? Porque o nosso modelo achou que não é negativo, só que na verdade são.

**[02:27]** Por isso o termo falso. A gente também poderia ter alguns casos aqui onde o meu modelo está achando que tem alguns números que são 5, que não são. Por exemplo, vamos supor que ele olhe por algum motivo esse 6 aqui, que eu desenhei aqui no canto superior direito, ou esse 3 e esse 1, e ele diga, ah, isso aqui é 5. A gente está vendo aqui que não é 5. Então, isso aqui levaria o nome de falso positivo. Ou seja, o modelo achou que é positivo, na verdade não é. E aqui a gente teria uns 5, onde o modelo achou que é 5, realmente é 5. Então, aqui a gente teria os true positivos. Então, tudo isso aqui é importante, porque essa matriz de confusão vai permitir que a gente calcule muitas estatísticas sobre o nosso modelo.

**[03:13]** Se eu somar todo mundo aqui, a quantidade dos valores que estão nessa linha, eu vou ter a quantidade total de 5, por exemplo. Se eu somar os valores que estão aqui, eu tenho também a quantidade total de não 5. Vocês devem ter ouvido falar bastante desses termos true positive, ou falso positivo, ou falso negativo, agora que a gente começou a discutir, agora nos últimos dois anos com a COVID, a gente estava dizendo que tal teste tem um alto índice de falso positivo ou falso negativo. É exatamente esse conceito aqui, ele deriva disso aqui. É um modelo que ele apontou algum resultado positivo ou negativo, quando na verdade o resultado é diferente. Ele deriva disso aqui.

**[03:59]** Inclusive, esses tipos de testes, eles podem ser avaliados do ponto de vista da ótica de uma matriz de confusão e com os mesmos conceitos que a gente usa para avaliar classificadores binários. Então, voltando aqui, a gente também pode calcular essas métricas que eu comentei com vocês anteriormente. A gente falou da curácea, né? A curácea também pode ser vista como a precisão. O que é a precisão do modelo? É todos os acertos que ele fez, dividido por todas as tentativas que ele fez. Então, se ele tentou 20 vezes e acertou 15 dessas 20, a precisão do modelo vai ser 15 dividido por 20. Vai dar um percentual aqui. Olhando desse ponto de vista, a gente pode, inclusive, pegar e descrever a precisão, que eu vou chamar aqui de P, como sendo os true positives, ou seja, esses valores aqui, dividido pelo somatório dos true positives mais false positives.

**[04:57]** Porque, percebam, tudo isso aqui foi o que o meu modelo disse que era verdadeiro. Então, essa aqui seria a precisão dele. Então, gravem essa medida de precisão, porque ela é muito importante. A gente vai ter uma outra medida, que é a chamada recall. O recall nada mais é do que os true positives divididos pelos true positives mais false negatives. Ou seja, é os valores que ele acertou, divididos por todos que haviam para acertar. Quantos ele deixou de fora dados que ele tinha que acertar. Então, aqui, o primeiro valor, ele está dizendo, ele achou que eram tantos, mas, na verdade, ele deixou de fora muitos outros eventos. O recall é o contrário, é ele acertou tantos dados de todos esses que teriam para ser acertado.

**[05:45]** E aí, vocês podem me perguntar, o que é melhor, precisão ou recall em um modelo? E isso, vocês vão ter que ter as respostas, porque vai variar de acordo com o tipo de problema de vocês. Por exemplo, se eu estivesse criando um modelo para o mercado financeiro, eu acho que mais importante seria a precisão do meu modelo do que o recall. Vamos supor que eu crie um modelo onde eu diga quando o preço do mercado vai subir ou vai cair. Para mim, não interessa tanto se ele deixou passar algumas operações, ou ele não conseguiu ler que o mercado iria subir em algum momento ou cair em outro momento. Mas o mais importante é que quando ele diga que vai subir, ou seja, quando ele deu algum chute, a precisão dele seja alta, porque ele acerte a maior parte dessas vezes. Porque esse tipo de erro, quando eu entro no mercado e eu erro, é mais caro.

**[06:34]** Eu ficar de fora de uma operação que subiu, tudo bem, não tem problema. Agora, quando eu entrei no mercado financeiro, eu espero que o mercado suba. Então, esse é um exemplo onde a precisão é mais importante. Tem outros problemas que é muito mais importante que vocês peguem todos os valores que realmente estão. E isso vai variar de caso a caso. E uma última métrica que a gente teria seria o que a gente chama de F1 score. O F1 score é calculado como sendo duas vezes a precisão vezes o recall dividido pelo somatório da precisão mais o recall. Essa aqui é a equaçãozinha do F1 score. Essa aqui embaixo. Por que vocês devem estar pensando, o que é isso aqui?

**[07:22]** Isso aqui é, matematicamente, o que a gente chama de uma média harmônica. A média harmônica é muito usada em vestibulares quando a gente quer penalizar pessoas que tiveram resultados muito disparelhos entre as médias. Então, se eu tenho um valor que está muito mais alto e outro que está muito mais baixo, é preferível eu ter um modelo que seja equilibrado tanto na precisão quanto no recall do ponto de vista do F1 score. Por isso que ele tende a dar pontuações maiores para modelos que têm esses dois valores equilibrados, precisão e recall, em detrimento de algum que tenha a precisão altíssima mas o recall muito baixo. Então, essas aqui são três métricas muito importantes que derivam aqui da nossa matriz de confusão. Eu vou mostrar como vocês vão calcular a precisão, recall, F1 score aqui no Python e como é que a gente pode visualizar uma matriz de confusão e como ela se adapta quando a gente tem mais classes do que simplesmente essas duas do nosso modelo.

**[08:21]** Mas essa aula aqui é bem importante, eu espero que tenha ficado claro. Qualquer dúvida, deixem no comentário, assistam ela de novo, porque ela é ponto de partida, eu acho que ela é a mais importante desse curso aqui de modelos de classificação, porque ela elucida bem todos esses conceitos. Então, garantam que tenham entendido bem ela. Qualquer dúvida, entrem em contato comigo. Então, próxima aula eu vou mostrar como construir tudo isso aqui no Python.

---

← [Medindo a acurácia de um modelo binário](../m01-modelos-de-classificacao/da22-m01-a05-medindo-a-acuracia-de-um-modelo-binario.md) · [Métricas de classificação no Python](../m01-modelos-de-classificacao/da22-m01-a07-metricas-de-classificacao-no-python.md) →
