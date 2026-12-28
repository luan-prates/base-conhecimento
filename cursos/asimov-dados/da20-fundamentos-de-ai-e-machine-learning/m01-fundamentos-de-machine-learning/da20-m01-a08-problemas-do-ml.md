---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de AI e Machine Learning"
modulo: "Fundamentos de Machine Learning"
aula: 8
titulo: "Problemas do ML"
duracao: "06:32"
status: transcrita
conteudo_id: 1940
video_id: "f2bd4b10-c67f-4647-b7a0-55c6f09e9b12"
temas: []
---

# Problemas do ML

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de AI e Machine Learning](../da20-fundamentos-de-ai-e-machine-learning.md) › [Fundamentos de Machine Learning](da20-m01-fundamentos-de-machine-learning.md)

← [Regressão x Classificação](../m01-fundamentos-de-machine-learning/da20-m01-a07-regressao-x-classificacao.md) · [Quiz – Conceitos essenciais de Machine Learning](../m01-fundamentos-de-machine-learning/da20-m01-a09-quiz-conceitos-essenciais-de-machine-learning.md) →

Material: <https://drive.google.com/file/d/1-8weX1aN-ua3VGBGLWjNuFamtkFwv7aK/view?usp=sharing>

## Transcrição

**[00:00]** Nessa última aula desse primeiro módulo, eu vou falar sobre quais são os desafios que, em geral, os nossos modelos de Machine Learning vão enfrentar na vida útil deles. O primeiro deles seria quando a gente for treinar e a gente não tem dados suficientes para desempenhar um bom treinamento. Como eu comentei, a qualidade do modelo é muito função da qualidade dos dados. É muito difícil a gente colocar dados ruins e obter modelos bons. Tem uma frase muito importante que é dita por maior parte dos cientistas de dados e engenheiros de Inteligência Artificial, que é Trash In, Trash Out. Então, se tu colocou dado ruim para dentro, muito provavelmente, o teu modelo também não vai ser muito bom. Ele vai te cuspir coisas ruins também. E quando a gente não tem dados suficientes, faz parte de uma experiência ruim.

**[00:45]** É a mesma coisa que a gente querer ser um bom jogador de algum esporte, de futebol, por exemplo, e não treinar. O modelo de Machine Learning é a mesma coisa. O treino dele é com a quantidade de dados que ele tem. Segundo grande problema seria quando os dados de treinamento não são representativos. Então, seria a mesma coisa que, para um jogador de futebol, ele ficar cobrando pênalti e achar que o treinamento de pênalti dele vai ser suficiente para fazer uma cobrança de falta a meia distância, por exemplo, ou vice-versa. Então, é importante que, se a gente quer que o nosso modelo seja bom em desempenhar uma tarefa, talvez essa tarefa tenha as suas especificidades, ela tenha as suas variações. E o nosso conjunto de dados tem que ser capaz de englobar muito bem todas as especificidades que a gente quer que ele desempenhe na prática depois. Então, o conjunto de dados tem que ser adequado e tem que conter treinamento suficiente para o problema que a gente quer desenvolver.

**[01:36]** O terceiro seriam dados de baixa qualidade. Então, diferentemente do segundo exemplo, aqui vamos supor que o nosso processo de captura de dados foi muito ruim. Os dados vieram com pouca precisão. Vamos supor que eu queria fazer um modelo para prever chuva, se vai chover ou não vai chover em certo local. Só que o meu sensor de umidade, sensor de temperatura está descalibrado, ele começa a pegar informações muito erradas. Então, como eu disse anteriormente, trash in, trash out. Dificilmente o modelo vai conseguir prever muito bem se ele foi treinado em dados de baixa qualidade. Quarto grande problema é quando a gente acha que a gente está passando características relevantes para o modelo, mas, na verdade, a gente não está. Por exemplo, se eu quero fazer um algoritmo para prever chuva, talvez não faça sentido eu colocar como uma variável a incidência de luz aqui no meu quarto nesse momento, ou no tempo, porque esta informação aqui provavelmente não tem impacto sobre o que a gente quer prever.

**[02:32]** Então, a gente precisa passar informações que a gente acredita que tenham algum poder preditivo. E a grande mágica do machine learning é que mesmo que a gente passe porcaria, a gente não sabe bem como desempenhar aquele trabalho. Só que se a gente começar a passar um monte de dado ruim, talvez a gente prejudique ele. Mas ele até consegue lidar se a gente coloca algumas informações que a gente acha, a gente quer ver se ele vai aprender a lidar utilizando aquela informação ou não, ele consegue selecionar o que é bom e o que não é. Só que se a gente só passar informação relevante para ele, aí não tem como ele prever nada mesmo. Esse, inclusive, é uma das minhas grandes discussões, uma das grandes críticas que eu tenho no mercado financeiro. Tem muita gente que tenta, no mercado financeiro, desenvolver estratégias baseadas em padrões e em regras que, na minha opinião, não têm qualquer impacto no preço do mercado.

**[03:18]** Quer tentar prever se o preço vai subir ou o preço cair usando informações técnicas, usando gráficos ou usando desenhos que os gráficos fazem, que, na minha opinião, não fazem diferença nenhuma em relação ao resultado do mercado prático depois. Então, se você passa dados ruins ou passa dados que não têm características adequadas, o teu modelo pode ser o mais refinado possível, pode ter a melhor bagagem e a estruturação matemática possível, que ele não vai fazer milagre. E o último que eu coloquei aqui como dois, que é o overfitting e o underfitting, a gente vai discutir isso melhor em um outro curso, quando eu falar sobre treinamento de modelos, mas só para resumir para vocês o que é, essas são duas palavras muito importantes que vocês vão ouvir muito na vida de vocês de engenheiros de dados, que é, quando a gente treina um modelo, o modelo precisa ser bom o suficiente para conseguir entender as características gerais do problema e não começar a pegar muitas especificidades.

**[04:14]** Então, imaginem, por exemplo, vocês que querem criar um algoritmo que consegue identificar fotos e identificar se tem ou não tem cachorro lá, ou se a foto é ou não é cachorro. E a gente passa várias fotos de cachorro e, eventualmente, a gente passa fotos de gato, mas a gente diz para ele, isso aqui é cachorro, isso aqui é gato. Para o algoritmo ser bom, ele vai pegar alguns padrões do rosto do cachorro, talvez o tamanho do rabo, talvez o rosto do cachorro, talvez o porte do cachorro e conseguir entender algumas estruturas que aquele animal tem para poder se classificar de cachorro. Só que se ele começar a se ater demais a alguns detalhes do dado de treino, por exemplo, a gente pode passar muitos conjuntos de dados onde os cachorros têm nariz preto, por exemplo. Aí o modelo pode concluir, sempre que houver algum animal ou alguma foto com nariz preto, é cachorro.

**[05:03]** E aí, daqui a pouco, podem haver outros animais com nariz preto, mas ele se apegou tanto a algumas características que não são relevantes dos dados de treino e ele overfitou, ou seja, ele conseguiu prever com precisão todos os dados de treino, só que quando a gente pega esse mesmo modelo treinado e passa para a prática, tenta passar dados que ele nunca viu, ele performa muito mal. Só que vai ficar mais claro em outros momentos, mas seria isso. Ele fitou bem demais para os dados de treino, só que ele não generalizou. O modelo de Geomachine Learning tem que ser bom em generalizar, ele tem que ser bom em conseguir entender a estrutura geral dos dados para depois conseguir ir para a prática e entender o que diferencia uma coisa da outra. Tem que ter bom senso. E o underfitting é justamente o contrário.

**[05:50]** A gente não treinou o suficiente. É muito parecido com dados insuficientes ou treinamento não representativo. Eu iterei pouco e ele não aprendeu o que deveria aprender. Então é isso, esses são os principais conceitos de Machine Learning. No próximo tópico desse curso, a gente vai fazer um passo a passo de um projeto completo de Machine Learning, onde eu nem vou explicar para vocês o método, mas vocês vão perceber que, mesmo sem entender o método, a gente já é capaz de fazer algumas coisas bem legais. E na essência, grande parte dos modelos de Machine Learning vão compartilhar esse mesmo princípio. Qualquer dúvida que tenha ficado desse módulo aqui, deixe nos comentários abaixo, pergunte na sala de aula ou entre em contato comigo, que eu estou aí para ajudar vocês. Grande abraço e até a próxima.

---

← [Regressão x Classificação](../m01-fundamentos-de-machine-learning/da20-m01-a07-regressao-x-classificacao.md) · [Quiz – Conceitos essenciais de Machine Learning](../m01-fundamentos-de-machine-learning/da20-m01-a09-quiz-conceitos-essenciais-de-machine-learning.md) →
