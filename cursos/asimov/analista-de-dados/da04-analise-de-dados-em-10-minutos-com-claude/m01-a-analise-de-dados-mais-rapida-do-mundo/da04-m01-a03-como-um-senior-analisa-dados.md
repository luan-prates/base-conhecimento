---
tipo: aula
curso: "Analista de Dados"
disciplina: "Análise de dados em 10 minutos com Claude Code"
modulo: "A análise de dados mais rápida do mundo"
aula: 3
titulo: "Como um sênior analisa dados?"
duracao: "04:52"
status: transcrita
conteudo_id: 75927
video_id: "af50a04f-96d3-4144-a781-30089399c4ac"
temas: []
---

# Como um sênior analisa dados?

[Analista de Dados](../../00-analista-de-dados.md) › [Análise de dados em 10 minutos com Claude Code](../da04-analise-de-dados-em-10-minutos-com-claude.md) › [A análise de dados mais rápida do mundo](da04-m01-a-analise-de-dados-mais-rapida-do-mundo.md)

← [O passo a passo da análise](../m01-a-analise-de-dados-mais-rapida-do-mundo/da04-m01-a02-o-passo-a-passo-da-analise.md) · [A estrutura ideal do projeto](../m02-entendendo-como-tudo-funciona/da04-m02-a01-a-estrutura-ideal-do-projeto.md) →

Material: <https://drive.google.com/file/d/1YAxiCA97EGnPjOj1Snh2x2CmtZBDex7a/view?usp=sharing>

## Transcrição

**[00:00]** Bom galera, então nessa aula bem curtinha aqui, eu quero só explicar para vocês por que um setup de análise de dados precisa funcionar dessa forma. Lembrando que aqui eu estou falando de uma análise de dados exploratória, que geralmente é feita num notebook desses, escrevendo bastante código, gerando gráficos, testando duas, três vezes a mesma coisa até ficar legal. E a melhor forma de fazer esse tipo de análise é da forma que está estruturada aqui, onde tu bota uma pergunta, tu gera algum código pequeno para avaliar a coisa. Então, quais produtos são campeões de faturamento do ano? Eu estou pegando aqui os dados nessa variável df, estou agrupando por produto, olhando para o faturamento de cada produto e somando, e depois dando um ordenamento. Isso tudo são funcionalidades do pandas, vocês podem aprender mais lá no curso de pandas. Mas o importante aqui é entender que teve uma linha aqui para fazer análise de dados, e a segunda linha foi só para aplicar uma formatação aqui, que ele converteu para reais e ficou um pouquinho mais bonitinho para a gente enxergar.

**[00:55]** Só que as análises têm que ser feitas nesses blocos pequenos de código, e o que acontece quando a gente tenta analisar dados com uma IA? Se a gente não tiver uma estrutura de projeto que force ela a agir dessa forma aqui, ela vai retornar um bloco gigantesco de código, geralmente dentro de um bloco desse só, com 100 linhas, 200 linhas, fazendo todas as análises de uma vez, salvando todas as figuras dentro de uma pasta, o que beleza, pode até funcionar se tu estiver apressado, se tu só quiser fazer uma análise muito rápida. Só que depois você não consegue voltar para isso, você não consegue entrar lá e fazer uma pequena alteração aqui, e ver qual é o resultado, e avaliar se as coisas estão fazendo sentido. De repente, eu quero só mudar essa legenda aqui desse texto, para gerar essa figura aqui diferente. Talvez eu gostei dessa tabela aqui de faturamento mensal, e eu quero salvá-la como arquivo CSV separado.

**[01:43]** Então, eu poderia criar uma célula aqui embaixo, e escrever algum código como faturamento mensal to CSV dados faturamento mensal ponto CSV. Ou seja, eu estou usando o IA para gerar bastante do código da análise de dados, gerar todas essas coisas para mim, mas ao mesmo tempo no formato que fica lógico, que eu consigo entender cada parte do que está acontecendo, e se for o caso, eu consigo entrar e modificar o código que ela gerou, ou até mesmo criar novo código que eu vá lá e crie. Outro ponto importante, no setup que eu criei aqui, sempre que possível, eu estou gerando um gráfico, e eu estou gerando uma tabela aqui de resumo, e algum texto explicativo aqui. E pode parecer besteira, ou talvez vocês achem que a IA esteja escrevendo coisa demais aqui, só que quando vocês forem voltar para essa análise daqui uma semana, ou forem entregar isso para um colega de vocês, ele vai ver um monte de código solto, um monte de código confuso, e sem ter essa clareza aqui do que foi observado com uma certa análise, ou o que esse código está tentando fazer com base na pergunta que está aqui em cima, fica às vezes inviável de entender o que o código está fazendo.

**[02:50]** Se não tivesse a estrutura onde você monta uma pergunta, faz uma análise, gera um gráfico, e explica um pouco do que você observou. E com isso, eu criei uma estrutura que já tem alguns valores padrão bem úteis, então os gráficos que são gerados aqui já têm um padrão esteticamente agradável, bem claros de serem observados, mas que ao mesmo tempo permitem que a gente vá lá e modifique as coisas, se eu quiser passar gráficos de referência, ou se eu quiser forçar algum tipo de gráfico específico que eu prefira. E além disso, como vocês viram lá na primeira aula, o agente está pronto para me fazer perguntas também. Então, se tiver alguma análise que eu estou querendo fazer, mas que não ficou muito claro, porque o texto não está muito claro, ou porque eu não considerei algum ponto lá da análise, eu estou fazendo o agente confirmar comigo primeiro qual é a coisa que eu quero observar. Porque é muito comum acontecer isso, eu vou lá e peço para ele analisar os dados, mas tem alguma dúvida que surge ali, que seria até natural de uma pessoa ter aquele mesmo tipo de dúvida da natureza dos dados, só que se a gente entregar na mão de um AI qualquer, ela vai lá e vai analisar da forma que ela acha melhor, ela não pergunta de volta para a gente o que a gente quer fazer, ou qual é o tipo de dado que a gente está querendo trabalhar.

**[03:52]** E beleza, pode ser que esse não seja o melhor setup que vocês encontrem por aí, talvez no futuro isso mude, pode ser que mude a IA, pode ser que mude o programa, pode ser que mude N coisas diferentes. Mas galera, eu estou testando de fato diversas IAs para análise de dados, para trabalhar com dados no dia a dia mesmo, pegando dados até da própria Zmove, e esse setup aqui foi o primeiro setup que eu encontrei que realmente me senti mais produtivo no dia a dia. Então, eu não estou falando aqui de um exemplo bobinho, tosco para ilustrar alguma coisa, mas de algo que eu pessoalmente estou utilizando no meu dia a dia para trabalhar com análise de dados. E claro, aqui a gente está usando o Cloud Code no terminal, mas vai funcionar da mesma forma com os plugins do Cloud Code para VS Code, PyCharm ou qualquer outro programa. Aqui eu estou em Linux, que é mais ou menos a mesma forma que funciona no Mac, mas eu também testei esse setup em Windows e funciona da mesma forma.

**[04:41]** Mas chega de conversa e vamos passar para a parte onde eu vou explicar para vocês o que tem de fato na estrutura do projeto que está ajudando o Cloud a trabalhar com esse analista de dados sênior. Então, bora lá para a próxima aula.

---

← [O passo a passo da análise](../m01-a-analise-de-dados-mais-rapida-do-mundo/da04-m01-a02-o-passo-a-passo-da-analise.md) · [A estrutura ideal do projeto](../m02-entendendo-como-tudo-funciona/da04-m02-a01-a-estrutura-ideal-do-projeto.md) →
