---
tipo: aula
curso: "Analista de Dados"
disciplina: "Gráficos Interativos com Plotly"
modulo: "Fundamentos do Plotly"
aula: 3
titulo: "Utilizando o make subplots"
duracao: "07:59"
status: transcrita
conteudo_id: 1591
video_id: "0cfb0171-45f8-4dbf-889e-43ff0a809da6"
temas: []
---

# Utilizando o make subplots

[Analista de Dados](../../00-analista-de-dados.md) › [Gráficos Interativos com Plotly](../da28-graficos-interativos-com-plotly.md) › [Fundamentos do Plotly](da28-m01-fundamentos-do-plotly.md)

← [Instalação Plotly](../m01-fundamentos-do-plotly/da28-m01-a02-instalacao-plotly.md) · [Scatter Plots](../m02-graficos-basicos/da28-m02-a01-scatter-plots.md) →

Material: <https://drive.google.com/file/d/1lkAZJxeWYnjdJ2nNrmSvW91y2Lau6wm6/view?usp=sharing>

## Transcrição

**[00:00]** É, e agora que a gente criou o primeiro gráfico com o Plotly, vamos explorar um pouquinho a funcionalidade que ele tem. Toda vez que a gente cria um gráfico aqui dentro, a gente vem com essa barrinha superior. Tem uma série de funcionalidades, auto-explicativas até. Então, a gente pode baixar nossa própria imagem aqui com o PNG, utilizando esse botão. Posso dar um zoom nela, com uma ferramenta de zoom aqui. Então, arrastaria e escolheria. Quando eu coloco o cursor em cima, a gente vê uma marcaçãozinha que também pode ser customizada depois. O que vai aparecer quando eu colocar o meu cursor ali. Nesse caso, ele retornou em parênteses o valor do eixo X e o valor do eixo Y, por exemplo. Eu poderia utilizar o Pen aqui para poder ficar selecionando e navegando pelo gráfico. Eu tenho uma caixa de seleção, onde eu poderia, no futuro, vamos supor que isso aqui seja um gráfico de pontos, eu poderia selecionar aqueles pontos e os pontos que forem selecionados fazer alguma coisa computacionalmente com eles.

**[00:54]** Supor, não sei, isso aqui for uma informação de algum tipo de dado de países, por exemplo. E eu faço uma seleção e calculo aqui embaixo alguma variável em função de todos que forem selecionados aqui. Isso aqui é possível se fazer com o Plotly. Eu tenho a mesma funcionalidade com esse Last Select. No caso, como a gente tem um gráfico de barra aqui, isso não faz tanto sentido, mas é possível. Tenho o Zoom In e Zoom Out. Tenho o Outscale, para ele automaticamente encontrar a melhor representação. Ou voltar para o eixo original. E aqui eu tenho... Isso aqui eu não costumo utilizar, mas é uma outra funcionalidade para eu ligar e desligar linhas no Spike. E aqui mostrar o dado mais próximo à minha seleção. E, por último, comparar os dados nessa minha seleção.

**[01:40]** Então, todas são funcionalidades que vêm junto com qualquer gráfico que a gente for fazer. Agora eu quero mostrar para vocês como a gente faz para criar múltiplos gráficos dentro de uma mesma figure. A forma mais fácil de a gente fazer isso é utilizando a função makeSubplots. Então, vou importar ela aqui agora. A gente vai utilizar import Plotly.subplots. Opa, desculpa, aqui é from. Então, do Plotly.subplots. Eu quero importar a função makeSubplots. E aqui embaixo eu vou criar uma figure. Então, essa função makeSubplots que eu vou utilizar da mesma forma como a go.figure que a gente tinha utilizado anteriormente, essa função aqui vai retornar uma figure para a gente.

**[02:26]** Só que nesse caso, como eu vou fracionar e colocar muitas coisas dentro de uma mesma figure, eu preciso ter essa figure na mão para conseguir atualizar ela. Então, é por isso que a gente faz essa definição aqui para poder trabalhar e manipular ela no futuro. E o makeSubplots também me dá uma figure e ele pede alguns parâmetros. Nesse caso, ele vai pedir o parâmetro de linhas, ou seja, quantas linhas eu quero que essa minha figure tenha. Eu vou especificar aqui uma e quantas columns ele quer que ele tenha. Então, vamos colocar dois. E no final aqui eu vou dar um fig.show, vou mostrar essa minha figure. Nesse caso aqui não é columns, eu acabei copiando errado, é calls. E como ele não tem nenhuma informação passada, ele só colocou um gráfico vazio que não nos mostrou nada.

**[03:11]** Então, se eu for começar a colocar valores aqui dentro, vocês vão ver que o resultado fica diferente. Então, para adicionar gráficos e dados aqui dentro, eu posso utilizar em uma figure minha o que a gente chama do addTrace, que seria um método dentro da figure, que me permite passar dados para o atributo data da minha figure. E aí eu vou vir aqui, vou colocar o go.bar, que seria um tipo de gráfico de barra. Vamos passar a variável y dele como sendo 1, 4, 5. A variável x como sendo 6, 5, 2. E aqui eu vou passar um parâmetro novo de colorização chamado markerColor. Eu vou escrever que eu quero um green. Eu também poderia passar aqui rgb, por exemplo. Aqui eu vou tirar esse parênteses, porque tudo isso aqui é pertinente ao go.bar.

**[03:56]** Vou dar uma vírgula e eu vou especificar dentro do addTrace aonde eu quero que esse gráfico de barras apareça. Então, para isso eu venho aqui e coloco row igual a 1, call igual a 1. Então, eu vou colocar esse gráfico na posição 1 e 1. Vou copiar tudo isso aqui. E eu vou criar agora um gráfico de scatter. E vou passar um outro valor, por exemplo. Aqui faltou colocar parênteses, porque isso aqui tem que ser uma lista, senão ele não compreende. Aqui eu vou fazer a mesma coisa no meu x aqui. E vamos passar, sei lá, um outro valor aqui. Vou deletar esse valor do final. E o gráfico de scatter é um outro gráfico que eu não tinha mostrado para vocês ainda, que vai me dar pontinhos. Então, a última diferença aqui, eu vou colocar call igual a 2 e executar. Então, reparem que a gente tem agora dois gráficos dentro da mesma figure.

**[04:43]** Um gráfico de barras aqui e um gráfico de linhas aqui. Esse gráfico de linhas fez a ligação entre elas baseado na sequência que eu passei aqui. Eu poderia vir aqui e trocar para mode markers e ele colocaria pontinhos. Então, os gráficos de scatter são tantos de pontos quanto de linhas, dependendo do que eu passar aqui. Se eu quero linhas, eu posso ou deixar vazio ou colocar lines que ele vai entender normalmente. Depois que a gente criou uma figure desse jeito, reparem que na primeira vez que a gente criou, eu tinha definido a figure com o goal.figure e criado data, layout, tudo dentro dessa criação. Mas eu poderia no futuro ir atualizando os valores do layout da minha figure e até mesmo os dados que estão presentes dentro delas, utilizando o web trace. E no caso do layout, eu vou utilizar a função updateLayout.

**[05:30]** Então, eu copiei esse nosso gráfico que a gente criou aqui em cima. Agora, eu vou só utilizar essa função nova, que é o updateLayout, para mostrar para vocês o resultado. Então, eu poderia vir aqui e colocar o titleText, colocar o parâmetro, colocar o valor que eu quero que apareça no meu título e dizer que eu quero que o titleFontSize seja igual a 20. Todos esses parâmetros aqui, vocês podem estar encontrando na documentação do Plotly, vai ser muito mais completo, eu não conseguiria passar aqui. Mas eu quero ir mostrando algumas possibilidades que vocês têm em mãos para já ir editando os gráficos de vocês de uma forma bem simples. E aqui eu tenho o gráfico que eu coloquei, que eu criei, com o título novo no tamanho de fonte 20 que eu havia colocado. Aqui eu tenho um outro exemplo, onde eu coloquei os dois gráficos criados na figure.

**[06:19]** E reparem que neste caso aqui, a diferença é que os dois gráficos foram plotados sobre o mesmo figure, sobre o mesmo eixo. Eu não utilizei o MakeSubplots. E reparem que aqui também eu não passei o layout na instanciação da figura, mas eu depois vim aqui no UpdateLayout e defini que eu quero que a altura dele seja 700 pixels. Poderia deixar bem pequeno, por exemplo, colocar 200 pixels e reparem que ele ficou achatado. E eu poderia também trocar algumas propriedades dos meus gráficos, por exemplo, nesse gráfico que eu fiz aqui de barras, eu poderia, depois da criação dele, acessar fig.data, ou seja, eu estou pegando os dados que estão passados aqui dentro. Eu vou pegar a posição 0, que seria o primeiro dado de data, que seria esse único, no caso. Ele já é a posição 0, porque ele é o primeiro.

**[07:04]** Se eu tivesse outros, eles seriam na posição 1, 2, 3, e assim sucessivamente. E eu posso vir aqui e pegar o marker dele, line e widget, e eu vou definir essa linha com espessura 4. Aqui não aparece nada. Reparem que ele até parece estar um pouquinho... Ele não está vindo, essa linha branca aqui, não está vindo até azul. Para deixar isso aqui mais claro, eu posso colocar color como black. E aí eu coloquei uma linha em volta do meu gráfico. Então, cada tipo de gráfico diferente, que a gente for aprender daqui para frente, eles vão ter essa mesma estrutura, eu preciso trabalhar com uma figa, e eles vão ter alguns parâmetros diferentes aqui dentro. Então, essa é a forma geral, essa é a estrutura básica de como a gente costuma conseguir utilizar o Plotly.

**[07:50]** E agora a gente vai começar a explorar um pouquinho mais de todos os tipos de dados que o Plotly nos dá. Então, vamos lá.

---

← [Instalação Plotly](../m01-fundamentos-do-plotly/da28-m01-a02-instalacao-plotly.md) · [Scatter Plots](../m02-graficos-basicos/da28-m02-a01-scatter-plots.md) →
