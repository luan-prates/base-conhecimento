---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Arquivos e caminhos"
aula: 4
titulo: "Caminhos Absolutos e Caminhos Relativos"
duracao: "07:14"
status: transcrita
conteudo_id: 1232
video_id: "7cae5d5f-f761-483f-9c9f-d728224b336c"
temas: []
---

# Caminhos Absolutos e Caminhos Relativos

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Arquivos e caminhos](da34-m01-arquivos-e-caminhos.md)

← [Construindo caminhos com pathlib](../m01-arquivos-e-caminhos/da34-m01-a03-construindo-caminhos-com-pathlib.md) · [Manipulando Caminhos de Arquivos](../m01-arquivos-e-caminhos/da34-m01-a05-manipulando-caminhos-de-arquivos.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Então, bem-vindos a mais uma aula, e nessa aula a gente vai falar de um conceito muito importante, muito importante mesmo, que se chama caminhos absolutos e caminhos relativos. O caminho absoluto, ele é o caminho completo, ele começa lá do diretório raiz do seu computador, e a partir dele, fazendo pasta, pasta, pasta, pasta, até chegar ao arquivo que você está procurando, ou a pasta que você está procurando. Então, que nem nós mostramos no exemplo anterior, vamos aqui para a tela, a gente abre um explorador de arquivos, e esse aqui é o caminho absoluto, aquele paste lá da pasta raiz, que no caso do Windows é C://, dentro dela a gente tem uma pasta chamada users, entramos nessa pasta, depois avessoares, entramos nessa pasta, e assim por diante, pasta, pasta, até chegar na pasta onde estão os nossos arquivos, e formando toda essa sequência de pastas, o caminho que a gente vai indo dentro do nosso disco, a gente encontra o nosso arquivo que a gente está procurando, e esse é um caminho absoluto, mas a gente pode também encontrar arquivos de forma relativa, relativa ao que? Relativa ao local que a gente está neste momento, voltando aqui para o código, a gente tem que ter um entendimento que todo o código, todo o software que a gente roda, ele vai rodar a partir de algum local do nosso disco, e o Python não é diferente disso, o nosso Python quando a gente coloca ele para rodar, a gente coloca ele para rodar a partir de algum local, então por exemplo, se eu abro um terminal, aqui a gente pode abrir um terminal do VSCode, vocês podem ver que esse terminal ele está rodando a partir da pasta, user, avessoares, documents, esse é todo o caminho absoluto,

**[01:50]** e aqui eu poderia rodar o meu Python, então esse Python está rodando em um local específico da minha máquina, e a partir desse local a gente pode encontrar caminhos relativos, ou seja, caminhos que estão acima desse local, que estão junto deste local, estão na mesma pasta deste local que eu estou rodando o Python, então por isso eu posso encontrar a nossa pasta, a primeira pasta que a gente tinha comentado antes, a gente pode fazer path, e fala, primeira pasta, .exist, aquele método .exist, ele mostra se aquela pasta de fato existe, ou se ela não existe, então a gente vê que a primeira pasta de fato existe, ou seja, o nosso interpretador está conseguindo localizar essa primeira pasta, isso por quê? Porque a gente abriu o nosso Python na pasta caminhos, que é onde está essa primeira pasta, mas o que acontece se a gente muda de lugar e abre o Python em outro local?

**[03:16]** Então eu vou sair o Python aqui, saindo em pasta tela, com o comando cls e com o chdir, dois pontos, isso aqui é para eu voltar uma pasta dentro de um terminal, então agora eu não estou mais na pasta caminhos, eu estou na pasta scripts, e eu vou abrir meu Python novamente, agora eu vou dar from path to import path, e agora vamos ver se a primeira pasta existe, não existe, e naturalmente não existe, porque a gente está usando caminhos relativos, ou seja, ele é relativo ao local que o Python foi inicializado, e na pasta anterior, a pasta caminhos, não existia uma pasta primeira pasta, seria essa pasta aqui, a gente abre aqui, de volta na pasta scripts, você pode ver que não tem a primeira pasta, então naturalmente não existe a primeira pasta, por isso são caminhos relativos, caminhos relativos são muito bons de utilizar, são muito mais fáceis, são muito mais práticos, mas pode ser que haja algum erro na hora que eu vou executar o meu código, quando eu utilizo caminhos relativos, então a gente tem que saber disso, saber onde a gente está se metendo, então vou sair aqui do meu código, vamos voltar de novo para o caminhos, eu vou abrir o Python de novo, e digamos que a gente quer saber onde o nosso Python está sendo rodado,

**[04:59]** então o pathlib, obviamente, ele tem uma solução ótima para isso, pathlib import path, agora foi, ele tem o comando que é path.cwd, e ele nos mostra que a gente está rodando de caminhos, escrevendo arquivos, scripts, caminhos, o que significa cwd? significa current working directory, current significa atual, current significa atual, working de trabalho, directory, diretório, então diretório atual de trabalho, se a gente for, vou dar de novo um exit, vou dar outro changedir, vou dar outro Python, vou importar o path, e aqui a gente pode ver que não tem mais o caminhos, a gente voltou para a pasta anterior, fomos ver onde o Python estava sendo rodado através do cwd, e naturalmente não tem mais o caminhos, porque nós voltamos na pasta quando a gente deu o changedir 2 pontos, beleza gente? é isso que eu queria falar brevemente sobre caminhos absolutos e caminhos relativos, nós vamos dar preferência pela utilização de caminhos absolutos aqui no nosso curso, por que? porque evita alguns erros, alguns erros bobos, mas que podem dar bastante dor de cabeça,

**[06:42]** pode evitar erro de a gente abrir Python no local errado, e por isso nosso script, nosso arquivo, nossa pasta não ser encontrada, pode evitar com que alguns outros usuários que não conhecem bem o nosso código e vão tentar utilizar, não tenham esse tipo de problema, quando a gente utiliza o caminho absoluto, então a gente evita qualquer possível problema, e eu vou ensinar agora nas próximas aulas formas fáceis de lidar com o caminho absoluto de uma pasta ou de um arquivo, espero que tenha ficado claro tudo para vocês, e nos vemos na próxima aula.

---

← [Construindo caminhos com pathlib](../m01-arquivos-e-caminhos/da34-m01-a03-construindo-caminhos-com-pathlib.md) · [Manipulando Caminhos de Arquivos](../m01-arquivos-e-caminhos/da34-m01-a05-manipulando-caminhos-de-arquivos.md) →
