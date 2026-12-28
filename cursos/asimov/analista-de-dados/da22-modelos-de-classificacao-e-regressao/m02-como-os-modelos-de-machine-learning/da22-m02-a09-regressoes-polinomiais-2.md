---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 9
titulo: "Regressões Polinomiais 2"
duracao: "06:12"
status: transcrita
conteudo_id: 1350
video_id: "675bf31b-bbe0-4ac3-aaa1-d22722caae56"
temas: []
---

# Regressões Polinomiais 2

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Regressões Polinomiais 1](../m02-como-os-modelos-de-machine-learning/da22-m02-a08-regressoes-polinomiais-1.md) · [Quiz – Regressão Linear e Fundamentos](../m02-como-os-modelos-de-machine-learning/da22-m02-a10-quiz-regressao-linear-e-fundamentos.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Então, aqui no código, vamos começar criando dados forjados que têm uma relação mais complexa entre a variável X e Y e vamos pedir para o nosso modelo de inteligência artificial entender quais são esses parâmetros. Então, vou começar definindo uma variável M, aonde eu vou criar 100 pontos e eu vou dizer que a minha variável X vai ser 6 vezes um np.random.range e range normal, ou seja, ele vai criar números de 0 a 1. Eu vou multiplicar esses números por 100. Eu quero criar M números de tamanho 1, ou seja, apenas um vetor, é 100 por 1, e vou subtrair de 3. Se eu ver agora o meu X, vou dar um simples plot nele, eu tenho números de menos 3 a 3. E eu vou pegar esse mesmo X e eu vou criar uma relação aqui bem específica que eu vou colocar 0.5 vezes X² mais X mais 2 e eu vou adicionar um componente aleatório para eu ter uma certa oscilação nos dados, para a gente fazer com que esses dados tenham mais cara de dado real, porque na vida real a gente nunca vai ter uma relação tão clara entre esses dois valores.

**[01:07]** Então, a única diferença vai ser que eu vou colocar um randN aqui e eu vou plotar esses valores para vocês verem o que a gente acabou de fazer. Eu coloquei um mais 6 sem querer, vou só tirar esse mais 6 aqui. Então, reparem agora que toda vez que eu executo, a princípio, a gente tem uma relação aqui de certa forma quadrática entre os valores. A gente até poderia passar uma curva aqui no meio, mas o melhor modelo possível nesse caso seria um modelo que passasse por aqui e viesse aumentando aqui no final e tivesse uma forma de curva. Então, como eu comentei anteriormente, eu, como pesquisador, ao ver esses dados, eu deveria saber que existe uma relação quadrática entre esses dados e talvez um modelo linear não fosse adequado para capturar bem a essência deles. Então, sabendo disso, eu vou começar utilizando uma classe do Scikit Learn dentro do módulo preprocessing e ele vai ser o polynomial features.

**[02:02]** O que esse modelo vai fazer? Se eu estou presumindo que o meu conjunto de dados é quadrático, eu tenho que alterar o meu valor X de forma que eu permita que o meu modelo encontre parâmetros θ0, θ1 e θ2 e que se encaixe dentro desses conjuntos de dados e que a gente consiga fitar alguma curva. Então, para isso, eu não posso simplesmente passar o X para ele e o Y porque ele só vai ter um parâmetro para conseguir encontrar, que seria o θ1. E eu vou fazer exatamente o que eu fiz anteriormente quando eu adicionei aquele valor 1 na coluna ao lado do X que permitia que existisse um θ0 que se encaixasse lá dentro. Então, o que eu vou fazer? Eu vou criar uma variável que eu vou chamar de polyfeatures, ela vai ser essa classe que eu acabei de importar e o grau do meu polinômio vai ser 2.

**[02:49]** E eu vou colocar aqui o parâmetro include bias, como falso. E agora eu vou alterar a minha variável X, que vai ser a X polinomial, para esse meu polyfeatures e eu vou aplicar o método fit transform. Então, eu vou passar o meu X e olha o que aconteceu. Agora, além de incluir o meu valor X, que é esse valor que está aqui, eu incluí o valor quadrático dele. Esse tipo de transformação, quando a gente tenta fazer uma regressão linear nos meus dados com termos quadráticos, vai permitir que o modelo encontre um parâmetro que ele deveria multiplicar essa casa aqui e esse valor aqui para chegar nessa relação entre os dois. Então, isso aqui é muito importante, porque eu estou, a priori, partindo do princípio que o meu modelo tem uma relação quadrática.

**[03:37]** Eu, como pesquisador, olhei para eles e acho, bom, talvez haja uma relação quadrática nos meus dados. Vamos tentar fitar esse modelo aqui. Então, aqui tem um pouco do toque humano, um pouco do toque da intuição em relação ao problema como um todo. E aí, feito isso, eu vou fitar um modelo linear, como eu já havia feito anteriormente. Eu só preciso importar ele. Então, eu venho aqui e coloco from scikit-learn.linearmodel import linear regression. Eu vou instanciar esse modelo e eu vou dar que o linear regression vai ser um simples fit entre o X transformado, no caso polinomial, e o meu Y. Ele fez a transformação, aqui ele não apresentou muita coisa. Se eu pegar e pedir para ele as variáveis intercept, ele vai me dar onde ele acha que é a interseção entre essas duas variáveis. E se eu pedir para ele o coefs, ele vai me dar as estimativas dele dos coeficientes.

**[04:26]** O que ele fez aqui? O interseção, como eu comentei anteriormente, é onde ele acha que essa curva corta no zero. Quando a gente criou o nosso modelo, a gente colocou esse termo 2 e a presunção dele é que ele seja 0.1. Quando eu coloquei o primeiro termo, eu multipliquei por 1. Então, ele colocou 0.96. E o segundo termo que multiplica o X quadrado, ele colocou 0.50, que é muito próximo a isso. Então, apenas esse termo aqui foi o termo que ele acabou não ficando muito próximo do modelo real. Foi o que eu construí no meu dado. Mas mesmo assim, a projeção que ele fez está muito boa. Vamos visualizar isso aqui? Então, para isso, eu teria que vir aqui, usar um plt.scatter, X e Y. Eu quero ver os meus dados normais. E aqui eu vou colocar de novo o X scatter e eu vou pegar o nosso próprio modelo e eu vou passar o X poly para ele.

**[05:14]** E aqui eu vou pedir para ele dar um predict. E olha lá, está aqui a projeção que ele fez. Essa é a curva que, do ponto de vista dele, melhor representam os nossos dados. Então, essa é uma forma bem simples e bem intuitiva de a gente começar a aumentar um pouco a complexidade do nosso modelo. Sendo bem sincero com vocês, eu nunca utilizei modelos de regressão polinomial na prática para afitar dados reais, porque eu acho que, na vida real, as relações entre as variáveis não são tão bonitinhas quanto as equações do papel, que dizem X mais X ao quadrado vezes tanto. As coisas são muito mais complexas, tem relações que a gente nem sempre consegue modelar bonitinho na matemática. Mas esse conceito aqui vai ser importante para vocês entenderem outras coisas que a gente precisa se preocupar quando for treinar modelos de machine learning.

**[06:00]** E a primeira delas é a relação viés variância. Eu vou entrar mais em detalhes desse conceito na próxima aula. Então, qualquer dúvida que tenha ficado até aqui, deixe nos comentários abaixo.

---

← [Regressões Polinomiais 1](../m02-como-os-modelos-de-machine-learning/da22-m02-a08-regressoes-polinomiais-1.md) · [Quiz – Regressão Linear e Fundamentos](../m02-como-os-modelos-de-machine-learning/da22-m02-a10-quiz-regressao-linear-e-fundamentos.md) →
