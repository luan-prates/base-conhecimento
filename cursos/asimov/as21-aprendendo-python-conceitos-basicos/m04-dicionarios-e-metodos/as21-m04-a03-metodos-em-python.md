---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Dicionários e métodos"
aula: 3
titulo: "Métodos em Python"
duracao: "06:02"
status: transcrita
conteudo_id: 1333
video_id: "d8ca9a99-1124-4eab-b8b7-2955c28e2743"
temas: []
---

# Métodos em Python

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Dicionários e métodos](as21-m04-dicionarios-e-metodos.md)

← [O operador in](../m04-dicionarios-e-metodos/as21-m04-a02-o-operador-in.md) · [Métodos de dicionários](../m04-dicionarios-e-metodos/as21-m04-a04-metodos-de-dicionarios.md) →

Material: <https://drive.google.com/file/d/1oZwIEIHWJmmrgWn85AOYGhsd9M4pR-yp/view?usp=drive_link>

## Transcrição

**[00:00]** Nessa aula, a gente vai falar da ideia de métodos dentro de Python. O que é um método? Em Python, a gente já viu diferentes tipos de dados aqui. A gente já viu strings, texto. A gente já viu números, com números inteiros os ints e números quebrados, números decimais os floats. A gente viu listas e tuplas e agora a gente viu dicionários. Cada um desse tipo de dado é considerado como sendo um objeto próprio dentro de Python. E a gente pode imaginar que para cada um desses objetos vai ter alguns procedimentos padrão, alguns tipos de operação que a gente vai querer realizar em cima de cada um deles. Por exemplo, no string eu posso querer trocar as letras maiúsculas por letras minúsculas. Ou numa lista, eu posso querer ir adicionando novos elementos aqui ao final dessa lista. Ou no caso de um dicionário, eu posso querer pegar dois dicionários e combinar elementos desses dicionários.

**[00:46]** Com o que a gente já aprendeu aqui no curso, a gente provavelmente consegue implementar esse tipo de operação. Por exemplo, trocar letras maiúsculas por minúsculos aqui, ou ir aumentando os elementos aqui da lista, por exemplo. Mas essas operações são tão comuns, tão recorrentes e tão úteis, que elas já estão embutidas dentro de cada um dos objetos, elas já estão acessíveis para a gente. E essas operações embutidas para cada um dos tipos de dados a gente chama de métodos. Então vão existir os métodos de strings, métodos de listas, métodos de dicionários e assim por diante para todos os tipos de dados que existem em Python. Uma outra forma da gente pensar métodos é que são funções que estão vinculadas àquele objeto específico. Então esse objeto aqui, esse Olá Mundo, esse string, vai ter algumas funções que já estão vinculadas a ele que são capazes de operar em cima dele.

**[01:32]** E esse conceito de método não é uma exclusividade de Python em si, na realidade outras linguagens de programação, principalmente as linguagens que vocês ouvirem por aí que são orientadas a objetos, provavelmente elas possuem também essa ideia de objetos contendo métodos próprios que operam em cima deles. Mas mais importante do que essa parte conceitual do que é um método é saber como usar e saber o que a gente pode fazer com cada um dos tipos de dados. Então eu vou dar um exemplo aqui para vocês. Eu vou abrir aqui novamente o console, vou pegar um outro dicionário que eu já tenho definido aqui só para agilizar um pouco, mas é um dicionário de produtos, então com o nome de cada um dos produtos e o valor, o preço associado poderia ser, dar um enter para definir ele. E agora eu vou só novamente exibir para mostrar que ele está aqui dentro. E eu vou mostrar um dos métodos de dicionários para vocês aqui, que é o método clear.

**[02:18]** Então se eu digitar o seguinte, produtos, ponto, a gente usa ponto para separar o objeto do método respectivo, até isso dá a ideia de vinculação, então o nome do produto está vinculado com o método que vem logo em seguida, mas o método no caso que eu quero usar é clear. Clear, assim, dessa forma, significa limpar em inglês. Abrir e fechar parênteses para executar ele, porque ele é uma função, então precisa abrir e fechar parênteses para executar. Vou dar enter, vocês vão ver que não deu erro, executou alguma coisa. Se eu acessar produtos novamente, vocês vão ver que ele é um dicionário vazio, ou seja, o método clear é usado para eu eliminar todos os valores que tem dentro de um dicionário, e é um exemplo de método que existe para os dicionários. E só para reforçar aqui, a forma que a gente acessa esses métodos, é usando uma variável, usando um valor, botando ponto, botando o nome do método, e aí pedindo para executar com parênteses.

**[03:07]** Possivelmente, em alguns casos, a gente pode passar argumentos para dentro desse parênteses, no caso do método clear ele não recebe nenhum argumento. E agora vocês provavelmente estão se perguntando, como é que eu vou descobrir quais métodos que existem dentro de cada um dos tipos de dados? Bom, uma forma de fazer isso, tem uma outra função de Python que é dir, que ela vai mostrar todas as coisas que tem dentro de um objeto. Se eu passar aqui produtos, vocês vão ver que ele vai listar aqui um monte de coisa, vou até subir aqui um pouquinho, ele devolve uma lista de nomezinhos, esses nomes aqui assim são os métodos que existem dentro do dicionário, dentro desse tipo de objeto aí. Esses métodos que começam com dois underscores aqui, eles são métodos mais internos, a gente não vai se preocupar com eles agora, são umas coisas um pouco mais avançadas em Python, mas vocês não precisam se preocupar com isso agora. Os métodos principais que a gente vai usar desses objetos, estão todos aqui embaixo, olha só.

**[03:54]** Então está aqui o nome do clear, e tem alguns outros que a gente vai ver um pouco mais na frente nesse curso. Vocês também podem usar aquela mesma função help, então eu posso acessar aqui, por exemplo, produtos.o nome do método, no caso eu vou acessar aqui clear, passando para dentro do help, ele vai mostrar ali uma descriçãozinha dessa função, o que ela significa, está mostrando aqui que remove, está escrito em inglês no caso, mas remove todos os itens do dicionário. Então é isso que a função faz, ou melhor, dizendo o método. Mas na vida real, normalmente o que a gente mais vai fazer é procurar online, então entrar lá no Google, botar métodos de dicionário, dar uma olhada em uma listinha, provavelmente vai ter links lá da documentação do Python para vocês olharem. Então dessa forma vocês começam a se acostumar com a ideia de métodos, conforme vocês forem fazendo a operação, vocês não precisam decorar essa lista aqui, geralmente as pessoas não decoram, não é uma coisa que eu preciso ser um bom programador e entender todos esses nomezinhos, é muito mais no sentido de a gente começar a utilizar esses métodos, e a gente começa a ir decorando naturalmente, conforme a gente vai precisando e conforme a gente vai usando eles.

**[04:56]** Então agora nas próximas aulas, a gente vai passar pelos principais métodos de cada um dos tipos de dados que a gente tem aqui dentro, então voltando aqui para cima, só para lembrar os strings, números, listas, tuplos e dicionários, e eu quero que ao longo das aulas vocês não se preocupem tanto em decorar todos eles, saber todos eles de cor, que argumentos aceitam e tal, mas é mais para vocês entenderem que essa funcionalidade existe, para depois vocês conseguirem voltar aqui assim e lembrar, ah, tinha aquela operação que eu gostaria de fazer, eu acho que eu já vi isso em alguma aula, e vocês conseguem voltar para esse material. E além disso, vocês podem também pensando ao longo das aulas como é que vocês aplicariam esses métodos, provavelmente vocês vão perceber que algumas das coisas que a gente teve que fazer manualmente no código, por assim dizer, a gente conseguiria fazer de uma forma mais simples usando alguns desses métodos, eu vou comentar isso em alguns momentos também, mas vocês podem imaginar as coisas que vocês vão querer fazer com o código de vocês, ou até mesmo no trabalho, na vida pessoal de vocês quando vocês estiverem programando, tem muita funcionalidade que já vem pronta para a gente dentro de Python, principalmente no formato desses métodos.

**[05:56]** Então vamos começar vendo todos os métodos ou os principais métodos que tem para adicionar isso.

---

← [O operador in](../m04-dicionarios-e-metodos/as21-m04-a02-o-operador-in.md) · [Métodos de dicionários](../m04-dicionarios-e-metodos/as21-m04-a04-metodos-de-dicionarios.md) →
