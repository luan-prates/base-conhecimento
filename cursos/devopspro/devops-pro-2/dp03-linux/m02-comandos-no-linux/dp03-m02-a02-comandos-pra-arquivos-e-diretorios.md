---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Linux"
modulo: "Comandos no Linux"
aula: 2
titulo: "Comandos pra Arquivos e Diretórios"
duracao: "13:44"
status: transcrita
conteudo_id: 14
video_id: "2e6c32be-62be-4a99-ae64-3a4a5b31967a"
temas: []
---

# Comandos pra Arquivos e Diretórios

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Linux](../dp03-linux.md) › [Comandos no Linux](dp03-m02-comandos-no-linux.md)

← [Comandos Básicos](../m02-comandos-no-linux/dp03-m02-a01-comandos-basicos.md) · [Execução de comandos, Redirecionamentos e Pipes](../m02-comandos-no-linux/dp03-m02-a03-execucao-de-comandos-redirecionamentos-e-pipes.md) →

## Transcrição

**[00:00]** Bom, então agora que você já sabe os comandos básicos para se trabalhar no Linux, vamos entender como trabalhar com arquivos e diretórios. E o primeiro comando é o pwd. O pwd mostra em qual diretório você está nesse exato momento. Aqui no caso, estou no barra home, Fabrício Veronese. Revisando, barra home, onde estão os diretórios dos usuários os workspaces dos usuários aqui no caso estou com o usuário Fabrício Veronese estou na minha pasta Fabrício Veronese então eu tô no meu workspace na minha pasta de usuário certo eu posso também utilizar o comando cd o cd ele faz o Change Director e navega para um outro diretório.

**[00:50]** Então, se eu vir aqui, CD, aula, eu fui para o diretório de aula. Fui para uma outra pasta na minha estrutura de diretório. Se eu vir aqui, PWD, ele vai me mostrar. Você está agora na pasta Home, Fabrício Veronese, aula. Então, aqui eu fiz um change directory. E eu posso fazer também o seguinte, vir aqui um cd, dois pontos, ele vai subir para o diretório acima, ele vai subir aí mais um diretório. Se eu vir agora aqui pwd, mostra lá, Tony Home home Fabrício Verones um outro comando muito utilizado que você vai utilizar bastante é o ls o ls é para listar os diretórios e está também os arquivos em lixo os arquivos e os diretórios aquela no caso eu tenho arquivo aqui erro txt saída txt eu tenho aqui os meus diretórios ó vídeos pede logo post mano live tem aqui uma porrada de diretórios eu posso também dar uma incrementada nesse ls eu posso ver e está aqui um ls-a esse cara ele vai listar todos os meus diretórios. Inclusive os diretórios ocultos.

**[02:08]** Então aqui tem uma porrada de diretórios ocultos. Tem o do Minikube. Eu tenho aqui o do Eclipse. Tem aqui do Scaffold. Tem o Snap. O Snap nem é oculto. Mas tem aqui o Gnome. Cadê? Deve estar aqui também o ponto kube onde tem o a configuração do kubectl certo então ls-a vai estar todos os meus arquivos e diretórios incluindo também os ocultos. E se eu vir aqui e executar um ls-l, ele vai dar mais detalhes de cada arquivo. Deixa eu diminuir aqui um pouquinho o zoom.

**[02:54]** Aqui vai falar qual é o usuário, qual é o grupo de usuário que pertence a esse arquivo, as regras de escrita, leitura, todos os dados de permissão, data e hora que eu alterei. Ele vai me dar, então, mais detalhes. Eu posso combinar também um ls menos la. Ele vai listar todos, incluindo os ocultos, e também dar mais detalhes, dar detalhes completos de cada arquivo e cada diretórios ocultos e também dar mais detalhes, dar detalhes completos de cada arquivo e cada diretório. Um outro comando que você vai utilizar muito também é o mkdir. Esse cara serve para você criar diretórios. Então vem aqui mkdir e coloca kubedev. Opa, kubede lá, ele vai criar para mim o diretório Kubedev.

**[03:45]** E eu também posso fazer aqui outra coisa. Vou botar Kubedev. Opa. mkdir kubedev. Vou botar aqui módulo Linux. Vou botar aqui separando aqui bonitinho. vou botar aqui separando aqui bonitinho vou botar aqui módulo linux barra aula dessa forma ele não vai criar para mim por que? porque esse módulo linux não existe dentro do kubedev mas eu posso vir aqui e passar como parâmetrometro o menos p esse cara ele vai falar olha cria esse diretório até o nível que eu desejo caso não exista a pasta uma subpasta ele vai criar também para mim vai criar a árvore toda mesmo que ela ainda não existe até a ponta que eu desejo Se eu vir aqui então, CD Cubedev, é um LS Tá lá, módulo Linux CD, módulo Linux LS, tá lá Aula, assim como eu Determinei aqui Então, mkdir-p Ele vai criar aqui Toda a estrutura, ela existindo Ou não, se você não passar Caso não exista alguma estrutura ela existindo ou não se você não passar caso não exista alguma estrutura ali do diretório ele não vai fazer para você e vai dar erro certo e agora se eu quiser deletar todos todas essas pastas aqui ou arquivos que eu criei no caso aqui eu só criei, no caso aqui eu só criei pasta, não criei arquivo, eu tenho o comando rm, então se eu vir aqui,

**[05:26]** rm kubedev, ele tenta remover o arquivo, mas por que? No caso aqui o diretório, mas aqui ele não vai remover, porque é um diretório, para forçar a remoção, eu venho aqui, rm menos rf-cubedev ele vai lá remove para mim e agora eu não tenho mais a pasta cubedev então para remover arquivos ou diretórios rm se você for deletar um diretório você vai botar lá rm-rf que vai ser o recursivo e o forçado. Você vai forçar a exclusão e vai fazer uma exclusão recursiva. Ele vai deletar também o diretório.

**[06:13]** E agora, caso eu queira fazer uma cópia de um arquivo, eu tenho o comando copy, que no caso é o cp. Esse cara vai fazer a cópia de um arquivo para mim, ou de um diretório também. Então, vou fazer um teste aqui, vou criar novamente mkdir, kubedev, opa, está lá, kubedev, e eu vou copiar aqui o arquivo saída para dentro desse arquivo, para esse diretório kubedev. arquivo saída para dentro desse arquivo para esse diretório cubedev fazer aqui um copy saída e eu vou agora para o cubedev saída.txt ele vai fazer a cópia para mim vir aqui ó cubedev ls tá lá o saída também então aqui eu posso também fazer essa cópia utilizando o copy agora posso também fazer um teste ó removendo lá já não tenho mais aqui o meu arquivo saída txt voltar aqui mais o nível e eu também posso fazer o move que vai fazer a o copy na verdade vai fazer a um movimento do meu arquivo é o diretório vai fazer o cut em paste não é o copy pra isso eu uso mv saída txt bota lá o kubedev, saída .txt.

**[07:50]** Olha lá, não tem mais o saída aqui. Vou vir aqui em kubedev. Está lá, o saída no kubedev de novo. E caso você queira renomear um arquivo, por exemplo erro.txt eu também posso utilizar o mv aqui ó erro.txt botar aqui novo erro.txt mls mudou pra novo erro.txt e o erro.txt já não existe mais. Então, se você quiser mover para um outro diretório ou quiser renomear o arquivo, você vai utilizar o mv, que é o comando de move. Todos esses comandos que eu fiz até agora foram para trabalhar com os diretórios ou para mover arquivos e diretórios.

**[08:42]** Agora, para trabalhar realmente com arquivos, eu tenho outros comandos como por exemplo o touch o touch ele vai fazer a criação ou a modificação do da data e hora de utilização de um arquivo então se eu vir aqui ó deixa eu pegar deixa eu dar um ls aqui ó não tenho o arquivo erro.txt agora eu vou criar ele utilizando só o touch vem aqui ó erro.txt erro.txt e se eu vir aqui ó ls-l vir aqui ó novo, eu mudei a data e hora de manipulação do arquivo.

**[09:51]** Então, o touch vai fazer o quê? Ele vai alterar a data e hora de manipulação do arquivo ou ele vai criar um arquivo novo vazio, caso esse arquivo não exista. Agora, caso você queira visualizar o conteúdo de um arquivo você pode utilizar aqui ó vou utilizar aqui o arquivo.txt vou utilizar aqui o cat cat arquivo txt ele me mostra todo o conteúdo de um arquivo agora aqui ficou meio grande né porque o arquivo tem muito conteúdo se quiser ver só o início do arquivo eu utilizo o red arquivo txt esse cara vai mostrar só o conteúdo inicial e eu posso limitar também arquivo botando menos n aqui dois ele vai mostrar só o início que vai limitar mais ainda o tamanho e caso queira ver só o final aí eu uso o tail aqui ele vai mostrar só a parte final e eu posso fazer também a mesma coisa. Vem aqui, tail, menos N2.

**[11:07]** Olha lá, ele vai me mostrar só um finalzinho aqui. Então, eu consigo diminuir o tamanho que eu quero visualizar com o head e com o tail. Mas eu tenho também o more. O more mostra de uma outra forma. Ele vai me mostrando o conteúdo aqui inicial e se eu vir aqui ó botando a seta para baixo ou pra cima eu consigo mover e aqui eu cheguei no final e já botou novamente mas saiu aqui mas posso vir aqui ó novamente eu subo e desço o arquivo e vai me mostrando aqui a porcentagem posso botar um enter também ó ele vai descendo e mostrando quanto falta para acabar o arquivo se eu ver até o final ele vai lá e tira para mim eu também tenho o less que faz a mesma coisa só que eu trabalho com o page up e o page down também certo e também posso utilizar para sair o que o que ele vai lá e sai para mim então você consegue utilizar o more e o less também e um outro comando que esse cara também é uma mão na roda é o grep grep você consegue fazer uma busca dentro do conteúdo do arquivo então se eu vir aqui ó arquivo txt e colocar aqui deixa eu ver aqui lolling e a e vai certo que dá certo ao contrário boto aqui loren ele não vai me mostrar, deixa eu ver aqui

**[12:48]** ah, é com m faz certo que dá certo olha lá, ele mostra aqui para mim, onde é que tem o loren e se eu quiser mais detalhes, eu consigo botar aqui menos n ele vai me dar lá dar o número da linha também. E eu posso também colocar o seguinte, se eu vir aqui, loren, maiúsculo e minúsculo, ele faz diferenciação. Mas, se eu colocar aqui menos N, menos I, ele vai ignorar e vai procurar, ó, maiúsculos e minúsculos. Então, se eu tirar aqui o "-n", ele vai me mostrar sem mostrar a linha. Se eu botar o "-n", ele mostra a linha para mim.

**[13:36]** Então, esses comandos são fundamentais para você trabalhar com arquivos e diretórios no Linux.

---

← [Comandos Básicos](../m02-comandos-no-linux/dp03-m02-a01-comandos-basicos.md) · [Execução de comandos, Redirecionamentos e Pipes](../m02-comandos-no-linux/dp03-m02-a03-execucao-de-comandos-redirecionamentos-e-pipes.md) →
