---
tipo: aula
curso: "Analista de Dados"
disciplina: "Automatizando Excel"
modulo: "Curso Completo"
aula: 3
titulo: "Fórmulas"
duracao: "06:37"
status: transcrita
conteudo_id: 1691
video_id: "008d5475-eec0-40cb-93d6-09be572460dd"
temas: []
---

# Fórmulas

[Analista de Dados](../../00-analista-de-dados.md) › [Automatizando Excel](../da36-automatizando-excel.md) › [Curso Completo](da36-m01-curso-completo.md)

← [Conceitos básicos](../m01-curso-completo/da36-m01-a02-conceitos-basicos.md) · [Estilização](../m01-curso-completo/da36-m01-a04-estilizacao.md) →

Material: <https://drive.google.com/file/d/1TvzCMo7BoomVxodS91HLSYVanbT09kXC/view?usp=sharing>

## Transcrição

**[00:00]** Pessoal, dando continuidade agora, eu quero ensinar vocês a como trabalhar com fórmulas utilizando o openpyxl. Então, para isso, eu vou deixar esse arquivo aqui, que eu prefiro deixar com as coisas mais básicas que a gente viu até então, manipulação de células, planilhas, inserir linhas, editar valores. Vamos criar um outro arquivo aqui, que eu vou chamar de formulas.py. Nele eu vou colocar as regras básicas para vocês lidarem com fórmulas. E aqui eu quero fazer uma pequena coisa diferente. Em vez da gente trabalhar com um arquivo que já existe no meu computador, que a gente vinha trabalhando aqui com o exemplo e o exemplo 2, eu vou criar um arquivo novo e aí para isso eu vou digitar from openpyxl import workbook. E a diferença aqui é que eu vou criar um workbook novo. Então, a gente pode instanciar ele simplesmente chamando essa classe aqui, criando um objeto com uma instância dessa classe.

**[00:49]** Aqui a gente vai ter um objeto completamente novo e a gente pode sair trabalhando dentro dele naturalmente. A única diferença é que como a gente não tem definido a priori abas, eu vou definir uma aba aqui como sendo wb.active. Ele vai selecionar a primeira delas. Eu só tive que rodar de novo aqui, porque eu não tinha rodado. Aqui, desculpa, é active, não chama função. Eu pego a aba ativa, que seria a minha sheet, que é a que eu vou trabalhar. Vamos fazer o seguinte. Eu vou selecionar a célula A1 e vou digitar um valor qualquer aqui, 100. Eu vou pegar a célula A2 e eu vou colocar um valor qualquer, como sendo 200. Para trabalhar com fórmulas dentro do openpyxl, a gente usa a mesma lógica. Aqui, desculpa pessoal, aqui é valley.

**[01:34]** Aliás, valley é minúsculo. Confundi esse ponto aqui. Agora vamos voltar. Para trabalhar com fórmulas, a gente altera o valor da mesma forma como está sendo aqui. Só que é importante a gente passar a string com a correspondência exata da fórmula que a gente quer colocar. Vamos supor que eu queira pegar na célula A3 o somatório da célula A1 e da célula A2. Como eu faria isso? Eu viria aqui, colocaria sum. O Excel pede que a gente passe um igual. Vamos colocar sum. E aí eu coloco A1 até A2. E eu executo dessa forma. Vamos ver o que acontece se eu executar essas três. Beleza, não apontou nenhum erro, a priori. Vamos ver o resultado dessa nossa fórmula aqui.

**[02:19]** Então eu executei, salvei no arquivo fórmula. Ele está aqui. Vou puxar para vocês aqui. Ele deu uma reduzidinha. E vou dar um zoom aqui, um pouquinho maior. Então reparem, a gente colocou o valor 100, 200. E aqui ele definiu como esse somatório, automaticamente. Então é assim que a gente lida com fórmulas. E algumas observações importantes. Primeiro, é importante que essa função aqui seja passada em inglês. E os separadores de argumento têm que ser vírgula. Isso é apenas um detalhe importante, porque vão haver outras funções dentro do OpenPyExcel para que vocês consigam mover células de lugar, lidar com referências. Então é importante que tenha essa conotação aqui quando for fazer a leitura para as outras funções funcionarem normalmente. Como que a gente faz isso? Vou mostrar agora um próximo exemplo com esse tradutor.

**[03:05]** Eu vou colocar na célula B1 e na célula B2 outros valores. Vou botar 300 e 250. Vou executar esses outros dois aqui. E é muito comum no Excel, quando a gente está trabalhando com ele, a gente copiar e colar as células. E naturalmente o Excel faz uma tradução para a gente, a não ser que a célula tenha um bloqueio, utilizando o F4 aqui, seja nas linhas ou seja nas colunas. Quem já tem um pouco mais de experiência com Excel sabe disso. Então nesse caso, para a gente poder fazer essa mesma tradução aqui, essa mesma transcrição, levar o conteúdo e adaptar para a célula ao lado, o OpenPyExcel nos dá um método que é o translator. Então ele fica guardado dentro de OpenPyExcel.formula.translate. Eu vou importar o translator.

**[03:52]** E a única coisa que eu vou fazer aqui é que eu vou chamar essa fórmula aqui como uma string e eu vou definir ela aqui. Eu fiz desse jeito porque eu também vou utilizar o meu translator aqui embaixo. O que eu faço agora? Eu vou dizer que eu quero que a célula B3, ela seja igual. E aqui um detalhe, se eu não me engano, eu acho que a gente também consegue definir os valores da célula sem estar passando o value aqui. Vou até fazer esse teste para garantir. E eu vou dizer que o resultado dessa célula B3, ela vai ser igual ao translator. Eu vou passar a fórmula que eu quero traduzir. Eu vou dizer onde ela está, qual que é a origem. Então aqui eu tenho origin e a origem vai ser A3. Eu quero que ela translate a fórmula para a célula final, que no caso é a célula B3.

**[04:38]** Então vou até reduzir um pouquinho para que vocês consigam ver o código completo. Olha o que eu fiz. Translator, fórmula original, fórmula de stritino e translate fórmula. Automaticamente ele vai pegar essa célula que está aplicada na célula A3 com essas referências e vai fazer o deslocamento apropriado para a célula B3. Eu vou executar isso aqui. Aqui ele deu um errinho dizendo que eu não tenho esse método definido porque eu não executei essa célula, nem essa, nem essa. Agora eu executo aqui. Fórmulas not defined, a mesma coisa aqui em cima. Agora eu vou executar de novo e a princípio foi. Eu vou salvar, fechar, não salvar e eu vou abrir de novo. Então se vocês repararem aqui, agora a gente tem as nossas duas outras células e essa terceira célula aqui, ela foi automaticamente interpretada e adaptada para ler esses dois valores aqui do lado.

**[05:26]** Então fórmulas a gente lida assim. Importante que vocês passem e conheçam as fórmulas do Excel que conhecendo naturalmente vocês vão conseguir trabalhar e definir essa função aqui, eu quero que faça isso, essa célula eu quero que tenha isso e assim por diante. E vocês também podem consultar todo o banco de fórmulas para fazer um cheque dentro do openpyexcel.utils. Importar essa lista aqui, se eu não me engano, essa fórmula aí, ele vai ter aqui uma tupla, na verdade, contendo todas as células, as funções que existem dentro do openpyexcel. Vou até ver o tipo disso aqui para não falar bobagem. Vou ser um tipo característico. Frozen set, é um set congelado, ele é imutável, como se fosse uma constante. E aqui a gente tem todas as funções que existem e na dúvida, se vocês querem saber, será que a função existe, que média C está aqui dentro?

**[06:12]** Vocês podem simplesmente colocar o nome da função que vocês querem utilizar na fórmula, perguntar se ele está aqui dentro e ele vai dizer se está ou não está, no caso é falso. Provavelmente seria minif. E aqui também não, então não lembro, if min. Enfim, não vou lembrar, vou dar uma pesquisadinha aqui. Mas na dúvida, tenho como referência o Excel em inglês. Ok? Qualquer dúvida que tenha ficado sobre essa aula, deixa nos comentários. Forte abraço e até a próxima.

---

← [Conceitos básicos](../m01-curso-completo/da36-m01-a02-conceitos-basicos.md) · [Estilização](../m01-curso-completo/da36-m01-a04-estilizacao.md) →
