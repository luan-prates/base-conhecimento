---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Arquivos e caminhos"
aula: 6
titulo: "Retornando Conteúdos de uma Pasta"
duracao: "08:18"
status: transcrita
conteudo_id: 1217
video_id: "42d6f6d9-e4fd-4dff-8b4e-e038aa31d54f"
temas: []
---

# Retornando Conteúdos de uma Pasta

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Arquivos e caminhos](da34-m01-arquivos-e-caminhos.md)

← [Manipulando Caminhos de Arquivos](../m01-arquivos-e-caminhos/da34-m01-a05-manipulando-caminhos-de-arquivos.md) · [EXERCÍCIO – Encontrando arquivo](../m01-arquivos-e-caminhos/da34-m01-a07-exercicio-encontrando-arquivo.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos a mais uma aula de lendo e escrevendo arquivos, nessa aula a gente vai tratar um pouco de como a gente faz para listar arquivos e pastas que estão contidas dentro de outra pasta. Então, tem uma forma bem utilizada que é utilizando o módulo os, que é uma forma muito utilizada em Python, vocês vão ver isso em diversos lugares. Então, como a gente pode fazer para listar arquivos dentro de uma pasta? Usando o método listdir do os. Vamos lá, print os.listdir, e agora a gente vai ter que dar um path, a gente quer que ele liste todos os diretórios, ou pastas, ou arquivos, de algum caminho que a gente faça para ele. Então, vamos dar o path.home, por exemplo, e olha, tem um monte de coisa dentro do nosso home, cwd, vai ficar mais fácil da gente ver, a gente vai ver que a gente tem todos esses scripts aqui e a gente tem também a primeira pasta.

**[01:05]** Como é que a gente faz a mesma coisa, só que com os nossos métodos de path, sem utilizar o os.listdir? A gente vai retirar o os.listdir, o path.cwd e a gente pode utilizar o .glob e o asterisco. Vocês podem ver que o .glob retorna um generator, um gerador, não sei se vocês já viram sobre geradores nos nossos cursos de nível intermediário, mas caso não tenham visto uma forma de transformar esse gerador em uma lista. Tirando o .listdir e aqui a gente pode ver que ele retorna a mesma coisa, só que ele retorna tudo como paths, então windows.path e já retorna também os caminhos absolutos, então 3 construindo caminhos.py A gente tem os 4 caminhos absolutos relativos que são os nossos arquivos aqui, então o 5, a gente tem o 6 que é o nosso atual e a gente tem a nossa primeira pasta.

**[02:14]** São duas formas e a gente vai acabar chegando ao mesmo resultado, eu sempre prefiro utilizar já o .glob porque ele já retorna todo o caminho absoluto evitando erros, que nem a gente já falou. O .listdir ele retorna caminhos relativos, claro que a gente passou anteriormente pra ele um caminho absoluto, então há chances de erros, mas também não são grandes. Perfeito, então assim a gente retorna todos os arquivos dentro da nossa pasta. Mas é agora, digamos que eu queira retornar apenas os arquivos .py dentro da minha pasta, então eu quero só esses scripts de python, então eu dou a mesma coisa, asterisco, .py E ele vai me retornar arquivos com aquela determinada extensão, que está aqui, vocês vão ver que vou ter só os arquivos .py e não vão estar presentes as pastas, a primeira pasta no caso.

**[03:09]** Mais uma coisinha que eu queria mostrar pra vocês, é como listar tudo dentro de uma pasta, o que eu quero dizer com tudo, é listar inclusive os arquivos e pastas que estão dentro de pastas Então por exemplo, quando a gente utiliza o .glob e asterisco, essa função aqui, ele retorna tudo que está nessa pasta, mas não retorna o que está dentro dessa pasta, não retorna a segunda pasta, não retorna esse arquivo .txt e não retorna esses arquivos. Como é que eu retorno tudo, eu quero saber tudo que tem dentro, então eu posso fazer asterisco, asterisco, barra, e aqui ele vai me retornar tudo, vocês podem ver aqui, arquivo 3.txt que está dentro da segunda pasta arquivo 2.txt que está na segunda pasta, e assim por diante, arquivo 1 que está lá dentro da segunda pasta, eu poderia pegar só os .txt por exemplo, e olha aqui, ele está me retornando arquivo 3.txt, arquivo 2.txt, arquivo 1.txt e assim por diante Então a gente consegue também pegar tudo que está dentro dessa pasta, inclusive os arquivos que estão dentro de outras pastas, e a gente ainda consegue filtrar por extensão, aqui eu vou tirar o filtro por extensão E agora eu queria reforçar com vocês aquele método que a gente já utilizou algumas vezes, o método de .exists, ele vai ser muito importante, é sempre bom a gente validar se um caminho ou um arquivo que a gente está tentando referenciar

**[05:04]** se ele de fato existe para evitar erros no nosso código, então só para deixar anotado aqui, path.home.exists, reforçando aqui, nosso path.home obviamente como foi o nosso próprio path que definiu onde é que está o home, então ele de fato vai existir, agora vamos inventar, não existe, path.home, a gente vai criar agora um caminho que não existe, que é este aqui não existe, .exists, não, simples assim, ele existe, não existe, é a pergunta que a gente está fazendo no nosso path, perfeito Outros métodos interessantes nessa parte de validação de caminhos e de pastas e de arquivos que eu gostaria de mostrar para vocês, por exemplo, vamos lá pegar o nosso file, lembra do nosso file?

**[06:26]** print path file, está aqui o nosso file, uma coisa que a gente pode perguntar para o nosso file é .is file, ou seja, file em inglês é arquivo, e aqui a gente está perguntando é um arquivo? com certeza é um arquivo, deixa eu comentar essa partezinha aqui, então nosso file sim é um arquivo, mas agora se a gente pegar por exemplo o .parent dele o .parent dele vai ser uma pasta, a pasta onde esse file está contido, lembram disso? e o .parent é um arquivo? não é um arquivo, ele é uma pasta, o que a gente pode perguntar também é ele é um diretório? sim, ele é um diretório, diretório podemos utilizar como sinônimo de pasta, é um diretório? sim, é um diretório, a gente pode pegar o nosso file, é um diretório falso, não é um diretório, obviamente, esses métodos vão ser muito importantes quando a gente estiver listando o conteúdo de uma pasta e quiser saber se isso é um arquivo ou diretório se ele for um diretório a gente pode querer entrar no diretório e verificar os arquivos que tem dentro dele, então esses métodos a gente acaba utilizando bastante

**[08:14]** por essa aula é isso, nos vemos na próxima aula

---

← [Manipulando Caminhos de Arquivos](../m01-arquivos-e-caminhos/da34-m01-a05-manipulando-caminhos-de-arquivos.md) · [EXERCÍCIO – Encontrando arquivo](../m01-arquivos-e-caminhos/da34-m01-a07-exercicio-encontrando-arquivo.md) →
