---
tipo: aula
curso: "Analista de Dados"
disciplina: "Gráficos Interativos com Plotly"
modulo: "Gráficos avançados"
aula: 3
titulo: "Candlestick"
duracao: "04:46"
status: transcrita
conteudo_id: 1572
video_id: "f186995f-0586-46e1-b662-7e9aa4b686e0"
temas: []
---

# Candlestick

[Analista de Dados](../../00-analista-de-dados.md) › [Gráficos Interativos com Plotly](../da28-graficos-interativos-com-plotly.md) › [Gráficos avançados](da28-m03-graficos-avancados.md)

← [Histogram2d e Heatmaps](../m03-graficos-avancados/da28-m03-a02-histogram2d-e-heatmaps.md) · [Mesh3D](../m03-graficos-avancados/da28-m03-a04-mesh3d.md) →

Material: <https://drive.google.com/file/d/1lkAZJxeWYnjdJ2nNrmSvW91y2Lau6wm6/view?usp=sharing>

## Transcrição

**[00:00]** Agora eu quero ensinar a vocês como trabalhar com candlesticks no Plotly. O que é candlestick? Candlestick é um tipo de gráfico muito comum para analisar dados financeiros, é uma forma de a gente visualizar como cotação de ativos no mercado financeiro se portou ao longo do tempo. Então, para caso vocês não tenham experiência, nunca tenham visto candlesticks, eu prefiro plotar ele antes e mostrar como a gente faz, para depois explicar o funcionamento. Então, aqui eu baixei alguns dados financeiros com a cotação de um ativo da Apple e como as ações da Apple evoluíram ao longo do tempo. Então, eu tenho aqui dados desde 2015 até 2017. A gente tem como abriu o pregão desse dia aqui, do dia 17 de fevereiro de 2015, quanto a Apple estava cotada, qual foi a máxima daquele dia, qual foi a mínima daquele dia e quanto o mercado fechou naquele dia e quanto foi negociado.

**[00:55]** Aqui eu tenho outras informações que eu não vou utilizar nesse gráfico, só essas cinco aqui, abertura, máxima, mínima e fechamento de volume para poder criar o nosso gráfico de candlestick. Então, a gente vai criar uma representação de cada dia para contar um pouco da história de uma forma mais adequada. Essa é a ideia do candlestick para simplificar essa visualização para a gente. Então, no plotly, o procedimento é sempre o mesmo, a única diferença é que cada tipo de gráfico vai pedir uma configuração diferente, mas vocês vão perceber que para entender isso aqui é questão de segundos, que nem eu vou mostrar aqui. Então, de novo, aqui go.figure, eu vou passar o data e nesse caso vai ser go.candlestick. E agora, o que ele pede? Ele vai pedir para a gente o X. Então, no X é muito importante que a gente passe a série temporal.

**[01:44]** Então, no X a gente tem que passar a série de tempo, que nesse caso vai estar em df na coluna date. Ele vai pedir a abertura, então eu vou passar df underline apple.open e eu vou copiar isso aqui várias vezes e ele vai pedir as outras informações. Então, eu tenho high, eu vou dizer que é apple.high, low que é apple.low e close que é apple.close. Se eu executar o meu gráfico, ah, faltou aqui o fig.show, se eu executar o meu gráfico eu tenho aqui um gráfico do tipo candlestick. Vamos interpretar esse gráfico, o que isso aqui significa? Reparem que a gente pode ter, dentro dele, dois tipos de cores. Eu só vou dar um zoom aqui.

**[02:33]** A gente vai ter sempre dois tipos de cores. Só um detalhe, para facilitar um pouco a leitura, eu vou colocar um parâmetro extra que ele vai tirar esse eixo de baixo aqui, porque isso aqui está complicando um pouco o meu zoom. Então, só parem e copiem esse valor que ele desabilita aquela janelinha de baixo que vem por padrão sempre. Agora facilita. Então, vamos lá. Ele sempre tem dois tipos de cores, cor vermelha e cor verde. Cor verde, obviamente, vai indicar quando o dia subiu, foi um dia que houve uma alta no preço do ativo e na cor vermelha a gente indica que tem uma queda no preço do ativo. Isso é importante para a gente entender que cada dia essa caixinha que a gente tem aqui representa uma coisa. Sempre a gente vai ter duas coisas, muito parecido com boxplot. A gente vai ter uma linha embaixo, uma linha em cima e uma caixinha.

**[03:19]** O ponto mais baixo da linha, se a gente for analisar aqui, é a mínima do dia. O ponto mais baixo da caixa vai variar a interpretação dele de acordo com a cor da caixa. Se é um dia de alta, então a base da caixa é o preço de abertura e o topo da caixa é o preço de fechamento. Se é um dia de baixa, esses dois valores se invertem. O topo da caixa é a abertura e a base da caixa é o fechamento. E essa linha aqui de cima é o valor máximo que o dia chegou. Vocês podem reparar também que vão acontecer alguns dias, eu vou só resetar o meu gráfico aqui, podem acontecer alguns dias aonde, por exemplo, esse cara daqui, a gente não tem nenhuma linha embaixo. Significa que a mínima do dia foi registrada na abertura do pregão.

**[04:04]** E o mesmo vale para a máxima do dia como esse valor aqui. Aliás, até tem uma fitinha aqui, até tem um tracinho para cima. Mas essa é a ideia do candlestick. Então, candlestick é um tipo de gráfico muito útil, muito conhecido para quem trabalha com finanças e trabalha no mercado financeiro e quer encontrar uma forma de utilizar o plotly para representar dados financeiros. Por padrão, a gente tem aquele range slider embaixo, que eu desabilitei aqui e ele vem como falso, eu vou colocar como true agora. E a gente pode também estar navegando nele, selecionando valores aqui embaixo e visualizar algum intervalo diferente. Poderia simplificar aqui, quero ver de semana a semana e posso ir navegando por ele. Eu não gosto muito dele, para ser sincero, mas fique à vontade se quiserem utilizar.

---

← [Histogram2d e Heatmaps](../m03-graficos-avancados/da28-m03-a02-histogram2d-e-heatmaps.md) · [Mesh3D](../m03-graficos-avancados/da28-m03-a04-mesh3d.md) →
