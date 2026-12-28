---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Cálculo"
aula: 7
titulo: "Derivadas para problemas de otimização"
duracao: "04:28"
status: transcrita
conteudo_id: 1862
video_id: "a6277483-162b-40b2-ba23-6ce95ed22149"
temas: []
---

# Derivadas para problemas de otimização

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Cálculo](da21-m02-calculo.md)

← [Aplicando derivadas](../m02-calculo/da21-m02-a06-aplicando-derivadas.md) · [Derivadas parciais](../m02-calculo/da21-m02-a08-derivadas-parciais.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:00]** Agora eu quero discutir com vocês um conceito que é muito útil ao estudar Machine Learning, que é o conceito de otimização matemática ou encontrar máximos e mínimos de funções. Então, quando a gente for estudar as técnicas de inteligência artificial, a gente nada mais vai estar fazendo do que criar alguma função que tente representar alguma variável que a gente quer otimizar. Por exemplo, se eu quero criar um algoritmo que detecta, sei lá, um tipo de café baseado na foto do café ou baseado em alguma das características fisico-químicas dele, por exemplo. A minha função tentaria dizer, encontrar algum número que classifique o tipo do café. Esse seria o objeto de estudo. E a gente poderia aqui ter vários parâmetros, x1, x2, x3, que a gente vai coletar da vida real e tentar otimizar essa função, fazer com que a função cada vez mais prediga os valores corretos nesse tipo de café.

**[00:59]** E aí nesse tipo de estudo, a gente sempre vai tentar criar uma coisa que a gente chama de função custo. Essa função custo, ela vai ser uma função que mais ou menos me diz quão bom está o meu modelo. Quanto ele está conseguindo acertar de predições reais. A gente vai tentar punir essa função quando ela começar a errar muito ou vai começar a dar recompensas para ela em função de como ela está boa. E essa função, em alguns casos, vai ter uma cara como essa, onde vai existir aqui algum parâmetro x1, dependendo do modelo que eu estou montando, que vai otimizar isso que a gente chama de função custo. Eu vou colocar aqui a letra W. Nesse caso aqui, só um detalhezinho pessoal, eu acabei invertendo a lógica da curva.

**[01:48]** Essa curva custo, ela costuma ser o contrário. Existe uma outra curva, que é chamada de curva de verossimilhança, que ela é positiva. Mas nesse caso aqui, a nossa curva de custo, a gente quer minimizar o custo, reduzir o custo do nosso modelo. Quanto menor for o custo, mais próximo de acertar os tipos de café o nosso modelo vai estar. Só essa pequena correção. E aí se vocês forem pensar, o que a gente quer fazer matematicamente? A gente quer encontrar esse ponto aqui. Por quê? Porque esse é o ponto onde a gente tem o menor custo, ou seja, o custo está mínimo aqui, está mais próximo do zero, em função de alguma variável x que a gente encontrou. Então a gente quer encontrar que ponto é esse. Qual é esse x aqui, x0, que minimiza o custo.

**[02:33]** E aí para isso entra algumas técnicas, que a gente vai aprender com calma depois. Aqui eu quero só deixar a intuição da coisa. Mas a gente vai trabalhar com derivadas. E uma coisa muito interessante quando a gente está trabalhando com funções de otimização, é que a gente está buscando matematicamente dentro de alguma função aqui, o ponto onde a derivada é igual a zero. Ou seja, a derivada de f em função de x1 tem que ser igual a zero. Por quê? Porque aqui a gente sabe que a gente está em um ponto de máximo. Porque depois daquilo ela vai começar a cair, e antes daquilo ela vai começar a subir. Inclusive esses tipos de problema aqui, esse de cima, se chama um problema de minimização. Existe o oposto dele, quando a gente tenta encontrar um valor máximo de uma curva, por exemplo, poderia ser esse valor aqui, que seria um problema de maximização.

**[03:32]** E a diferença entre os dois problemas, é que nos dois casos a gente está tentando encontrar o ponto onde a derivada é zero. Porque isso significa matematicamente que a gente chegou no máximo ou no mínimo. Mas a única diferença é que quando a gente está trabalhando com o máximo, o ponto anterior tem derivada positiva, ou seja, ele estava subindo e parou de subir. E o ponto sucessivo tem derivada negativa. E aqui o inverso. Antes tinha derivada negativa e começou a subir. Mas, em essência, esses dois problemas aqui vão usar os conceitos de derivada. Reparem que a gente está trabalhando explicitamente com isso. Ela vai ser muito útil para a gente conseguir encontrar o nosso mínimo.

**[04:18]** E se vocês dominaram bem o conceito que a gente apresentou nesse módulo até então, tudo isso aqui vai ficar bem fácil.

---

← [Aplicando derivadas](../m02-calculo/da21-m02-a06-aplicando-derivadas.md) · [Derivadas parciais](../m02-calculo/da21-m02-a08-derivadas-parciais.md) →
