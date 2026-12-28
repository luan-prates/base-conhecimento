---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Análise dos preços da gasolina no Brasil"
aula: 1
titulo: "Apresentação dos exercícios"
duracao: "05:03"
status: transcrita
conteudo_id: 1596
video_id: "cf238cce-da05-4a83-96c8-7b2c8a4ed011"
temas: []
---

# Apresentação dos exercícios

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Análise dos preços da gasolina no Brasil](da08-m07-analise-dos-precos-da-gasolina-no-brasil.md)

← [Quiz – Interagindo com bancos SQL com Pandas](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a06-quiz-interagindo-com-bancos-sql-com-pandas.md) · [Resolução dos exercícios – pt1](../m07-analise-dos-precos-da-gasolina-no-brasil/da08-m07-a02-resolucao-dos-exercicios-pt1.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Fala, pessoal. Então, para terminar esse módulo inicial, eu criei uma lista de exercícios bem grande, que, de certa forma, eu acho que contempla bem todas as ferramentas que eu apresentei até aqui. E como vocês devem ter percebido, a gente teve até agora uma, duas horas, mais ou menos, de aula, onde eu apresentei todas as ferramentas do pandas. Talvez vocês já tenham conseguido imaginar um pouco como aquilo poderia ser útil na vida enquanto cientista de dados. Mas a grande verdade é que dominar o pandas, assim como dominar a programação, exige muita prática. Muita e muita prática. Então, o que vai acontecer, galera? Eu criei essa lista aqui, que eu acho que é a primeira porta de entrada para vocês, onde eu quero que vocês peguem ela e, basicamente, o que vai ter?

**[00:46]** Dentro do nosso conjunto de dados, a pasta de datasets, que vocês já devem ter baixado e devem ter visto, tem uma série de arquivos que vão ser utilizados não só agora, mas ao longo dos outros projetos que eu colocar aqui no curso. E eu tenho dois arquivos em específico. Esse que eu chamei de gasolina 2000 e esse gasolina 2000 e 10+. Esses dois conjuntos de dados foram extraídos do Kaggle e contém informações sobre gasolina, preços de gasolina no Brasil. Vocês podem abrir aí no Excel ou mesmo no Jupyter. Eu estou utilizando o JupyterLab aqui. Fiquem à vontade para utilizar Visual Studio Code, PyCharm, Jupyter, JupyterLab. Eu vou fazer as coisas aqui. E eu quero que vocês trabalhem nesse arquivo aqui, que é o exercício pandas, que está junto das apostilas aqui em cima.

**[01:34]** Junto dele, vocês também têm a solução, que eu vou abordar na próxima aula. Mas a grande essência dessa aula aqui é que eu quero que vocês tentem resolver todas essas questões que eu coloquei, que são uma série de perguntas que eu quero que vocês explorem os dados usando tudo até aqui. Então assim, a melhor forma de aprender é, cara, tenta ler as perguntas, tenta quebrar um pouco a cabeça, tenta voltar nas aulas, tenta de fato colocar aquilo para rodar. Se não encontrou nenhuma forma na aula, aprende aí para o Google. Eu garanto para vocês que se vocês conseguirem encontrar alguma forma de resolver tudo isso aqui sem ver as respostas ou nada e realmente quebrar a cabeça, tentar entender como ir para a internet e encontrar as respostas que tem por aí, de fato vocês vão aprender pandas.

**[02:21]** Eu acho que o curso de pandas, como o curso de essência de dados como um todo, eu estou focando nesses próximos meses aqui em colocar muitos outros projetos, muitos outros exercícios para que vocês sejam expostos a coisas diferentes e tentem resolver aí, como eu já falei. E vocês vão perceber que algumas aulas que vão ter no decorrer desse curso aqui, elas são um pouquinho mais antigas. Eu gravei ela dois anos atrás e aos pouquinhos a gente vem atualizando. Então a gente vai ter aí uma certa variação de cenários, são diversos projetos diferentes, mas eu acho que a essência da coisa é tentem fazer. Estou sendo bem repetitivo com isso porque só assim vocês vão aprender. E eu mesmo aqui, ao tentar responder essas questões, teve algumas que eu tive que ir para a internet. Essa última, por exemplo, que eu até chamei de desafio.

**[03:06]** Fiquei um tempinho procurando porque eu nem sabia a resposta. E como eu comentei anteriormente, a melhor forma de aprender ciência de dados é a gente pegar algum conjunto e tentar colocar primeiro perguntas sobre ele e depois tentar encontrar as respostas. Então, de fato, eu já deixei bem clara a mensagem aqui. Eu fui bem repetitivo porque é bem importante isso. Agora vamos voltar ao que a gente tem aqui. Então eu tenho esse conjunto de dados. Vão reparar que ele tem aqui data inicial e data final. E qual que é a ideia? Aqui a gente tem uma série de... É um período no qual foi feita uma amostragem no Brasil inteiro em estados. Foram consultados diversos postos ao longo do tempo e a gente foi vendo aí o preço médio da gasolina, do etanol, do gás, do GNV. A gente tem alguns dados estatísticos sobre o desvio padrão e a média que estão encontrados em cada um desses estados.

**[03:52]** Preço máximo, preço mínimo, a margem da revenda. Basicamente, eu quero que vocês foquem nas colunas estado. A gente vai trabalhar especificamente com a gasolina. Nós vamos ver especificamente essa coluna, preço médio de revenda. E eu vou fazer uma série de perguntas sobre como se deu o preço da gasolina no Brasil. Como que evoluiu? Qual que era o estado mais caro na data específica? Vocês vão ter que usar algumas operações de combinação, porque a gente tem dois data frames diferentes. Nós vamos ter que trabalhar com séries temporais. Vocês vão ter que entender como fazer filtros. Então, eu deixei bem completo a aula aqui. Se vocês não tiverem afim de tentar resolver isso e de fato quiserem ir para a resposta, na aula seguinte eu vou mostrar para vocês a forma que eu fiz. Não é a única, existem muitas outras. Mas é o jeito que eu acho que, como eu tenho um pouco mais de experiência, talvez seja um pouco mais simples do que a solução que vocês tentarem de primeira.

**[04:45]** Deixo aqui essa mensagem. Essa mensagem vale não só para esse curso, mas para todos os outros cursos. Tentem praticar. Tentem pensar. Tem que desenvolver a cabeça de vocês enquanto programador. O cérebro tem que ser acostumado a olhar para um problema e pensar enquanto programação. E isso leva tempo.

---

← [Quiz – Interagindo com bancos SQL com Pandas](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a06-quiz-interagindo-com-bancos-sql-com-pandas.md) · [Resolução dos exercícios – pt1](../m07-analise-dos-precos-da-gasolina-no-brasil/da08-m07-a02-resolucao-dos-exercicios-pt1.md) →
