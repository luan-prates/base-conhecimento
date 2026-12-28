---
tipo: aula
curso: "Analista de Dados"
disciplina: "Gráficos Interativos com Plotly"
modulo: "Gráficos avançados"
aula: 4
titulo: "Mesh3D"
duracao: "03:04"
status: transcrita
conteudo_id: 1573
video_id: "37652582-799a-4e33-bae8-cfd680eb4f99"
temas: []
---

# Mesh3D

[Analista de Dados](../../00-analista-de-dados.md) › [Gráficos Interativos com Plotly](../da28-graficos-interativos-com-plotly.md) › [Gráficos avançados](da28-m03-graficos-avancados.md)

← [Candlestick](../m03-graficos-avancados/da28-m03-a03-candlestick.md) · [Plotly Express](../m03-graficos-avancados/da28-m03-a05-plotly-express.md) →

Material: <https://drive.google.com/file/d/1lkAZJxeWYnjdJ2nNrmSvW91y2Lau6wm6/view?usp=sharing>

## Transcrição

**[00:00]** E o último tipo básico de gráfico do Plotly que eu queria apresentar para vocês são os Mesh 3D. Então, eu quero criar superfícies tridimensionais que a gente pode ir interagindo com elas e visualizando ela de ângulos diferentes. Então, para isso eu vou criar aqui três vetores bem grandes, de tamanho N, no caso 70, e eu vou criar, vou multiplicar ele por alguns valores só para a gente ter, como é que eu vou dizer, amplitudes diferentes entre cada um deles. Então, eu criei uma variável X, que vai ser 70 vezes essa variável aleatória, um Y que é 55 e o Z igual a 70. Então, se a gente quisesse visualizar eles, por exemplo, vou colocar aqui o X, eu tenho alguns exemplos do X aqui, o Y também, e assim por diante. E eu quero visualizar isso aqui em três dimensões. Eu poderia utilizar o heatmap, mas ele não ficaria muito bom, porque lembrem, ele precisa de um valor categórico.

**[00:53]** Então, é muito, caso a gente queira visualizar três dimensões e a gente quer especificar a terceira dimensão, que é algo que a gente não consegue nos histogramas em duas dimensões, o Mesh 3D nos ajuda bastante para isso, fica um gráfico bem legal, bem interativo. Então, para isso eu vou vir aqui, vou colocar um low.figure, vou passar o data e o parâmetro que ele pede é Mesh 3D. Aqui eu abro parênteses e passo X como sendo igual a X e Y igual a Y e Z igual a Z. Eu vou colocar também uma opacidade de 0.5 e vou visualizar isso aqui. Como sempre, faltou só o fig.show. Então, reparem, aqui a gente tem um gráfico tridimensional das variáveis X, Y e Z combinadas, eu vou reduzir um pouquinho esse gráfico para a gente ver como é que ele se comporta.

**[01:40]** E eu poderia vir aqui e ficar dando um zoom e olhando melhor essa superfície e entendendo como é que ela se comporta. Como ela foi feita a partir de valores aleatórios, a cara dela não diz muita coisa para a gente, mas se porventura isso aqui fosse latitude, longitude e altura de um terreno, eu poderia plotar até a topografia dele utilizando o plotly, visualizar como é que ele se comportaria, que é um mapa, ficaria bem legal de se ver. Então, é um gráfico bem simples de se fazer, vocês reparam que não tem muita complexidade aqui, eu poderia só no máximo trocar a cor dele. Vamos passar aqui, por exemplo, um RGB, FF0912, ele aceita RGB, trocou para um vermelho aqui e fiquem à vontade para trocar da forma como vocês quiserem. Então é isso, espero que tenham entendido essas funções mais básicas do plotly, todas que eu apresentei até agora são as principais, existem muitas outras na documentação, mas vocês vão perceber que toda a essência do plotly é muito parecida com a que eu apresentei lá no começo e que eu vim apresentando até aqui, é a gente criar uma figure, passar um data e dependendo do tipo de gráfico que eu criar, eu vou trocar lá, go, ponto, o tipo de gráfico diferente.

**[02:44]** E se eu quiser criar múltiplas representações, eu uso make subplots. Espero que tenha ficado claro e na próxima aula a gente vai começar a estudar o plotly express, que é uma simplificação desses métodos que a gente viu aqui, só para conseguir criar alguns gráficos um pouquinho mais fáceis, através de uma função que o plotly nos apresenta. Então, até a próxima.

---

← [Candlestick](../m03-graficos-avancados/da28-m03-a03-candlestick.md) · [Plotly Express](../m03-graficos-avancados/da28-m03-a05-plotly-express.md) →
