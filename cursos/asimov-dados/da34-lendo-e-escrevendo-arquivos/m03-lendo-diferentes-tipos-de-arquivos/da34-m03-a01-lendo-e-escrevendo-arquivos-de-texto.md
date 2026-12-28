---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Lendo diferentes tipos de arquivos"
aula: 1
titulo: "Lendo e Escrevendo Arquivos de Texto"
duracao: "25:28"
status: transcrita
conteudo_id: 1224
video_id: "02c32ca3-9242-40f4-aebd-600ba9e16b36"
temas: []
---

# Lendo e Escrevendo Arquivos de Texto

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Lendo diferentes tipos de arquivos](da34-m03-lendo-diferentes-tipos-de-arquivos.md)

← [Quiz – Copiando e movendo arquivos](../m02-copiando-e-movendo-arquivos/da34-m02-a05-quiz-copiando-e-movendo-arquivos.md) · [DESAFIO – Modificando arquivo html](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a02-desafio-modificando-arquivo-html.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Então, bem-vindos a mais uma aula, e essa aula a gente vai começar a trabalhar com a escrita e a leitura de arquivos. Então, é finalmente a gente vai chegar no que a gente realmente queria, que é a parte daquilo que a gente comentou lá no início, da criação de memória de longo prazo. Então, como é que a gente vai criar esses arquivos e como é que a gente vai ler esses arquivos, como é que a gente vai ler essa memória que a gente já tem armazenado no nosso disco. E a gente vai começar da forma mais simples possível, que é criando e lendo arquivos .txt, é a forma mais básica de arquivos que vocês podem encontrar. Então, vamos lá. Então, arquivos .txt são arquivos de texto simples, e a gente vai mostrar aqui um método muito básico de Python, que é para, de fato, a criação destes arquivos.

**[00:52]** Primeira coisa, já importei o meu .pflip, então a gente vai ir para a pasta atual, como sempre, nada de diferente. Perfeito. A gente tem aqui já um arquivo chamado lista de compras. Lista de compras. Tem vários elementos, itens, que a gente vai querer comprar e a gente colocou no arquivo .txt. Como é que a gente faz para ler esta lista de compras? Então, lista de compras. Open, open é uma função já construída dentro da linguagem Python, pasta atual, barra, lista de compras .txt, simples assim.

**[01:52]** A gente pode dar uma lista de compras. Quando a gente dá um open, o Python cria um objeto de leitura, um objeto de arquivo. E esse objeto de arquivo é como se a gente estivesse pegando uma planilha ou um arquivo e dando dois cliques, e o Python abre ele. Mas não necessariamente já lê esse arquivo, ele vai ficar esperando que o usuário peça para que esse arquivo seja lido. E como é que a gente lê? A gente pega ele e dá um .read. E depois, para fechar esse arquivo, funciona exatamente da mesma forma nosso computador. Se a gente vai clicar duas vezes em um arquivo, ele vai ficar aberto. Enquanto a gente não der ordem para ele ser fechado, ele não vai fechar e vai ficar consumindo espaço na memória RAM do seu computador.

**[02:40]** Então é sempre importante a gente dar uma lista de compras .close. Close em inglês é fechar. Open é abrir, close é fechar, read é ler. E tá aqui, demos um print e com esse print ele leu toda essa lista de compras, retornou uma grande string, printando, e tá aqui o resultado. Simples assim. Essa aqui, gente, não é a forma recomendada de se abrir um arquivo. Não é recomendada por quê? Deixa eu comentar aqui. Não é recomendado porque existe uma chance grande de a gente ficar abrindo diversos arquivos.

**[03:25]** Digamos que a gente quer abrir 10 arquivos diferentes para pegar o conteúdo deles e mesclar eles de alguma forma e a gente vai abrir um monte de arquivos. Depois a gente tem que lembrar de fechar esses arquivos. Isso pode gerar alguns problemas de erros, de esquecimentos de fechar esses arquivos. Bom pessoal, mas tem uma forma bem mais atual de a gente abrir arquivos e lê-los. É utilizando o if do Python. Talvez alguns já tenham visto isso. O formato é bem similar. If, open, s, lista de compras. Vamos chamar tudo da mesma forma que a gente tinha chamado antes. Qual é a grande diferença disso?

**[04:13]** Falta um passo atual aqui. Vou copiar aqui. Qual é a grande diferença? Dessa forma, ele funciona da mesma forma. Se a gente tivesse feito aqui lista de compras igual ao open, essa variável lista de compras, esse objeto, é exatamente a mesma coisa quando a gente cria ele com o if. Dessa forma. Ou se a gente cria assim, explicitando o open e igualando a variável. Só que a diferença é que a gente pode utilizar essa lista de compras durante a identação dela, mas no momento que saiu da identação, automaticamente essa lista de compras é fechada. Então a gente não precisa dar o método lista de compras.close.

**[04:59]** Isso nos facilita porque lembra que poderíamos ter erros e esquecermos de fechar os arquivos. Isso aqui nos garante. Então saiu da identação, fechou o arquivo, não precisa se preocupar. E é recomendado que se utilize dessa forma. Se a gente for ver o resultado, é exatamente igual ao de antes, mas nós vamos seguir na sequência utilizando dessa forma. O if, no inglês é como, as é como, então com essa lista de compras aberta, esse objeto aberto, e as como lista de compras, vai ser definido como lista de compras, e daí a gente faz todas as manipulações que a gente quer com essa lista de compras.

**[05:44]** Perfeito? Agora eu quero mostrar alguns modos possíveis diferentes de abertura de um arquivo. O modo default é o modo mode, é igual a R. R em inglês é o read, ler. Mas tem diversos outros modos, por exemplo, nesse modo R eu não consigo escrever nada nessa lista de compras, eu só consigo ler, read. Temos diversos outros modos, eu separei aqui um pouco, deixa eu ver se eu consigo mostrar aqui pra vocês, esse é o material da nossa apostila, então a gente tem diversos modos. Aqui eu separei alguns principais, R, R+, W, A, RB, e cada modo tem permissões diferentes, que nem a gente falou, o R ele é uma permissão de leitura, o R+, ele é uma permissão de leitura e de escrita.

**[06:44]** O W, ele é uma permissão para escrita, escrita apenas, mas sem leitura. O W+, é leitura e escrita. Qual a diferença de um R mais para um W mais? O R mais, ele não cria um arquivo novo caso esse arquivo não exista, então ele só consegue escrever em arquivos já existentes, isso é bem importante. Já o W mais, ele sempre cria um arquivo, então mesmo que o arquivo já estivesse lá, já existisse, ele sobrescreveria aquele arquivo. Por fim a gente tem os modos A e A+, os A são de acrescentar, apende em inglês, são de acrescentar, então ele pega um arquivo já existente, para acrescentar no final mais coisas àquele arquivo.

**[07:35]** A gente vai explorar um pouco de cada método, agora e também nas próximas aulas, mas aqui no material você já tem um pouco de como utilizar cada modo. E lembrando que o modo default, o modo padrão, é o R, então se a gente não especificar nada, que nem a gente não estava especificando antes, ele vai estar no modo R de apenas leitura. Bom, agora a gente já viu então como ler o arquivo, assim a gente lê todo o arquivo com esse método .read, tem outras formas de ler o arquivo, por exemplo, o início aqui todo é igual, vou copiar, eu posso ler ele linha a linha, como é que eu faço? Posso pegar um outro método, vai ser liscompras.readline, vou só mostrar para vocês o que é readline.

**[08:30]** O que ele fez? Ele me printou a primeira linha, como é que eu faço para pegar as próximas linhas? Eu vou ter que ficar iterando, while, linha, e a gente sabe que a última linha, ela vai ser uma linha vazia, então a gente vai iterar até chegar a sua última linha, que vai ser uma linha vazia. A gente vai dar um print para a linha, e vai ler a próxima linha.

**[09:18]** Por que ficou um espaço aqui? Porque no final dessas linhas sempre tem um barra N, que é uma quebra de linha. Toda vez que a gente dá um print, ele tem uma quebra de linha, todo print novo que a gente dá vai ser uma nova linha, só que essas linhas da lista de compras já tem quebras de linhas, o que permite quando a gente faz o print dela, ela mostra linha a linha como o arquivo original estava escrito. Então para que não haja essa quebra de linha, a gente pode remover o barra N que vai ter no final, ou a gente pode simplesmente fazer, usar o método print, não sei se vocês conhecem, end igual. Esse end, ao invés de você adicionar uma barra N, ou seja, uma quebra de linha, você vai adicionar nada.

**[10:09]** É basicamente o que está falando o metaprint, escrevendo ele desta forma. Isso aqui até pode parecer um pouco mais complicado, mas as vezes a gente tem arquivos muito, muito grandes, então se torna necessário ler linha a linha, porque senão pode ocupar muito espaço na memória do nosso computador, ou pode acarretar outros erros, ou a gente simplesmente não quer todas as linhas, ou a gente quer ler só até aparecer algum elemento da linha e a gente para, então pode ser útil. E por último a gente vai ver como ler esse arquivo de forma quebrada, então que cada linha nova vai vir em um elemento a mais dentro de uma lista, assim que ele vai outputar, é um outro método de ler arquivos.

**[11:03]** E olha aqui, ele me dá uma lista de linha por linha, cada linha é um elemento da lista. Então ele me dá todo o arquivo, só que quebrado, linha por linha, dentro de uma lista, e agora eu posso utilizar essa lista para fazer o que eu quiser. Perfeito, já sei ler um arquivo, agora vamos ir para a parte de escrita. Vocês lembram que escrita foi aquele outro modo que eu comentei, não mais o R, mas sim o W, W de write em inglês, que significa escrever.

**[11:57]** Digamos que eu já comprei farinha, fermento e água. Então itens já comprados, farinha, fermento e água. Eu não quero mais esses itens na minha lista, ou quero atualizar minha lista, melhor. Então, a primeira coisa que eu vou fazer é pegar e ler a minha lista atual. If, open, pasta atual, realmente é isso aqui né, é o arquivo de itens. Deixa eu comentar isso aqui, não vou atrapalhar, pego a pasta atual, perfeito.

**[12:56]** Então eu peguei os itens da minha lista e salvei em uma variável chamada itens listas, podem ver aqui. Então o que eu vou fazer, vou criar um arquivo de lista atualizada e vou escrever item a item, com exceção dos itens que eu não quero mais, ou seja, os itens que já foram comprados. Então, if, open, pasta atual, lista de compras atualizada. .txt, asListaAtualizada, for item, itensLista, para cada item dentro da itens lista, vou iterando dentro deles.

**[13:59]** Será que eu tenho que escrever ou não tenho que escrever? Então, if item, eu vou remover o barra n, pode ser que algumas tenham barra n, então eu vou remover ele. .replace barra n, acredito que eu tenho que colocar duas barras n aqui, vamos ver. Se não estiver nos itens já comprados, a gente vai dar, e daí vai utilizar o método novo que a gente está aprendendo, agora a gente vai dar o .write, vamos ver se vai funcionar.

**[15:00]** Opa, esquecemos aqui do modo, que eu tinha comentado antes, e o importante é que tem que estar no modo w, ele não conseguiu abrir porque lista de compra atualizada não existia, ele tentou abrir no modo r, e se lembram que o modo r nunca cria um arquivo, ele só abre arquivos. Lista de compra atualizada, vamos ver aqui o que a gente queria retirar, farinha, fermento e água, farinha, água, só tiramos o fermento, ou não, então esse barra n era só o mesmo. farinha, fermento, água, farinha, fermento, água, só ficou água aqui, por que ficou água?

**[15:53]** Vamos debulgar isso aqui. farinha, fermento, água, água sem assento aqui, não quer funcionar, perfeito. Então, água, vou tirar o assento tudo aqui, porque a gente não tem mais esses erros. Perfeito, tirou a água, o erro era por causa que eu estava colocando assento aqui, não tinha assento lá, ou ao contrário, não me lembro, mas tudo bem.

**[16:41]** O importante é que esses elementos tem que ficar exatamente iguais, o Larissa nunca vai conseguir fazer essa comparação de forma correta, perfeito? Agora tudo certinho. Outra forma que nós poderíamos fazer isso era através do método writeLines, ou seja, a gente tem uma lista de linhas que a gente vai querer escrever no arquivo, e depois a gente escreve toda essa lista de uma vez, é bem similar ao que a gente já tinha aqui. Vamos fazer por esse outro método. Primeira coisa, passo atual, vamos pegar tudo aqui igual, isso aqui não muda nada, e a gente tem preencheItensLista.

**[17:43]** No método do writeLines ele já escreve uma lista com os valores. Deixa eu até apagar o atualizado aqui também pra gente não se perder. Então o que eu vou fazer? Primeira coisa, eu vou modificar esses itens lista antes de entrar na parte de escrever no arquivo, pra já garantir que esse itens lista reflete a nossa lista atualizada. Lista atualizada igual a uma lista vazia, for item in. A gente poderia fazer isso aqui em uma linha só com compreensão de listas, mas não tenho certeza se vocês já aprenderam isso, já passaram por isso, então vamos aprender do modo clássico.

**[18:33]** Replace if item, mesma coisa que a gente fez antes, replace by, por nada, in item já comprado, if not. A gente vai fazer um append nessa lista. Então a gente vai passar item ali item nessa nossa itens lista, correto? Se ela já não estiver nesse item já comprado, ou seja, if not item em itens já comprados, lembra que a gente dá o replace pra tirar aquele barra aí que fica atrás, que representa a quebra de linhas, se não estiver a gente vai dar append, tá?

**[19:27]** Vamos ver como é que tá a nossa itens lista e como é que tá a nossa itens lista atualizada. Olha aí, certinho, água, farinha e fermento foram retirados. E agora como é que a gente vai escrever essa lista? if open, aqui a gente já dá o nome da nossa lista, compras atualizada.txt, o mode. Tem que ser igual a W, agora a gente não vai esquecer mais, as lista atualizada, aqui vai dar um lista atualizável, write, write descrever, escreve linhas, itens atualizados.

**[20:20]** E está aqui a lista atualizada. Vocês podem ver que ficou com um barra N, ficou com uma quebra de linha a mais, tanto que tem um item 5 aqui, que não tem nada, porque o nosso late, se vocês viram no original, ele estava com essa quebra de linha. Então se a gente voltar para cá, mostrar o print, pode ver que estava com barra N, se a gente não quer que fique aquela quebra de linha, a gente tem que garantir que o nosso último item não tenha barra N. Então a gente pode fazer isso assim, de segunda forma. Ixi. Melhor.

**[21:07]** E agora não tem mais aquela linha. Perfeito. Última coisa para finalizar essa aula é como adicionar itens a nossa lista. Então digamos que a gente já tem uma lista pronta, mas a gente quer adicionar mais alguns valores a ela. Vamos comentar o que a gente fez até aqui. Para isso a gente pode utilizar o modo append, modo A, que é o modo que significa acrescentar. Vamos começar com tudo igual, nem sempre.

**[21:59]** O que eu vou chamar aqui de novos itens. Eu quero comprar a famosa banana. Só banana eu vou querer comprar. E eu vou querer atualizar a minha lista de compras. Vou ficar aproveitando o código aqui, para ser um pouco mais rápido. E agora eu vou utilizar o modo A. Perfeito. Lista adicionada. Agora a lista adicionada. Ponto. Write. Eu posso tanto dar write como posso dar write lines.

**[22:50]** No caso aqui como eu estou com uma lista, então tem que ser write lines. Vamos ver se vai dar certo isso aqui. Opa, olha a banana ficou junto do fermento. Por que isso aconteceu? Porque a gente tem que ter um barra n se a gente quiser uma quebra de linhas dentro do nosso arquivo. Toda vez que a gente quiser uma quebra de linhas a gente tem que dar um barra n. Como é que a gente faz isso? Então a gente pega esses novos itens. Primeira coisa, a gente vai adicionar quebras de linhas a esses novos itens. Pelo que vocês viram aqui a gente tem que adicionar uma quebra de linha antes do item ser adicionado.

**[23:40]** Então, novos itens com quebra. Novos itens. Ponto. Barra n. Ponto item. E agora eu vou adicionar os novos itens com a quebra. Deixa eu tirar essa banana aqui que não ficou legal.

**[24:28]** Rodei. E olha, a banana ficou certinha. Perfeito, gente? Esse for aqui que eu mostrei não é a forma mais paitônica que a gente chama de fazer um for para isso. A gente poderia fazer com list comprehension, compreensão em lista. Vou mostrar aqui para vocês como é que se faz, mas também se vocês não souberem não se apeguem a isso. Poderia ter sido feito desta forma, só para que vocês saibam. E agora eu vou adicionar abacate, porque eu adoro guacamole.

**[25:16]** Está aqui, abacate foi adicionado certinho com o barra n sem problemas. Então é isso por essa aula pessoal, espero que tenham gostado e a gente se vê na próxima.

---

← [Quiz – Copiando e movendo arquivos](../m02-copiando-e-movendo-arquivos/da34-m02-a05-quiz-copiando-e-movendo-arquivos.md) · [DESAFIO – Modificando arquivo html](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a02-desafio-modificando-arquivo-html.md) →
