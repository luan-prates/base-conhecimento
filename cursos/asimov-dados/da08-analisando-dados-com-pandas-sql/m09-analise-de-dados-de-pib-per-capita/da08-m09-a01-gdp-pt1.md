---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Análise de dados de PIB per capita"
aula: 1
titulo: "GDP – pt1"
duracao: "09:20"
status: transcrita
conteudo_id: 1581
video_id: "9b12afb1-fc9e-478a-9837-7574a4d13dd8"
temas: []
---

# GDP – pt1

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Análise de dados de PIB per capita](da08-m09-analise-de-dados-de-pib-per-capita.md)

← [Análise de dados da obesidade – pt2](../m08-analise-de-dados-de-obesidade-mundial/da08-m08-a04-analise-de-dados-da-obesidade-pt2.md) · [GDP – pt2](../m09-analise-de-dados-de-pib-per-capita/da08-m09-a02-gdp-pt2.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos à segunda etapa do nosso projeto. Nessa etapa, a gente vai começar a trabalhar com dados da evolução do PIP per capita de diversos países ao longo do século passado, entrando um pouquinho no século atual, aqui em 2011. Então, esses dados aqui, da mesma forma como os anteriores, eles já estavam disponíveis na dataset de vocês. Eu importei ele aqui para o Colab e já executei, e ele tem essa cara. Então, a gente tem aqui alguns países, a gente tem aqui a região na qual esses países fazem parte. Esses dados, como vocês podem perceber, eles foram coletados de 5 em 5 anos, e aqui está a informação do PIP per capita em dólares do país naquela data. Esses dados aqui são anuais. Então, se a gente pegasse toda a receita do país no ano e dividisse pela população, seria o equivalente ao que cada pessoa no país teria disponível.

**[00:53]** Enfim. Então, o primeiro ponto que a gente vai trabalhar aqui seria, da mesma forma como o dado anterior, é a gente limpar esse conjunto de dados. A gente dar uma trabalhada e conseguir organizar para que a gente consiga utilizar melhor ele no futuro para responder as próximas questões. Então, tem dois dados aqui que são muito importantes, que eu vou mostrar para vocês, que muito provavelmente vão estar com problemas. É o dado year. Então, eu vou selecionar a coluna year. Eu vou mostrar para vocês que aqui embaixo, o Pandas nos diz que esse aqui é um Detype Object. Então, provavelmente esse dado aqui é do tipo String. Eu posso fazer isso aqui, acessando o primeiro elemento. Reparem que a gente tem uma aspas simples aqui no canto. Isso aqui já indica que é uma String. Mas, por via das dúvidas, eu poderia perguntar o type e ele retornaria String.

**[01:40]** Então, isso aqui precisa ser tratado para que a gente consiga trabalhar com esse dado. Especificamente nesse caso, existem muitas formas de a gente poder trabalhar com dado de texto, limpar e trabalhar com esses dados. Mas, nesse caso aqui, a gente só está interessado no year aqui no final. Então, essa operação aqui é relativamente mais simples. E eu vou utilizar um conceito que eu já utilizei na última aula para poder limpar, que é o split. Então, caso vocês não lembrem, eu vou tentar recapitular um pouco a ideia, mas uma explicação mais aprofundada tem na aula anterior. Então, aqui eu vou utilizar o método .apply e vou aplicar a cada elemento aqui dentro uma função, que ele vai ser uma função, e aplica o split. Só que, nesse caso, eu quero que ele faça um corte na barra.

**[02:31]** E isso aqui retorna uma lista, se vocês lembrarem. Vai ser uma lista contendo 1, 1 e 1901, 1901. Então, nesse caso, eu me interesso apenas pelo último elemento dessa lista. Então, dei aqui o "-1", e por final, eu vou aplicar o inteiro. Então, ficou uma operação um pouco extensa aqui, ficou muitas parênteses. Mas, nesse caso, reparem, primeiro eu comecei fazendo o split, peguei o último elemento da lista, e no final, converti tudo em inteiro. Se eu faço isso, isso me retorna uma series onde todos os valores agora são números. Então, eu simplesmente vou subscrever a coluna ir, vou executar, e está feita a limpeza para essa coluna.

**[03:20]** A próxima parte do nosso processo de limpeza dos dados seria a gente trabalhar com a coluna GDP per people. O problema disso é que não está evidente agora. Eu levei até um certo tempinho tentando entender o problema que estava acontecendo. Mas essa coluna aqui, o nome dela não é exatamente o que está aparecendo aqui. Se a gente tentar acessar a coluna simplesmente copiando esse valor aqui e colando aqui, a gente recebe um QError. Se a gente tentar entender o porquê, a gente pode digitar aqui o .columns para ver qual é a string que realmente está lá. E vocês vão perceber que tem um espaço antes e depois. Isso aqui é um problema que eventualmente acontece com dados que a gente pega da internet ou algo do tipo, que muitas vezes o processo de leitura, o pd.reads.sv, ele não lê da forma mais adequada.

**[04:12]** Então, a gente precisaria selecionar colocando esses espaços anteriormente para conseguir trabalhar com dados. E colocando o valor aqui, usando o método .lock, vocês vão perceber que também as nossas strings também possuem esse valor antes e depois. Então, da mesma forma que a gente havia feito anteriormente para o ir, a gente vai ter que fazer um tratamento aqui para levar isso aqui em consideração. Então, a estratégia que eu vou usar aqui vai ser utilizar o split. Vou colocar um... Abrir e fechar parênteses com esse espaço. Aqui a gente retorna três valores. Eu poderia não passar o parâmetro. E reparem que o resultado, ele muda.

**[04:58]** Nesse caso, ele entende e simplesmente toca fora aqueles valores e recebe uma lista com apenas um valor. Então, vou usar esse método aqui, pegar o valor zero, vou com ele na mão. Se eu tentar converter isso aqui em float, a gente tem uma conversão limpa e o processo de leitura teria funcionado corretamente. Então, se eu tentar aplicar essa lógica que eu criei aqui utilizando um apply, vocês vão perceber que, infelizmente, a gente não vai conseguir também limpar o nosso dado. Eu vou criar uma outra coluna aqui para não subscrever a coluna antiga. Vou digitar aqui... Opa, gdpp. Vou colocar aquele espaço que tinha, vou dar um ponto apply, vou digitar um lambda x e vou trocar esse valor aqui, essa seleção aqui.

**[05:51]** Isso aqui representa o nosso x. Então, se quiserem dar uma entendida na função, dei um pause para entender um pouco melhor o conceito dela. Faltou um parênteses aqui no final, mas eu peguei basicamente a lógica que eu criei anteriormente e tentei aplicar aqui dentro. É a lógica dessa célula de cima aqui, escrita numa forma de lambda. Vou dar um enter. Vocês vão reparar que a gente tem um outro tipo de problema aqui. Eu vou só fazer uma alteração, eu não vou subscrever esse valor aqui ainda, eu vou seguir apenas executando essa célula aqui cruamente para ver se a gente consegue chegar numa series limpa. Então, aqui ele está dizendo que ele não conseguiu converter isso aqui float. O que isso aqui significa? Ele está com um problema para tentar trabalhar com esses dados que possuem vírgula.

**[06:41]** Ou seja, à medida que os anos forem passando, os países foram saindo da casa das centenas de dólares por indivíduo para a casa de milhares de dólares, eventualmente dezenas de milhares, centenas de milhares. Na notação norte-americana, esses valores são separados, os milhares são separados com vírgula. E o Python não consegue entender isso na hora de fazer uma conversão float. Então, a gente também precisa tratar isso. Eu vou criar uma outra célula aqui agora. Vou colocar esse valor e vou mostrar para vocês a estratégia que eu vou utilizar para tratar esse caso. Então, as strings também possuem uma função chamada replace, onde a gente consegue internamente na string substituir um valor por outro. Nesse caso, a gente precisa de dois parâmetros.

**[07:28]** O primeiro parâmetro é o valor que eu quero substituir e o segundo parâmetro é pelo quê. Então, nesse caso, eu vou substituir uma vírgula por nada. Ao executar isso aqui, a gente tem a mesma string sem aquela vírgula. Então, é esse conceito que eu vou utilizar na hora de fazer a limpeza desse dado aqui dentro. Para isso, eu precisaria, logo após eu ficar com a string, e antes de fazer a conversão, ou seja, dentro da função float, eu vou passar esse replace com vírgula e aqui um valor aberto. E vocês podem me perguntar, mas o que aconteceria se não existisse uma vírgula? Daria um erro? Vou fazer esse exemplo aqui agora, vou executar sem vírgula e reparem que caso não haja o valor, ele simplesmente não faz nada.

**[08:17]** Então, isso aqui é uma vantagem, porque a gente pode, nos valores que não tem vírgula, ele não faz nada e nos valores que tem vírgula, ele vai substituir. Então, essa aqui é a lógica que a gente vai usar para poder fazer a limpeza dos dados. Então, ao executar, agora a gente conseguiu uma coluna series com valores floats limpos, que eu posso simplesmente vir aqui, descomentar essa linha de cima, no meu caso, eu estou utilizando o alt, o alt barra. Eu acredito que cada string operacional vai ter uma configuração diferente, talvez no Windows seja ctrl, ctrl barra. Aqui no Mac é command barra, na verdade. E eu vou executar essa célula. Então, reparem que agora a gente não obteve nenhum erro. E para finalizar, eu posso simplesmente deletar essa coluna aqui, que ela não me interessa mais.

**[09:04]** E a gente ficou com um conjunto de dados limpo, onde a gente tem inteiros nos anos e o GDP aqui a gente tem um float. A partir daqui, a gente pode começar a fazer as nossas operações.

---

← [Análise de dados da obesidade – pt2](../m08-analise-de-dados-de-obesidade-mundial/da08-m08-a04-analise-de-dados-da-obesidade-pt2.md) · [GDP – pt2](../m09-analise-de-dados-de-pib-per-capita/da08-m09-a02-gdp-pt2.md) →
