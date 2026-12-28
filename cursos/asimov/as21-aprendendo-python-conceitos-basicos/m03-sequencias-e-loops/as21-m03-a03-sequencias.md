---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Sequências e loops"
aula: 3
titulo: "Sequências"
duracao: "07:32"
status: transcrita
conteudo_id: 1314
video_id: "8d25a27e-127d-4018-bd5f-773f653a3e18"
temas: []
---

# Sequências

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Sequências e loops](as21-m03-sequencias-e-loops.md)

← [Tuplas e dados mutáveis](../m03-sequencias-e-loops/as21-m03-a02-tuplas-e-dados-mutaveis.md) · [Slicing](../m03-sequencias-e-loops/as21-m03-a04-slicing.md) →

Material: <https://drive.google.com/file/d/1oZwIEIHWJmmrgWn85AOYGhsd9M4pR-yp/view?usp=drive_link>

## Transcrição

**[00:00]** Bom, a gente viu que as listas e as tuplas, elas aceitam indexação, né? Eu consigo passar um índice e pegar um dos elementos dela, e elas aceitam esse tipo de operação porque elas são sequências. Na realidade, a gente já conhece um outro tipo de sequência, apesar de eu não ter chamado atenção para isso, que são os strings. Então, por exemplo, se eu tiver aqui assim o string nome, e eu pegar o primeiro elemento dele com essa indexação, eu vou pegar a letra j. Ou seja, strings também são consideradas sequências, a diferença é que eles são sequências de caracteres, né? E não sequências de elementos quaisquer dentro do Python, como listas e tuplas. Mas a gente pode fazer o mesmo tipo de operação, então eu posso pegar o elemento 3, índice 3, posso pegar o último elemento, então a última letra e assim por diante, como a gente estava fazendo também com os outros tipos de sequências.

**[00:50]** Se eu tiver uma sequência, como por exemplo uma lista dentro de Python, e eu quiser transformar ela em uma tupla, eu consigo fazer isso com uma função específica tuple, eu passo uma lista para dentro e ele transforma isso em uma tupla. E da mesma forma o contrário, né? Então, se ao redor dessa tupla que eu acabei de criar com essa função eu passar a função list, então ele vai transformar ela de volta para lista, e aqui eu fiz a conversão de lista para tupla, e depois de tupla para lista de volta. Então, eu posso, sempre que eu precisar de um dos tipos de dados, passar esse tipo de função para fazer essa conversão de tupla para lista e vice-versa. Com a função string em si, que a gente já viu, funciona um pouquinho diferente, né? Se a gente tiver uma lista e a gente passar para dentro da função string, ele vai retornar uma representação de texto daquela lista, mas não é exatamente a mesma coisa que a gente tinha antes, porque os elementos eram esses números, e agora o elemento é cada um dos caracteres aqui, incluindo as vírgulas e incluindo os colchetes.

**[01:46]** E da mesma forma, né? Lembrando que eu tenho aqui minha variável nome, se eu passar isso para dentro de uma lista, cada um dos elementos do meu string é um caractere, né? Então, eu vou tornar uma lista onde cada um dos... Opa, desculpa, eu botei aqui assim o nome da variável, mas o nome da função em inglês é essa daqui que fica em verdinho, lista. Cada um dos elementos aqui assim é um caractere, então acaba sendo uma lista onde eu tinha um string inteiro e cada um dos elementos desse string, dos caracteres, se tornaram um elemento dentro da minha lista, né? Como se ele expandisse esse string para os elementos individuais. Outro detalhe importante é que qualquer sequência em Python pode ser vazia, tá? E sequências vazias, no caso, possuem tamanho zero e não aceitam nenhum tipo de indexação porque sempre vai dar um dos erros de índice. Por exemplo, eu posso definir um string vazio.

**[02:33]** Dessa forma, eu abri e fechei aspas e não botei nenhum caractere ali dentro. Se eu perguntar qual é o tamanho desse string com um leno, vai mostrar que é zero. E se eu tentar fazer qualquer tipo de indexação, pegar o primeiro elemento, vai dar um indexError justamente porque ele não tem nenhum elemento dentro dele, né? É um string completamente vazio, sem elementos. E de forma equivalente, eu poderia pensar em uma lista vazia. Seria assim. De novo, se eu pegar qual é o tamanho dela, vai mostrar que é zero. Se eu tentar indexar ela de alguma forma, vai dar o erro. E mesma coisa para tuplas. Abri e fecho parênteses. Tamanho da tupla é zero. E tentando indexar, vai dar erro. E outra forma para criar essas sequências vazias é usando a função mesmo propriamente, sem passar nenhum valor para dentro. Então str, a função string. Abrindo e fechando parênteses, crio um string vazio.

**[03:19]** A função list também cria uma lista vazia. E a função tuple vai criar até uma tupla vazia. E a gente pode imaginar também o que seria considerado como uma sequência ser verdadeira ou ser falsa em Python. Então existe uma outra função em Python, chamada bool, que vai converter qualquer argumento para um valor booleano. Por exemplo, se eu tiver bool de 10, por exemplo, ele vai retornar true. Porque qualquer número que não seja zero, ele considera como sendo verdadeiro. Então bool zero vai retornar o valor falso, por exemplo. Mas quando a gente está falando de sequências, o que significa a sequência ser verdadeira ou ser falsa? Nesse caso, todas as sequências que são vazias, essas que têm comprimento zero, são consideradas como sendo falsas. E qualquer outra sequência que tem elementos dentro dela é considerada como verdadeira. Então, se eu pegar o valor booleano desse string vazio aqui, sem nenhum caractere, vai passar falso.

**[04:09]** Mas na hora que eu botar caracteres aqui dentro, ele vai retornar verdadeiro. E isso é verdade mesmo se os caracteres representarem só espaço. De novo, lembrando, espaço em branco, com a barra de espaço, também é um caractere em Python. Ele vai retornar verdadeiro. Da mesma forma, então, o valor booleano de uma lista vazia é falso. Na hora que eu boto elementos dentro dessa lista, ele se torna verdadeiro. E isso se mantém mesmo se os elementos em si fossem representar valores falsos. Então, se eu encher uma lista de zeros, por mais que o valor zero seja representado como falso, na hora que eu tenha elementos dentro da lista, não importa os elementos, a lista em si é considerada como verdadeira. E o mesmo também é válido para as tuplas. Eu imagino que vocês conseguem imaginar isso e podem até testar no terminal de vocês para ver isso acontecendo. Vocês podem pensar que em muitos momentos no código de vocês, vocês vão precisar testar, ter certeza se uma sequência é vazia ou não antes de fazer algum tipo de operação.

**[05:01]** Por exemplo, fazer indexação para pegar o primeiro elemento. E tradicionalmente, em outras linguagens de programação, o que a gente faria seria algo como isso. Sequência, 1, 2, 3. E aí eu faria algo como se o tamanho da sequência é maior do que zero, isso daqui significaria que a sequência não é vazia. Se o tamanho dela é 1, 2, 3 elementos. Mas em Python, como o valor booleano da lista ou das tuplas ou de qualquer sequência está relacionado a elas serem vazias ou não, eu não preciso nem passar esse tipo de informação aqui. Eu poderia simplesmente perguntar dessa forma. Ifsec. Porque, por padrão, o Python vai sempre tentar retornar um valor booleano, que é 5. Então, ele vai pegar a lista, passar para dentro da função bool, o que efetivamente vai checar para ver se a lista é vazia ou não.

**[05:48]** Então, normalmente, em Python, a gente acaba atalhando, por assim dizer, fazendo esse tipo de comparação aqui. E aí eu poderia printar, por exemplo, lista, ou melhor, sequência não está vazia. E aqui embaixo, então, um else. Print, sequência não está vazia. Então, a gente fica com uma estrutura dessas aqui. E na hora que eu executo o código aqui, opa, apareceu ali do lado, vou fechar essa partezinha embaixo. Está mostrando aqui que a sequência não está vazia, né? Porque esse valor aqui, assim, deu verdadeiro, porque a sequência, de fato, não está vazia. Ele efetivamente está fazendo aqui embaixo como se fosse isso. Chama a função bool, passa a sequência, e é isso que dá o controle de fluxo nesse caso.

**[06:35]** E vocês notem que eu resolvi justamente um else de sequência, porque isso vai ser válido para qualquer sequência. Então, se, por exemplo, eu passar aqui um string vazio, a sequência está vazia. Se eu botar caracteres, a sequência não está vazia. E a mesma coisa vai ser válida, então, para tuplos. Uma tupla vazia, sequência está vazia. Botei elementos dentro dela, sequência não está vazia. Então, esse conceito de sequência vai ser bastante importante nas próximas aulas, porque a gente vai começar a entrar na questão de loops, de iteração, e de passar por cima de diversos elementos, de alguma sequência, normalmente. Até aqui a gente já viu esses três tipos de sequência. Existem outros tipos de sequência em Python também. E os programadores mais avançados também conseguem definir os próprios tipos de sequência que eles acham interessantes no código deles.

**[07:22]** Mas qualquer sequência em Python se comporta dessa forma. Então, é importante saber isso, até para a gente saber o que a gente pode e o que a gente não pode fazer com elas. Então, vamos agora para a próxima aula.

---

← [Tuplas e dados mutáveis](../m03-sequencias-e-loops/as21-m03-a02-tuplas-e-dados-mutaveis.md) · [Slicing](../m03-sequencias-e-loops/as21-m03-a04-slicing.md) →
