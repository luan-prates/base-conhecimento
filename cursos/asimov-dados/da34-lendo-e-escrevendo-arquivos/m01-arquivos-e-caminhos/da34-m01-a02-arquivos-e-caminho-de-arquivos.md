---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Arquivos e caminhos"
aula: 2
titulo: "Arquivos e Caminho de Arquivos"
duracao: "04:05"
status: transcrita
conteudo_id: 1236
video_id: "ed4ce53e-c950-45f0-8f09-813c1611ae76"
temas: []
---

# Arquivos e Caminho de Arquivos

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Arquivos e caminhos](da34-m01-arquivos-e-caminhos.md)

← [O que vamos aprender neste curso](../m01-arquivos-e-caminhos/da34-m01-a01-o-que-vamos-aprender-neste-curso.md) · [Construindo caminhos com pathlib](../m01-arquivos-e-caminhos/da34-m01-a03-construindo-caminhos-com-pathlib.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Então, bem-vindos à primeira aula de fato do nosso curso. A gente ainda nessa aula não vai pegar em código, mas já vamos aprender um elemento aqui fundamental para conseguir trabalhar de uma forma fluida o resto do curso. Eu quero apresentar as duas propriedades principais de um arquivo e quais são elas? É o caminho e o nome do arquivo, tá? O caminho também é conhecido como path, vamos ver aqui na apresentação. E como vocês podem ver aqui também, o caminho também é conhecido como path em inglês. Path é a mesma coisa que caminho em português e diversas bibliotecas, métodos vão utilizar o nome path. Então, já saibam que está se referindo ao caminho de um arquivo. E o outro elemento principal é o nome do arquivo. Todo arquivo pode ser encontrado dentro do disco do arquivo. O disco é onde a gente armazena aquelas memórias de longo prazo, se somando o caminho, que é o local do disco onde está armazenado esse arquivo, mais o nome do arquivo. E esse mais, ele é formado por uma barra. Então, é caminho, barra, nome. Já o nome do arquivo, ele é formado por duas partes, a base do nome e a extensão. E ele é formado com um ponto no meio. Então, a gente coloca o nome base do arquivo, ponto, a extensão daquele arquivo. Mas o que é a extensão do arquivo? A extensão do arquivo mostra para o teu sistema operacional que tipo de arquivo é aquele que ele está tentando abrir. Então, por exemplo, se a gente coloca um arquivo que é .txt, é um arquivo de texto. Então, quando você dá dois cliques naquele arquivo, o

**[01:43]** sistema já sabe que ele tem que abrir um software que reconheça arquivos de texto. Se o teu arquivo é .xlsx, esse é um tipo de arquivo de planilhas de Excel. Então, no momento que eu dou dois cliques, ele vai abrir um software que saiba ler planilhas de Excel e assim por diante. Então, cada arquivo que a gente salva vai ter uma extensão bem diferente, representando a forma que aqueles dados estão organizados dentro desse arquivo e mostrando para o sistema operacional qual software ele deve utilizar para abri-lo. Então, aqui eu dou alguns exemplos. Meu arquivo de texto .txt, minha planilha .xlsx, meu csv .csv. Sempre vai ser formado assim o nome de um arquivo.

**[02:31]** Eu quero mostrar isso na prática para vocês, aqui abrindo o meu explorador de arquivos no Windows. Então, aqui a gente está no meu explorador de arquivos. Vocês podem ver que tem diversas pastas aqui dentro, né? Exatamente. Então, a pasta C é a pasta base, raiz. Ela representa o disco do teu computador. Então, é a pasta mais embaixo. Dentro dela está contido todas as outras pastas que estão no seu computador. Então, se eu estou na pasta C, vou entrar aqui em usuários, avessoares, vou entrar nos documentos. Vocês podem ver que eu estou sempre entrando em uma pasta, que está dentro de outra pasta, que está dentro de outra pasta e assim por diante. Vou entrar, por exemplo, em um dos projetos que eu estou desenvolvendo e esse é o arquivo principal do projeto. Ele é um arquivo de Python, ou seja, ele é representado pelo ponto py.

**[03:23]** Se a gente for entrar nas propriedades, ele vai mostrar aqui, que é um ponto py. Pode estar escrito pequenininho aí, mas se vocês quiserem abrir um arquivo Python, vocês vão notar isso também. No detalhe, a gente pode ver o caminho, que é aquilo que a gente tinha comentado. O caminho até o local que está este arquivo. Aqui também a gente tem o caminho desse arquivo. A base do nome e a extensão. E a partir disso a gente consegue encontrar qualquer arquivo dentro do nosso computador. Esse é o primeiro elemento básico que vocês devem saber e agora a gente vai começar a trabalhar com caminhos e nomes de arquivos com Python. Vai ser bem interessante na próxima aula.

---

← [O que vamos aprender neste curso](../m01-arquivos-e-caminhos/da34-m01-a01-o-que-vamos-aprender-neste-curso.md) · [Construindo caminhos com pathlib](../m01-arquivos-e-caminhos/da34-m01-a03-construindo-caminhos-com-pathlib.md) →
