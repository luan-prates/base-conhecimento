---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Arquivos e caminhos"
aula: 5
titulo: "Manipulando Caminhos de Arquivos"
duracao: "14:02"
status: transcrita
conteudo_id: 1216
video_id: "5f130ad7-9336-4a2d-b413-757e7649752d"
temas: []
---

# Manipulando Caminhos de Arquivos

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Arquivos e caminhos](da34-m01-arquivos-e-caminhos.md)

← [Caminhos Absolutos e Caminhos Relativos](../m01-arquivos-e-caminhos/da34-m01-a04-caminhos-absolutos-e-caminhos-relativos.md) · [Retornando Conteúdos de uma Pasta](../m01-arquivos-e-caminhos/da34-m01-a06-retornando-conteudos-de-uma-pasta.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Então meus queridos, bem-vindos a mais uma aula. Nessa aula a gente vai tratar um pouco de manipulação dos caminhos, manipulação de path, vamos utilizar bastante métodos diferentes do próprio path, do pathlib que a gente tem utilizado até agora. Então vamos lá. Primeiro para relembrar, vamos retornar aqui o current working directory, cwd, diretório atual de trabalho, que é onde o nosso python está rodando, path.cwd. Lembram disso? Perfeito, ele está rodando aqui dentro da pasta, dentro do screen.arquivo, scripts, caminhos, tá? E agora, na aula anterior a gente falou bastante sobre caminhos absolutos, e os caminhos relativos. Vamos ver se esse caminho é absoluto, e a gente tem um método dentro do path para verificar isso.

**[00:55]** True, de fato este caminho é absoluto, e a gente sabe disso porque todos os caminhos absolutos começam lá da pasta raiz, do diretório raiz, no caso do windows é c://. Então a gente já sabia que era absoluto, mas a gente agora tem um método para verificar se de fato um caminho que a gente tem é absoluto ou não. Então vamos criar outro caminho, agora um caminho relativo. Lembra que a gente tem a nossa primeira pasta, e vamos ver se este caminho é absoluto ou não. A gente já sabe a resposta disso, mas a gente quer ver o método nos respondendo. Perfeito, falso, falso, não é verdadeiro.

**[01:48]** Se a pergunta foi, é absoluto? Isso, inclusive, é. É absoluto? Não é, falso. Perfeito, mas agora como é que eu transformo este meu caminho? Primeira pasta em um caminho absoluto. Essa é uma pergunta que a gente quer saber, até porque a gente conversou na aula anterior que caminhos relativos podem gerar problemas, porque ele sempre vai depender de onde estamos rodando nosso código em Python. Então, de preferência, sempre utilizaremos caminhos absolutos e não relativos. Uma das formas seria a mais fácil, mas pode gerar problemas, seria fazendo como? A gente pode pegar o nosso CWD e adicionar a primeira pasta.

**[02:39]** E olha, pode ver, estava em caminhos, primeira pasta. Será que ficou certo? Tem um método para a gente descobrir. Não sei se vocês lembram, a gente comentou rapidamente na outra aula, é um método para descobrir se essa pasta de fato existe. Então, vamos ver. Vamos ver se ele existe. True. Então, até aqui foi tudo certo. Mas agora, o que ocorre se a gente muda o CWD, o Diretório de Trabalho Atual? Vocês sabem que a gente sempre pode estar propenso a mudar esse diretório. Pode ser que a gente abra Python em outra pasta e rode um arquivo.

**[03:27]** Ou esse arquivo está sendo rodado por outro arquivo e o Python está em outra pasta. Ou a gente troca de CWD durante o nosso trabalho, que é o que eu vou fazer agora. E vamos ver se essa pasta vai continuar existindo desta forma. Para isso, eu vou importar o módulo os. A gente vai utilizar aquela função que eu já comentei na aula anterior, que é os.chdir. O que é chdir? É changedir em inglês, muda diretório. Vocês lembram o que é a home? A home do usuário é aquela pasta base do usuário. Onde vai ter todos os arquivos do meu usuário dentro do meu sistema operacional.

**[04:12]** Então eu estou trocando de pasta. E agora eu vou ver se após eu trocar de pasta, a partir daqui meu script trocou de pasta. Se este caminho vai ter mudado. Então eu vou rodar as mesmas duas linhas que eu rodei anteriormente. Olha aqui, olha como mudou. Então isso era o que eu tinha anteriormente.

**[04:57]** Primeira pasta e ela existia, estava no local correto. Mas agora meu script acabou trocando de working directory, de diretório de trabalho. Ele foi lá para o path.home, lá para a pasta base do meu usuário. E depois a gente tentou criar o caminho absoluto da mesma forma que a gente tinha criado anteriormente. E esse caminho não existe mais. A gente criou o caminho para a primeira pasta no local errado. Então essa é uma forma de criar caminho absoluto, mas eu não recomendo utilizar ela. Porque pode gerar esse tipo de erro. Então a gente acaba tendo alguns problemas similares a simplesmente utilizar caminhos relativos. Mas a pergunta fica, como a gente trabalha de uma forma correta, que não possibilite erros.

**[05:45]** E cria caminhos absolutos de uma forma que também seja simples. Vamos lá. Primeiro eu vou comentar isso aqui. Lembrando que esses scripts depois a gente passa, estão nos materiais do curso. Bom, para criar nosso caminho absoluto a gente vai utilizar uma variável especial do Python chamada file. E o que o file faz? Olha, ele retorna todo o caminho para o arquivo que eu estou rodando neste momento. Então eu estou rodando aqui o arquivo 5-manipulando-caminhos.py. E é exatamente o que o file está mostrando para mim. E isso aqui depende de onde é que está o meu diretório de trabalho atual.

**[06:32]** Se ele está na home, se ele está onde a pasta está rodando. Ele sempre vai me dar o caminho completo para o meu arquivo. Isso aqui garante que quando eu estou procurando pastas que estão junto do meu arquivo, eu consiga achá-la a partir deste file. E como é que a gente faz isto? Primeira coisa, a gente gosta sempre de trabalhar com o path. Então a gente vai adicionar o file lá no path. Vamos tentar. Primeiro vamos pintar isto. Mais fácil. E temos a mesma coisa. O path não modifica o caminho, ele só adiciona suas funcionalidades a um caminho que a gente já passou. A gente transforma aquela string do caminho file em uma variável path que tem muitas outras funcionalidades.

**[07:19]** Mas quando pintada, quando mostrada, ela só mostra como se fosse a mesma string. Vamos ver se ela é absoluta. É um caminho absoluto, exatamente isso. A gente quer começar a criar caminhos absolutos. Então ele sempre tem que partir de outros caminhos absolutos, senão não faria sentido. Agora a gente pode pegar e utilizar um método bem interessante do path, que é o .parent. E olha que o .parent retorna, ele retorna a pasta onde este arquivo estava contido. Caminhos. E é justamente a pasta que a gente queria. É nessa pasta que está a nossa primeira pasta. E isso aqui de novo, falando, reforçando. Não depende de onde a gente estiver rodando nosso Python.

**[08:06]** Não depende do nosso diretório atual de trabalho. Então se eu quiser construir um caminho para minha primeira pasta, eu posso fazer simplesmente .parent.primeirapasta. Desculpa, primeira pasta. Está aqui, primeira pasta. Vamos ver se isso aqui existe. Existe. Então criamos um caminho absoluto para nossa primeira pasta. Que independe de onde estamos rodando o nosso Python, de onde está nosso diretório atual de trabalho.

**[08:55]** E criamos ele da forma correta, tanto que existe. Perfeito. Agora a gente vai utilizar alguns outros métodos. Alguns outros métodos do próprio path, que vão nos ajudar a manipular um pouco esses caminhos. Pegar trechos deles. Vocês já vão ver, eles são bem úteis. Vocês vão utilizar bastante, eu tenho certeza. Então vamos criar um caminho. Caminho do nosso arquivo. Como é que a gente cria esse caminho? A gente já falou antes. path.file Perfeito. Caminho do nosso arquivo.

**[09:40]** Primeira coisa que a gente vai mostrar para vocês é o .anchor. O que é o .anchor? Ele é a nossa pasta raiz, a pasta do nosso disco. É a pasta que contém todas as outras pastas e arquivos dentro do disco do nosso computador. Então se a gente quiser retornar ela, é só dar um .anchor. Próximo, .parent, a gente já tinha visto anteriormente, deixa uma coisa que é importante eu fazer aqui para ficar bem claro, vou só pintar o caminho antes, então pintei o caminho, .parent é a nossa pasta anterior, a pasta que está contido este file, nosso arquivo.

**[10:29]** E é claro, a gente sempre pode retornar, e já que este .parent retorna um .path, uma variável .path, então se a gente for dar um type, a gente vai ver que isso é uma variável .path, e a gente já reconhece que é do WindowsPath, como é uma variável .path ele vai ter todos os métodos que a gente está utilizando, .anchor, .parent, então a gente poderia inclusive ir retornando, retornar mais um aqui por exemplo, .parent, e eu retorno mais um, ele estava no caminhos, agora foi para scripts, se eu der mais um .parent, retorno mais um, fui para lendo e escrevendo arquivos, e assim por diante, vou deixar aqui só o .parent, perfeito, próximo, vou mostrar para vocês o .name, o .name é o nome do arquivo, então somando o .parent mais o .name faz o caminho absoluto para aquele arquivo, e ele é composto da base do nome mais a extensão que a gente já tinha falado nas primeiras aulas, depois a gente vai ver o .steam, o que é o .steam?

**[11:51]** É a base do nome, sem a extensão, depois vamos ver o .suffix, o que é o .suffix? É obviamente a nossa extensão, o sufixo, é como termina o nosso nome, e por último a gente vai ver o .drive, e o que é o .drive? Ele é o nome do nosso disco, do nosso computador, ele é um pouquinho diferente do .anchor, porque o .anchor retorna uma pasta, é a pasta do nosso disco, já o .drive é o nome do nosso drive, o nome do nosso disco para o nosso computador, geral para o Windows vai ser C dois pontos, perfeito até agora?

**[12:44]** Então a última coisinha que eu queria mostrar para vocês é o .parents, deixa eu comentar isso aqui, vamos montar aqui, não tem problema, quero comentar o .parents, o que é o .parents? Ele é um pouquinho diferente do .parents, vou colocar o .parents no final, se a gente pegar o .parents zero, você pode ver que ele fica exatamente igual ao .parents, mas o .parents permite que a gente vá retornando de uma forma bem mais rápida e mais fácil para as outras pastas anteriores que compõem aquele caminho, então essa é a primeira pasta, retornei um, agora retornei dois, voltei mais um, retornei três, lendo e escrevendo arquivos, agora já está, retornei quatro, voltei mais um, e assim por diante, então é uma forma fácil de eu ir pegando as pastas anteriores que formam um caminho.

**[13:52]** E por essa aula é isso pessoal, espero que vocês tenham gostado, pratiquem um pouquinho esses métodos, tenho certeza que vão ser muito úteis para vocês e nos vemos na próxima aula, valeu!

---

← [Caminhos Absolutos e Caminhos Relativos](../m01-arquivos-e-caminhos/da34-m01-a04-caminhos-absolutos-e-caminhos-relativos.md) · [Retornando Conteúdos de uma Pasta](../m01-arquivos-e-caminhos/da34-m01-a06-retornando-conteudos-de-uma-pasta.md) →
