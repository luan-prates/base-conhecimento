---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Construindo dashboards com Dash"
aula: 10
titulo: "Callbacks com múltiplos inputs"
duracao: "06:26"
status: transcrita
conteudo_id: 1882
video_id: "06a9ad1f-2ac3-41e0-a018-0326dc202511"
temas: []
---

# Callbacks com múltiplos inputs

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Construindo dashboards com Dash](da29-m02-construindo-dashboards-com-dash.md)

← [Callbacks com gráficos](../m02-construindo-dashboards-com-dash/da29-m02-a09-callbacks-com-graficos.md) · [Quiz – 1](../m02-construindo-dashboards-com-dash/da29-m02-a11-quiz-1.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Então, para finalizar essa nossa parte inicial do curso de Dash, eu quero mostrar para vocês um último conceito, que é usando múltiplos inputs dentro de um mesmo callback para alterar um único componente. Então, eu tenho aqui um dashboard feito pela equipe do Dash, não fui eu que o desenvolvi, onde eles pegaram um conjunto de dados de estatísticas, várias estatísticas ao longo do tempo. Então, eu tenho aqui, por exemplo, emissões de CO2 total, eu tenho crescimento anual do PIB per capita no mundo, eu tenho taxa de fertilidade, no caso aqui ficou o mesmo, porque é o mesmo valor, a mesma coisa, energia usada equivalente para o PIB per capita. Tem uma série de informações que a gente tem aqui de dados estatísticos e econômicos do mundo inteiro, mas em essência não é isso, eu só quero mostrar para vocês como a gente faz para cada um desses componentes alterar o mesmo elemento aqui, que é essa figure.

**[00:52]** Então, o que a gente está vendo? Essa drop-down aqui da esquerda, ele está fazendo o plot no eixo X, e a gente pode controlar se a gente quer a escala desse eixo linear ou logarítmica. Eu também posso fazer o mesmo aqui no eixo Y, e eu posso ficar alterando os valores que estão no eixo Y, e eu posso alterar os valores no eixo X. Então, eu posso fazer estudos para saber se existe alguma correlação entre essas variáveis. Será que, por exemplo, emissão de CO2 tem a ver com o PIB per capita do mundo, elevação do PIB per capita do mundo? Será que a agricultura, o valor adicionado ao percentual do PIB tem a ver com a emissão de CO2? E ao longo dos anos, como é que foram esses dados? Então, a gente tem tudo isso aqui acontecendo ao mesmo tempo. Então, eu vou passar com vocês de novo, passo a passo, como é que esse projeto foi construído.

**[01:42]** Ele é um projeto relativamente simples, não tem muita complexidade. Então, de novo, o pessoal começou aqui importando esse CSS padrão e colocou no projeto Dash. Aqui fizeram a importação desse arquivo CSV, que, na verdade, vai dar o DataFrame, que vai ser utilizado para fazer esse gráfico. Colocaram aqui uma variável chamada Vable Indicators, que isso aqui vai ser utilizado para criar aquele drop-down menu. E aqui um detalhe importante, se vocês notarem, eles sempre começaram com esse HTML Div. A única diferença, colocaram essa caixa como um todo, e aqui eles criaram dentro desse Div, duas outras caixas que vão conter esses elementos aqui em cima. Então, ele tem um Div contendo um outro Div que fica à esquerda, e eles colocaram uma marcação aqui, um estilo específico dele de largura 48%, esse outro também 48%, flutuando à direita, com o display em line block.

**[02:40]** Então, por isso que os dois estão lado a lado. Isso aqui é CSS, gente, não se estressem. Se eu abrir esse cara, a gente vai ter um drop-down menu e um radio items, que seriam esses dois aqui. E essa Div aqui, ela é idêntica a essa Div aqui. A única coisa é que a gente está trocando os IDs deles. O que a gente tem aqui nesse de cima? Eu tenho o ID dele como sendo o x-axis, eu tenho os options dele. Então, lembrem, o option dele é feito por uma lista contendo dicionários, onde cada um desses dicionários tem que ter label, e o valor do label, e value, e o valor do value. Isso aqui é uma exigência do Dash. Então, eles fizeram dessa forma aqui, pegando o available indicators aqui em cima, e iterando dessa forma, utilizando compreensão em dicionários.

**[03:28]** E aqui escolheram um valor para iniciar, para deixar selecionado já. O radio item segue a mesma ideia, a única diferença é que, em vez de iterar sobre available indicators, eles iteraram sobre linear e logaritmo. Deixaram o valor pré-selecionado, e eles colocaram um parâmetro a mais aqui, de label style, ser colocado em line block. Por isso que ele fica dessa forma aqui. Então, essa foi a parte da esquerda, a parte da direita é a mesma coisa, a única diferença é os IDs, se vocês pararem para ver esse código, que acompanha a documentação, e o valor inicial que eles escolheram aqui, colocaram na mão um outro valor. Aqui embaixo a gente tem o espaço na qual o nosso gráfico vai conter, ele não tem nenhuma figure associada aqui, eles deixaram para fazer isso depois.

**[04:16]** Colocaram esse slider aqui embaixo, contendo a mesma essência do que a gente tinha na última aula, e é isso. Então, a princípio é isso, o layout dele, agora a gente precisa fazer ele funcionar. Então, o que diferencia esse projeto dos projetos que a gente viu até então? Esse projeto, vocês reparem aqui, essa lista contém uma série de inputs. Então, toda vez que houver alguma alteração em qualquer um desses valores aqui, essa função de baixo vai ser chamada. E reparem que ela tem uma quantidade de parâmetros idêntica à quantidade de inputs aqui. Então, se eu tiver uma alteração aqui no x-axis, por exemplo, ele vai passar esse valor para essa variável, e também vai passar todos os valores que já estão para todas as variáveis.

**[05:03]** Ele tira uma foto de todo mundo, sempre que houver alguma seleção dessas, e passa adiante para os outros caras. E aqui a gente tem todo o cálculo da figure. Então, ele seleciona o ano, ele pega e faz... Para cada um dos valores, ele pega as colunas, os valores da coluna X, os valores da coluna Y, plota isso dentro de uma figure com PX scatter, e faz algumas alterações no layout, baseado se ele é linear ou não, e aqui uma alteração só para ter um designzinho melhor. E aí retorna essa figure. Então, eu passei aqui um pouco rápido esse projeto, porque ele é um projeto que contém todas as essências e todas as ideias do que a gente já viu. E, em suma, é isso. A gente vai ter aqui um projeto onde todas essas variáveis alteram a mesma figure.

**[05:50]** Então, pessoal, se vocês quiserem fazer mais projetos e ver outras ideias que contém coisas acontecendo ao mesmo tempo, tem alguns projetos que eu coloco aqui adiante para vocês consultarem e estudarem melhor, mas eu vou fazer uso de tudo que está acontecendo, tudo que eu já expliquei aqui, porque, em suma, o Dash é isso. É a gente criar o layout, criar funções, decorar essas funções, dizer que elementos do layout estão ligados com quais e botar para rodar que ele funciona automaticamente para a gente. Então, qualquer dúvida que tenha ficado até aqui, de novo, deixe nos comentários abaixo. Um grande abraço e até a próxima.

---

← [Callbacks com gráficos](../m02-construindo-dashboards-com-dash/da29-m02-a09-callbacks-com-graficos.md) · [Quiz – 1](../m02-construindo-dashboards-com-dash/da29-m02-a11-quiz-1.md) →
