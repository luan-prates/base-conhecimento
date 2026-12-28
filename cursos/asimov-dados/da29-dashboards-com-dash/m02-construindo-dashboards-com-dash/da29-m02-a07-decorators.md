---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Construindo dashboards com Dash"
aula: 7
titulo: "Decorators"
duracao: "07:31"
status: transcrita
conteudo_id: 1898
video_id: "0fad5ce3-77c5-4cb2-ba5f-45f8aabc1374"
temas: []
---

# Decorators

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Construindo dashboards com Dash](da29-m02-construindo-dashboards-com-dash.md)

← [Layout 2](../m02-construindo-dashboards-com-dash/da29-m02-a06-layout-2.md) · [Callbacks – 1](../m02-construindo-dashboards-com-dash/da29-m02-a08-callbacks-1.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:01]** Agora a gente vai entrar na parte de como dar vida para o nosso projeto. Só que antes de mostrar como fazer isso no Dash, eu preciso só reforçar um conceito de Python que não é muito usual, mas que os desenvolvedores do Dash utilizaram para poder fazer os projetos. Eu não quero assustar vocês, daqui a pouco você não tem toda essa experiência com Python, daqui a pouco vem esse conceito aqui e podem se assustar, que são os decoradores. Decoradores são uma forma que a gente tem de modificar o comportamento de funções. Para isso que eles servem e eu vou fazendo uma série de exemplos e tentar fazer um passo a passo aqui de mostrar como eles nasceram e por que eles nasceram. Então vamos supor que eu comece definindo uma função qualquer aqui. Eu tenho a função, sei lá, soma1. Ela é uma função que eu passo um número para ela e ela retorna esse número mais um.

**[00:49]** Primeiro conceito que eu tenho que falar para poder explicar decoradores. Talvez vocês já saibam, mas é possível a gente definir variáveis como sendo funções. Então eu viria aqui, pegaria esse meu soma1, definia essa função. Se eu selecionar só o soma1 e executar, o Python vai me dizer que isso é uma função. Eu poderia chamar isso aqui de f1, soma1, por exemplo. E eu viria aqui no f1, reparem que o f1 agora é a minha função soma1 e eu poderia chamar o f1 como se ele tivesse sido soma1, porque na verdade ele é, eu disse que os dois são iguais aqui. Então se eu passar um 1, ele vai retornar 2. Mesmo não tendo criado def igual a soma1. Eu simplesmente disse que o f1 é igual a soma1, aqui do lado, e ele se comportou como um tal.

**[01:36]** Então o primeiro conceito é, a gente pode definir variáveis como funções. Então vou até colocar aqui em cima, definindo variáveis como funções, seria o primeiro passo. Segundo conceito que a gente tem que lembrar, a gente pode definir funções dentro de outras funções. Como a gente faz isso? Vamos supor que eu tenha aqui o soma1. Só que se eu quiser, eu posso fazer uma função aqui dentro, onde eu vou chamar adiciona1, que eu pego um número, no caso vai ser esse mesmo número aqui, que está dentro do escopo, e eu vou retornar o número mais 1. E o retorno da minha soma1 poderia ser simplesmente o adiciona1 passado esse número. Então eu poderia executar isso aqui, vou limpar o meu terminal, vou executar isso aqui, vamos passar aqui um 4, por exemplo, e reparem, a gente conseguiu o mesmo resultado tendo uma função interna aqui dentro.

**[02:27]** Então essas duas coisas são importantes e dá para ser fazer no Python. Definir variáveis dentro de funções e definir funções dentro de funções. Terceiro conceito bem importante, a gente pode passar funções como argumentos de outras funções. Então além de passar valor ou número, eu poderia passar uma função inteira como argumento. Então reparem aqui, eu defini uma função soma1, que é a mesma que a gente já rodou outras vezes, eu chamei aqui uma função que eu chamei de functionToCall e ela recebe uma função, define um número qualquer aqui e pega esta função que foi passada como argumento do meu functionToCall e passa esse número aqui na função. Então aqui eu teria definido 5, se eu passasse uma função qualquer, eu passaria ela como argumento, esse número aqui como argumento dessa função e isso seria o meu retorno.

**[03:13]** Então se eu executar essas duas coisas aqui, reparem que, como já estava definido internamente que o valor era 5, ele pegou a função soma1 como argumento da função functionToCall, chamou ela aqui dentro, pegou esse valor e passou para ela. Então a gente tem um terceiro elemento que é importante para a gente entender os decoradores. Quarto elemento, as funções também podem ser retornadas dentro de funções. Então reparem que a gente tem muita maleabilidade no Python, posso passar função, posso passar ela como variável, posso chamar ela mesmo que eu tenha definido de um jeito, com outro nome. Vamos supor que eu criei aqui uma função olá e aí eu passe digaOi, executo isso aqui e ele me retorna um raio qualquer. Eu poderia retornar essa função digaOi como uma função. Então se eu executar isso aqui, olhem o que acontece, eu chamei essa função hello e o hello passou a ser como resposta uma função, que é esse function.funçãoolá.locals, é uma forma interna do Python representar isso aqui.

**[04:13]** Mas na verdade eu chamei a função digaOlá e o retorno foi uma função. Então agora que a gente tem todos esses conceitos na manga, eu posso explicar para vocês o que é um decorador. Decorador é uma função que ela vai utilizar de todos esses conceitos para poder modificar o comportamento de uma função que a gente já criou no Python. Como é que a gente faz isso? Vamos supor que eu quero fazer uma função que ela vai operar, ela vai manipular outras funções que retornam strings, por exemplo. Vamos supor que eu tenha feito um código que tem várias funções que retornam strings. E em vez de fazer com que aquela função retorne maiúsculo, eu tenho que entrar uma por uma e alterar, fazer retorno.upper, retorno.upper, eu poderia criar uma função que ela vai ser chamada de um decorador e eu vou passar um comandinho no Python para que todas as minhas outras funções automaticamente agora retornem maiúsculos sem eu ter que estar entrando código a código ou modificando o código dela.

**[05:08]** Então como é que a gente faz isso? O conceito que vocês vão ver aqui vai ser isso. Eu vou chamar uma função que eu vou chamar de decorador maiúsculo. Ela vai ter como atributo, como parâmetro, uma função. Dentro dela eu vou definir um wrapper. Ela vai pegar essa função que ela vai decorar, ou seja, essa é a função aqui que tem que ser passada para eu alterar o comportamento dela. Eu vou fazer, function vai ser igual ao retorno dessa função e aqui eu vou chamar uma função que eu chamo de cria maiúsculo, que vai ser esse resultado aqui, .upper. Aqui está a funcionalidade que eu estou introduzindo no retorno da minha função. Então reparem, aqui eu chamei a minha função, aqui eu introduzi uma modificação nela e aí eu retornei este resultado, cria maiúsculo, e retornei essa função como retorno.

**[05:57]** Então o que aconteceu? Eu peguei essa função aqui, alterei o comportamento dela e retornei o wrapper. E vamos supor que eu tenha essa função que simplesmente é um reloader, qualquer coisa aqui. Se eu executo essas duas funções, eu poderia dizer para o Python, função decorada vai ser o meu decorador maiúsculo aplicado ao digaOi. E se eu executar isso aqui agora, eu poderia pegar o função decorada e chamar e reparem que ele simplesmente colocou isso em caixa alta. Então esta forma aqui de alterar o comportamento da minha função, o Python possui uma funcionalidade que é um decorador. Então como é que eu faria isso? Eu poderia, em vez de simplesmente fazer dessa forma, eu venho antes da função e eu coloco o símbolo de arroba, que é um decorador, e eu estou decorando essa função com o comportamento dessa função acima.

**[06:53]** Se eu chamar a função dessa forma, isso aqui vai ser equivalente ao que aconteceu aqui em cima. Então é uma forma que o Python tem de fazer essa modificação de funções e o Dash usa esse componente estritamente para poder fazer todas as modificações que a gente vai ter. Basicamente no ar do Dash a gente vai estar definindo funções que trabalham com o nosso código e a gente tem que aplicar um decorador padrão que ele nos dá para a gente entender que componente liga com o quê. Ou seja, se um componente altera, ele chama a função e devolve o resultado para o outro. Então vamos ver isso na prática, mas esse conceito aqui é importante para entender isso.

---

← [Layout 2](../m02-construindo-dashboards-com-dash/da29-m02-a06-layout-2.md) · [Callbacks – 1](../m02-construindo-dashboards-com-dash/da29-m02-a08-callbacks-1.md) →
