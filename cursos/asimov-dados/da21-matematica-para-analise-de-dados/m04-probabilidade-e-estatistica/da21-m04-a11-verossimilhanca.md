---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Probabilidade e estatística"
aula: 11
titulo: "Verossimilhança"
duracao: "08:18"
status: transcrita
conteudo_id: 1890
video_id: "d9e92097-7ec4-48e7-9b1f-eb0e047c2c34"
temas: []
---

# Verossimilhança

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Probabilidade e estatística](da21-m04-probabilidade-e-estatistica.md)

← [Outros modelos de distribuição](../m04-probabilidade-e-estatistica/da21-m04-a10-outros-modelos-de-distribuicao.md) · [Teste final](../m04-probabilidade-e-estatistica/da21-m04-a12-teste-final.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:00]** É agora para finalizar o nosso módulo de probabilidade, eu quero discutir o conceito de verossimilhança. O que é verossimilhança? É a gente conseguir encontrar os melhores parâmetros para alguma função que a gente escolheu que vai representar o nosso conjunto de dados e o nosso processo. Então vamos lá, vamos supor que a gente começou a medir, de novo, aquele problema que eu apresentei antes de altura das pessoas na rua. A gente foi fazendo entrevistas e colocando pontinhos aqui para cada altura que a gente foi encontrando. Encontrei uma pessoa com 1,60m, um com 1,70m, aí outros aqui com 1,80m, talvez mais algumas pessoas aqui ao redor. Outras pessoas aqui com 1,90m, talvez um cara aqui com 2 metros, por exemplo. Vocês vão perceber que se a gente plotar um histograma desse dado, talvez ele tenha uma cara semelhante a uma normal como a gente fez anteriormente.

**[00:49]** O que é o conceito de verossimilhança? Lembrem que eu comentei com vocês anteriormente que existem muitos modelos diferentes para a gente tentar representar os nossos dados. A gente tem lá a normal, vai existir lá a exponencial, a gente também tem uma log normal. Cada uma dessas funções aqui em cima vai ter uma equação diferente, com parâmetros diferentes que a gente vai ter que encontrar e que se a gente começar a mexer nesses parâmetros, o formato da curva vai mudar. Só que ele não muda sempre porque cada uma das funções, os parâmetros vão permitir algum tipo de alteração na geometria, mas não totalmente. Eu nunca conseguiria levar uma função normal para ter o formato de uma exponencial porque estruturalmente ela foi construída de uma forma que ela só consegue ter esse formato de sino.

**[01:42]** Então se eu pegasse aqui e decidisse que eu quero representar os meus dados usando uma normal, eu vou ter aqui alguns parâmetros para encontrar. Esses parâmetros numa normal vão ser o mi e o sigma, e o mi ele tem a capacidade de deslocar o centro da minha curva, então se eu alterar o mi, e o sigma ele vai ter a capacidade de deslocar a largura da minha curva. E é isso que eu tenho que fazer. Então o que eu quero fazer? Eu quero encontrar uma forma de encontrar, seja qualquer equação, seja exponencial, seja log normal, ou mesmo algum modelo matemático que eu inventei, quais são os parâmetros desse modelo matemático que melhor representam o meu conjunto de dados.

**[02:29]** Para isso a gente constrói o que a gente chama de uma função de verossimilhança, que em inglês, eu acho que vocês vão encontrar mais artigos e livros do termo em inglês, que é chamado de likelihood. Basicamente diz isso, eu aprendi como sendo verossimilhança, mas likelihood também dá, que é o quanto os meus dados se assemelham a uma certa curva. Porque vocês devem perceber que se eu pegar uma curva qualquer e colocar a média aqui, ela não se assemelha tão bem a esse conjunto de dados quanto uma curva que tenha esse formato aqui. Essa curva que foi produzida pelo conjunto de parâmetros mi1 e mi2, ela é muito melhor do que a curva mi2 aqui, por exemplo, que teria esse formato aqui na esquerda, e sigma2, ela se assemelha mais.

**[03:18]** E aí a gente vai criar essa função que a gente chama de verossimilhança, e vocês vão ver que ela tem um valor máximo, ela está mais próxima dos meus dados, ela tem esse número que essa função verossimilhança vai me dar maior do que a função alternativa. Então como é que a gente faz isso? Eu venho aqui e vou definir essa função que eu vou chamar de L. Essa função L já está associada a um modelo que eu escolhi, nesse caso aqui eu escolhi o modelo normal. Ela vai ter um conjunto de parâmetros θ, e aqui eu vou representar usando álgebra linear, isso aqui vai ser um vetor de parâmetros, θ no caso vai ser igual a mi e sigma. E eu quero encontrar qual que é a minha verossimilhança dos parâmetros θ, dado o meu conjunto de dados, x1, x2 e assim por diante.

**[04:08]** Ou seja, eu vou ter um vetorzinho aqui contendo todas essas observações, e eu quero criar uma funçãozinha que eu vou jogar os valores aqui, tentar alguns valores diferentes de mi e sigma, e vou calcular essa verossimilhança. Como que eu faço isso? Eu pegaria para cada um dos meus valores aqui, qual que é a probabilidade de eu obter o valor x1, dado os parâmetros θ. E eu faria isso e multiplicar para cada um dos outros valores, x2, θ e assim por diante. Ou seja, eu pegaria esses valores que eu chutei no começo aqui, seria uma função, essa verossimilhança seria uma função de θ, que seria simplesmente isso, essa função que eu criei, qual a probabilidade de obter x, a probabilidade de obter x2, a probabilidade de obter x3, todas elas fixas pelo parâmetro θ.

**[04:56]** O que que a gente vai obter nesse processo? A gente vai encontrar, se eu fizesse graficamente aqui, vamos supor que eu coloque aqui um gráfico em três dimensões com mi, com meu sigma aqui e com meu L de sigma, ou seja, essa verossimilhança. Provavelmente a gente teria uma superfície, aqui seria como se fosse uma montanha, porque a gente está vendo em duas dimensões, e esse aqui seria o ponto máximo. Ou seja, seria um ponto localizado aqui no centro desses dois, na qual a minha média e o meu desvio padrão, esses valores específicos aqui, mi1 e sigma1 aqui, que eu coloquei errado, espera aí, esse valor sigma1 aqui, maximizam a verossimilhança dos meus dados para os meus parâmetros.

**[05:43]** É esse conceito aqui que é utilizado matematicamente para a gente derivar a função da média que a gente aprendeu lá na escola, porque é um pouco complexo passo a passo aqui, mas usando esse mesmo conceito aqui para tentar encontrar a média e o desvio padrão de uma função qualquer dado, os dados, vocês vão chegar naquela equação que a gente apresentou anteriormente, que curiosamente, no caso do desvio padrão, a média pode ser encontrada fazendo 1 sobre n, vezes o somatório de xi, de todos os pontos, e o desvio padrão é aquilo, é raiz quadrada de 1 sobre n, vezes xi menos a média ao quadrado. Essas equações aqui, elas foram obtidas matematicamente através de um processo um pouquinho mais extenso, usando esse conceito.

**[06:31]** Mas esse conceito de verossimilhança aqui é importante para vocês conseguirem encontrar os parâmetros de qualquer função que vocês quiserem encontrar. Inclusive aqui, lembrem, como a gente está falando de um processo de encontrar o máximo, a gente precisaria pegar a nossa função aqui, representar dessa forma e encontrar o quê? A derivada desse ponto, ou seja, qual que é o plano que está passando aqui em cima, na qual o parâmetro xi e sigma i são máximos, ok? Isso aqui é só uma pincelada sobre o conceito de verossimilhança, tem muito mais coisa feita em cima disso, mas em essência é isso, é como a gente faz para encontrar os parâmetros de uma função que a gente definiu para representar algum conjunto de dados específico. Essa função de verossimilhança vai depender da função que a gente escolher, dos parâmetros que a gente escolher e do nosso conjunto de dados, porque cada conjunto de dados vai ter uma função ótima que vai depender daqueles parâmetros, ok?

**[07:28]** Então espero que tenha ficado claro essa pincelada que eu dei, essa introdução que eu dei nos principais conceitos de probabilidade estatística. Eu acho que a partir daqui vocês vão conseguir dar passos mais avançados e tentar entrar em cada uma das áreas, só que eles não vão ser mais mistério para vocês, não vão ser nenhuma novidade, porque eu tentei dar essa introdução aqui. Eu espero que isso consiga melhorar um pouco da forma como vocês lidam com dados na profissão de vocês, no trabalho, se decidirem seguir consciência de dados ou mesmo na vida, porque isso aqui é muito replicável em muitas coisas. Qualquer dúvida que tenha ficado sobre o conceito de verossimilhança ou de funções de distribuição ou qualquer outra coisa desse curso, por favor, entrem em contato comigo e deixem nos comentários. Forte abraço para vocês, vejo vocês nos próximos cursos aqui da plataforma.

---

← [Outros modelos de distribuição](../m04-probabilidade-e-estatistica/da21-m04-a10-outros-modelos-de-distribuicao.md) · [Teste final](../m04-probabilidade-e-estatistica/da21-m04-a12-teste-final.md) →
