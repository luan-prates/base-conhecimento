---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Álgebra linear"
aula: 5
titulo: "Transposição e inversão matricial"
duracao: "05:42"
status: transcrita
conteudo_id: 1854
video_id: "034a88f4-c66d-4245-afb5-8da6e3ca3e25"
temas: []
---

# Transposição e inversão matricial

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Álgebra linear](da21-m03-algebra-linear.md)

← [Operações com matrizes](../m03-algebra-linear/da21-m03-a04-operacoes-com-matrizes.md) · [Quiz 2](../m03-algebra-linear/da21-m03-a06-quiz-2.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:01]** E para finalizar o nosso estudo de álgebra linear, o último conceito que eu quero passar para vocês, que eu acho interessante, são alguns tipos especiais de matrizes. Então a gente tem lá a nossa matriz normal, que é a matriz M por N. Ela pode assumir qualquer tamanho, que a gente já comentou anteriormente. Aqui pode ser um número bem grande, como o caso de uma imagem. Então ela vai ser M por N. Se M for igual a N, a gente tem uma matriz que se chama matriz quadrada. Esse é um conceito importante. Tem algumas peculiaridades que surgem, algumas técnicas que só funcionam com matriz quadrada. E existe um caso específico de matriz quadrada, que é a chamada matriz identidade. A matriz identidade, ela é como se fosse o número 1 das matrizes. E o que ela é?

**[00:48]** Aqui no que a gente chama a diagonal principal, e lembrem, a diagonal principal de uma matriz é sempre quando a gente estiver acessando algum elemento na qual a linha é igual a coluna. Então coluna 1, linha 2, coluna 2, linha 3, coluna 3. Se os valores da diagonal principal forem 1 e todos os outros valores da matriz forem 0, isso aqui a gente chama de matriz identidade. Ela leva um termo aqui importante, chamado I, e é como se fosse o número 1 de matrizes. Por quê? Porque essa matriz, sempre que a gente multiplicar uma matriz pela identidade, uma matriz A qualquer, a resposta vai ser a matriz A. Ela meio que preserva todas as propriedades e os mesmos valores da matriz A, da mesma forma como o número 1 preservaria se a gente estivesse multiplicando por um escalar do tipo 1. Lembrem, para poder multiplicar por uma matriz identidade, a gente tem que ter obrigatoriamente três colunas nessa matriz aqui. E os últimos dois conceitos que eu vou apresentar para vocês são o conceito de transposição de matriz e de inversão de matriz.

**[01:54]** Uma matriz transposta é quando a gente pega ela e troca linhas por colunas. Então vamos pegar uma matriz bem simples aqui, 2 por 2, contendo valores diferentes, 2, 4, 6 e 9. Essa aqui seria minha matriz A. Para eu transpor a matriz, é como se eu trocasse as linhas de lugar com as colunas. Então o que passaria se eu aplicasse o que a gente chama de uma operação de transposição nela, levo ela para sua versão transposta, a resposta seria 2 e 6 e 4 e 9. E a curiosidade aqui é que uma matriz transposta, e se eu transpor ela, ela volta a ser A. É meio óbvio, mas a gente saiu de A, inverteu e reinverteu. Então isso é uma matriz transposta, ela inclusive dentro do Panda, se vocês já usaram essa biblioteca do Python, existe a forma de a gente transpor um DataFrame, trocar linhas e colunas deles de lugar, e isso se assemelha muito a esse conceito aqui de matrizes, porque de certa forma aquelas tabelas de dados que a gente trabalha no Pandas não deixam de ser matrizes. A única diferença é que os valores podem ser qualquer coisa, podem ser strings, mas aqui a gente está trabalhando só com números. Mas em essência o próprio Pandas se baseou no conceito de matrizes aos dados. E o último conceito aqui é o conceito de inversão de matrizes, que eu vou colocar um símbolo menos 1, e a matriz inversa de uma matriz é aquela na qual ela vezes a sua inversa é igual à identidade, que é aquela 1. Da mesma forma como 3 vezes 1 sobre 3, que lembrem, 1 sobre 3 aqui é a mesma coisa que 3 elevado a menos 1, o inverso de 3 seria 1 sobre 3, isso aqui é 1. Então tem um

**[03:40]** paralelo aqui entre o mundo matricial e o mundo escalar, o mundo numérico, que a gente está acostumado a trabalhar. E essa matriz aqui, vou ser bem sincero, ela é bem difícil de ser calculada, existe um método que, dependendo do tamanho da matriz, computacionalmente pode levar muito tempo. Tem uma técnica que envolve o cálculo de determinantes de matriz para chegar a esse número. Aqui eu quero que vocês saiam só com o conceito do que é a matriz inversa, ela é uma matriz na qual ela vezes a própria matriz dá 1, dá no caso a identidade, e isso aqui vai ser muito útil quando a gente estiver trabalhando com alguns modelos de regressão linear, que vocês vão ver que tanto o conceito de matriz transposta quanto o conceito de matriz inversa são utilizados para a gente chegar num modelinho de machine learning super básico, super poderoso, que a gente vai utilizar para prever alguns preços de imóveis no estado de São Paulo, que é um modelo do curso.

**[04:39]** Então eu vou encerrar aqui o modo de álgebra linear, eu sei que tem muito assunto que eu estou devendo em relação a isso, eu poderia falar horas sobre vários tipos de operações matriciais em si, mas eu tenho certeza que vocês não iriam guardar, porque até eu mesmo não guardo e quando eu sinto necessidade de entender um pouco mais desses conceitos, eu vou atrás pontualmente de cada um deles. Caso vocês queiram alguma aprofundada em algum desses termos, ou mesmo trocar uma ideia comigo, fiquem à vontade para me chamar aí no chat ou em redes sociais que eu estou à disposição. E aí no próximo módulo a gente vai começar a falar sobre probabilidade estatística, que é a área dessas três que eu mais gosto, que eu mais defendo, que eu mais acho que vocês, faz diferença vocês terem um bom entendimento, porque tanto cálculo quanto álgebra linear, dá para se virar no mundo da ciência de dados sem entender os dois, agora probabilidade estatística não tem como.

**[05:32]** Aqui vai estar a grande diferença entre o bom e o mau cientista de dados. Forte abraço e vejo vocês no próximo módulo.

---

← [Operações com matrizes](../m03-algebra-linear/da21-m03-a04-operacoes-com-matrizes.md) · [Quiz 2](../m03-algebra-linear/da21-m03-a06-quiz-2.md) →
