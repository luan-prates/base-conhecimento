---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Comandos e Conceitos Intermediários do Linux"
aula: 9
titulo: "Uso de PIPE"
duracao: "07:11"
status: transcrita
conteudo_id: 64651
video_id: "0f3b02ea-541a-484b-81bd-f1b994b71c1a"
temas: []
---

# Uso de PIPE

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Comandos e Conceitos Intermediários do Linux](da16-m03-comandos-e-conceitos-intermediarios-do.md)

← [Usando Documentação de Comandos](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a08-usando-documentacao-de-comandos.md) · [Quiz 3 – Comandos e Conceitos Intermediários do Linux](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a10-quiz-3-comandos-e-conceitos-intermediarios-do.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente ao nosso curso de Linux e agora vamos trabalhar com o comando cat e combinação de comandos com o comando grep e pipes. Uma coisa que a gente já viu, mas assim, não explorou muito foi o comando cat. Você lembra do comando cat? Pra que ele serve? Ele serve pra você ver conteúdo de arquivos de texto. Então, por exemplo, pra ver o conteúdo do arquivo password, de password, etc, passwd, é cat e o nome do arquivo. Só que eu posso também fazer pra mais de um arquivo. Então, eu vou criar dois arquivos aqui em branco. Primeiro em banco, arquivo 1 e o arquivo 2. Aí no arquivo 1 eu vou botar o seguinte conteúdo, vou abrir com um editorzinho, um feeder pad. Aí eu vou chamar de texto 1 e no outro eu vou chamar de texto 2.

**[00:59]** Então, se eu tiver o comando cat, vou botar o comando clear aqui pra limpar a tela do terminal. O comando cat botar arq1 simplesmente, ele vai botar só o conteúdo do arquivo 1 na tela. Se eu botar só o arquivo 2 na tela, agora se eu fizer arq1 e depois arq2, então ele bota primeiro todo o conteúdo do primeiro arquivo e depois todo o conteúdo do segundo arquivo. Só que assim, o comando cat só coloca o arquivo na tela, mas ele não procura coisas dentro do arquivo. Então, uma maneira de você fazer um filtro é usando um comando chamado grep. Esse comando grep, ele filtra a entrada de dados que aparecem nele. Como é que a gente consegue fazer isso? Então, a gente consegue fazer isso usando um operador pipe.

**[01:51]** Então, o operador pipe aqui no Linux é essa barra vertical aqui. E o que esse operador pipe faz? Se você tiver um programa 1 que você está executando antes do operador pipe e um programa 2 que você está executando depois do operador pipe, a saída do programa 1, ou seja, o que iria para a tela fornecido pelo programa 1, vira a entrada do programa 2, como se fosse você digitando um teclado. Então, a gente pode utilizar isso para pegar a saída de um programa e colocar a entrada no outro. Então, a gente já conhece a saída do cat addset pswd que vai botar todos os logins da máquina e o grep vai fazer um filtro. Ele faz filtro por linha. Então, por exemplo, se eu botar Daniel aqui com grep, ele vai filtrar exatamente a linha que contém o nome Daniel.

**[02:47]** Se eu botar Maria, ele vai filtrar exatamente a linha que contém o nome Maria. Lembrando qual o conteúdo do arquivo addset pswd. Ele tem aqui uma linha com Daniel e outra linha com Maria. Então, ele serve para você fazer filtros, o comando grep. Mas, então, a saída de um programa vira a entrada de outro. Então, você consegue com isso fazer um pipe, um encadeamento de processamento de programas e aí você pode combinar programas para fazer comandos mais poderosos. Por exemplo, o comando ls. Se eu fizer ls-l, eu consigo ver a lista de tudo que tem aqui na minha pasta home.

**[03:38]** Agora, se eu quisesse fazer um filtro usando o grep e pegar somente tudo que contém a letra D. Então, ele acaba me devolvendo desktop, documentos e downloads. Só que é exatamente a letra D maiúscula. Então, eu vou criar aqui também um diretório chamado docs e se eu fizer aquele filtro novamente com a letra D maiúscula, ele não vai aparecer. Então, eu gostaria que ele aparecesse, mas eu crio todos os diretórios que tem a ver com documentos. Desktop não tem a ver com documentos nem downloads, mas eu sei que docs e documentos tem a ver com documentos.

**[04:25]** Então, a tendência era eu fazer algo como doc, só que só aparece documentos. Então, aí fica chato, porque eu queria que aparecesse o docs também. Isso é porque o grep, quando ele faz a seleção por linha, ele pega os exatos caracteres D maiúsculo, O minúsculo, C minúsculo. E aqui nós temos D minúsculo, O, C e S, todos minúsculos. Então, eu teria que ter uma maneira de passar letras maiúsculas e letras minúsculas. E o que eu posso fazer é ignorar maiúsculas e minúsculas. Como? Com o parâmetro "-i". O parâmetro "-i", para o grep, ele vai ignorar, tanto faz maiúscula quanto minúscula. Então, vai aparecer tanto docs quanto documentos. Isso serve para fazer filtros com o comando ls, tudo bem, mas serve para fazer filtros também em arquivos, se você utilizar o comando cat.

**[05:19]** Então, vamos criar um documento, vamos chamar de arquivo.txt, vamos abrir, e eu vou botar algumas palavras, palavras mesmo, palavras, não, palavras não, eu vou colocar algumas palavras, por exemplo, sei lá, bike, o que me vem à mente, editar, pesquisar, sei lá, editor, o que estava me vindo à mente. Linux, e aí eu vou fazer um filtro nas linhas desse arquivo. Então, o filtro nas linhas desse arquivo seria um cat. Antes de fazer o filtro, se eu botar só arquivo.txt, eu vou pegar todo o conteúdo. Agora, fazendo um pipe, para desviar a saída do cat para a entrada do grep, eu posso fazer, por exemplo, todas as palavras que tem ed, todas as palavras que tem a letra b, todas as palavras que tem a letra i, já foi um bocado de palavras, todas, se não me engano, tem a letra i.

**[06:25]** E aí você consegue fazer filtros. Então, imaginando que você tenha, por exemplo, uma tabela enorme com vários nomes, valores e tal, você consegue fazer o filtro usando o grep. É claro, isso aqui é só a introdução a pipes. Existem maneiras muito mais interessantes de fazer isso daqui, programas muito mais complexos que você pode fazer, só que aí seria num momento onde a gente ia abordar as coisas mais avançadas. Então, aqui e acolá você vai ver pipes, talvez até aqui no curso de Linux. Então, já fica essa dica desse novo operador do bash, da linha de comando, que a gente usa para pegar a saída de um programa e jogar para a entrada de outro. Então, a gente fica por aí nessa aula e até a próxima.

---

← [Usando Documentação de Comandos](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a08-usando-documentacao-de-comandos.md) · [Quiz 3 – Comandos e Conceitos Intermediários do Linux](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a10-quiz-3-comandos-e-conceitos-intermediarios-do.md) →
