---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Técnicas avançadas em callbacks"
aula: 2
titulo: "Callbacks em cadeia"
duracao: "06:00"
status: transcrita
conteudo_id: 1865
video_id: "0f1f44a2-4a45-43f2-a84d-d107eb00e9b5"
temas: []
---

# Callbacks em cadeia

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Técnicas avançadas em callbacks](da29-m03-tecnicas-avancadas-em-callbacks.md)

← [O uso de States](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a01-o-uso-de-states.md) · [Quando callbacks são executados?](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a03-quando-callbacks-sao-executados.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** O próximo conceito que eu quero ensinar a vocês é o uso de callbacks sem cadeia. Callbacks sem cadeia é uma técnica aqui dentro de callbacks, onde o output de um primeiro callback vai ter um elemento aqui que vai servir de input para um segundo callback. Então, qualquer alteração que a gente faça nos inputs do primeiro callback, eles vão fazer o seu cálculo, devolver um output e esse output de um dos componentes vai ser usado para ligar um segundo callback. Então, por instância, toda vez que a gente fizer uma alteração aqui em cima, começa desencadeando tudo por consequência. O primeiro elemento controla todos os demais. Isso é uma estrutura em cadeia. Vamos ver na prática isso aqui acontecendo. A gente tem um dashboard bem simples aqui, que eu também peguei na documentação do Dash, onde eu tenho dois países, Estados Unidos e Canadá, através de um radio items e aqui embaixo eu tenho cidades desses países.

**[00:53]** E aqui embaixo eu também tenho uma div. Este primeiro elemento aqui, ele vai controlar esse radio items e também vai controlar esse texto que aparece aqui nessa div do final. Se eu troco, ele calcula para mim outras cidades aqui embaixo e troca para a minha frase também. Então, reparem, esse daqui controla este e controla este. Porém, esse de baixo aqui só controla esse daqui. Então, vocês devem estar imaginando que muito provavelmente este elemento aqui está servindo como input para esse elemento de baixo para a gente determinar quais são os itens que vão aparecer aqui uma vez que nós escolhemos os países de cima. E esses elementos que foram selecionados aqui estão sendo utilizados para a gente montar essa div de baixo.

**[01:38]** Isso aqui é um exemplo muito simples e muito prático do uso de callbacks em cadeia. Então, vamos ver como é que no código isso é feito e por que isso funciona e como isso funciona. Então, esse dashboard tem a seguinte cara. Eu vou explicar para vocês por partes. Primeiro, a gente tem os importos normais. Depois, a documentação do dash aqui, ele só importou um CSS padrão. Vocês podem até ignorar isso aqui. Acho que mais vai confundir do que vai ajudar. Aqui o dash está sendo instanciado e aqui ele criou um simples dicionário contendo dentro dele, cada elemento, uma lista. Então, eu tenho aqui as chaves como sendo Estados Unidos e Canadá e para cada um deles eu tenho uma lista com as cidades correspondentes em cada um deles e ele chamou esse dicionário de all options. Aqui embaixo, daqui até aqui, é a definição do layout.

**[02:25]** Então, o nosso layout começa com uma div até aqui. Reparem que eu tenho uma chave, ou seja, isso aqui é uma lista e aqui eu tenho o radio items. Então, é este o primeiro radio items aqui. Ele tem como elementos uma lista de todas as chaves aqui. Então, isso aqui, se a gente executasse esse keys, ele só vai retornar uma lista contendo Estados Unidos e Canadá e ele, por início, definiu que Estados Unidos é o que está marcado. E ele chamou isso aqui de CountriesRadio. Então, guardem essa informação. Isso aqui se chama CountriesRadio. Ele colocou um HR, que é essa linha vertical aqui. É só um elemento de estilo, pertence ao HTML. Depois a gente colocou um DCC radio items para colocar CitiesRadio e não fizemos nada, por enquanto deixamos vazio, porque isso aqui vai ser preenchido dentro do callback, programaticamente.

**[03:14]** Outro HR e uma DIV para colocar esse display. E aqui a gente tem três callbacks. O primeiro callback faz o vínculo entre este elemento e este elemento. Ou seja, aqui eu tenho o meu CitiesRadio sendo outputado em função do que eu tiver selecionado dentro do CountriesRadio. E o resultado aqui, como já expliquei anteriormente, é uma lista de dicionários contendo chave e valor para cada um desses elementos selecionados aqui em cima. Então, se a pessoa, por ventura, entrou com SelectedCountry, ele vai pegar o nosso dicionário ali, vai fazer a seleção naquele ponto, ou seja, selecionei Estados Unidos, ele vai determinar essas três cidades. E aí eu vou usar uma compreensão em listas aqui, misturado com uma compreensão em dicionários para montar esse dicionáriozinho que vai ser utilizado aqui.

**[04:03]** Então, essa é a forma que a gente usa para montar os elementos que vão dentro do radio items, como aquele, valor e chave. Eu também tenho um outro elemento aqui, aonde eu também vou determinar qual é o valor selecionado dentro do CitiesRadio. Então, o que ele faz? Ele pega, uma vez que o CitiesRadio aqui foi definido, essa função aqui vai servir de input para chamar esse segundo callback. E esse segundo callback vai pegar todas as novas opções e vai dizer que o primeiro valor selecionado é o primeiro elemento daqui. E aí, toda vez que a gente fizer qualquer alteração, tanto nos valores do CountriesRadio quanto do CitiesRadio, esses dois vão servir de input para atualizar essa terceira div que está aqui embaixo. Ele vai retornar essa stringzinha.

**[04:51]** Então, reparem o que está acontecendo. Se eu marcar o CountriesRadio, automaticamente ele vai atualizar o CitiesRadio, esse cara daqui de baixo. Quando esse cara é preenchido, essa segunda função aqui é chamada, ele vai marcar esse valor aqui. A gente tem que ter um valor marcado por início. E aí, por fim, qualquer alteração em qualquer um dos dois também chama essa segunda função. Então, esse é um conceito importante, onde muitas vezes o output de um callback serve como input de um outro callback. Reparem aqui, o output é o CitiesRadioOptions e ele também é input desse callback de baixo. Então, toda vez que eu atualizar aqui o CountriesRadioValue, ou seja, esse elemento aqui, ele vai chamar essa função, essa função vai atualizar esse valor.

**[05:40]** Quando esse valor é atualizado, ele chama essa outra função aqui e atualiza esse outro valor também. Então, esse conceito é importante vocês entenderem que isso acontece no código de vocês quando, porventura, qualquer callback tem como output algo que é input de outro. Então, isso pode ser útil para que vocês construam componentes especiais e técnicas diferentes no futuro.

---

← [O uso de States](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a01-o-uso-de-states.md) · [Quando callbacks são executados?](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a03-quando-callbacks-sao-executados.md) →
