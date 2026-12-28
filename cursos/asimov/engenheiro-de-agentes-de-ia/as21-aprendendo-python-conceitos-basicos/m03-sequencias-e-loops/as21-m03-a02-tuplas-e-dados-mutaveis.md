---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Sequências e loops"
aula: 2
titulo: "Tuplas e dados mutáveis"
duracao: "05:29"
status: transcrita
conteudo_id: 1315
video_id: "c5483ff8-d22a-48a1-8838-70436498dbf7"
temas: []
---

# Tuplas e dados mutáveis

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Sequências e loops](as21-m03-sequencias-e-loops.md)

← [Listas](../m03-sequencias-e-loops/as21-m03-a01-listas.md) · [Sequências](../m03-sequencias-e-loops/as21-m03-a03-sequencias.md) →

Material: <https://drive.google.com/file/d/1oZwIEIHWJmmrgWn85AOYGhsd9M4pR-yp/view?usp=drive_link>

## Transcrição

**[00:00]** Bom, nessa aula eu quero falar um pouquinho sobre a ideia de mutabilidade, que é central, na verdade, quando a gente for pensar em listas, e apresentar uma estrutura de dados muito parecida com listas, é quase como se fosse um primo das listas, que são as tuplas. Então vamos pegar aqui assim de novo a lista de alunos, vou redefinir ela aqui, Ana, Bruno, Carlos. E como é que funciona a ideia de mutabilidade? As listas, além de eu poder pegar valores dela, como por exemplo, alunos 0 para pegar o primeiro elemento, eu posso também redefinir esses valores. Então se eu escrever agora alunos 0 igual a, por exemplo, Marcos, e eu for olhar aquela mesma lista de novo, vocês vejam que os dados foram modificados agora. Eu posso até modificar isso de forma, por exemplo, botar agora um valor numérico ali no meio daquela lista. Se eu olhar de novo para a lista agora, a segunda posição, o índice 1, mudou o valor para um valor numérico.

**[00:57]** Ou seja, os dados aqui estão sendo modificados dinamicamente, e eu estou sempre usando aquela mesma variável, sem precisar mexer na variável em si, eu estou chegando lá dentro dos dados apenas, e isso está sendo modificado. Isso é uma coisa que não acontecia até então com nenhum outro tipo de dado. Inclusive, eu posso usar a palavra del, por exemplo, de deletar, outra palavra especial em Python, por exemplo, deletar o primeiro elemento dessa lista. Então del alunos 0, se eu olhar agora a lista alunos de novo, vocês vão ver que a lista agora foi deletada, esse primeiro valor, e ela reduziu para uma lista de dois elementos apenas. Mais para frente no curso a gente vai ver outras formas de manipular listas, de modificar elas, formas mais eficazes de fazer isso, mas o que é importante ressaltar aqui assim, é que isso é diferente, completamente diferente de tudo que a gente já viu agora de dados em Python.

**[01:44]** Se eu escrevo aqui assim, x igual a 2, eu não tenho como modificar esse valor aqui da variável x diretamente, a não ser que eu bote uma coisa como x agora igual a 3, se eu redefinir ela especificamente, se eu falar para a variável, bom, agora tu vai ter um novo valor. Enquanto aqui não, aqui assim a lista alunos, ela começa de um jeito e eu posso dinamicamente modificando, botando valores, tirando valores dentro dela, modificando os valores que estão ali, e ela vai continuar sempre sendo a mesma variável. Esse é um pouco da ideia de mutabilidade dos dados, existem então tipos de dados mutáveis e dados imutáveis em Python, todo o resto que a gente já trabalhou até aqui, strings, floats, ints, valores booleanos, são todos dados imutáveis, eu não consigo pegar aqui assim esse x e fazer algum tipo de operação que faça com que aquele valor seja modificado, pelo menos eu não consigo fazer isso sem explicitamente redefinir a variável.

**[02:36]** Bom, e falando nesse conceito então de mutabilidade, a gente chega nas tuplas. O que são tuplas? Tuplas são essencialmente idênticas a listas, mas elas têm algumas pequenas diferenças. Então, uma das diferenças de tuplas é que elas são definidas com parênteses, então se eu tiver aqui uma lista de valores 1, 2, 3, ela fica dessa forma, é uma lista, mas se eu quiser definir uma tupla, a partir disso daqui assim, seria no caso a tupla valores com parênteses 1, 2, 3. Isso não muda muito, é só uma questão mais de sintaxe, mas é assim que eu defino uma tupla. Eu posso até usar o type aqui, valores, para checar que de fato é uma tupla. Mas outro ponto muito mais importante do fato de ser uma tupla é que eu não consigo modificar os valores, então de frente da lista eu não consigo dizer que agora o primeiro valor vai ser 100, porque ele vai me dar um erro que justamente está dizendo que o objeto tupla não aceita ser modificado.

**[03:30]** Eu posso ainda continuar pegando os elementos em si, eu posso perguntar para as tuplas qual é o primeiro valor que tem ali dentro, eu posso perguntar para ela qual é o último valor, isso tudo continua normalmente, voltando aqui com a lista de valores, só para lembrar, lista não é no caso uma tupla de valores, mas eu não consigo mais modificar os valores dentro dessa tupla, ou seja, as tuplas são como se fossem uma versão imutável de listas. E aí vocês podem estar se perguntando, mas qual é o sentido de ter duas estruturas de dados que são basicamente idênticas, mas uma é imutável e a outra não é imutável? Uma coisa que é imutável, ela está teoricamente protegida de algum programador inadvertido, do nosso próprio código que chega lá em certo ponto e modifica um valor, então no momento que eu crio uma tupla eu tenho certeza que aqueles valores ali dentro vão se manter daquela mesma forma, isso dá uma certa segurança a mais no programa, na hora que a gente estiver trabalhando com um programa que tem 10 mil linhas de código, um volume absurdo de informação, é bastante útil saber que um certo valor específico que a gente quer que seja constante, de fato não vai conseguir ser alterado em nenhum momento do código.

**[04:33]** Por outro lado, as tuplas também são bastante utilizadas para trazer algum tipo de estrutura, então se a gente tiver uma sequência específica de três valores, por exemplo, eu posso ter o primeiro valor representando o nome de uma pessoa, o segundo representando o e-mail e o terceiro representando o cpf, e aí com tuplas eu posso pegar essa informação e sempre representar ela da mesma forma. Eu garanto que tenham tuplas de três tamanhos e aquelas informações estão representadas dentro da estruturezinha própria da tupla. Mas assim, sendo bastante sincero em termos práticos aqui no nosso curso, a gente não vai trabalhar muito com tuplas porque geralmente tudo que a gente vai conseguir fazer com tuplas a gente consegue também fazer com listas, então em termos bastante práticos as listas já vão nos servir bastante, mas lembre-se que as tuplas existem, lembre-se de que em alguns momentos vocês podem precisar usar, mas pelo menos vocês podem encontrar elas em códigos e vocês vão entender para que elas funcionam.

**[05:25]** Beleza? Vamos então para a próxima aula para a gente falar de sequências.

---

← [Listas](../m03-sequencias-e-loops/as21-m03-a01-listas.md) · [Sequências](../m03-sequencias-e-loops/as21-m03-a03-sequencias.md) →
