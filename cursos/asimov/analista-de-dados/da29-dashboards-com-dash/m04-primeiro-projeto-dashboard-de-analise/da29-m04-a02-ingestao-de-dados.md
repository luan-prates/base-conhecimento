---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Primeiro projeto – Dashboard de análise de vendas em supermercados"
aula: 2
titulo: "Ingestão de dados"
duracao: "06:25"
status: transcrita
conteudo_id: 1831
video_id: "59d5a81c-d6ee-4358-b06a-0f7ace0be5fe"
temas: []
---

# Ingestão de dados

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Primeiro projeto – Dashboard de análise de vendas em supermercados](da29-m04-primeiro-projeto-dashboard-de-analise.md)

← [Apresentação do projeto de vendas em supermercados](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a01-apresentacao-do-projeto-de-vendas-em-supermercados.md) · [Layout – Dashboard de vendas](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a03-layout-dashboard-de-vendas.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Então, para que vocês consigam replicar esse projeto, eu vou deixar um arquivo zipado aqui nessa aula, contendo uma estrutura básica, que é essa aqui. Todos os nossos projetos do Dash, a gente pode, claro, dispor de muitas formas diferentes. Eu vou apresentar para vocês depois outras formas, mas a forma que eu gosto de utilizar, que eu acho mais padrão, mais simples, para projetos simples, é a gente pegar e colocar tudo dentro de um único arquivo. Inclusive, essa aqui é a sugestão dos próprios desenvolvedores da biblioteca. Então, aqui em cima, a gente vai colocar os imports de todas as coisas que a gente vai utilizar no nosso projeto. Então, reparem, a gente tem aqui imports do Dash. Eu estou importando o HTML Components, o Dash Core Components. Aqui eu tenho algumas dependências de input e output para eu poder criar os meus callbacks.

**[00:47]** Aqui no meio, eu coloquei algumas bibliotecas auxiliares para manipulação de dados. No caso, eu vou utilizar o pandas e o numpy. E, por fim, eu coloquei as bibliotecas de criação de gráficos, o Plotly Express, como PX, e o GraphObjects, como Go. E depois, a gente instancia o nosso servidor e vai colocar uma parte layout, a parte de baixo callbacks, e aqui eu coloco o servidor para rodar. Então, essa é a estrutura mais básica. A gente vai ter uma sessão, depois de customização e estilização, onde eu vou apresentar outros formatos que vocês podem utilizar para construir projetos mais avançados. Projetos que podem ter múltiplas páginas, que podem ter muitos componentes, que vocês queiram, daqui a pouco, segmentar um pouco as coisas e não queiram colocar tudo dentro de um único arquivo. Mas esse aqui é para projetos mais simples, como é o caso desse.

**[01:34]** Então, eu vou partir daqui. Então, para a gente rodar o projeto, eu abri o meu terminal aqui, normalmente, eu vou simplesmente rodar esse meu arquivo, Python 3.index, e se vocês forem reparar, aqui, ignorem esse arquivo app, se vocês forem reparar, a gente já tem aqui o Supermarket Sales, que é o conjunto de dados que eu vou utilizar. Então, esse projeto aqui já roda, por si só, ele é acessível no navegador. Eu deixei aqui, rodando, numa outra porta, o projeto que eu quero replicar com vocês, e a gente vai ficar, de tempos em tempos, comparando os dois. O nosso projeto está rodando na porta 8050, então não tem nada, ele é simplesmente a tela branca, mas ele já existe. Se eu começar a colocar componentes aqui dentro, ele já vai funcionar. Então, vamos lá. Por onde eu gosto de começar os nossos projetos?

**[02:21]** A primeira parte, é a parte de ingestão e tratamento de dados. Então, dependendo da forma como vocês forem criar o projeto, se vocês quiserem consumir dados do tipo CSV, ou dados de algum banco de dados, ou fazer algum tipo de web scrapping, ou mesmo pegar dados de alguma API, eu gosto de ter um espaço aqui no começo, onde eu faço toda a manipulação de dados. Eu vou deixar aqui todos os dados já pré-carregados e tratados, para que eu possa utilizar eles no dashboard da forma mais fácil possível. Então, eu vou começar aqui importando esse nosso supermarket sales.csv aqui. Para isso, eu vou utilizar a função pd, do pandas, .read.csv e vou ler esse arquivo CSV. Como vocês devem ter percebido, eu gosto de depurar e ir testando e executando o meu código, usando o Jupyter, que fica aqui na direita do Visual Studio Code.

**[03:11]** Então, se vocês não configuraram o Jupyter ainda, ou estão com dificuldade para isso, voltem algumas aulas, tem um artigo que a gente colocou, que a gente tenta manter atualizado, para que vocês consigam ter essa mesma configuração. Então, eu coloquei o cursor aqui em cima, eu vou executar tudo isso aqui, vou usar o atalho Command Enter aqui no Mac, que no Windows é Alt Enter, se vocês configuraram assim, para executar no Jupyter tudo o que vocês selecionaram. Então, eu quero que ele execute tudo isso aqui, essa seleção aqui. Então, ignorem aqui em cima, porque eu executei isso aqui antes de ter importado pandas e etc. E aqui, se vocês repararem, eu tenho todos os imports. Eu poderia, inclusive, clicar naqueles pontinhos ali, e ele vai mostrar tudo o que ele já rodou e o tempo no qual ele rodou. Então, se eu selecionar só o dfData, eu tenho aqui o meu conjunto de dados.

**[03:58]** Aqui, eu acabei clicando, eu voltei que eu vou dar de novo. Está aqui. Então, eu tenho aqui o meu conjunto de dados, e todas aquelas informações que eu mostrei para vocês anteriormente, são elas que a gente vai usar. Eu não gosto muito de ver os dados aqui, eu acho que, às vezes, é mais fácil a gente simplesmente conseguir ficar olhando por um arquivo CSV, um leitor de CSV, ou um Excel, ou mesmo o Google Sheets, só para a gente poder ir se orientando e saber. Ah, eu quero essa coluna aqui e ali, eu quero essa aqui e talvez eu faça um filtro dessa forma. Então, é bom vocês terem o dado sempre próximo para poder refletir melhor sobre a construção do dashboard. Uma outra sugestão que eu gosto de dar é o seguinte. Antes de começar a projetar ele, peguem uma folha em branco, peguem um caderno, sei lá, como por exemplo esse aqui, façam um desenho de o que vocês querem. Eu quero ver essa informação, eu quero ter um botão que quando eu apertar ele vai acontecer isso aqui, quero poder ver meu dado dessa forma ou da outra.

**[04:52]** Por exemplo, eu já apresentei o projeto final que eu quero ter. É um projeto como esse, ele é relativamente simples, eu coloquei aqui filtros de cidades e eu quero poder trocar e analisar informações, tanto por rating, quanto por faturamento. Mas vocês olhando esse conjunto de dados, a gente poderia criar inúmeros outros dashboards. Por exemplo, qual que é a distribuição de tipos de membro em função da cidade? Será que existem cidades que têm tipos de membro diferente? Ou mesmo por gênero? Será que o gênero é importante para determinar o faturamento? Ou mesmo para determinar a cidade ou a branch? Então, enfim, tudo isso é bom de ter um planejamento a priori antes de sair programando, ok? Então, nesse caso aqui eu já tenho o carregamento dos dados, os dados eles vão ser bem simples, não tem nada demais aqui que eu tenha que fazer.

**[05:38]** O único ponto é que se eu der um ponto info nele, vocês vão perceber que aqui eu tenho o tipo das colunas e tem uma coluna em especial aqui que o Pandas não entendeu da forma como eu gostaria que ele entendesse, que é a coluna date. Então, se eu vir aqui e olhar a coluna date, reparem que a gente tem uma string aqui, cada elemento desse é uma string e eu precisaria que ele fosse um datetime. Então, eu vou simplesmente pegar e substituir isso aqui por ele e eu vou aplicar a função pd.toDatetime, que é uma função que vai transformar isso aqui... Vai transformar isso aqui, vou dar de novo, num datetime. E aí a gente conseguiria fazer plot usando isso e tal. Mas assim, como o nosso conjunto de dados é simples, a etapa de processamento é só isso nesse caso.

---

← [Apresentação do projeto de vendas em supermercados](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a01-apresentacao-do-projeto-de-vendas-em-supermercados.md) · [Layout – Dashboard de vendas](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a03-layout-dashboard-de-vendas.md) →
