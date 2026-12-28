---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Índices filtros e groupby"
aula: 3
titulo: "Índices multiníveis"
duracao: "05:07"
status: transcrita
conteudo_id: 1608
video_id: "00fa4974-f14b-4e1f-90ed-88211ccdff21"
temas: []
---

# Índices multiníveis

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Índices filtros e groupby](da08-m04-indices-filtros-e-groupby.md)

← [Operações com índices](../m04-indices-filtros-e-groupby/da08-m04-a02-operacoes-com-indices.md) · [Tratamento de dados ausentes](../m04-indices-filtros-e-groupby/da08-m04-a04-tratamento-de-dados-ausentes.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Agora eu vou entrar em hierarquia de índices e índices múltiplos. Para isso, eu vou copiar um conjunto de dados que eu deixei na apostila para vocês. Eu criei aqui uma lista contendo duas strings repetidas três vezes cada uma delas e um conjunto de números, uma sequência 1, 2, 3 e 1, 2, 3. Cada uma colocada dentro do inside e outside, são duas variáveis. E aqui eu fiz uma lista onde eu zippo junto essas duas informações. Na hora que acontece, se eu ver aqui esse índice hierarquia, eu tenho uma tupla contendo um par, ele olha e juntou cada um deles aqui e criou uma listinha para mim. É isso que o método zipp faz, ele encaixa as duas listas e nos dá uma tupla formada dessa forma. Para que serve isso? Porque eu vou utilizar um método do pandas para criar um elemento chamado multiíndex.

**[00:46]** Então, vai acontecer em alguns cenários um pouco mais raros que vocês tenham índices múltiplos. Se vocês voltarem no exemplo que eu dei na primeira sessão onde eu apresento aquele nosso projetinho de análise de dados, tem alguns momentos que eu pego ele e eu faço uma operação de agrupamento por dois elementos ao mesmo tempo. Naquelas condições, se vocês lembrarem, vão aparecer índices múltiplos. O que é isso? Vou mostrar na prática como é que fica a cara de um DataFrame criado a partir disso. Primeiro, eu vou mostrar como é que ficaria esse índice múltiplo que foi criado aqui. Nada mais é do que uma outra forma de dispor essa lista de tuplas, que é o que a gente tem aqui. Só que eu poderia, através do pandas, criar um DataFrame. Aqui eu vou utilizar um método numérico aleatório para criar uma DataFrame com seis linhas e duas colunas. E eles vão ter... O índice vai ser esse índice múltiplo que eu estou criando aqui com duas colunas A e B.

**[01:37]** Olha o que acontece. É isso que eu tenho. Eu tenho duas camadas de índices. Isso aqui poderia ser, tranquilamente, alguma análise que alguém fez sobre, por exemplo, quanto que gasta dentro do meu supermercado mulheres, que poderiam ser esse índice de fora, em cada uma das minhas filiais. Isso seria um exemplo bem simples, mas existem outras infinitas aplicações, eu acho que vocês conseguem pensar em algumas, onde se faz sentido a gente ter duas camadas de índice. Então é por isso que o pandas permite que a gente crie esse índice com muitas camadas. Eu uso raramente isso, para ser sincero, mas já me aconteceu de usar. Tem projetos que eu fiquei trabalhando diretamente com isso. Então é uma ferramenta que eu acho que é bom que fique na cabeça de vocês para vocês não tomarem um susto quando virem isso na prática em outro momento. E aqui, como é que eu faço para trabalhar com isso? Eu poderia utilizar o lock para colocar alguma seleção em algum dos elementos.

**[02:25]** Então reparem, eu selecionei o G1 aqui e o retorno foi um DataFrame só com essa parte de cima, que é onde há um G1. Só que se eu colocar um 1, ele dá um problema, porque por padrão ele olha apenas o primeiro índice, ele não vai olhar para esse segundo. Então a forma que eu tenho de fazer isso é, primeiro eu preciso passar qual é o elemento do meu índice 1, vamos colocar aqui um G1, para depois eu poder passar o elemento de índice 2. Um detalhe importante que eu acho que algumas pessoas também esquecem no Python às vezes é, quando eu faço isso aqui, eu simplesmente rodo e eu tenho esse DataFrame como resposta, tudo isso aqui é a mesma coisa que esse DataFrame aqui, isso é meio óbvio. Mas o que significa isso? Que eu posso a partir daqui começar a utilizar ponto e puxar método de DataFrame, eu começar a fazer coisas a partir daqui.

**[03:11]** Por isso que a gente faz esse lock aqui, porque eu quero aplicar um lock 1 nesse DataFrame aqui. E o lock 1, quer dizer, se o lock 1 fazia sentido quando a gente aplicava lá em cima em DataFrames normais, um DataFrame que foi criado como uma resposta de uma seleção dessa também faria naturalmente. Um detalhe importante também, eu poderia vir aqui procurar pelo índex, retorno esse multiíndex e eu posso procurar quais são os names deles. E ele me retorna um valor aqui, FrozenList, ele não tem nome. Por isso que até alguns DataFrames, quando vocês vão perceber, não tem nome apresentado aqui em cima, é só índex. Mas eu poderia vir aqui e definir esse nome, por exemplo, como sendo grupo e número. E aí se eu perguntar de novo, se eu vi o DataFrame de novo, eu tenho essa cara, grupo e número, que é diferente do que eu tinha aqui em cima.

**[03:58]** Só que é caso vocês queiram acessar os DataFrames de vocês, os índices, utilizando essa nomenclatura. E aí, por fim, tem uma funçãozinha que vai nos ajudar a lidar com isso, que é a função xs, que é uma função, um método aqui, que vai permitir que a gente faça cortes e operações semelhantes ao que estava sendo feito utilizando o lock. Com uma única diferença. O xs, que é essa seleção em índices múltiplos, permite que eu acesse esse segundo índice aqui, esse segundo nível, desde que eu especifique aqui que nível que eu quero. Então, por isso que foi importante eu colocar um nome, porque eu posso agora dizer que eu quero aplicar diretamente o DataFrame original, procurar todos os elementos de índice 1 no level número. E a diferença é, agora ele pegou este e ele pegou este. Ele não teve que descartar em qualquer lugar.

**[04:44]** E ele pegou este, ele não teve que descartar informações a priori, ele conseguiu voltar com informações do grupo 1 e do grupo 2. Então, essas são as principais ferramentas que eu acho úteis de ensinar para vocês na seleção de índices múltiplos. Fiquem aí na cabeça com essa informação, lembrem que existam. Acho que a principal ideia de todas essas aulas aqui é isso, apresentar as ferramentas, não decorem, mas lembrem que elas existam e tentam praticar, porque só assim vocês vão fixar.

---

← [Operações com índices](../m04-indices-filtros-e-groupby/da08-m04-a02-operacoes-com-indices.md) · [Tratamento de dados ausentes](../m04-indices-filtros-e-groupby/da08-m04-a04-tratamento-de-dados-ausentes.md) →
