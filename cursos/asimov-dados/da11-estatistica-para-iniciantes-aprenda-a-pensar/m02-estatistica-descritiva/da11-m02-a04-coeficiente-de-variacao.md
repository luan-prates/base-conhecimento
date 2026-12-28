---
tipo: aula
curso: "Analista de Dados"
disciplina: "Estatística para iniciantes - aprenda a pensar como um analista"
modulo: "Estatística descritiva"
aula: 4
titulo: "Coeficiente de Variação"
duracao: "05:35"
status: transcrita
conteudo_id: 71479
video_id: "1d6bfd39-328a-4327-84e4-7d173ac3af7b"
temas: []
---

# Coeficiente de Variação

[Analista de Dados](../../00-analista-de-dados.md) › [Estatística para iniciantes - aprenda a pensar como um analista](../da11-estatistica-para-iniciantes-aprenda-a-pensar.md) › [Estatística descritiva](da11-m02-estatistica-descritiva.md)

← [Erro-padrão](../m02-estatistica-descritiva/da11-m02-a03-erro-padrao.md) · [Medidas separatrizes e Boxplot](../m02-estatistica-descritiva/da11-m02-a05-medidas-separatrizes-e-boxplot.md) →

Material: <https://drive.google.com/file/d/1H0YGtej01-XPKnGZt8DFZ7jtWqGGgV3l/view?usp=sharing>

## Transcrição

**[00:00]** Então, pessoal, uma última medida de dispersão que eu quero abordar aqui com vocês é o coeficiente de variação, ou CV. Ele é um pouquinho diferente das outras medidas que a gente já viu, como amplitude, variância ou desvio padrão. Porque enquanto essas medidas nos mostram o quanto os dados variam em relação à média em valor absoluto, ou seja, na mesma unidade, na mesma escala da variável que a gente está analisando, o coeficiente de variação faz outra coisa. Ele nos mostra o quanto teve de variabilidade em relação à média, mas com uma variabilidade relativa. O CV vai ser calculado dividindo o desvio padrão, que é sigma, pela média da amostra, que é o x barra. Ele vai ser um valor entre 0 e 1. Quanto mais próximo de 1, mais variabilidade a gente tem nos dados. Geralmente, ele ainda é multiplicado por 100 para a gente obter ele em forma de porcentagem. Tá, mas por que ele é importante? Porque medidas absolutas de variabilidade, como o desvio padrão, funcionam muito bem para comparar variáveis que são, de fato, comparáveis entre si.

**[00:51]** E com isso, eu quero dizer variáveis que têm a mesma escala, que têm a mesma unidade, ou que têm uma média muito parecida. Só que quando você começa a comparar a variabilidade de variáveis que têm uma média diferente uma da outra, uma escala diferente uma da outra, ou então uma unidade diferente uma da outra, começa a perder o sentido. E essas medidas absolutas podem te enganar sobre o quanto, de fato, os dados têm de variabilidade. Por exemplo, duas variáveis podem ter exatamente o mesmo desvio padrão, mas um deles pode ser proporcionalmente mais ou menos impactante que o outro, dependendo de quanto é a média de cada variável. Então, se eu tenho um desvio padrão de 5 quando a média é 10, isso representa uma variabilidade muito grande, porque é 50% da média. Agora, se eu tenho um desvio padrão de 5 quando a média é 100, ele é praticamente irrelevante. Então, o interessante do coeficiente de variação é que, por ser uma medida relativa expressa em porcentagem, ele nos permite comparar variáveis que estão em escalas diferentes e também em unidades diferentes, coisa que o desvio padrão não nos permite fazer.

**[01:47]** Por exemplo, no contexto dos nossos dados, você não poderia comparar o desvio padrão do consumo em quilômetro por litro dos veículos com o desvio padrão do preço deles para saber qual varia mais. Porque mesmo que a variável de preço dos veículos tenha um desvio padrão de 5 ou 10 mil reais e a variável de consumo em quilômetros por litro tem um desvio padrão de consumo de 2.5 quilômetros por litro, isso não quer dizer que o preço varia mais que o consumo. Não tem como saber isso porque eles estão em escalas completamente diferentes e em unidades diferentes também. Então, essa comparação direta entre eles não faz sentido. Mas, como o coeficiente de variação normaliza a variabilidade em relação à média, dividindo o desvio padrão pela média e também cortando as unidades de cada um, ele nos permite fazer essa comparação direta. Infelizmente, não existe uma função pronta para calcular o desvio padrão no Python, mas a gente consegue extrair ele usando uma linha só de funções do Pandas.

**[02:35]** E para mais de uma variável ao mesmo tempo, inclusive. Então, para extrair ele, a gente pode fazer o seguinte. A gente vai pegar os dados. A gente vai agrupar eles por alguma variável qualitativa. Então, pode ser um modelo. Então, a gente vai analisar cada modelo de carro. A gente vai pegar e vai criar aqui uma dupla colchetes. Vai botar preço de venda vírgula consumo Km por litro. Aí a gente vai usar a função apply lambda x. E a gente vai dizer que x.std de standard deviation dividido por x.min.

**[03:25]** Isso aqui multiplicado, cadê o asterisco aqui, por 100. Então, o que eu fiz aqui foi agrupar os dados de acordo com o modelo dos carros. E aí eu peguei as variáveis preço de venda e consumo Km por litro. E aí eu usei a função apply lambda para que, para cada valor de x nessas duas variáveis, eu calculasse o desvio padrão, que é o std aqui. Depois calculasse a média, dividisse um pelo outro e multiplicasse por 100, que é exatamente o que a fórmula do coeficiente de variação nos pede. Então, agora eu vou rodar isso aqui. Então, aqui como saída, a gente tem o coeficiente de variação para essas duas variáveis, preço de venda e consumo em Km por litro, para cada um dos modelos de carros que a gente tem nos nossos dados. E aí é possível a gente fazer uma análise interna dentro de cada modelo.

**[04:12]** Então, aqui, por exemplo, o modelo Civic, os veículos que pertencem a esse modelo, eles tiveram aqui, em média, 11% de variação em relação à média no preço de venda e 15% de variação em relação à média no consumo Km por litro. Então, a gente pode dizer que para os modelos de carro do tipo Civic, o consumo por litro dos veículos tende a variar mais que o preço de venda. E a gente também pode fazer uma análise externa, comparando diferentes modelos. Então, a gente pode ver aqui que, por exemplo, o Civic comparado com o Fiesta, o Fiesta teve uma variabilidade no preço de venda maior do que o Civic. E a gente pode, inclusive, comparar variáveis diferentes. Então, a gente pode dizer que o preço de venda do Civic variou menos de acordo com o coeficiente de variação. Então, ele teve uma variação de 11%, enquanto o Fiesta teve uma variação no consumo em Km por litro de quase 30%.

**[05:01]** Então, a gente pode fazer essas comparações. E aqui, claro, esses valores estão em porcentagem. Então, a gente pode fazer uma comparação tanto interna, comparando as variáveis diferentes para o mesmo modelo, ou uma comparação externa, fazendo uma comparação entre modelos diferentes para a mesma variável ou para variáveis diferentes. E o coeficiente de variação nos permite fazer isso. Então, em resumo, o desvio padrão vai te dizer o quanto os dados variam em média em relação à média aritmética. Já o CV, o coeficiente de variação, vai te dizer o quão grande é essa variação em porcentagem ou não, dependendo de como você multiplica a fórmula, em comparação à média.

---

← [Erro-padrão](../m02-estatistica-descritiva/da11-m02-a03-erro-padrao.md) · [Medidas separatrizes e Boxplot](../m02-estatistica-descritiva/da11-m02-a05-medidas-separatrizes-e-boxplot.md) →
