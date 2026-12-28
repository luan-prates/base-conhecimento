---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 8
titulo: "Regressões Polinomiais 1"
duracao: "03:23"
status: transcrita
conteudo_id: 1239
video_id: "08e2c512-d997-4d34-bfeb-0a72e803db30"
temas: []
---

# Regressões Polinomiais 1

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Implementando o Gradient Descent](../m02-como-os-modelos-de-machine-learning/da22-m02-a07-implementando-o-gradient-descent.md) · [Regressões Polinomiais 2](../m02-como-os-modelos-de-machine-learning/da22-m02-a09-regressoes-polinomiais-2.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Agora a gente vai começar a trabalhar com uma classe de modelos que são um pouquinho mais complexos do que a gente viu até agora. Então, aqui a gente vai ter os modelos polinomiais. Então, nós vamos trabalhar com um método chamado regressão polinomial, que vai tentar encontrar os parâmetros desse modelo. O que é isso? Até agora, a gente trabalhou com modelos lineares, ou seja, a gente tinha parâmetros θ0 e θ1, que eles eram utilizados dentro de uma equação linear da seguinte forma. Y vai ser igual a θ0 mais θ1 vezes X. Essa classe de modelos aqui, pela natureza matemática dela, ela produzia retas, relações lineares entre X e Y.

**[00:45]** O parâmetro θ0 e o parâmetro θ1, a única capacidade que eles tinham era de alterar a inclinação da nossa reta, ou seja, o θ1, quanto maior ele fosse, mais inclinada era a nossa reta, quanto menor, menos inclinado. Se o θ1 fosse negativo, a nossa reta seria para baixo. E o θ0 vai indicar no eixo Y aonde que minha reta corta o eixo, ou seja, este ponto aqui. Este ponto é determinado por θ0 e essa inclinação aqui é determinada por θ1. O problema é, esse modelo por si só é muito simplista. Ele não consegue entender relações entre X e Y que não sejam lineares. A ideia de um modelo polinomial e das regressões polinomiais é a gente conseguir entender relações muito mais complexas que, eventualmente, podem existir nos dados.

**[01:38]** Então, vamos supor aqui que eu tivesse um conjunto de dados que se portasse desta forma. Se existisse, por ventura, alguma relação exponencial entre os dados. A minha reta, no máximo, ela seria uma simplificação boba desse modelo aqui que eu fiz, que é uma curvinha aqui, inclinadinha, que seria essa curva em azul claro aqui. E o meu modelo em verde, ele só poderia fazer uma simplificação não muito correta. O que a gente estaria fazendo, nesse caso, se a gente tentasse fitar a curva verde a um modelo real que pede um modelo mais complexo? A gente estaria errando. O nosso modelo não seria capaz de compreender as relações entre os dados. Então, por isso que se faz necessário a gente encontrar modelos mais complexos.

**[02:24]** E a primeira forma que a gente tem de encontrar modelos mais complexos é simplesmente alterando essa equação aqui. Eu poderia dizer que y agora vai ser igual a, por exemplo, um θ0 mais um θ1 vezes x. E eu poderia criar um θ2 e colocar x² ou x³ ou x⁴ ou x elevado a e. Poderia colocar outras formas dessa curva aqui. Eu poderia inserir outros termos que permitiriam a essa estrutura matemática aqui, dependendo do parâmetro, encontrar fórmulas entre x e y muito mais complexas. Então, a gente vai começar trabalhando com o modelo polinomial de ordem 2, que a gente olha pelo termo x² aqui. Mas no futuro a gente pode ir x³, x⁴, x⁵ e assim por diante.

**[03:13]** E essa curva aqui, cada vez mais ela pode ficar bem complexa em função da ordem do meu polinômio. Vamos para o código agora fazer isso aqui.

---

← [Implementando o Gradient Descent](../m02-como-os-modelos-de-machine-learning/da22-m02-a07-implementando-o-gradient-descent.md) · [Regressões Polinomiais 2](../m02-como-os-modelos-de-machine-learning/da22-m02-a09-regressoes-polinomiais-2.md) →
