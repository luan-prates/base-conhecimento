---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Sequências e loops"
aula: 8
titulo: "While loops"
duracao: "05:09"
status: transcrita
conteudo_id: 1451
video_id: "c43d5f72-e92b-4e0f-b739-fe7c60f25c95"
temas: []
---

# While loops

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Sequências e loops](as21-m03-sequencias-e-loops.md)

← [Iterando sobre sequências](../m03-sequencias-e-loops/as21-m03-a07-iterando-sobre-sequencias.md) · [Break e continue](../m03-sequencias-e-loops/as21-m03-a09-break-e-continue.md) →

Material: <https://drive.google.com/file/d/1oZwIEIHWJmmrgWn85AOYGhsd9M4pR-yp/view?usp=drive_link>

## Transcrição

**[00:00]** Bom, agora a gente já falou dos for loops, dos loops que executam para cada elemento de uma sequência. Vamos falar de um outro tipo de loop, que é o while loop. Ele vai executar enquanto uma certa situação for verdadeira. Vamos ver como é que funciona isso. Então, um while loop, ele funciona com uma condição de parada. A gente tem que executar uma coisa até que a coisa deixar de ser verdadeira. Vou mostrar um exemplo aqui para vocês, que é usando, por exemplo, um número que a gente começa com 0, n igual a 0. Vou dar um pouquinho de zoom aqui. E enquanto esse valor de n for menor do que 3, então, while n menor do que 3, escrevo dessa forma, vou dar enter. De novo, vai cair aqui dentro da indentação desse while loop. Eu vou printar, por exemplo, o valor de n é, e passar aqui para dentro a variável n.

**[00:49]** Então, aqui na verdade seria um fstring, né? Faltou aqui no começo botar o f. Mas isso vai acontecer, então, enquanto o valor de n for menor do que 3. E aí nota uma coisa muito importante aqui, a gente tem que lembrar de atualizar esse valor aqui, porque senão isso daqui sempre vai ser verdadeiro, o n nunca vai mudar de valor e esse loop não vai acabar nunca. Então, tem que botar aqui n igual ao próprio n, mais 1. Então, a cada iteração, esse n vai subir 1. E depois eu vou botar aqui embaixo só para a gente ver também, o loop acabou. Vamos rodar isso. E aí vocês vão ver o que vai acontecer, mais ou menos o que a gente esperava, né? O n começa em 0, vai printar que o n é 0, vai somar 1, vai voltar para cá, vai checar essa condição, e assim por diante vai indo até que a condição deixe de ser verdadeira, por isso que é while, né?

**[01:34]** Enquanto a condição for verdadeira, continue fazendo esses passos ali embaixo. A gente pode até ver isso também pelo debugger, né? A gente começa aqui na primeira linha, n vale 0, tá aqui a variável dentro. Enquanto o n for menor que 3, o n é menor que 3, o n é 0, então vai entrar para dentro do loop. O valor de n é tal valor, ele vai printar agora, printou aqui embaixo. Agora na próxima linha, que assim vai atualizar o valor de n para o mais 1. Então, o n está valendo 0, vou clicar aqui, somou 1 n. Vai fazer de novo o teste. O n continua sendo menor do que 3? Sim, continua, o n agora é 1. Então, ele vai passar para a próxima linha, vai fazer a mesma coisa, vai printar, vai atualizar. Voltou aqui para cima, n agora é 2. O n é menor do que 3? Sim, verdadeiro. Então, ele vai continuar aqui dentro desse loop e agora o n é 3, né? E ele vai perguntar, o n é menor do que 3?

**[02:21]** Não, nesse caso agora o n é exatamente igual a 3. Então, nesse momento ele vai sair para fora do loop, vai printar aqui embaixo e vai acabar o programa. Um detalhe na sintaxe de Python é que essa funcionalidade aqui de fazer a própria variável mais um valor aqui, mais 1, n mais 1, isso daqui pode ser reduzido para essa forma aqui, n mais igual a 1. Então, isso daqui assim eu estou basicamente, na verdade é exatamente a mesma coisa. Então, essas duas linhas aqui assim são equivalentes, n igual a n mais 1 ou n mais igual a 1, é só uma forma reduzida de escrever, né? Quero sumar para dentro daquela mesma variável um valor novo. Então, essa é a forma reduzida que vocês vão muitas vezes encontrar nesse tipo de loop aqui, n mais igual a 1. E aí, só para ver isso rodando de novo, a gente chega no mesmo resultado. E o que vai acontecer se a gente esquecer de fazer essa atualização aqui?

**[03:08]** O n nunca vai mudar de valor, como eu comentei antes, e isso vai acabar num loop infinito. Então, se eu botar aqui assim um comentário de forma que essa linha nunca seja interpretada pelo Python, a gente vai executar e a gente vai ver aqui, está printando infinito as vezes o valor de n e e não vai parar nunca. Nesses casos, a gente vai procurar algum botão, alguma coisa para fazer parar o código aqui, porque senão ele não vai parar nunca por si mesmo. E no Python, geralmente, se a gente apertar Ctrl C, também é um comando para parado. Então, se eu executar, clicar Ctrl C, ele vai parar em algum momento. As vezes ele até avisa que ele parou, deixa eu ver se eu consigo fazer ele mostrar aqui. Aqui, ele até mostra em alguns momentos que ele parou o código. Mas, de qualquer forma, nos outros momentos ele também estava parando, só não estava exibindo a mensagem.

**[03:53]** Mas Ctrl C, que geralmente a gente vincula a ideia de copiar em Python ou em vários programas que rodam dentro da parte de um terminal, de uma linha de comando, é geralmente o comando para a gente cancelar. Então, imagina em Ctrl C começando de cancelar e não de copiar. No caso desse código que é assim, o fato de ter tornado um loop infinito não vai ser muito problema. Bom, o computador vai ficar rodando, vai ficar emitindo aquele monte de mensagem ali sem parar, mas eu não vou, por exemplo, estourar a memória, não vai ter nenhum problema desse tipo, ele só vai ficar emitindo um monte de mensagem sem parar. Mas se a gente estivesse pensando em um programa onde eu estou escrevendo uma coisa para um banco de dados, ou eu estou, sei lá, calculando uma coisa em memória e acumulando um resultado para utilizar depois, e eu esqueci de fazer uma atualização para ter uma condição de parada num loop desses, aí sim a gente pode chegar num momento onde pode acabar espaço em disco, pode acabar a memória, o computador pode travar, e muitas vezes a solução é ir reiniciar.

**[04:48]** Então, lembrem sempre que num loop while esse é o loop que pode acabar se tornando infinito, sem nunca acabar. Então, também cuidado para sempre incluir uma condição de parada. Existem algumas outras palavras para ajudar a controlar um pouco mais o fluxo dentro de loops, sejam loops for ou loops while, e a gente vai ver isso então na próxima aula. Até lá.

---

← [Iterando sobre sequências](../m03-sequencias-e-loops/as21-m03-a07-iterando-sobre-sequencias.md) · [Break e continue](../m03-sequencias-e-loops/as21-m03-a09-break-e-continue.md) →
