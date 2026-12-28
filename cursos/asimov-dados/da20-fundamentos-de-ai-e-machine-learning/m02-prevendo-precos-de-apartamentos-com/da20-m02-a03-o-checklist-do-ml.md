---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de AI e Machine Learning"
modulo: "Prevendo preços de apartamentos com Machine Learning"
aula: 3
titulo: "O checklist do ML"
duracao: "05:11"
status: transcrita
conteudo_id: 1934
video_id: "24fd9010-09a1-4468-857a-7ec5602a1870"
temas: []
---

# O checklist do ML

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de AI e Machine Learning](../da20-fundamentos-de-ai-e-machine-learning.md) › [Prevendo preços de apartamentos com Machine Learning](da20-m02-prevendo-precos-de-apartamentos-com.md)

← [Apresentação do Kaggle](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a02-apresentacao-do-kaggle.md) · [Análise exploratória dos dados](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a04-analise-exploratoria-dos-dados.md) →

Material: <https://drive.google.com/file/d/1-8weX1aN-ua3VGBGLWjNuFamtkFwv7aK/view?usp=sharing>

## Transcrição

**[00:00]** Apresentado para vocês o nosso problema, onde a gente quer tentar criar um modelo que vá predizer os preços dos imóveis de São Paulo, de aluguel especificamente, no ano de 2019, com dados físicos do imóvel. Esse é o objetivo do nosso projeto. Eu quero discutir com vocês com calma agora o fluxo que a gente vai seguir ao longo desse projeto. A gente vai entrando em detalhes em cada um deles, mas se vocês pararem para perceber, todos os projetos que eu vou desenvolver agora e no futuro dentro da plataforma tentando utilizar Machine Learning e Data Science seguem essa estrutura. Essa é uma estrutura que eu utilizei durante muito tempo e sigo utilizando, aplicando esses dados para o mercado financeiro, mas já dei algumas consultorias de outros projetos que usaram em engenharia ou usaram em áreas médicas e todos eles seguem essa mesma estrutura porque é um modelo meio que universal para a ciência de dados.

**[00:49]** Então esse método aqui é muito importante que vocês compreendam, que vocês voltem na apostila na vida de vocês e sigam aquele checklist e eu vou dar uma visão geral sobre o que a gente tem que fazer. Então o primeiro passo do nosso método é um olhar geral sobre o problema. Aqui a gente tem que parar e refletir sobre o que a gente quer fazer, qual que é o nosso objetivo, qual que é aquele objetivo que eu quero chegar que eu comentei com vocês antes no primeiro módulo, que os modelos de Machine Learning tem um objetivo. Nesse caso o nosso objetivo aqui é predizer o preço dos imóveis de São Paulo. Se existem soluções humanas que já foram desenvolvidas para isso, como que um ser humano faria isso, que tipo de ferramentas e de variáveis são importantes para esse problema. É mais para a gente se situar aonde a gente está no problema, se a gente acredita que é possível a gente investir e dar os outros passos aqui, se Machine Learning é adequado para isso ou não.

**[01:38]** Segundo passo, se a gente já concluiu e tem uma ideia geral na nossa cabeça do que a gente deve fazer, a gente deve começar trabalhando nos dados especificamente. Aqui a gente deveria ir atrás de fontes de dados que consigam nos dar a inteligência necessária para eu poder criar um modelo inteligente. Lembra que eu comentei anteriormente um princípio muito importante que é, se os dados forem ruins, não tem modelo que seja bom o suficiente para passar por cima disso. Tem uma frase interessante até sobre culinária que diz assim, o prato que a gente cozinha nunca pode ser melhor que a qualidade dos ingredientes. Então, grandes chefes aí, por exemplo, sempre focam em pegar os melhores ingredientes possíveis para poder construir, para poder fazer bons pratos. E aqui na parte de ciência de dados e Machine Learning não é diferente. Então, essa aqui eu diria que é uma das principais partes, é uma das partes que se diz que os cientistas de dados eles ficam 70, 80% do tempo aqui, porque vocês vão perceber que os outros passos aqui eles são mais tranquilos.

**[02:36]** Esse aqui exige um certo carinho, a gente tratar bem nossos dados, a gente garantir que eles estão sendo bem alimentados, que nossa fonte de dados ela está recorrentemente sendo alimentada, que não tem problema em nenhum deles, porque qualquer problema nos dados, todos os outros passos não tem nenhuma validade. Terceiro ponto, dado que a gente já entendeu o problema, o que a gente quer fazer e a gente quer garantir, a gente já garantiu que nossos dados são bons, é bom a gente fazer o que a gente chama de uma análise exploratória de dados. Então, aqui a gente vai pegar o nosso conjunto de dados, vai começar a utilizar a programação, eu gosto muito de trabalhar aqui com Jupyter e com Python, tem outras formas de se trabalhar, você pode utilizar R, pode utilizar alguma IDE, como Visual Studio Code ou PyCharm, mas eu gosto de utilizar o conjunto Jupyter com Python, que eu acho que ele integra muito bem.

**[03:25]** E o que a gente vai fazer aqui? A gente vai começar a olhar para os dados, olhar para as variáveis, entender a distribuição delas, entender o que tem que ser feito em cada uma delas, para que os modelos de Machine Learning consigam, no futuro, entender esse processo e consigam se alimentar desses dados. E aqui a gente vai tirar alguns insights também, que à medida que vocês forem ficando cada vez mais experientes com outros modelos de Machine Learning, vocês vão perceber, vão cada vez mais ter insights relevantes nessa etapa. A próxima etapa exige um certo conhecimento técnico, aqui a gente vai preparar os dados para os algoritmos de Machine Learning, então cada modelo de Machine Learning vai ter um tipo de preparação diferente, a gente vai discutir esses pontos no momento adequado. Depois, a gente vai selecionar algum modelo de Machine Learning e treinar ele. A gente vai otimizar o nosso modelo, existem técnicas para fazer com que o modelo performe cada vez melhor, posso mudar alguns parâmetros dele, deixar ele um pouquinho mais eficiente, para que ele consiga ser o máximo inteligente possível, dado o conjunto de dados que eu passei para ele.

**[04:24]** Por último, a gente vai apresentar a nossa solução, dependendo do que a gente for fazer, se eu estou sendo contratado para alguém, ou falar com um time de colegas, eu vou organizar uma forma de apresentar o que o modelo entendeu. E por último, não menos importante, a gente vai colocar o modelo em produção. Colocar alguma coisa em produção é um termo usado, pelo menos na parte da programação, para dizer que a coisa está rodando. Colocar em vida, ele vai para o mundo real para eu poder utilizar ele ou outras pessoas utilizarem esse projeto. Então esse aqui é um guia simples sobre o que a gente vai fazer com os nossos dados e sobre o nosso problema em si. Na apostila, vocês vão ver que tem uma série de outros pontos que são pertinentes a cada problema diferente, e eu vou, à medida que a gente for resolvendo esse problema aqui com vocês, vocês vão perceber que vão surgindo mais insights sobre cada um deles.

---

← [Apresentação do Kaggle](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a02-apresentacao-do-kaggle.md) · [Análise exploratória dos dados](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a04-analise-exploratoria-dos-dados.md) →
