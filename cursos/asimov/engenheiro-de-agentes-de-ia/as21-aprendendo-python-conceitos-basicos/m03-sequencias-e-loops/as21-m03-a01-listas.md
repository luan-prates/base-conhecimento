---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Sequências e loops"
aula: 1
titulo: "Listas"
duracao: "06:02"
status: transcrita
conteudo_id: 1316
video_id: "9512a304-651c-4a74-a8cc-cb4394c3a8d1"
temas: []
---

# Listas

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Sequências e loops](as21-m03-sequencias-e-loops.md)

← [Quiz – Controle de fluxo](../m02-controle-de-fluxo/as21-m02-a06-quiz-controle-de-fluxo.md) · [Tuplas e dados mutáveis](../m03-sequencias-e-loops/as21-m03-a02-tuplas-e-dados-mutaveis.md) →

Material: <https://drive.google.com/file/d/1oZwIEIHWJmmrgWn85AOYGhsd9M4pR-yp/view?usp=drive_link>

## Transcrição

**[00:00]** Bom, a gente já trabalhou até aqui com números, com índice floats, com o texto, que são os strings, e com os valores verdadeiros e falsos, que são os booleanos. Agora a gente vai conhecer um novo tipo de dado em Python, que são as listas. Para isso, vou abrir aqui no console, vou usar aqui um pouquinho mais em cima, um pouco mais de zoom. E as listas em Python, elas são basicamente uma sequência de elementos, e esse elemento pode ser de qualquer tipo. Para a gente definir elas, a gente usa colchetes assim, e a gente passa os elementos aqui dentro. Então, eu passo os elementos com vírgula entre eles, e agora se eu der enter, isso vai ser considerado uma lista em Python. Eu posso até checar isso, passando de novo aquela mesma função, o type, e aí ele me mostra que isso é de fato uma lista.

**[00:45]** Então, as listas, elas são essas sequências, e elas podem conter qualquer tipo de dado dentro delas. Por exemplo, eu poderia definir uma lista aqui com um número inteiro, com um float, com um valor true ou falso. Poderia passar um string aqui dentro também. Isso é uma lista válida, por exemplo. Inclusive, as listas podem conter outras listas dentro delas mesmas. Então, eu poderia pensar aqui uma variável lista misturada, que é uma lista com os valores 0, 1.1, um string Python, um valor true, e aqui depois, então, uma lista dentro da própria lista. Aqui no finalzinho, vejam que tem uma outra lista. Se eu pergunto agora o valor dessa variável lista misturada, ele vai me devolver que sim, essa lista inteira contendo uma outra lista dentro.

**[01:30]** Só que, normalmente, a gente não vai querer que a lista represente valores tão arbitrários assim. Geralmente, as listas, ou a ideia de ter listas é conseguir botar vários valores que façam sentido estarem juntos. Por exemplo, poderia ter uma lista de alunos de um curso. Então, aqui eu tenho Ana, tenho Bruno, tenho Carlos, por exemplo. E aí, uma lista dos alunos. Ou poderia ser, sei lá, lista de vendas. Então, no primeiro dia eu vendi 50, depois eu vendi 40, depois eu vendi 45, depois eu vendi 30. Geralmente, a gente vai pensar em listas como uma estrutura que vai manter alguma informação relevante para a gente. Bom, eu tenho esses elementos aqui dentro das listas, mas como é que eu faço para pegar eles e trabalhar com os elementos que estão, de fato, dentro das listas?

**[02:15]** Uma forma de fazer isso é utilizando o que se chama de indexação. Então, para acessar um dos valores, por exemplo, da minha lista misturada, eu abro colchetes e passo o número do índice que eu quero pegar. Por exemplo, se eu passar a lista misturada zero, ele vai me retornar o primeiro valor aqui, assim. Fica um pouco confuso porque as duas coisas são zero, mas vamos pegar, por exemplo, alunos. Se eu passo zero aqui, ele vai retornar o primeiro elemento dessa lista alunos. Lembrando aqui um ponto muito importante, que indexação em Python e em muitas outras linguagens de programação começa sempre de zero. Então, o elemento zero é o primeiro elemento que eu tenho aqui na lista. O elemento um, por outro lado, alunos um, vai ser o segundo elemento da lista.

**[03:03]** Então, lembre-se disso. Muito comum a gente passar, principalmente quando a gente está aprendendo a programar, passar aqui o valor um esperando pegar o primeiro elemento, mas o primeiro elemento é o zero. E outra consequência dessa indexação começar em zero é que, se a gente for ver aqui assim, a gente pode pegar também o comprimento de uma lista. Comprimento, no caso, é o número de elementos que tem dentro dela, com aquela função len que a gente já viu antes. E esse comprimento sempre é o último índice mais um. Porque aqui seria o índice zero, o índice um, o índice dois, e aqui eu tenho o valor três. Ou seja, eu poderia até pegar o último elemento de qualquer lista passando alunos, len alunos, alunos, menos um. Dessa forma, eu estou pegando aquele comprimento da lista que for, vou diminuir um daquele valor e vou pegar, então, o último elemento.

**[03:54]** Só conferindo aqui assim, o alunos, a lista alunos, o último elemento é caro. Então, está correto. Mas uma operação desse tipo é tão comum de ser feita, de pegar o último elemento, que o Python permite uma forma mais ágil para a gente fazer isso, que é passando alunos e simplesmente passar esse menos um. Então, seria esse menos um que a gente está botando aqui, a gente passa dessa forma e assim a gente pega o último elemento da lista. Então, assim, eu consigo pegar o Carlos. Inclusive, eu posso ir além pegando, por exemplo, menos dois, menos três para ir pegando de trás para frente os elementos sempre que eu passo um índice negativo. E lembrando que eu tenho aquela minha outra lista lá, a lista misturada e ela tem uma outra lista dentro dela mesma. Então, o que acontece aqui? Se eu pegar, por exemplo, o último elemento dessa lista misturada e passar agora menos um, eu estou pegando uma coisa que já é, em si, uma lista.

**[04:45]** Ou seja, eu poderia, na verdade, encadear duas operações aqui dentro. Se eu quiser pegar esse dois específico aqui, eu tenho que primeiro pegar essa lista e depois pegar o elemento de índice um, ou índice menos um, dependendo se eu estou começando de trás para frente, mas ficaria uma coisa com essa cara aqui. Isso daqui, eu estou primeiro pegando o último elemento dessa lista misturada, que é essa lista aqui, então esse elemento aqui. E aqui dentro, eu estou pegando ainda dele o elemento de índice um. Então, aqui zero, aqui é um, então eu peguei o valor dois ali de dentro. E talvez vocês já devem estar se perguntando o que acontece se eu passar um índice que está fora dentro da lista. Então, eu poderia pegar a lista misturada aqui de novo e passar uma coisa como mil. E nesse caso, o Python é bastante esplicito. Não é possível fazer isso porque o índice está além do número de elementos que tem naquela lista.

**[05:34]** E ele dá um erro bastante específico aqui, indexError, erro de índice. O índice da lista está fora do alcance do tamanho da lista. Então, vocês não conseguem pegar elementos que estiverem além. A mesma coisa acontece para índices negativos. Então, eu estou contando de trás para frente, mas se eu passar um valor muito alto, vai dar o mesmo erro que a gente teve anteriormente. Acho que deu para pegar a ideia base de lista, mas nas próximas aulas a gente vai desenvolvendo um pouco mais e vocês vão entendendo um pouco mais da utilidade delas também. Então, vamos lá para a próxima aula.

---

← [Quiz – Controle de fluxo](../m02-controle-de-fluxo/as21-m02-a06-quiz-controle-de-fluxo.md) · [Tuplas e dados mutáveis](../m03-sequencias-e-loops/as21-m03-a02-tuplas-e-dados-mutaveis.md) →
