---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos Não Supervisionados"
modulo: "Os modelos de aprendizado não supervisionado"
aula: 1
titulo: "Apresentação do curso – Aprendizado não supervisionado"
duracao: "04:56"
status: transcrita
conteudo_id: 1993
video_id: "2124bd15-5875-492f-8dbd-e15aaf459bc7"
temas: []
---

# Apresentação do curso – Aprendizado não supervisionado

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos Não Supervisionados](../da23-modelos-nao-supervisionados.md) › [Os modelos de aprendizado não supervisionado](da23-m01-os-modelos-de-aprendizado-nao.md)

[KMeans na prática](../m01-os-modelos-de-aprendizado-nao/da23-m01-a02-kmeans-na-pratica.md) →

Material: <https://drive.google.com/file/d/1WqC2DVJD1ZEkNE5sDrOrXLQtgDuGKkjF/view?usp=sharing>

## Transcrição

**[00:00]** Sejam bem-vindos a mais um curso aqui da Asimov Academy, na nossa trilha de treinamentos de Ciência de Dados e Machine Learning Nesse curso aqui, a gente vai discutir um pouco sobre as técnicas de aprendizado não supervisionado Então, até agora, tudo que eu passei para vocês eram técnicas onde é necessário a gente passar um conjunto de features, ou X, e também passar um Y, ou seja, o que eu espero de cada um desses valores aqui. Os nossos modelos, eles entendiam a relação entre os dois, e toda vez que no futuro eu apresentasse um novo conjunto de X, ele conseguia prever o Y A grande diferença das técnicas de aprendizado supervisionado para as que a gente vai aprender aqui, é que a gente não passa mais essa label A gente simplesmente vai passar um X e espera que o modelo consiga concluir automaticamente algumas relações nos dados Isso aqui é um grande diferencial. Para ser sincero, grande parte dos investimentos que a indústria faz hoje em dia está nos modelos de aprendizado supervisionado, porque levam a resultados muito bons e grande parte do que a gente utiliza no nosso dia-a-dia tem essa classe Só que o grande problema é que toda vez que, por exemplo, alguma alteração é feita em algum dado que a gente está treinando, a gente vai precisar recategorizar tudo Muitas vezes esse processo é caro, demanda que seja colocado um ser humano com experiência lá para criar todas as labels, uma a uma, para que assim o modelo possa ser apresentado para esses novos conjuntos de dados e ser retreinado para voltar a ter resultados muito bons Então esse processo de colocação de labels é caro E a grande diferença com esses modelos de aprendizado não supervisionado, que vão ser discutidos nesse curso, é que isso aqui não é mais necessário A gente pode direto passar o conjunto de dados X e o modelo chegar às próprias conclusões Tem pesquisadores que defendem que uma vez que se desenvolvam novos modelos de aprendizado não supervisionado, que se as técnicas avancem, a gente vai ter um novo grande passo de evolução

**[02:00]** no mundo do Machine Learning, porque a maioria dos dados do mundo não são supervisionados, eles não têm labels É necessário chegar à conclusão de quais são as labels por si só E aí eu fiz um esquema aqui para apresentar quais são os três grandes tipos de problemas que a gente vai discutir nesse curso O primeiro deles é chamado de clustering, ou agrupamento, que é quando são passados dados para algum modelo E a nossa intenção aqui é entender quais são os grupos naturais que se surgem O modelo vai ser capaz de automaticamente encontrar A, B e C simplesmente sem eu passar para ele nenhuma relação Esses são os chamados de dados de agrupamento que buscam similaridades Eu vou dar um exemplo para vocês de como eu já utilizei na minha carreira dados de clustering no mercado financeiro, por exemplo No mercado a gente tem alguns momentos onde a bolsa está caindo, o dólar está subindo ou vice-versa A bolsa está subindo, o dólar está caindo, os juros estão de uma forma, a inflação está de uma forma Existem várias variáveis econômicas que estão de uma forma, a volatilidade do mercado está de uma forma E muito provavelmente cada um desses cenários e cada um desses estados Um tipo diferente de política de tomada de decisão faz sentido Talvez uma estratégia que funciona no mercado de baixa não funcione no mercado de alta e vice-versa A gente já construiu outras vezes no mercado modelos que olhavam para o mercado baseado nas configurações e entendiam O mercado desse jeito aqui se parece com esse outro mercado, ele está agrupado nessa outra condição Talvez o mercado em queda seja parecido ou não parecido com uma grande crise Ou com uma crise mediana que aconteceu em algum outro período do tempo Talvez as estratégias que funcionassem lá funcionem agora e vice-versa Então esse tipo de agrupamento de onde está o mercado financeiro é uma aplicação que eu já utilizei em modelos de clustering que a gente vai discutir aqui agora

**[03:45]** Um outro tipo de modelo muito utilizado é o chamado de detecção de anomalias Então aqui a gente trabalha com um conjunto de dados que tem um comportamento padrão Reparem que a gente tem alguns pontos aqui, todos eles meio próximos E eventualmente vão acontecer alguns pontos fora da curva Esse tipo de ponto aqui é importante se desenvolver um modelo que consiga automaticamente detectar quando um ponto está fora do valor esperado Esse tipo de modelo é usado por exemplo em bancos para poder fazer detecção de fraudes em cartão de crédito ou fraudes em transações Ou mesmo na indústria quando a gente tem alguma linha de produção que está produzindo produtos e por algum motivo algumas especificações vão fora Tem casos onde essa detecção de anomalias é bem difícil e modelos de machine learning não supervisionados podem nos ajudar E o terceiro dele que pode parecer um pouco abstrato mas é muito útil é chamado estimação de funções de densidade probabilística A gente quer conseguir construir algum modelo matemático que consiga dizer qual que é a relação de probabilidade entre uma variável x e uma variável y Então essas são três das principais aplicações que modelos de hoje em dia conseguem resolver Vamos começar trabalhando agora com o principal modelo mais conhecido chamado k-means Na próxima aula

---

[KMeans na prática](../m01-os-modelos-de-aprendizado-nao/da23-m01-a02-kmeans-na-pratica.md) →
