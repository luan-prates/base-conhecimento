---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 7
titulo: "Implementando o Gradient Descent"
duracao: "06:01"
status: transcrita
conteudo_id: 1352
video_id: "09283c75-05f2-43a1-8f29-0a5f4384e5a1"
temas: []
---

# Implementando o Gradient Descent

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Gradient Descent](../m02-como-os-modelos-de-machine-learning/da22-m02-a06-gradient-descent.md) · [Regressões Polinomiais 1](../m02-como-os-modelos-de-machine-learning/da22-m02-a08-regressoes-polinomiais-1.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Então, antes de ir para o código, eu só quero recapitular com vocês o que a gente vai fazer. Então, da última aula, a equação que a gente vai aplicar para o gradient descent vai ser o próximo θ vai ser igual ao θ menos um eta. Eu acho que eu coloquei errado na última aula. Eu quero substituir a minha taxa de aprendizado vezes o meu gradiente da função custo. No futuro, vocês vão perceber que o conceito do gradient descent é o mesmo, mas o custo vai sendo alterado. Então, neste caso em específico, para calcular as derivadas parciais desse modelo, a gente consegue uma solução analítica que ela deriva, a gente pega aquela equação do custo e faz a derivada parcial aqui, e a gente chega nessa equaçãozinha aqui, que é ela que eu vou utilizar no nosso código. E por que a gente tem menos um eta vezes a taxa de aprendizado?

**[00:47]** Porque se eu perceber que, por exemplo, neste caso em específico aqui, o meu θ1, se ele tem uma derivada negativa em relação a esse ponto, por exemplo, aqui a derivada dele seria zero. Ou seja, se eu aumento ele, o valor do custo reduz. Então, o que eu quero fazer? Eu quero inverter essa relação, porque reparem, aqui, incrementos positivos geram uma queda nesse valor. Se eu cresço aqui, eu subtraio aqui. Por isso que eu tenho essa inversão aqui. Eu quero substituir o gradiente para atualizar e fazer com que, se eu tiver derivada negativa, eu quero aumentar o meu valor, o menos com menos aqui. E essa vai ser a equaçãozinha que a gente vai utilizar para calcular o gradiente do meu custo.

**[01:34]** É 2 sobre M vezes X transposto, que é o nosso conjunto de dados, vezes X normal vezes o θ, θ atual, no caso, menos Y. Então, vamos para o código agora fazer isso. Então, aqui eu tenho o nosso conjunto de dados de antes, eu vou colocar, vou criar algumas linhas embaixo, vou colocar eta igual a 0.1, e eu vou dizer que nIterations vai ser igual a 10. Eu vou fazer 10 iterações nesse processo. E eu tenho 100 dados para serem calculados. Vamos começar aqui inicializando um θ aleatório. Eu vou utilizar um numpy.random, .random normal, e eu quero um vetor de 2 por 1. Eu vou até executar isso aqui e mostrar para vocês que a gente tem aqui o θ0 e o θ1 aqui iniciados aleatoriamente.

**[02:25]** Sempre que eu executar esse código, a gente vai ter valores diferentes e a nossa curva inicial, que lembrem, é um chute que a gente dá, ela vai estar em pontos diferentes. E aqui eu vou criar uma figure com PLT.subplots, onde eu vou mostrando para vocês os dados e as curvas, como elas vão ficando dentro de cada iteração. Então, cada vez que eu for atualizando, vocês vão ver que a nossa curva vai ficando cada vez melhor. E eu vou começar plotando o x e o y que a gente já tinha anteriormente. Então, a gente tem aqui a nossa mesma curva de antes, só que nesse caso, em vez de chegar na solução final direto, eu vou começar rodando. Para cada iteração no espectro nIterations, eu vou fazer o seguinte, eu vou calcular os gradientes, que vão ser 2 sobre m, vezes xb, que é aquele vetor x modificado, comportando o nosso número 1, para que ele consiga encontrar um parâmetro adequado para o nosso θ0, ponto transposto, ponto dot, fazer uma multiplicação vetorial aqui, xb, ponto dot, θ.

**[03:33]** E aqui eu vou substituir de y. Então, esse aqui é o cálculo do gradiente. E o que a gente faz aqui? A gente faz que o nosso θ vai ser igual ao nosso próprio θ, menos o eta vezes os gradientes. E eu quero plotar, vamos colocar aqui a x.plot, para cada iteração eu quero plotar como está ficando esse nosso gráfico. Então, para isso eu vou plotar o x, e eu preciso calcular aqui agora o que seria um y. No caso, um y chapéu, que é a nossa estimativa neste momento da iteração. Como que a gente faz isso? Eu faço um θ, pego o primeiro parâmetro, θ0, e aí eu somo com x vezes o θ1. E aqui eu vou plotar y chapéu. Eu vou fazer um alfa de 0,3, mas eu vou incrementar esse 0,3 com a iteração dividido por todas as iterações.

**[04:23]** Então, a gente vai aumentando esse valor aqui. Ele começa baixinho e vai ficando cada vez mais escuro, para que eu consiga visualizar no final um gráfico aumentando a opacidade à medida que a minha iteração for caminhando. E eu vou colocar uma cor geral aqui de azul. Então, eu vou executar. Reparem, está aí feito o nosso método, o nosso algoritmo convergiu. Ele começou aqui embaixo, deu um primeiro passo para cá, depois para cá, depois para cá. Reparem, a gente está cada vez mais... Ele deu um passo bem grande no começo, porque a derivada aqui era muito grande. Depois ele deu um passo menor e um passo menor, até que no fim ele praticamente não deu mais passos nenhum. Eu poderia vir aqui e brincar com esse valor. Então, ao invés de botar 0.1, eu botaria 0.01. Reparem, ele praticamente não avançou. Ele ficou muito parado aqui, porque a gente tem uma taxa de aprendizado muito baixa.

**[05:12]** A gente não utilizou o nosso gradiente propriamente dito. E eu poderia botar um eta muito grande. E olha o que acontece, o nosso gráfico fica muito louco. Que nem faz sentido, inclusive, botar um eta de 1. Mesmo no eta de 1, ele começa a divergir já. Eta de 20, sei lá. Ficou completamente maluco. Ele simplesmente oscilou e no fim ele até conseguiu convergir lá. Mas mesmo assim, dependendo do problema, tem vezes que ele nem converge. Então é isso, eu espero que vocês tenham entendido esse importante conceito de Machine Learning, que é o Grade and Descent. Aqui a gente aplicou num modelo bem simples, mas ele vai aparecer muito ao longo da vida de vocês e nos próximos modelos que a gente aprender. Qualquer dúvida que tenha ficado até aqui, por favor, deixem nos comentários, perguntem nos fóruns ou entrem em contato comigo que eu estou aí para ajudar vocês.

---

← [Gradient Descent](../m02-como-os-modelos-de-machine-learning/da22-m02-a06-gradient-descent.md) · [Regressões Polinomiais 1](../m02-como-os-modelos-de-machine-learning/da22-m02-a08-regressoes-polinomiais-1.md) →
