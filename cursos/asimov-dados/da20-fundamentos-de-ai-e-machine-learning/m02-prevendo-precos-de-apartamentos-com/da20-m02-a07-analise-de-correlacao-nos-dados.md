---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de AI e Machine Learning"
modulo: "Prevendo preços de apartamentos com Machine Learning"
aula: 7
titulo: "Análise de correlação nos dados"
duracao: "04:13"
status: transcrita
conteudo_id: 1925
video_id: "53e55fd3-e74b-43f0-89e8-0bde377512e9"
temas: []
---

# Análise de correlação nos dados

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de AI e Machine Learning](../da20-fundamentos-de-ai-e-machine-learning.md) › [Prevendo preços de apartamentos com Machine Learning](da20-m02-prevendo-precos-de-apartamentos-com.md)

← [Correlação](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a06-correlacao.md) · [Como funciona o treino?](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a08-como-funciona-o-treino.md) →

Material: <https://drive.google.com/file/d/1-8weX1aN-ua3VGBGLWjNuFamtkFwv7aK/view?usp=sharing>

## Transcrição

**[00:00]** E tem uma imagenzinha bem legal aqui no artigo da Wikipédia sobre correlação, que eu abri maior aqui, que aqui a gente consegue ver alguns valores numéricos, porque é possível matematicamente calcular quão correlacionados estão duas variáveis. Eu não vou entrar em detalhes nesse curso agora sobre como fazer isso, mas a gente consegue chegar a valores e a correlação matemática, dependendo do modelo que a gente usa, ela varia entre "-1 e 1". Então, quando a gente tem uma variável que possui dois variáveis, porque lembra que a correlação é entre duas coisas, possui correlação 1, elas estão muito correlacionadas, é muito forte a ligação entre as duas. Quando elas possuem valor zero, uma variável não tem nenhuma relação com a outra. E quando elas possuem valor "-1", elas têm uma correlação muito forte negativamente.

**[00:47]** E elas podem se situar em qualquer ponto desse degradê. Então, nessa imagem aqui, imaginem que a gente tem um eixo cartesiano aqui, que eu tenho o eixo x e o eixo y, e se eu plotasse duas variáveis, o valor de x e o valor de y, de duas coisas ao mesmo tempo, tivesse um gráfico assim e calculasse a correlação matemática delas, nessa incidência aqui eu teria correlação 1. Aqui eu teria uma correlação 0,8, porque percebam, os pontos não estão precisos ao longo de um eixo de correlação 1. Eles têm uma certa variância, mas eles têm uma correlação muito alta, 0,8 é muito alta. Eu posso dizer que praticamente x, eu tendo o valor de x, eu quase consigo fazer um modelo para inferir o valor de y com muita precisão. Quando eu começo aqui, ter 0,4, por exemplo, reparem que tem uma grande variabilidade, que a gente até tem uma relação positiva entre os dois, porque o x cresce para cá e o y cresce para cá, mas essa relação entre os dois aqui de 0,4 já não é tão mais forte.

**[01:44]** E o zero, ele se comporta como uma bolinha. E aqui eu inverteria, começaria a ter correlações negativas de 0,4, depois de 0,8 e aí o menos 1. E um detalhe muito importante desse gráfico é essa parte aqui de baixo. Reparem que independente da inclinação, a correlação vai ser sempre 1. Por quê? Porque a correlação não me diz qual que é a intensidade da dependência entre as duas, ela me diz apenas que quando uma cresce, a outra cresce em 100% das vezes que eu vi. Então aqui ele está dizendo mesmo que haja uma pequena subida, essa aqui por mais que suba mais, a correlação entre elas é sempre 1, independente da inclinação. E aqui ele fez até alguns desenhos aleatórios e calculou na correlação, não existe correlação entre essas variáveis aqui, curiosamente.

**[02:32]** Então voltando para o nosso projeto aqui, eu tenho uma forma muito simples dentro do Pandas de calcular o que a gente chama de uma matriz de correlação. Isso aqui pode parecer bem confuso, mas reparem que todos os valores que estão aqui, estão aqui. Então ele repetiu as colunas e as linhas. Então isso aqui é uma matriz e cada ponto dessa matriz, ele calcula a correlação entre duas variáveis. Então o que eu tenho interesse em saber aqui? Eu tenho interesse em saber como as variáveis se correlacionam com o preço. E o que eu vou fazer? Eu vou dar uma ordenadinha neles. Eu vou dar um sort values e eu vou dar um ascending igual a false. Só para a gente ordenar do maior para o menor. Então o primeiro deles é o preço. Obviamente o preço vai se correlacionar com o preço, em 1, porque ele é ele mesmo.

**[03:17]** Aqui eu tenho o size, ou seja, o tamanho do apartamento é a variável que mais se correlaciona com o preço. Em tese, quanto maior o apartamento, mais caro ele fica o aluguel dele. Condomínio também. Estacionamento, o fato de ter estacionamento justifica muito bem o preço, só que não tanto quanto o size. Aqui no caso, quantidade de vagas, quantidade de suítes, quantidade de banheiros, de quartos. E aqui o fato de ter piscina, se está mobiliado e elevador, justifica um pouco. Até porque, se vocês lembrarem, esses valores aqui são ou 0 ou 1. Dificilmente eles vão ficar tão certinhos no gráfico de correlação quanto esses aqui. Então agora a gente terminou a terceira etapa, deu uma boa visão sobre os nossos dados, a gente entendeu tudo que a gente tem. Eu acredito que a gente está bem pronto para conseguir agora tentar montar um modelo de Machine Learning utilizando esses dados.

**[04:03]** Como eu comentei com vocês, vão ser necessários alguns ajustes nos dados que eu vou fazer nas próximas aulas. Mas em tese a gente já pode dizer que eu realmente compreendo o que eu estou trabalhando.

---

← [Correlação](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a06-correlacao.md) · [Como funciona o treino?](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a08-como-funciona-o-treino.md) →
