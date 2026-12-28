---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Pensando como um Programador (usando Python e IA)"
modulo: "Aprendendo os elementos da programação através do Python"
aula: 13
titulo: "While"
duracao: "03:35"
status: transcrita
conteudo_id: 79594
video_id: "02b1c6e3-2b37-4f05-935d-d7559e5394cb"
temas: []
---

# While

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Pensando como um Programador (usando Python e IA)](../as13-pensando-como-um-programador-usando-python-e.md) › [Aprendendo os elementos da programação através do Python](as13-m02-aprendendo-os-elementos-da-programacao.md)

← [Quiz for Loops – Pensando como um Programador (usando Python e IA)](../m02-aprendendo-os-elementos-da-programacao/as13-m02-a12-quiz-for-loops-pensando-como-um-programador.md) · [Quiz while – Pensando como um Programador (usando Python e IA)](../m02-aprendendo-os-elementos-da-programacao/as13-m02-a14-quiz-while-pensando-como-um-programador-usando.md) →

Material: <https://drive.google.com/file/d/1OWf6cSyUGOh3zxaLJvM6H5TxMos4UTn7/view?usp=sharing>

## Transcrição

**[00:00]** Pessoal, ainda dentro de estruturas de repetição, a gente tem uma aulinha bem rápida sobre mais um elemento que também acaba aparecendo em todas as linguagens, que é o while. Então, é uma segunda forma de nós fazermos repetição, só que reparem que quando a gente estava trabalhando com for, na maioria das vezes a gente tinha pré-definido o tamanho de repetições que eu gostaria de fazer. Ou seja, quando eu iterava sobre os alunos, o número de operações seria igual ao tamanho da lista de alunos, a quantos alunos eu tinha. Quando eu itero sobre um cardápio de itens, eu também sei que a quantidade de operações que vai ser feita aqui dentro, no caso os prints, é igual a quantidade de itens que eu tenho. Mas existem casos onde vocês não sabem a priori por quanto tempo deveriam ficar fazendo uma checagem. Ou seja, o tamanho de operações é incerta, mas a gente precisa ficar repetindo aquilo até que algo aconteça que nos permita parar com aquela iteração.

**[00:51]** É para isso que criaram o while. O while, em uma tradução literal, ele seria enquanto. E normalmente a estrutura que a gente usa aqui é colocar o while, algum booleano aqui no meio, ou alguma operação que retorne um booleano. E enquanto isso aqui retornar verdadeiro, ele vai seguir fazendo as suas operações sem parar. Então, dito isso, coloquei um while bem pequenininho, bem simples aqui para vocês entenderem um pouco dessa ideia. Vamos supor que eu tenha uma variável que ela age como um contador, e eu quero ir printando na tela um número atrás do outro. Isso aqui, é claro, poderia ser facilmente feito com o for, com o range, que a gente aprendeu na última aula, mas aqui só para demonstrar a ideia do while, porque como eu disse anteriormente, ele é melhor aplicado quando a gente não sabe por quantas vezes vai querer rodar.

**[01:37]** Mas nesse caso específico aqui, a gente colocou contador igual a 1, e aí eu pergunto, enquanto o contador for menor do que 5, reparem que agora, como ele vale 1, essa expressão aqui retorna true, retorna verdadeiro, ele vai aqui e vai rodar. Print no meu contador, no caso, como ele vale 1, ele printaria aqui 1, depois ele pegaria contador, se torna o valor atual do contador mais 1, ou seja, passa a ser 2, porque aqui o valor é 1 mais 1, e atualiza para 2. Quando ele termina de rodar aqui, ele volta para o while, verifica de novo essa condição, e repete tudo de novo, até que isso aqui vire falso. Vamos ver isso aqui em execução? Vamos lá. A gente rodou e ele printou 1, 2, 3, 4, 5, quando ele se tornou maior que 5, no caso 6, ele parou e saiu do meu for.

**[02:28]** Então, um ponto importante, galera, se ele vai ficar repetindo isso aqui de maneira indefinida, enquanto o valor retornar true, você tem que cuidar que existe um caso aqui onde a gente pode fazer o que nós chamamos de um loop infinito, ou seja, se eu colocar o while true, ele vai rodar isso aqui para sempre, e vai travar o nosso computador. Eu vou dar um play, e olha o que vai acontecer, está printando muitos números aqui, 1 milhão, vai longe e roda para sempre, até que eu dê um pause e ele trave e pare de executar. Ou seja, estruturas com loop infinito são uma ótima forma de você travar o teu aplicativo e fazer a coisa funcionar. Como é que a gente poderia cogitar e trocar isso aqui para que ele não travasse? Nós poderíamos colocar aqui um verificador que pergunta se o nosso computador é maior que 5, e nós aqui utilizarmos uma palavrinha reservada do Python chamado break, e o break encerra o loop, ou seja, é a mesma coisa do que antes.

**[03:23]** Então, lembre-se, o while serve para a gente poder trabalhar com estruturas infinitas, e o break nos permite controlar e quebrar, de repente, a lógica que estava acontecendo aqui dentro. São duas formas de a gente trabalhar com repetição de código.

---

← [Quiz for Loops – Pensando como um Programador (usando Python e IA)](../m02-aprendendo-os-elementos-da-programacao/as13-m02-a12-quiz-for-loops-pensando-como-um-programador.md) · [Quiz while – Pensando como um Programador (usando Python e IA)](../m02-aprendendo-os-elementos-da-programacao/as13-m02-a14-quiz-while-pensando-como-um-programador-usando.md) →
