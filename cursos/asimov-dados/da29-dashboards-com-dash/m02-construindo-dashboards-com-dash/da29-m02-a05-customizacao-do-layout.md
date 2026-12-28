---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Construindo dashboards com Dash"
aula: 5
titulo: "Customização do layout"
duracao: "04:16"
status: transcrita
conteudo_id: 1910
video_id: "6af87bfe-628f-4ef0-bcda-b0e3ea63892e"
temas: []
---

# Customização do layout

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Construindo dashboards com Dash](da29-m02-construindo-dashboards-com-dash.md)

← [Layout 1](../m02-construindo-dashboards-com-dash/da29-m02-a04-layout-1.md) · [Layout 2](../m02-construindo-dashboards-com-dash/da29-m02-a06-layout-2.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Agora, dando continuidade à parte de layout, vou mostrar algumas outras funcionalidades de customização desse nosso projeto. Então, eu coloquei aqui uma lista com um link contendo o que a gente chama de uma folha de estilos externa. Então, seria um local da internet que contém algum arquivo CSS para a gente poder estilizar o nosso projeto de uma forma diferente. O Dash também tem uma possibilidade, se vocês têm conhecimento de CSS, customizar o código de vocês de forma padrão. Eu acho que o Dash é assim, a gente não precisa aprender JavaScript, não precisa aprender HTML, mas CSS é uma linguagem que é muito boa a gente ter domínio porque a gente vai conseguir dar a cara que a gente quer no nosso projeto. HTML aqui a gente se vira, a gente aprende umas duas coisinhas e já consegue fazer um projeto bem legal.

**[00:45]** Agora, CSS não. CSS é bom que realmente a gente domine para poder dar a cara mais customizável possível, deixar o nosso projeto bem bonito de verdade. Então, aqui tem muitas formas de a gente customizar. Eu vou mostrar para vocês as três principais. Primeira delas, eu poderia usar uma folha de estilos externa, vir aqui e colocar external stylesheets e colocar essa lista que eu criei e automaticamente o Dash já usaria essa folha de estilos e alteraria a cara do nosso projeto. Segunda delas, eu poderia vir aqui e criar uma nova pasta que eu vou chamar de assets e aqui dentro eu vou criar uma folha de estilos padrão. Então, vamos criar aqui, por exemplo, styles.css e eu poderia abrir esses styles e digitar html e eu vou colocar background igual, vamos botar um preto, vamos ver se funciona.

**[01:34]** E aí eu copiei aqui o mesmo projeto que a gente fez na última aula, bem simples, com html div, um h1 e um div e eu vou botar para rodar ele. Então, só repliquei isso aqui. Vou comentar essa folha de estilos e eu vou mostrando para vocês as alterações que esse nosso projeto vai tendo. Então, a primeira delas, eu coloquei uma aspas aqui, eu acabei errando, tem que tirar as aspas no CSS. Se eu colocasse um background preto, salvasse o nosso projeto aqui, ele está nessa cara, automaticamente eu já consegui customizar tudo ele. Eu poderia vir aqui e colocar, por exemplo, um vermelho, botar um ff0000. E uma coisa interessante do Dash é o seguinte, se a gente for fazendo alterações simples no layout dele, eu não preciso pausar o projeto e rodar de novo, ele automaticamente, esse servidor que está aqui, ele fica procurando por alterações e recarregando nossa página para que a gente consiga ver as alterações o mais rápido possível.

**[02:28]** Eu poderia também vir aqui, descomentar essa linha. Vou rodar essa outra linha aqui e como a gente está alterando o Dash, o projeto em si, neste caso em específico, eu vou ter que pausar o projeto e rodar de novo. Então, vem aqui, dou um Ctrl C, executo de novo, atualizo o meu projeto. Vocês podem reparar que aqui ele ficou negrito, mudou um pouquinho a fonte. O fundo ficou igual, porque ele segue utilizando essa nossa folha de estilos. Eu vou deletar ela e salvar. E reparem que ele voltou para a versão original. Então, essas são duas das formas que a gente pode fazer para customizar. Todo arquivo CSS que estiver dentro de uma pasta chamada assets, automaticamente o Dash vai entender. Então, não precisa o nome ser styles.css. Qualquer coisa .css aqui ele já vai entender e vai jogar para dentro do código de vocês.

**[03:14]** Mas eu sugiro que vocês entendam um pouquinho de CSS, como é que vocês fazem para alterar por ID, por classe, as principais tagzinhas e regras. Mas assim, CSS é uma linguagem super fácil de entender, os principais conceitos, as coisas mais básicas. O difícil é a gente pegar ali todas as tags, entendendo detalhezinho ela. Eu mesmo não sei uma grande parte delas, mas entendendo a estrutura geral, vocês já conseguem se virar super bem. E a terceira forma de estilização seria eu automaticamente colocar aqui dentro o atributo style. Eu poderia vir aqui, vamos supor que eu queira colocar a cor dessa tag em específico. E aqui eu passo um dicionário de Python com o código de CSS que eu quero passar para isso. Então, passei aqui um color, eu nem sei que cor é essa.

**[04:02]** Fiz um rosa aqui. Então, essa terceira forma que a gente tem é ou via folha de estilos externa, ou via assets, ou via customização específica de cada componente. Então, sintam-se à vontade para fazer da forma como vocês acharem interessante.

---

← [Layout 1](../m02-construindo-dashboards-com-dash/da29-m02-a04-layout-1.md) · [Layout 2](../m02-construindo-dashboards-com-dash/da29-m02-a06-layout-2.md) →
