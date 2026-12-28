---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Arquivos e caminhos"
aula: 3
titulo: "Construindo caminhos com pathlib"
duracao: "09:59"
status: transcrita
conteudo_id: 1233
video_id: "f56add2f-29fc-4e0b-b07e-5fff39e020e8"
temas: []
---

# Construindo caminhos com pathlib

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Arquivos e caminhos](da34-m01-arquivos-e-caminhos.md)

← [Arquivos e Caminho de Arquivos](../m01-arquivos-e-caminhos/da34-m01-a02-arquivos-e-caminho-de-arquivos.md) · [Caminhos Absolutos e Caminhos Relativos](../m01-arquivos-e-caminhos/da34-m01-a04-caminhos-absolutos-e-caminhos-relativos.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Então galera, vamos para a nossa próxima aula. Agora a gente vai de fato para o código e vamos ver como a gente cria caminhos, como a gente consegue localizar arquivos no nosso computador. Para isso a gente vai utilizar a biblioteca, uma biblioteca padrão já do Python, chamada pathlib. Então pathlib import path. Se lembram que a gente comentou que path em inglês significa caminho, ou seja, resta é a biblioteca para caminhos, e ela faz exatamente isso. Aqui eu tenho meu script e vocês podem ver que eu tenho duas pastas, eu estou usando o VSCode, temos a primeira pasta, dentro da primeira pasta nós temos a segunda pasta.

**[00:47]** Dentro da segunda pasta a gente tem uma série de arquivos .txt e dentro dessa primeira pasta a gente tem mais um arquivo .txt. Digamos que eu quisesse criar um caminho para a primeira pasta, a gente faria da seguinte forma. Primeira pasta. Simples e fácil, não tem dúvida nenhuma quanto a isso. Vou mostrar qual é o resultado disso aqui. Primeira pasta, se a gente dar um print nesse pf ele só mostra o nome do caminho. E como é que a gente faria se a gente quisesse acessar a segunda pasta? Seria simplesmente segunda pasta.

**[01:37]** E aí já criamos o caminho para a segunda pasta. Assim a gente consegue localizar a segunda pasta a partir do nosso arquivo. Ou seja, para o nosso arquivo chegar até a segunda pasta ele primeiro tem que passar pela primeira pasta e depois pela segunda pasta. Eu não sei se vocês notaram que aqui a gente colocou uma barra normal e quando a gente fez o print ele mostrou uma barra invertida. Então isso é uma característica de cada sistema operacional. Sistemas Linux e sistemas Mac utilizam a barra normal. Já sistemas Windows utilizam a barra invertida. Isso foi definido lá quando fizeram os sistemas operacionais. E essa característica dos sistemas operacionais faz com que seja muito importante a gente utilizar a path.

**[02:23]** Porque a gente pode definir de uma única forma, digamos com uma barra normal, e já vai ser compatível com qualquer sistema operacional. Tanto Linux quanto Windows. Por exemplo, a gente pode criar caminhos também direto com strings. Ou seja, a gente poderia ter criado o caminho da seguinte forma. Porém, se a gente tentar encontrar um arquivo utilizando esse tipo de caminho com a barra normal, ele não vai funcionar no Windows. Ele não funcionaria no Windows, porque o Windows trabalha com barras invertidas. Agora quando eu utilizo o path, ele automaticamente percebe qual sistema operacional a gente está utilizando.

**[03:08]** No caso aqui é o Windows. Então ele já faz a conversão para a forma de caminho do sistema operacional que nós estamos utilizando. Inclusive se a gente colocar o type desse caminho, pra gente ver qual é o tipo dessa variável, a gente vai ver que ele é um WindowsPath. Ou seja, um path dado que eu estou em um computador com sistema operacional Windows. Então galera, como é que eu poderia acessar ou criar o caminho para esses três arquivos que a gente tem dentro da segunda pasta? Bom, nós já temos o caminho formado para a segunda pasta e lembrem que um arquivo é localizado sempre pelo caminho dele mais o nome do arquivo.

**[03:56]** Então o que a gente poderia fazer, vou apagar aqui, for name1 na lista de arquivo 1.txt 2 caminho barra nome do arquivo.

**[04:45]** Então basicamente é assim que a gente cria o caminho completo. O caminho completo eu estou chamando caminho mais o nome, a gente separa ele por barras. A gente pode ver, rodando esse... Então primeira pasta, segunda pasta, arquivo 1.txt, primeira pasta, segunda pasta, arquivo 2.txt e primeira pasta, segunda pasta, arquivo 3.txt. Então a gente vai criando esse caminho do arquivo utilizando barras. Outra coisa que a gente poderia ter feito é isso aqui. Primeira pasta, barra, path, segunda pasta.

**[05:30]** Vocês vão ver que o resultado é exatamente igual. Então a gente pode juntar eles diretamente na string que forma o path ou pode juntar depois utilizando barras e uma string. A única coisa importante é que a primeira variável aqui seja uma variável path. Não esqueçam disso. Então depois que a primeira variável é path, você pode ir somando novas strings com a barra. Beleza? Mas a gente não está utilizando o caminho completo para o arquivo. Isso aqui gera algumas facilidades de erros que a gente vai comentar depois quando a gente falar sobre caminhos absolutos e caminhos relativos. Mas o que eu digo com o caminho completo?

**[06:15]** Vocês lembram que todos os arquivos estão dentro de pastas e todas as pastas também estão dentro de outras pastas. Até a nossa pasta raiz, que no caso do Windows é a pasta C2. E como é que eu poderia encontrar o caminho completo? Eu posso simplesmente abrir aqui o explorador de arquivos e aqui na parte superior ele me dá o caminho completo. Claro, isso aqui no Windows. Outra forma seria, com o botão direito, a gente pode, isso no VSCode, copiar caminho. E ele vai te dar todo o caminho numa string. Mas uma coisa que é importante, vocês podem ver que o nosso próprio VSCode já mostrou que tem alguns erros no nosso código.

**[07:05]** Quando a gente coloca uma barra invertida em string e quer que essa barra de fato apareça, a gente tem que colocar sempre duas barras. Acho que vocês vão lembrar isso aqui das aulas de strings. Porque uma barra única é um caractere especial dentro das strings. Tanto que se a gente colocar uma barra invertida única mais N, ele representa uma quebra de linha. Então se a gente quer que essa barra invertida realmente seja representada dentro da string, a gente tem que colocar duas barras invertidas. Isso já é um problema quando a gente usa o sistema operacional Windows. Mas não ocorre com outros sistemas operacionais. E aqui tá o caminho completo. Então vou enxergar aqui a parte do script. E esse seria o caminho completo até esses arquivos 1.xt, arquivo 2.xt.

**[07:54]** Desde lá da nossa pasta raiz, C2, vai entrar em user, avessoares, quebra-usuar, documentos, até onde a gente está dentro do computador. Se a gente sempre utilizar o caminho completo, a gente tem uma garantia que o nosso script nunca vai ter nenhum problema. Se a gente usar o caminho renomeado, a gente não vai ter nenhum problema. Se a gente usar caminhos relativos, que é a forma que a gente estava utilizando antes, a gente pode ter alguns problemas, que é o que eu vou comentar na próxima aula sobre caminhos absolutos e caminhos relativos. E a última coisa que eu queria comentar nessa aula é como encontrar um diretório, um caminho que é muito importante para nós, que é o nosso diretório home. O que é o diretório home? É o diretório principal do nosso usuário, do usuário que está sendo utilizado no nosso sistema operacional.

**[08:43]** No meu caso, eu comentei antes que era o avessoares. E a forma para achar isso com o Perflip é muito simples. A gente dá um ponto home. Vamos jogar isso. A gente já vê que é C, dois pontos, barra, user, barra, avessoares. Então a gente já sabe onde é o nosso home, porque a partir do home partem a maior parte dos nossos arquivos e pastas. Então este arquivo aqui está dentro do documents, que está dentro do home, e assim vai uma sequência de arquivos. Então outra forma que a gente poderia utilizar para construção de caminhos. Aqui depois poderíamos colocar barra, documents, barra manual, documents, barra, e assim por diante.

**[09:45]** E construindo o nosso caminho a partir do home, que já facilita bastante. Depois a gente vai ver mais alguns métodos de home e vamos para a próxima aula. Muito obrigado gente e continuamos juntos!

---

← [Arquivos e Caminho de Arquivos](../m01-arquivos-e-caminhos/da34-m01-a02-arquivos-e-caminho-de-arquivos.md) · [Caminhos Absolutos e Caminhos Relativos](../m01-arquivos-e-caminhos/da34-m01-a04-caminhos-absolutos-e-caminhos-relativos.md) →
