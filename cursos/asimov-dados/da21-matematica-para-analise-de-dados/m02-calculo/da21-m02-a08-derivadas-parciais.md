---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Cálculo"
aula: 8
titulo: "Derivadas parciais"
duracao: "06:27"
status: transcrita
conteudo_id: 1861
video_id: "b43c9822-ef77-4da0-a839-1944a81424b4"
temas: []
---

# Derivadas parciais

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Cálculo](da21-m02-calculo.md)

← [Derivadas para problemas de otimização](../m02-calculo/da21-m02-a07-derivadas-para-problemas-de-otimizacao.md) · [Quiz 1](../m02-calculo/da21-m02-a09-quiz-1.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:00]** E agora para finalizar o nosso estudo de derivadas e de cálculo, acho que esses aqui são os principais conceitos que vão ajudar vocês bastante a entender os modelos de Machine Learning, eu preciso comentar sobre derivadas parciais. Se vocês já entenderam o conceito de derivada, a gente estava trabalhando até então com o Y, que era uma função de uma única variável X. E aqui a gente colocava alguma funçãozinha com vários termos, X², mais 2X, qualquer coisa que ia gerar para a gente lá um certo gráfico. Então aqui a gente representava X, aqui a gente representava Y. Só que na grande maioria das vezes, na vida real inclusive, Y dificilmente vai ser uma função de um único X. Na grande maioria das vezes Y vai ser função de X1, X2, X3, vai ser função de muitas outras variáveis e muitas outras coisas. Se fosse função apenas de X1 e de um X2, a gente conseguiria representar um gráfico de três dimensões, onde eu teria o Y aqui, o X1 aqui e o X2 aqui, e aqui a gente passaria já a ter alguma coisa que seria uma superfície, por exemplo, uma montanha, um morro, por exemplo, porque a gente aumentaria o grau de dimensões. Se eu quisesse representar três dimensões aqui, eu teria uma dificuldade por conta da natureza, da nossa capacidade de visualização, que ela se encerra em três dimensões. Então a gente perderia a capacidade de fazer gráficos aqui, mas essa aqui, que é uma função de múltiplas variáveis, é a cara mais natural que essas funções assumem na vida real. Então para isso a

**[01:41]** gente precisa entender o que seria o conceito de derivadas parciais, e derivadas parciais nada mais é só a gente avaliar quanto o Y está variando em função de cada uma dessas variáveis ao longo do tempo. Então se antes a gente calculava a derivada dela em função de um único X, agora a gente vai começar a calcular a derivada de Y em função de X1, e isso aqui seria o que a gente chama de uma derivada parcial. Se a gente olhasse nesse gráfico aqui em três dimensões, seria a mesma coisa que eu queria calcular quanto que seria agora essa derivada, só que aqui existe um ponto. Falando um pouco de geometria, um pouquinho de visualização de planos, nesse plano aqui que a gente tinha em duas dimensões, a nossa tangente ela cai uma dimensão, ela é uma reta. Então se a gente tinha um plano aqui, ou seja uma folha que ficasse sentada dessa forma aqui, a nossa tangente ela é, ela volta uma dimensão e ela é uma reta.

**[02:43]** No caso de gráfico em três dimensões, a nossa tangente ela aumenta uma dimensão, ela é um plano que está tocando aqui naquele ponto onde eu coloquei a bolinha. E esse plano, se vocês perceberem, ele tem uma projeção aqui no eixo Y, isso aqui é um pouco difícil da gente conseguir compreender até, mas ele tem uma projeção aqui nesse eixo que ele vai ser uma reta aqui e uma reta aqui nesse outro eixo que está aqui atrás de X1 por Y1. Então quando a gente aumenta a dimensão, a nossa tangente cai uma dimensão. Nesse problema específico a gente vai sempre estar falando para poder entender completamente a derivada de Y, a gente precisa se referir a variável, as duas variáveis como elas estão impactando o meu Y.

**[03:33]** Então nesse caso, se o Y, por ventura, ele for uma função de X1 e de X2, a gente precisa calcular a derivada dele total como sendo a derivada dele em função da variável X1 e a derivada dele em função da variável X2. Se a gente tivesse uma equaçãozinha, por exemplo, 2X1 mais 3X2 ao quadrado, por exemplo, e a gente quisesse derivar isso aqui, como que a gente faria? A derivada de Y em função de X1, a gente derivaria normalmente o termo X1 e tornaria esse termo aqui constante, porque eu não estou avaliando quanto esse termo aqui impacta no Y quando eu estou calculando a derivada de Y por X1, eu estou calculando só esse cara daqui, então isso aqui não interessa.

**[04:31]** Eu desconsidero esse termo e eu trato ele como sendo uma constante. Então nesse caso aqui a derivada seria 2, porque imagina que eu tenho 1 aqui, e 1 desce multiplicando esse 2, 2 vezes 1 é 2, o meu X1 aqui, esse 1 perde um número, então eu multiplico ele por X0, se você lembrar de X0 igual a 1, então isso aqui é igual a 2. E o meu dy por dx2 seria eu tratar esse termo aqui como um termo constante, que não interessa, porque eu estou avaliando apenas por X2, e eu teria 2 que desce multiplicando, então eu teria 2 vezes 3, vezes X2, e agora eu vou reduzir esse termo, se eu tinha 2 agora é 2 menos 1, então o resultado final seria 6X2.

**[05:20]** Então esse aqui seria a derivada de Y em função de X2, e esse termo aqui seria a derivada de Y em função de X1, para essa função representada em 5. Não se estressem tanto com a técnica, mas sim com o conceito da coisa, o conceito é esse, como cada uma das variáveis influencia na variável descrita final aqui no Y de forma individual. Então é isso, está encerrado o nosso curso de cálculo, qualquer dúvida que tenha ficado sobre esses conceitos aqui, entre em contato comigo, posso regravar qualquer uma dessas aulas, se alguma das ideias aqui não ficou perfeitamente clara. Lembrem-se, tentem gravar as ideias, entender o conceito da coisa, e como eu comentei anteriormente, se vocês conseguirem visualizar isso na vida de vocês de alguma forma, eu acho que a missão desse curso aqui está feita.

**[06:16]** Próximo módulo a gente vai começar a discutir sobre álgebra linear e probabilidade estatística, que talvez a gente puxe alguns conceitos aqui de cálculo para lá.

---

← [Derivadas para problemas de otimização](../m02-calculo/da21-m02-a07-derivadas-para-problemas-de-otimizacao.md) · [Quiz 1](../m02-calculo/da21-m02-a09-quiz-1.md) →
