---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Índices filtros e groupby"
aula: 4
titulo: "Tratamento de dados ausentes"
duracao: "06:18"
status: transcrita
conteudo_id: 1602
video_id: "ef88fde5-d717-4eea-9dac-8f7a4b489899"
temas: []
---

# Tratamento de dados ausentes

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Índices filtros e groupby](da08-m04-indices-filtros-e-groupby.md)

← [Índices multiníveis](../m04-indices-filtros-e-groupby/da08-m04-a03-indices-multiniveis.md) · [Groupby](../m04-indices-filtros-e-groupby/da08-m04-a05-groupby.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Uma questão muito importante que vocês vão precisar lidar quando estiverem trabalhando com dados no Python, em qualquer ferramenta, é saber lidar, o que fazer ou manipular dados ausentes. Então, imagine que, por exemplo, vocês capturaram dados de uma grande pesquisa, algum censo populacional, por exemplo, e nem todas as informações estavam disponíveis. A gente nem sempre vai ter acesso a todos os dados. É importante que ao puxar informações desse censo dentro do Python, a gente consiga traçar estratégias ou ter ferramentas que nos auxiliem a como lidar com esse tipo de questão. Então, é isso que eu quero ensinar nessa aula. Então, para isso, eu vou fazer um import de novo aqui do pandas e do numpy e eu vou criar um DataFrame bem simples, que vai ter algumas informações ausentes. Para isso, eu vou utilizar um método numpy, que é o np.nan, e olha a cara desse DataFrame.

**[00:49]** Vamos supor que a gente tenha aqui valores coletados de uma coluna A, B e C, linha 1, 2 e 3, só que algumas informações aqui foram perdidas por algum motivo. Não tenho, não consegui coletar, o sensor quebrou, a pessoa não estava presente no momento. Tem infinitas razões do porquê e como essas coisas acontecem na prática, mas a gente tem que saber lidar com isso. Então, o pandas nos dispõe de algumas ferramentas para conseguir ou tirar fora, ou ter um certo nível de quando tirar fora, ou mesmo preencher esse valor com outras coisas. E o primeiro deles que eu quero apresentar é o dropNa. Então, vamos lá. O dropNa é um método que ele vai jogar fora, ou seja, drop em inglês, Na de Na, que é o que a gente tem. Ele vai jogar fora linhas ou colunas que de alguma forma possuem valores ausentes.

**[01:34]** E lembrem, isso aqui é uma função de pandas, então se eu executar e tiver retorno, é porque a função original, o DataFrame original, aliás, foi preservado, como é o caso daqui. Reparem o que ele fez. Ele jogou fora o índice 1 e o índice 2, porque ele viu que existia algum tipo de Na nesses casos. E aqui, por padrão, se eu der um Shift Tab, ele vai me dizer no Axis dele, no eixo, que ele está avaliando o que seria o eixo 0, ou seja, aqui ele até me diz, eixo 0 é índex, 1 é coluna. O que ele quer dizer com isso? Que aqui ele está jogando fora as linhas. Eu poderia vir aqui e aplicar para ele que eu quero Axis igual a 1. Então, tudo que for coluna que contém algum valor com Na, ele joga fora. E o resultado seria diferente aqui. Esse aqui de cima é o resultado contendo cortes nas linhas e aqui a gente vai fazer cortes nas colunas.

**[02:25]** Então, esse é um dos parâmetros que essa função tem. E ela tem um outro parâmetro que é bem interessante, que é o chamado de Trash. O Trash seria um Threshold, ou seja, qual que é um limite que a gente teria que ter de números ausentes para ele decidir que vai descartar aquela coluna. Ou aquela linha. Eu poderia vir aqui, passar esse parâmetro, ou seja, eu quero que o meu Trash seja igual a, por exemplo, 2. Então, sempre que ele encontrar dois ou mais valores ausentes, aí sim ele vai descartar. Aqui eu passei alguma coisa errada, o Trash tem H, eu vou resetar. E reparem que a coluna A ficou porque ele está abaixo do limite de tolerância dele. Ele permitiu que ela se mantivesse. Então, esse método aqui é super útil para a gente decidir descartar quando a gente percebe que, por algum motivo, esse conjunto de dados, sem aquela informação, a gente não teria como trabalhar.

**[03:15]** Guardem isso. E, claro, a gente tem um outro parâmetro importante, que acho que praticamente todas as funções vão ter, que é o Inplace, que você já conhece. Beleza, um outro método importante aqui, tratamento de dados, é o que a gente chama de Fillnum. Ou seja, preencher dados com num. Nesse caso, eu poderia preencher com qualquer coisa. Em geral, com dados numéricos, existem muitas estratégias diferentes, mas eu poderia simplesmente preencher com um valor zerado. Aqui, eu quero que sempre que ele encontrar algum Na, ele troque por zero. E olha o que acontece aqui. Eu poderia preencher com alguma String, por exemplo, vou botar aqui Conteúdo, e ele preencheu com uma Stringzinha aqui. Então, o Fillna é uma forma que a gente tem de dizer para o Pandas como que eu quero que ele preencha aqueles valores para que eu possa seguir trabalhando com ele, mas que ele não atrapalhe as minhas operações.

**[04:02]** Eu teria uma outra forma importante também, que seria definir com a média. Tem alguns tipos de estudo que é bem importante que a gente consiga substituir o valor aqui com a média dos outros valores para que ele não prejudique a distribuição amostral desses dados. Então, eu poderia pegar minha coluna A aqui, por exemplo, e eu vou dar um Fillna nela e aplicar o valor médio de todos os valores que ele encontrou. Então, aqui eu poderia passar um Value, e uma função importante do Pandas que eu ainda não mostrei é que a gente poderia fazer operações aritméticas nas minhas Series ou nas minhas colunas, aplicando um ponto aqui, dando um ponto Sum, ele soma os valores. Ou eu poderia utilizar um ponto Min, fazer a média dos valores. Se eu tento fazer dessa forma, ele já descartou ali aquele valor, ele não considerou, e ele fez a média entre 1 e 2.

**[04:48]** E eu poderia vir aqui e substituir esse valor pela média, que é o que eu faria nesse caso. Então, reparem o que a gente tem ali. E os últimos dois métodos que eu gosto muito, eu como trabalhei durante muito tempo com o mercado financeiro, esses são métodos essenciais quando a gente trabalha com Séries temporais, ou seja, conjuntos de dados onde o índice é tempo. Isso serve para Séries financeiras, por exemplo. É o método Forward Fill, ou seja, eu vou preencher o valor, que não tem None, com o último valor observável. Então, aqui eu poderia usar o método FFill do Pandas. Se eu executo ele, olha o que acontece. Esse aqui é o meu conjunto de dados original, e eu preenchi os valores com a última observação que eu tinha logo acima. Então, ele pegou o 5 e colocou aqui, pegou o 5 e colocou aqui, e aqui ele vai colocar o 2.

**[05:36]** Aqui ele vai manter igual, porque ele não teve Ninguém. Esse método aqui é super útil, porque para Séries temporais, imagina que a gente está falando em coleta de informações, ou calculando, por exemplo, o PIB de algum país, e eu não tenho o PIB do país novo, por exemplo. Eu poderia simplesmente pegar o do ano anterior e extrapolar para, de alguma forma, conseguir lidar com essa informação. Ou mesmo estou pegando as Séries históricas de cotação de ações, e eu não tive nenhuma negociação no dia de hoje. Eu poderia só replicar a cotação do dia anterior. No dado original eu teria um None, mas eu poderia jogar alguma informação ali. E eu também tenho um outro método aqui, que aqui não vai funcionar muito bem, que é o chamado Back Fill. Vou fazer o inverso. Eu pego a primeira observação, que é mais de baixo, e jogo para os anteriores. Então, tudo vai variar de acordo com o caso de vocês.

---

← [Índices multiníveis](../m04-indices-filtros-e-groupby/da08-m04-a03-indices-multiniveis.md) · [Groupby](../m04-indices-filtros-e-groupby/da08-m04-a05-groupby.md) →
