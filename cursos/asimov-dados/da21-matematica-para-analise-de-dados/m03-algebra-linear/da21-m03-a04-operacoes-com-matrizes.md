---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Álgebra linear"
aula: 4
titulo: "Operações com matrizes"
duracao: "07:06"
status: transcrita
conteudo_id: 1853
video_id: "9a5d78f7-3361-4f28-957c-039009e1cd49"
temas: []
---

# Operações com matrizes

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Álgebra linear](da21-m03-algebra-linear.md)

← [Matrizes e Vetores](../m03-algebra-linear/da21-m03-a03-matrizes-e-vetores.md) · [Transposição e inversão matricial](../m03-algebra-linear/da21-m03-a05-transposicao-e-inversao-matricial.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:00]** Vamos discutir um pouquinho agora sobre operações que a gente pode fazer com matrizes. Então, ao longo dos anos se desenvolveram algumas operações aritméticas, da mesma forma que a gente aprendeu as operações com números. Ah, e um detalhe importante. Números, quando a gente está dentro do universo de álgebra linear, a gente costuma chamar de escalares, como se fosse uma matriz de um único ponto. Se eu colocasse aqui uma matriz contendo uma linha e uma coluna, ela é um escalar, ela é um número. É só um nomezinho que se dá, nada muito relevante. Nas operações mais básicas, vamos começar aqui com adição e subtração. Se a gente quer somar uma matriz A com uma matriz B, é bem simples.

**[00:46]** A matriz A, ela vai ter tamanho m por n, ou seja, m linhas por n colunas. E, obrigatoriamente, essa matriz B tem que ter o mesmo tamanho, porque senão não vai encaixar. Então, se eu tivesse aqui uma matriz contendo 2, com 2, com 4, com 3, essa aqui seria a minha matriz A. Para somar ela com a matriz B, 4, 1, 6 e 9, por exemplo, eu vou simplesmente somar os valores correspondentes, linha com linha, quer dizer, mesma linha e coluna com mesma linha e coluna. O 2 vai somar com 1, o 4 com 6 e o 3 com 9. E o resultado seria uma matriz também do mesmo tamanho, m por n, contendo essas somas. É bem simples e se as matrizes não tiverem os mesmos tamanhos, vocês não podem fazer as operações de adição e subtração.

**[01:37]** Agora, o ramo da multiplicação de matrizes, eu acho que ele é um pouquinho mais confuso de se entender. Eu vou tentar utilizar aqui uns recursos do tablet para vocês conseguirem visualizar melhor como isso aqui funciona. Então, para isso eu coloquei o mesmo sistema de equações que deu origem às matrizes e a algumas operações matemáticas que a gente viu no último vídeo aqui da tabelinha. E vocês talvez tenham ficado um pouco confusos, como é que isso aqui multiplicou isso aqui? Qual que é a lógica por trás dessa multiplicação? Realmente não é muito fácil, a fórmula como isso aqui foi criada precisa de uma certa decoreba, eu acho. Então, eu vou ter que explicar para vocês aqui, infelizmente, como é que é essa decoreba. Uma matriz M por N, ela vai poder multiplicar uma matriz, por exemplo, B, que vai ter um tamanho C por D, se, obrigatoriamente, as colunas de A forem iguais às linhas de B.

**[02:32]** E a matriz resultante, no caso C, ela vai ser uma matriz contendo M linhas por D colunas. Então, ela é M por D. Isso aqui é uma decoreba, meu professor, quando eu aprendi, ele me fez a seguinte relação, que esses dois termos aqui têm que ser iguais e a resultado da matriz vai ser, obrigatoriamente, isso aqui. E lembrem, como essa operação, esse valor tem que ser igual a esse, A por B, uma matriz, no caso, é diferente de B vezes A. Inclusive, nesse caso aqui, as duas matrizes não se multiplicam. Essa aqui é chamada multiplicação matricial. Vocês, talvez, já vejam no Python a multiplicação de matrizes, às vezes, fazendo ponto a ponto, que nem é feita aqui no somatório de matrizes.

**[03:24]** Isso aqui também é possível, mas é chamado do dot product, ou multiplicação ponto a ponto, ou escalar, se eu não me engano. Mas a multiplicação matricial, ela é útil para alguns modelos que a gente vai estudar, principalmente o modelo de regressão linear, que é o mais básico, que usa bem esses conceitos. E a multiplicação se dá da seguinte forma. Aqui vai ser a hora que eu vou tentar fazer uma certa animaçãozinha com vocês. Eu copiei aquela matriz ali de cima. Lembrem, a gente tem 3 por 1 e 3 por 3, então, nesse caso, a gente até consegue fazer a operação, porque o 3 por 3 dessa matriz e o 3 por 1 dessa, 3 e o 3 são iguais, e o resultado é uma 3 por 1, aqui, como está representado.

**[04:11]** Vamos lá, como que é essa multiplicação? Vou apagar os termos aqui. A gente vai pegar a matriz que a gente está tentando representar, no caso, essa matriz A aqui, e a matriz que vai multiplicar é quem a gente vai fazer uma certa bagunça aqui. Vou dar um zoom na tela para vocês visualizarem. O que a gente faz? A gente pega essa matriz e gira, e encaixa em cada um dos pontos, como se ela fosse passando por essa, como se fosse uma carta aqui. Então, o que a gente faz nesse primeiro passo? A gente pegaria e multiplicaria x1, que é o valor que está ali, vezes 1, mais, e abre parênteses, menos 4 vezes x2, mais 1 vezes x3. Essa resultaria na operação matemática que eu deveria colocar na primeira resposta aqui do canto.

**[05:02]** E a gente repetiria esse mesmo processo para todas as linhas. Então, a segunda linha da resposta aqui vai ser uma equação bem grande, sendo 0 vezes x1, mais 2 vezes x2, menos 1 vezes x3, e aqui 2 vezes x1, mais 2 vezes x2. Se vocês pegarem e voltarem aqui em cima, é exatamente o que a gente tem aqui. Então, é isso. Imaginem a multiplicação de matrizes, como eu quero pegar essa matriz aqui e fazer como se ela fosse uma carta passando por ali, e a matriz resultante, eu vou apagar aqui B, vai ser alguma coisa assim. Então, linha, aqui linha vezes coluna, então x1 mais, aqui imaginei a carta de novo, esse valor vai passar e multiplicar por esse, então eu vou ter aqui menos 4 vezes x2, e por último eu tenho 1 vezes x3, que dá x3.

**[05:55]** Essa foi a primeira linha da minha matriz resposta. Depois eu vou ter 0 vezes x1, 2 vezes x2, menos x3. E a última, 2 vezes x1, 2 vezes x2, e 0 vezes x3. Então, é isso. É assim que é feita a multiplicação matricial. Essa é uma técnica que, de novo, como eu comentei no mesmo vídeo de cálculo, depois que eu entendi isso aqui na faculdade, eu passei acho que uns 3 ou 4 meses fazendo multiplicação com tudo que é tipo de matriz. Obviamente eu esqueci todas as peculiaridades e todas as coisas, porque o que importa mesmo aqui é o conceito, e vocês entenderem como é feita essa técnica. Provavelmente vocês não vão replicar isso no dia a dia, mas essa técnica aqui, ela traz alguns conceitos que a gente vai lembrar depois quando eu começar a falar de multiplicação matricial, ela é um pouco relevante para o estudo de modelo de regressão linear.

**[06:50]** Mas, em essência, compreender as coisas por cima em alto nível já está de bom tamanho. Então, essas são as principais operações feitas com matrizes e com vetores. Qualquer dúvida que tenha ficado, deixe nos comentários abaixo.

---

← [Matrizes e Vetores](../m03-algebra-linear/da21-m03-a03-matrizes-e-vetores.md) · [Transposição e inversão matricial](../m03-algebra-linear/da21-m03-a05-transposicao-e-inversao-matricial.md) →
