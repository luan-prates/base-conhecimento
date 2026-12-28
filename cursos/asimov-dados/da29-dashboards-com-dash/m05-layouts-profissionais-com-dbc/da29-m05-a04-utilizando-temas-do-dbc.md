---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Layouts profissionais com DBC"
aula: 4
titulo: "Utilizando temas do DBC"
duracao: "04:55"
status: transcrita
conteudo_id: 1808
video_id: "0fad17a1-de5e-4295-b999-4a7616e8424b"
temas: []
---

# Utilizando temas do DBC

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Layouts profissionais com DBC](da29-m05-layouts-profissionais-com-dbc.md)

← [Revisão de CSS e como utilizar no Dash?](../m05-layouts-profissionais-com-dbc/da29-m05-a03-revisao-de-css-e-como-utilizar-no-dash.md) · [Componentes de Layout](../m05-layouts-profissionais-com-dbc/da29-m05-a05-componentes-de-layout.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Beleza, agora é hora de a gente começar, de fato, a utilizar o Dash Bootstrap Components e dar umas pequenas pinceladas na parte de estilização. Então, vamos lá. Eu vou abrir a documentação da biblioteca. Vocês entrem aí nesse site ou digitem Dash Bootstrap Components no Google. E ele tem um tutorial bem simples aqui de como a gente já conseguir customizar, mas primeiro vocês vão ter que instalar o projeto. Então, o que eu recomendo? Eu já tenho ele instalado aqui, mas eu recomendo que vocês abram o terminal de comando de vocês. Digite pip install-bootstrap-components ou se vocês usam pip3, pip3 install-bootstrap-components. E aí, feito isso, dentro do projeto vocês vão executar essa linha, ele vai dar que a instalação foi bem sucedida.

**[00:47]** E vocês vão vir no Python de vocês e vão dar import-bootstrap-components como dbc. Só para a gente poder ter acesso a tudo da biblioteca por um comandinho bem simples. Se vocês tentarem executar o projeto de vocês e der algum problema, é porque deu alguma coisa errada nessa instalação aqui. Mas não deve dar, porque é uma instalação bem simples. Então, eu tenho meu projeto rodando, eu vou apagar o nosso Stylus aqui. Vamos voltar para o nosso projeto original, ele está aqui com essa cara. E agora eu vou começar fazendo a primeira coisa que eu gosto dos meus projetos, que é customizando eles usando alguma folha de Stylus padrão do dashboard-strap-components. Então, ele tem até uma explicação de como ele faz aqui tudo o que a gente poderia fazer.

**[01:35]** O que ele está mandando? Ele manda a gente substituir, primeiro, claro, importar o dashboard-strap-components, depois ele diz, cara, substitui aí o teu external style sheets, que é puxa uma folha de Stylus externa, puxa um arquivo CSS contendo toda a estilização do teu projeto, de um caminho externo. E aqui ele tem os seus temas, tem vários desses temas que vocês poderiam colocar nos projetos. Então, eu vou copiar esse trechinho de código aqui, eu vou substituir pelo do meu projeto. Então, ele rodou aqui. E esse dbc.themes.bootstrap, existem muitas opções. Vocês podem ver essas opções clicando aqui em Documentation, em Themes, e vindo aqui embaixo e clicando em Bootstretch Themes.

**[02:22]** Então, aqui ele até diz, se vocês voltarem, que tem todas essas opções de temas aqui, é muita coisa, mas se vocês virem na prática, se vocês se interessam por alguma, a gente já tem várias delas aqui. Então, a gente tem algumas em escuro, umas com temas, com os botõezinhos aqui também, com a paleta de cores definida para o botão. Aqui uma nave barra vermelha com os botões dessa cara. Eu vou escolher um tema preto para ficar mais evidente para vocês agora, de que a gente realmente fez essa troca. Então, eu vou começar pegando esse tema aqui, que é o Darkly. Vamos ver como é que ele se comporta. Então, eu volto meu projeto, eu vou tirar esse Bootstrap aqui, vou dar um D, ele já sugeriu para mim ali, Darkly. Eu vou salvar e eu vou ver a cara que meu projeto ficou. Então, nesse caso, eu acho que não funcionou, porque o Darkly também tem um modo noturno.

**[03:12]** Aliás, é um modo noturno, ou talvez eu tenha que reexecutar, deixa eu ver. Eu vou cancelar o programa em rodar de novo, vou atualizar. É, agora funcionou, ele ficou preto. Então, reparem que aqui ele ficou preto, só que os nossos gráficos ainda estão brancos, não casou muito bem a cor do gráfico com a cor do projeto. Tem duas formas de fazer isso. Ou a gente atualiza o template do gráfico, que é o que eu vou fazer aqui agora, mas vai ter algumas aulas daqui para frente que eu vou mostrar uma outra forma que é bem legal, que esses mesmos desenvolvedores do Dash Bootstrap Components criaram uma outra bibliotequinha que permite que vocês troquem as cores dos gráficos para que as cores dos plots e dos gráficos fiquem certinho de acordo com a paleta de cores do tema que vocês escolheram. Não vou fazer isso agora, porque exigiria um pouquinho mais de explicação.

**[04:00]** Eu vou vir direto aqui na parte do meu callback que atualiza o template e aqui no fim eu vou colocar o seguinte, eu vou dar um update layout e eu vou passar template igual a plot.lib.underline.dark e eu vou colocar isso para todos os meus gráficos. Rodrigo, de onde eu tirei isso? Se vocês virem na documentação do plot.lib no Google e digitarem plot.lib template vocês vão ter essa página aqui e essa página fala sobre todos os templates possíveis. Eu peguei o plot.lib.dark e aqui embaixo ele até tem exemplos de como fica cada uma das cores. Então, aquela ali, o plot.lib.dark, eu acho que é o mais adequado para o nosso projeto.

**[04:45]** E aí está aí, a gente já conseguiu fazer uma troca simples de estilização no nosso projeto usando o Dash Bootstrap Components e alterando o tema do nosso gráfico.

---

← [Revisão de CSS e como utilizar no Dash?](../m05-layouts-profissionais-com-dbc/da29-m05-a03-revisao-de-css-e-como-utilizar-no-dash.md) · [Componentes de Layout](../m05-layouts-profissionais-com-dbc/da29-m05-a05-componentes-de-layout.md) →
