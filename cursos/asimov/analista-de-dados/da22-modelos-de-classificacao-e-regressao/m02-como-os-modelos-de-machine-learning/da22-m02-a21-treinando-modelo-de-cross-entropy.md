---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 21
titulo: "Treinando Modelo de Cross Entropy"
duracao: "05:14"
status: transcrita
conteudo_id: 1028
video_id: "f5d9d0f6-9943-4487-b5a7-646402e2ae6b"
temas: []
---

# Treinando Modelo de Cross Entropy

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Cross Entropy](../m02-como-os-modelos-de-machine-learning/da22-m02-a20-cross-entropy.md) · [Quiz – Conceitos Avançados](../m02-como-os-modelos-de-machine-learning/da22-m02-a22-quiz-conceitos-avancados.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** E agora que a gente já entendeu como o modelo de Softmax funciona, o que é entropia, o que é cross-entropia, vamos partir para o código e tentar fazer com que ele aprenda a classificar as nossas classes de pétalas. Eu vou voltar no nosso problema anteriormente. Eu vou pegar aqui a classe Data. Lembrem, a gente fez um import disso quando estava explicando regressão logística. Dessa vez, eu vou pegar duas classes para a gente poder visualizar isso melhor. A classe 2, eu vou passar uma tupla aqui, e a classe 3. E em vez de agora tentar alterar a minha classe Target, eu vou pegar ela pura e simplesmente do jeito que ela é. Então, baseado nessas duas features aqui, que são largura e altura da sépala, a gente vai tentar encontrar que classe isso aqui pertence. Então, eu vou utilizar aqui o Softmax regression, e ele, dentro do scikit-learn, já vai estar dentro do logistic regression.

**[00:49]** Com a única diferença que, se por padrão, eu tentar treinar o modelo da forma como ele está, o scikit-learn vai treinar três modelos diferentes de regressão logística. Porque, lembra, ele só calcula a probabilidade de ser de uma classe ou não. Então, ele vai fazer três modelos internamente e vai nos dar a probabilidade do maior deles e vai dizer que o maior dos meus modelos previu, que é isso ou logo é isso. Só que eu posso passar um parâmetro aqui, Multiclass, e eu passar Multinomial. E, ao fazer isso, eu estou dizendo para o scikit-learn que eu quero que ele use uma regressão Softmax. E eu vou dar um Softmax.fit no valor X e no valor Y. E tudo isso que a gente falou até agora, todas essas aulas, etc., é simplesmente para reduzir isso aqui. Internamente, ele vai pegar a nossa crozentropia, vai calcular a derivada dela, ou seja, como uma pequena alteração nos parâmetros altera a minha crozentropia, vai fazendo várias iterações sucessivas até que a gente consiga fazer com que o nosso modelo esteja cuspindo as probabilidades que melhor resultem nessa combinação de parâmetros aqui em cima.

**[01:53]** Então, eu vou executar. Ele fez o meu treinamento. E agora eu poderia pegar um ponto qualquer aqui. Por exemplo, eu vou pedir para ele predizer o que ele acha se eu passar 5 e 2. Aqui só faltou uma lista a mais. É uma lista de listas. Então, ele diz que ele acha que pertence à classe 2 e eu poderia, inclusive, ver a probabilidade que ele atribui para cada uma das classes. Então, reparem, se eu pegar esses valores aqui, a gente tem 0.78, ou seja, 78% de chance, do ponto de vista do meu modelo, de pertencer à classe 2, 21% de chance de pertencer à classe 1 e aqui, o restante, eu acho que é 0.2% de ser a classe 0. Então, é assim que o nosso modelo vai predizer. A gente vai pegar o valor que maximiza, o maior das probabilidades e vai dizer o modelo acha que é isso.

**[02:41]** E agora eu peguei um código que... Vocês podem dar uma olhadinha na apostila depois. É um código pronto do próprio Matplotlib para a gente conseguir visualizar todas as fronteiras de decisão do nosso modelo. Eu não vou entrar em muito detalhe sobre isso, porque não é tão importante, mas eu acho mais legal do ponto de vista visual do que o nosso modelo está fazendo. Então, aqui eu tenho como o modelo toma as decisões dele. Ele pegou e para cada um dos valores que a gente passou, aqui tem larguras e comprimentos de sépalas dessas plantas diferentes no conjunto de dados e aqui na esquerda, a gente tem um tipo, aqui a gente tem um outro tipo e aqui a gente tem um outro tipo. Então, ele criou o que a gente chama de fronteiras de decisões, que dependendo de onde a minha combinação sépala e pétala cair, ele classifica como uma espécie diferente.

**[03:30]** Não se estressem muito com esse ponto em si, porque na prática, quando a gente começar a executar esses modelos, a gente nem sempre vai ter acesso a visualizações como essa. Inclusive, eu estou planejando fazer um curso mais avançado depois sobre interpretabilidade de modelos de machine learning, porque à medida que a gente for aumentando a complexidade dos modelos, vocês vão perceber que a gente não vai mais ser capaz de conseguir interpretar com tanta facilidade. Um dos porquês de eu ter escolhido essas duas classes aqui é porque a gente conseguiria criar uma representação tridimensional com duas classes. Se eu colocasse três classes, ficaria mais difícil. E usando todas as classes, as quatro classes, talvez o modelo ganhasse precisão, mas eu não conseguiria visualizar mais isso. Então, é um ponto que vocês vão ter que desapegar daqui para frente por um tempo, se acomodar com o fato de que vocês vão ter que conseguir interpretar se o modelo está fazendo bobagem ou não pelos números, não mais pelo aspecto visual.

**[04:24]** E caso seja extremamente necessário no futuro interpretar como o modelo aprendeu o que ele aprendeu, a gente vai ter que fazer um outro estudo à parte, porque cada vez mais esses modelos se tornam complexos a ponto de a gente não conseguir compreender como eles estão fazendo o que fazem. Então, eu espero que tenha ficado claro esse curso, que tenha aberto, de certa forma, um pouco da caixa dos modelos para vocês e a mente do funcionamento das coisas. Eu sei que ele teve uma carga de matemática e alguns conceitos um pouquinho mais complexos. Voltem sempre a esse curso quando quiserem rever os conceitos, porque é muito importante que vocês se fixem bem neles para conseguir dar passos mais avançados no mundo machine learning daqui para frente. Qualquer dúvida que tenha ficado, eu estou à disposição para poder auxiliar vocês. Um forte abraço e vejo vocês nos próximos cursos.

---

← [Cross Entropy](../m02-como-os-modelos-de-machine-learning/da22-m02-a20-cross-entropy.md) · [Quiz – Conceitos Avançados](../m02-como-os-modelos-de-machine-learning/da22-m02-a22-quiz-conceitos-avancados.md) →
