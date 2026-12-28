---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Construindo dashboards com Dash"
aula: 8
titulo: "Callbacks – 1"
duracao: "07:03"
status: transcrita
conteudo_id: 1894
video_id: "3467b141-df48-46f0-9781-534e003e1da4"
temas: []
---

# Callbacks – 1

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Construindo dashboards com Dash](da29-m02-construindo-dashboards-com-dash.md)

← [Decorators](../m02-construindo-dashboards-com-dash/da29-m02-a07-decorators.md) · [Callbacks com gráficos](../m02-construindo-dashboards-com-dash/da29-m02-a09-callbacks-com-graficos.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Então, agora vamos começar a dar vida aos nossos dashboards. Então, eu criei um dashboard bem simples, onde eu coloquei um texto aqui em cima, um input, e eu quero que uma digitação qualquer que eu coloque aqui apareça aqui embaixo, algum valor, essa alteração específica aqui embaixo. Então, esse dashboard tem a cara bem simples, nada que a gente não tenha visto até agora. Eu criei aqui um layout com uma div, como sempre, aquela caixa, coloquei um h6, que é isso que a gente está vendo aqui, coloquei uma div dizendo entrada, é uma div que tem duas linhas, a entrada está aqui, e esse input aqui embaixo, e reparem que eu também já coloquei os IDs. Por quê? Porque eu quero que quando eu alterar qualquer coisa nesse ID aqui, o Python automaticamente compreenda e coloque o valor numa div que está vazia, que não existe ainda, mas que está aqui embaixo.

**[00:48]** Então, como que a gente faz isso? Então, lembra que eu disse para vocês que a gente ia separar um espacinho do código aqui embaixo? Tudo vai começar com a gente definindo funções. Essas funções, no primeiro momento, não vão parecer muita coisa, elas vão simplesmente entender que valor vai entrar e que valor vai sair, mas depois a gente vai usar um decorador específico do dash para conseguir fazer essa operação aqui e ele linkar esses dois componentes da forma como tem que ser. Então, eu vou chamar essa minha função de updateOutputDiv, ela vai ter um input, que vai ser o valor que eu estou passando aqui, então vamos chamar de valor, e o retorno vai ser uma simples string, onde eu vou colocar a saída e vou formatar esse valor.

**[01:35]** Essa função aqui, por si só, se eu rodar o meu código, ela não faz nada, mas para dar vida ao nosso código, eu vou utilizar um decorador padrão do dash, que é o app.callback. Então, dentro desse nosso projeto, que foi instanciado aqui em cima no app, ele vem junto aqui, da mesma forma como layout, ele vem junto ao callback. E esse modificador que eu passo aqui faz com que ele consiga linkar os componentes. Então, a gente faz o seguinte, a gente abre e fecha parênteses, e o app.callback vai ter três grandes elementos. Eu vou colocar, imagina que a gente tem três grandes listas aqui. A primeira lista vai ser a lista contendo todos os IDs dos outputs do nosso projeto. Uma coisa muito importante é que cada elemento só pode ter uma função associada aqui embaixo de saída.

**[02:27]** Então, a saída é única. Se eu atribuir esse elemento aqui a essa função, só pode existir esse callback que modifica essa função. Ao contrário, vai dar problema. Então, aqui nesse primeiro elemento, a gente vai ter os elementos de saída. Aqui, a gente pode listar quantos inputs a gente quiser. Então, por input, a gente vai entender o seguinte. Toda vez que eu ver qualquer modificação em algum dos componentes do input, o dash vai entender, vai chamar a função e vai passar o valor como input desta função aqui embaixo. O retorno dele vai ser encaixado nesse valor aqui do lado. E o terceiro elemento é o que a gente chama de state. Então, state é, a gente pode precisar de algum valor de algum outro desses componentes para poder fazer algum cálculo ou alguma coisa, mas a gente não quer que a alteração dele trigue nossa função.

**[03:22]** Então, em essência, a teoria é essa, mas eu vou mostrar para vocês na prática como isso aqui fica. Então, para fazer isso funcionar, eu vou ter que vir aqui em cima e colocar from dash ponto dependences import input output e eu vou puxar também o state. A gente não vai utilizar o state por agora, mas saibam que ele se encaixa dessa forma. Eu também não vou passar o state no primeiro momento, eu vou só trabalhar com input e output. Então, quem que eu quero alterar? Eu quero alterar o componente id my output. É este cara que eu estou alterando. E primeiro eu aponto quem eu quero alterar e segundo eu passo o que eu quero alterar desse cara. Nesse caso da minha div, eu tenho que dizer qual que é o componente, eu tenho que dizer qual que é o atributo que eu quero alterar dessa minha div.

**[04:11]** Nesse caso, eu passaria o component property e eu quero alterar o children dele. Eu quero que o que estiver aqui dentro, o filho dele vai ser alterado por essa função. Vou dar um enter aqui, vou colocar um input e eu vou usar a mesma lógica do input para dizer que o meu input é o componente que eu quero linkar com isso e a propriedade que eu estou observando é o value. Então, no fim das contas, o que vai acontecer? Toda vez que eu ver alguma alteração na propriedade value do componente input, essa função é chamada, esse valor aqui foi alterado, é passado como parâmetro para essa função, ele é operado, eu faço qualquer coisa que uma função poderia fazer aqui dentro, posso colocar todo e qualquer tipo de código.

**[04:57]** No final, ele vai calcular esse retorno, me dá esse retorno, passar isso aqui para esse componente. Então, eu vou salvar, executar e mostrar isso aqui na prática como é que funciona. Eu vou atualizar o meu projeto, aqui ele deu um problema, eu vou só tirar essa lista aqui para não confundir ele. Vou atualizar. Então, a gente até já tem um valor definido. Uma coisa importante é o seguinte, toda vez que a gente começa o nosso projeto, o Dash automaticamente roda todas as funções que a gente tem. E olha o que eu vou fazer. Se eu for alterando, automaticamente o Dash vai alterando o valor ali embaixo. Por quê? Porque ele está notando que eu tenho alterações nesse componente, está passando esse valor aqui como parâmetro, está fazendo a operação que precisa e devolvendo para esse componente daqui.

**[05:44]** O detalhe importante é, se eu tiver múltiplos inputs, a minha função precisa prever isso, ela precisa lidar e aceitar todos esses inputs e aí eu faço o que eu achar necessário com ele e devolvo para algum valor. Então, é isso. O valor de saída aqui, ele tem que ter a cara, algum componente que caiba nessa propriedade. No caso, uma string, ela casa perfeitamente com a children de uma div, mas a gente vai ver depois que a gente também pode alterar valores de gráficos, eu também posso alterar os elementos disponíveis dentro de um drop-down menu. Então, todos esses valores que a gente for vendo aqui, a gente pode fazer alteração. O Dash permite que a gente faça qualquer coisa. Inclusive, eu poderia alterar isso aqui, alterar o elemento dele mesmo, poderia alterar o texto disso aqui, eu poderia clicar e fazer alguma coisa e o meu dashboard como um todo mudar de localização.

**[06:36]** Então, tudo isso a gente tem possibilidade através das propriedades dos nossos componentes. Então, eu espero que esse conceito tenha ficado claro. Nas próximas aulas eu vou aprofundar um pouquinho ele mais, vou mostrar outras variações, mas essa aqui eu acho que é a aula mais difícil para entender esse conceito, porque eu falei da essência de como ele funciona. Então, qualquer dúvida que tenha ficado aqui, deixe nos comentários abaixo ou na sala de aula da plataforma que eu auxilio vocês lá. Grande abraço. Até a próxima.

---

← [Decorators](../m02-construindo-dashboards-com-dash/da29-m02-a07-decorators.md) · [Callbacks com gráficos](../m02-construindo-dashboards-com-dash/da29-m02-a09-callbacks-com-graficos.md) →
