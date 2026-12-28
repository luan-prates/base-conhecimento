---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Modelos de classificação"
aula: 3
titulo: "Explorando o dataset"
duracao: "06:36"
status: transcrita
conteudo_id: 1443
video_id: "73342c4c-9e6c-4ef1-8719-090b3cb7f485"
temas: []
---

# Explorando o dataset

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Modelos de classificação](da22-m01-modelos-de-classificacao.md)

← [MNIST](../m01-modelos-de-classificacao/da22-m01-a02-mnist.md) · [O classificador binário](../m01-modelos-de-classificacao/da22-m01-a04-o-classificador-binario.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Então, já vamos direto ao ponto. Eu comecei abrindo um documento Jupyter e vou importar aqui quatro bibliotecas básicas que sempre me acompanham em praticamente todos os projetos que eu uso. Seria aqui o MeshPlotLib, para a gente poder criar a visualização de dados. Tem curso aqui na Asimov sobre isso. O Seaborn também tem curso sobre isso. Pandas e o Numpy, que vão ser as bibliotecas de análise de dados. E eu vou fazer uma adição aqui, que eu vou colocar From Scikit-Learn, que é a biblioteca de Machine Learning que a gente vai utilizar nos próximos cursos, ponto Datasets. Então, dentro do Scikit-Learn, existe um módulo chamado Datasets, onde a gente consegue fazer a importação de conjuntos de dados que são pré-feitos para a gente. E esse conjunto de dados que a gente vai trabalhar aqui, que é o do MNIST, já está aqui dentro.

**[00:47]** Eu vou dar um import e vou colocar FetchOpenML e vou rodar. E aí, o que eu vou fazer? Vou criar uma variável onde eu vou chamar de MNIST e eu vou usar essa função FetchOpenML, que ela puxa alguns dados de Machine Learning prontos para a gente. E eu vou colocar esse aqui, MNIST784v1. Não convém muito aqui entrar em detalhes sobre qual é qual. Essa leitura vai demorar um pouco. Então, coloquem para rodar no computador de vocês e aguardem. Depois de executar, a gente pode visualizar que isso aqui, na verdade, é um dicionário. Eu vou até perguntar que tipo esse dado tem. Vou botar aqui o tipo. Na verdade, ele é um scikit-learn-utils.bunch, só que a gente consegue acessar métodos semelhantes ao que eu teria em dicionários. Então, se eu der um keys, vocês vêm que vem muita informação aqui dentro.

**[01:36]** Tem uma descrição sobre o que é esse conjunto de dados. Então, por exemplo, colocar aqui MNIST, colocar desktop. Ele tem uma descriçãozinha aqui com um códigozinho sobre o que é, algumas informações a mais dele. As categorias do dado e o que me interessa aqui? Eu vou me interessar pelo data e pelo target. Então, o que eu vou fazer? Eu vou colocar x,y vai ser igual a MNIST data. Isso aqui vai vir no formato de pandas, de DataFrame. Depois eu vou passar isso para NumPyArray, mas para a gente poder visualizar melhor esses dados, eu vou deixar assim. Então, coloquei aqui o data e o target nas variáveis x e y. Se a gente colocar a variável x, a gente tem uma grande tabela contendo 70 mil dígitos e 784 colunas.

**[02:24]** Cada uma dessas colunas aqui representa um pixel na minha imagem, porque eu comentei para vocês anteriormente que o nosso conjunto de dados vai ser uma imagem com 28 pixels por 28 pixels. Só que esse dado aqui vem, cada um desses pixels, eles pegaram essas camadas de 28, que seriam 28, e colocaram lado a lado. Então, matematicamente falando, em vez de a gente ter uma grande matriz de 28 por 28, ela foi reagrupada para que ela seja um grande vetor, na verdade, de 784, porque 784 é 28 vezes 28. Então, voltando para o nosso conjunto de dados, aqui a gente não consegue ter uma noção clara do que está acontecendo. Depois eu vou mostrar para vocês alguns desses números para deixar isso aqui mais evidente. Mas eu vou botar um ponto red aqui e eu vou mostrar para vocês o que vem junto no y.

**[03:14]** Então, cada linha desse nosso conjunto de dados está associado a um y que seria o que é, que número é aquele. Então, para a gente ver realmente isso, se faz sentido que essa linha aqui corresponda a um 5, vamos ver esse dado visualmente. Isso é a melhor coisa que a gente tenha que fazer naquela etapa 3 do passo a passo que eu passei para vocês de projeto de Machine Learning, visualizar o dado e ver se tem alguma inconsistência, se funciona o primeiro passo de todos. Então, como é que eu vou começar trabalhando com esse dado? Eu não vou querer trabalhar com ele no formato de pandas. Eu, particularmente, nesse caso específico eu não gosto, mas fiquem à vontade se vocês quiserem. Então, eu vou substituir isso aqui, eu vou usar dentro desse dado o ponto values, que vai só extrair o que tem de dentro, vai jogar fora a coluna e linha, e eu vou ficar aqui com numpy array deles, dos dois casos.

**[04:05]** Então, aqui, claro, eu não vou ter mais o método ponto red e também não vou ter o método ponto red, mas eu tenho aqui só esse conjunto de números. Vamos ver a cara desse dado? Vamos ver como é que se comporta cada uma das linhas? A única coisinha que eu tenho que fazer antes é, se vocês perceberem, o nosso y aqui está em string. Todos os valores estão em string. Então, se eu vou substituir, vou colocar y vai ser igual a y ponto stipe, que é um método do numpy, porque isso aqui agora é um vetor numpy, é uma matriz numpy. Eu posso converter o formato dele usando o stipe ou passar para float. É agora assim, todo mundo está em número. Vamos visualizar agora um dado. Como é que eu faço isso? Eu vou usar uma função do Plotly, que é a função imageShow. Então, o que ela espera? Ela espera que a gente passe para ela uma tabela, em duas dimensões, uma matriz agora, com cada pixel da imagem, e ela vai fazer um desenho de uma imagem para a gente.

**[04:55]** É uma forma bem simples de, no Python, a gente visualizar imagens. Como eu sei que isso aqui são imagens, só que cada uma delas está, o que a gente chama de esticada, tem um stack dela, está tudo na mesma linha, eu preciso reformatar ela em um formato correto. Então, como é que eu faço isso? Eu vou vir aqui, eu vou acessar a primeira linha, por isso que eu usei o x e peguei o colchete e passei o 0, e eu vou usar o método reshape de reorganizar. E eu vou colocar, em vez de 784, se não me engano, eu quero que ele seja reorganizado no formato 28 para 28. E eu vou dar um plt.show. Olha aqui o nosso 5. Reparem que ele ficou no formato um pouco estranho aqui. Eu só vou mudar a escala de cor aqui, porque eu quero que ele seja preto e branco. Então, está aí. A gente tem agora um dos nossos desenhos, com os pixels aqui, e a gente vai ter que o primeiro elemento, no caso print, qual que é a classe do primeiro elemento, vai ser 5.

**[05:51]** Então, ele está dizendo, isso aqui é um 5, e aqui está a representação dele. Eu vou substituir todos esses zeros aqui agora por n, para a gente poder ficar testando e brincando mais rapidamente, para visualizar os valores. Eu vou colocar n igual a 1, e eu vou executar. A gente tem um zero, no n igual a 2 eu tenho um 4, e assim por diante. Então, esse é o nosso conjunto de dados. Reparem, essa nossa matriz aqui, ela tem tamanho de 70 mil, por 784. Então, a gente tem 70 mil números. E são esses valores aqui, que a gente vai tentar botar um modelo de Machine Learning, para só lendo os pixels, conseguir prever o que é. Então, vamos lá. Legendas pela comunidade Amara.org

---

← [MNIST](../m01-modelos-de-classificacao/da22-m01-a02-mnist.md) · [O classificador binário](../m01-modelos-de-classificacao/da22-m01-a04-o-classificador-binario.md) →
