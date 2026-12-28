---
tipo: aula
curso: "Analista de Dados"
disciplina: "Estatística para iniciantes - aprenda a pensar como um analista"
modulo: "Introdução à estatística"
aula: 2
titulo: "Preparando o ambiente e conhecendo os dados"
duracao: "03:52"
status: transcrita
conteudo_id: 71486
video_id: "b43f7a91-0f1d-4da3-b3b5-1ad4572d7b40"
temas: []
---

# Preparando o ambiente e conhecendo os dados

[Analista de Dados](../../00-analista-de-dados.md) › [Estatística para iniciantes - aprenda a pensar como um analista](../da11-estatistica-para-iniciantes-aprenda-a-pensar.md) › [Introdução à estatística](da11-m01-introducao-a-estatistica.md)

← [Apresentação do curso – Estatística para iniciantes](../m01-introducao-a-estatistica/da11-m01-a01-apresentacao-do-curso-estatistica-para-iniciantes.md) · [Tipos de Variáveis](../m01-introducao-a-estatistica/da11-m01-a03-tipos-de-variaveis.md) →

Material: <https://drive.google.com/file/d/1H0YGtej01-XPKnGZt8DFZ7jtWqGGgV3l/view?usp=sharing>

## Transcrição

**[00:00]** Fala, galera! Estou aqui de volta e agora o que a gente vai fazer é preparar o ambiente para as nossas aulas. Então, a gente vai carregar e acessar o Python Notebook que vocês baixaram na parte anterior e também vamos carregar o arquivo CSV que contém os dados que vão servir como base para as nossas próximas aulas. Então, acompanha comigo aqui na tela o que a gente vai fazer. A gente vai acessar o Google Drive e a gente vai cair na tela inicial. Talvez você tenha aqui essa pastinha Colab Notebooks. Quando você cria um notebook do Google Colab aqui no Google Drive, essa pastinha aqui é criada, mas caso você não tenha, você pode fazer fora aqui mesmo. Então, o que a gente vai fazer é clicar em Novo, Upload de Arquivo e a gente vai fazer o upload desse Estatística Básica para Dados.aipanb, que é o nosso Python Notebook. Então, a gente clica, ele vai começar a fazer o upload, a gente vai acessar esse notebook e pronto, acessamos ele.

**[00:51]** A estrutura desse caderno é basicamente a mesma de um Jupyter Notebook. Então, ele vai ter essas células, esses blocos de células, na verdade, que são esses retângulos aqui e que eles vão ser divididos em dois tipos, basicamente, os blocos de texto, ou então Markdown, e também os blocos de código, que são esses aqui escuros. Nos blocos de texto ou de Markdown, eu coloquei o tópico que a gente vai abordar em cada aula e para cada um deles uma espécie de resuminho teórico dos conceitos que vão ser abordados. Você não precisa mexer nesses blocos aqui, mas se você quiser usar eles para fazer alguma anotação, pode dar dois cliques e aí você vai abrir essa tela de edição aqui e aí você pode anotar coisas, digitar qualquer coisa aqui e ele vai aparecer aqui do ladinho, a edição. Mas se você não quiser, você pode deixar eles quietinhos aqui e vai ficar inalterado.

**[01:36]** Já nos blocos de código, que são esses escuros aqui, é onde a gente vai fazer a aplicação prática do que a gente viu em aula, usando funções específicas de cada biblioteca para isso. Então, primeiro, o que eu vou fazer, antes de tudo, é importar as bibliotecas que a gente vai utilizar no decorrer das aulas e para isso, eu posso clicar aqui nessa setinha branca para rodar essa célula, ou então usar o Shift e Enter, que ele vai rodar. Ele às vezes demora um pouquinho, porque ele tem que se conectar com o servidor do Google para isso, então eu vou deixá-lo rodando. Quando aparecer esse checkzinho verde aqui, é porque ele carregou as bibliotecas. Feito isso, eu vou então abrir esse arquivo de pastinha aqui, vou fazer o upload do arquivo CSV que contém os dados que a gente vai utilizar nas aulas. Então, eu vou dar dois cliques nele e ele vai carregar esse arquivo aqui nessa pastinha, numa pasta da nuvem, digamos assim, que vai ficar armazenado aqui nesse ambiente.

**[02:27]** E aí, o que eu vou fazer agora é carregar esse arquivo depois de ter feito o upload dele aqui no nosso notebook. Então, agora aqui nessa célula onde está escrito carregando base de dados, eu vou criar uma variável chamada dados e vou usar a função do pandas pd.readUnderlineCSV, abro parênteses, abro aspas, eu vou clicar nos três pontinhos aqui, copiar caminho do arquivo, vou colar aqui. Depois disso, eu vou colocar dados.sample, abro parênteses, 10, e aí ele vai ler meu arquivo e vai pintar para mim dez amostrinhas aleatórias aqui do meu... Dez linhas aleatórias, na verdade, do meu arquivo para a gente poder visualizar. Vamos então dar uma olhadinha rápida nesses dados aqui. O que a gente tem aqui são dados sintéticos, fictícios, criados para fins didáticos apenas, que são referentes à venda de veículos.

**[03:15]** Então, aqui a gente vai ter uma série de informações diferentes, como o ID do veículo, marca, modelo, ano de fabricação, cor, vamos ver o que mais, tipo de combustível, número de portas, potência em cavalos, consumo do carro, preço de venda, vendedor, etc. Tem várias informações aqui. Então, esse aqui vai ser o dataset que a gente vai utilizar para as próximas aulas. E feito isso, nosso ambiente já está pronto para ser utilizado, a gente já carregou nossos dados aqui, já demos uma olhadinha neles. E na próxima aula, o que a gente vai fazer é discutir alguns conceitos básicos de estatística para que vocês já dominem eles quando a gente começar assuntos um pouquinho mais aprofundados. Então, a gente se vê na próxima aula. Até breve.

---

← [Apresentação do curso – Estatística para iniciantes](../m01-introducao-a-estatistica/da11-m01-a01-apresentacao-do-curso-estatistica-para-iniciantes.md) · [Tipos de Variáveis](../m01-introducao-a-estatistica/da11-m01-a03-tipos-de-variaveis.md) →
