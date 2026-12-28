---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Técnicas avançadas em callbacks"
aula: 1
titulo: "O uso de States"
duracao: "07:26"
status: transcrita
conteudo_id: 1867
video_id: "c60e86cb-cbd6-4148-af03-6b981424d360"
temas: []
---

# O uso de States

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Técnicas avançadas em callbacks](da29-m03-tecnicas-avancadas-em-callbacks.md)

← [Quiz – 1](../m02-construindo-dashboards-com-dash/da29-m02-a11-quiz-1.md) · [Callbacks em cadeia](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a02-callbacks-em-cadeia.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Fala, pessoal. Bem-vindos a esse novo módulo, onde eu vou apresentar algumas técnicas avançadas para callbacks. Então, até então, vocês aprenderam a criar funções e decorar elas com um decoradorzinho específico do Dash. E essa função decorada, que conecta um componente a outro, ou múltiplos componentes a outros múltiplos componentes, leva o nome de callback. É ele que dá vida para o nosso projeto. Vai permitir que a gente faça com que as coisas aconteçam, tenha interatividade, eu consigo calcular funções, alterar parâmetros, alterar gráficos. Isso é um dos elementos mais importantes do Dash, que vai fazer a coisa toda acontecer. Nesse módulo aqui, eu quero apresentar algumas técnicas especiais para que vocês consigam resolver alguns problemas que podem vir a acontecer, que vão dar mais poderes para nós no desenvolvimento de projetos. Eu peguei a maior parte dos códigos aqui da documentação do próprio Dash.

**[00:48]** Então, eu vou simplesmente replicar, explicando para vocês ela aqui em tempo real, a ideia do porquê isso ou porquê aquilo. Para que vocês no futuro tenham a possibilidade de simplesmente consultar a documentação se acharem necessário, e conseguir tirar algumas dúvidas, porque os tópicos já vão ser familiares. E eu deixei a parte de construção de projetos, são todas únicas. Então, os projetos que vocês vão ver, eles só existem aqui na plataforma da Ximove Academy, naquela última sessão que a gente tem de desenvolvimento de projetos. Então, vamos lá. Essa aula aqui, a gente vai falar sobre states. O que são states? Para explicar a ideia e o porquê dos states, eu peguei esse trecho de código aqui da documentação do Dash, que ele recria um dashboard super simples, que ele tem aqui. O layout dele é composto por dois inputs, Input 1 e Input 2.

**[01:36]** Ele tem aqui ID 1, ele é do tipo texto, e ele tem um valor pré-preenchido aqui Montreal. E a gente replicou esse input como Input 2 e criou uma caixinha vazia aqui, chamada de Div Number Output. E aqui embaixo, eu criei esse callback, da mesma forma como a gente criou anteriormente, ligando esses dois elementos como inputs e um terceiro elemento como output, que seria essa div. Esse callback, o que ele está fazendo? Ele está recebendo o valor Input 1, que é justamente este daqui. Ele está recebendo o Input 2, que é esse daqui, e está calculando, toda vez que essa função é chamada, esses valores que estão escritos aqui são passados como argumento para a função e a função calcula essa string aqui embaixo. Isso aqui é uma string, pessoal.

**[02:22]** E ele tem esse ponto format para poder encaixar esses dois elementos aqui. Uma vez que essa string é calculada, esse elemento aqui é jogado de volta dentro do Tuner. Então, vamos ver esse dashboard na prática. Eu já deixei ele rodando aqui. Se eu vim aqui e começar a digitar algum elemento, reparem que o nosso projeto, ele já vai atualizando aqui embaixo o output da div que está aqui. Em tempo real, eu não preciso esperar para calcular nada nem rodar. Ele simplesmente sai rodando a função e sai executando ela. Sem que eu tenha dito qualquer coisa, sem apertar um botão nem nada. Isso porque a gente está fazendo uso do input aqui. Então, o que o input faz por cima das coisas? Toda vez que essa propriedade deste componente é alterada, a função é chamada.

**[03:09]** Toda vez que eu digito alguma coisa aqui, eu estou alterando a propriedade texto, aliás, a propriedade value do meu input. Eu estou mudando ela. Então, para cada pequena digitação do teclado, aquela função está sendo chamada de novo. E qual é o problema disso? Porque, às vezes, a gente não quer que isso aconteça. Eu quero usar esses valores como input de alguma coisa, mas eu gostaria de esperar por algum comando do usuário, algum botão. Pensem em vocês, quando estão acessando algum site e querem, por exemplo, fazer login a uma página. Você tem que colocá-la o usuário e senha. Quando vocês colocam o usuário e senha, vocês não querem que a função que acontece por debaixo dos panos do projeto que loga vocês, saia executando se vocês digitarem só a primeira letra do usuário. Imagina se isso aqui, por exemplo, fosse um usuário e senha e eu tivesse aqui um botão.

**[03:56]** Eu não quero que o programa tente me logar se eu recém comecei a digitar, Rodrigo. Eu quero esperar que eu coloque todo o meu usuário, quero esperar que eu coloque toda a minha senha e a função só vai ser chamada quando eu apertar um botão que vai existir aqui. Então, para isso é importante a gente fazer uso do state. Tem algumas variáveis que vão ser úteis, no processo de cálculo do callback, mas a gente não quer que elas iniciem o callback. A função tem que ser chamada quando eu passar uma instrução clara para ele, apertar um botão. Então, para isso, a gente vai criar um outro projeto aqui, um outro arquivinho, que eu vou chamar de states2, que aqui eu vou meio que replicar essa ideia que a gente já fez, copiar aqui e vou colar.

**[04:42]** Só que dessa vez, eu vou fazer algumas pequenas alterações no meu projeto. Primeiro, eu vou parar o projeto aqui, eu vou rodar o states2, que é o que eu acabei de criar. Ele roda normalmente, porque ele é simplesmente uma cópia do meu states. Qual que é a alteração? Eu vou vir aqui no dash dependencies e eu vou também importar o que eu chamo de state. Por enquanto, isso aqui não está fazendo nada. Reparem que ele é até um pouquinho mais cinza do que os outros aqui, por conta da paleta de cores que eu escolhi para o meu código. E aqui embaixo, eu vou criar um pequeno botão. O botão vai ser útil depois do nosso projeto. Eu chamei de SubmitButtonState. Esse Nclicks aqui a gente pode tirar, não é relevante. E o Children dele, ou seja, o texto que está aparecendo nele é Submit. Vamos vir no meu projeto. Agora ele automaticamente já colocou o botãozinho aqui.

**[05:29]** Ele ainda não faz nada. E se eu começar a digitar coisas, também não faz nada. Como é que eu faço para ele fazer alguma coisa? Lembrem, eu preciso trocar o input por states desses dois, porque eu não quero que eles saiam executando a minha função. Se eu salvar aqui agora, eu acho que... Vamos ver se dá problema. É, ele dá problema, porque ele está dizendo que a minha função está faltando inputs. Eu vou colocar um deles como input e o outro como output. Então, reparem que a gente já vai ter mais ou menos a mesma lógica. Eu posso digitar Canadá quando eu quiser. Ele não atualiza isso aqui. Só que se eu digitar Montreal, ele vai atualizar, porque ele é input. Para que a coisa fique um pouquinho mais certa, eu vou criar... Vou transformar os dois em states. E eu vou dizer que apenas o meu botão é um input.

**[06:17]** Então, olhem a diferença. Eu vou atualizar o código. Aqui ele está dando um errinho. Por quê? Porque input... Quando a gente passa tanto input quanto state, a gente precisa automaticamente passar também aqui embaixo esses valores associados. Então, como a gente está trabalhando? Então, como nós estamos trabalhando com esse nClicks aqui, eu vou passar o nClicks, que é o parâmetro que vai ser passado para dentro dessa função. Ele não vai ser útil, mas ele é importante estar aqui, porque o Dash vai jogar o input1 e o input2 em ordem. Primeiro ele joga isso aqui, depois ele joga isso aqui, depois esse aqui para dentro. E aqui embaixo eu vou salvar, atualizar, para tirar esse erro daqui. E agora eu tenho minha função rodando. O que vai acontecer? Se eu digitar o que eu quiser aqui, ele não vai autorizar a minha função ali embaixo.

**[07:06]** Eu preciso vir aqui e clicar em Submit para que os valores sejam atualizados. Então, essa é a ideia do state. É criar algum componente que é útil no processo de callback, mas ele não o atualiza mediante qualquer alteração do state. É preciso que a gente chame um outro componente para fazer essa atualização. E a principal utilidade disso, em geral, são formulários.

---

← [Quiz – 1](../m02-construindo-dashboards-com-dash/da29-m02-a11-quiz-1.md) · [Callbacks em cadeia](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a02-callbacks-em-cadeia.md) →
