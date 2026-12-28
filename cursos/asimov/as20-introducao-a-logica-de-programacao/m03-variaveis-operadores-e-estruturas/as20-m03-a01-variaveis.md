---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Introdução à Lógica de Programação"
modulo: "Variáveis, operadores e estruturas"
aula: 1
titulo: "Variáveis"
duracao: "05:22"
status: transcrita
conteudo_id: 982
video_id: "5b12365e-455c-45f6-af14-0b6617298c51"
temas: []
---

# Variáveis

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Introdução à Lógica de Programação](../as20-introducao-a-logica-de-programacao.md) › [Variáveis, operadores e estruturas](as20-m03-variaveis-operadores-e-estruturas.md)

← [Quiz – Algoritmos](../m02-logica-de-programacao/as20-m02-a06-quiz-algoritmos.md) · [Operadores](../m03-variaveis-operadores-e-estruturas/as20-m03-a02-operadores.md) →

Material: <https://drive.google.com/file/d/1sQS4OCkFRMFnFMmnfI6r3WLQLgsEdEd1/view?usp=sharing>

## Transcrição

**[00:00]** Então, começando agora com variáveis. Variáveis e constantes, mas principalmente variáveis. O computador de vocês devem ter percebido quando foram comprar, caso vocês não conheçam esse termo, vou falar uma coisa bem básica aqui, mas ele possui o que a gente chama de memória RAM. Dentro dele existem vários componentes, mas a memória RAM, em específico, é a memória que a gente chama de memória de curto prazo do computador. Então, toda vez que ele vai desempenhar alguma tarefa, vai fazer alguma coisa, e ela abre um aplicativo ou aplicação no momento e guarda as informações que ele está ali, ele precisa acessar a memória RAM. Ela foi criada porque é uma memória de curto prazo com acesso muito rápido. O computador consegue manipular esse dado muito rápido, consegue gerenciar e trabalhar muito rápido com ele. E existe a memória em disco, que ele precisa lá registrar e escrever.

**[00:45]** Então, a gente pode fazer uma comparação muito simples, onde a memória RAM é a nossa memória de cabeça. A gente consegue lembrar muito mais rápido do que se eu tiver que ler ou acessar algum documento que eu escrevi, algum conhecimento que eu já sabia a priori. Mas, claro, eu não consigo lembrar de todas as coisas do mundo, não consigo lembrar de um livro como um todo. Se vocês me perguntarem agora onde eu moro, posso dizer rapidamente pra vocês onde eu moro. Só que se tu me perguntar, diga o livro inteiro completo, eu preciso ir lá acessar e ler esse livro pra poder me lembrar desse dado. O disco do computador e a memória RAM funcionam dessa forma. Um serve muito rápido, mas tem pouca memória. Então, no caso, a gente tem memória RAM. O meu computador aqui tem 8GB, enquanto de HD, que seria o espaço físico dele, ele tem 120GB. E na memória RAM, vamos conter as variáveis do nosso programa. Então, toda vez que a gente for escrever algum algoritmo ou algum software, o nosso programa vai precisar, dependendo da aplicação que a gente está fazendo, ele precisa manipular algumas informações.

**[01:38]** No exemplo que a gente tinha do purê de batata, ele precisava saber quantas batatas tinha. No exemplo do GPS, que eu dei depois, ele precisa saber de onde é que tu vai sair, pra onde tu vai, pra depois começar a fazer operações em cima daquilo e chegar a algum resultado qualquer. Então, variáveis, eu coloquei uma definição um pouquinho grande, que eu vou ler com vocês e destrinchar. Variáveis e constantes, elas são elementos básicos que um programa manipula. Uma variável é um espaço reservado na memória do computador para armazenar um tipo determinado de dado. Então, assim, se eu tiver um programa que está calculando essa distância de um ponto ao outro, ou um GPS de um ponto ao outro, vai existir cada variável para cada tipo de dado que eu quero guardar. Se for interessante para o programa saber meu nome, ele vai guardar uma variável escrito meu nome. Se existir algum outro, por exemplo, a localização onde eu estou, ele pode gravar como latitude, longitude, ou ele pode gravar como um nome, na rua tal, endereço, isso vai ser uma outra variável.

**[02:32]** E todas essas variáveis, que nem está escrito aqui, elas têm tipos de dados diferentes. A gente vai explorar isso aqui daqui a pouquinho. Embora uma variável possa assumir diferentes valores, ela só pode armazenar um valor a cada instante. Ou seja, se no computador, vou pegar um post aqui, vamos supor que eu chego no computador e eu pego e digo para ele. Computador, eu quero que tu guarde, tu reserve para mim esse espaço na memória aqui, que eu quero guardar informações aqui dentro. Ele vai lá, beleza. Tua aplicação começou agora, eu tenho um espaço que eu deixei para te escrever o que tu quiser. Essa aqui é a primeira variável que eu coloquei. E esse papelzinho aqui só pode conter uma frase por vez. E esse papelzinho fica lá no computador. Quando eu for acessar o valor desse papel, vai estar escrito. Isso aqui vale tanto. Eu posso trocar essa variável ao longo do tempo.

**[03:17]** Eu posso apagar essa folhinha e eu posso escrever outra coisa em cima. Mas uma coisa de cada vez. E isso fica lá no meu programa. Então, é isso que essa última frase aqui está dizendo. Ela pode assumir diferentes valores. Ela pode trocar ao longo do tempo. Ela só pode armazenar um valor a cada instante. Então, variáveis por enquanto é isso. E aí, falando sobre os tipos de dados. As variáveis e as constantes podem ser basicamente de quatro tipos. Numéricas, caracteres, alfanuméricas ou lógicas. Então, eu vou mostrar um exemplo para vocês aqui. Imagine que eu estou fazendo um programa que cadastrar usuários em um sistema. Eu posso criar aqui, no caso eu criei cinco variáveis. Nome, idade, a senha da pessoa, se ele é casado e se ele é homem. A informação nome é uma informação de caractere.

**[04:02]** Que nem a gente tinha dito aqui. É só caractere. A idade é um número. Então, também é um outro tipo de dado que o computador vai manipular de uma outra forma. A senha dele é uma alfanumérica. No Python, especificamente, aqui e aqui não faz muita diferença. Mas para outras linguagens de programação faz. Se ele é casado ou se ele é homem, reparem que aqui o computador está perguntando uma coisa. E a gente está respondendo sim ou não. Dentro do computador, isso se chama booleano. Eu vou falar do booleano outras vezes. Que são variáveis que assumem verdadeiro ou falso. O termo verdadeiro ou falso para o computador é mais correto do que utilizar sim e não. Mas traduzindo para o nosso português aqui, fica mais conveniente a gente chamar o booleano. Esse tipo de variável aqui de sim e não. E tudo isso aqui é importante do programa saber. Porque tem variáveis aqui que para ele representar isso aqui internamente na memória dele.

**[04:51]** Tem variáveis que pesam muito mais do que outras. Umas são muito mais complexas do que outras para serem guardadas. Uma precisaria, dependendo do tipo de dado aqui, poderia precisar de múltiplos bloquinhos desses para guardar. Muitos kbytes, às vezes megabytes de informação. E variáveis como, por exemplo, true e false aqui. Se ele é casado ou se ele é homem. São variáveis que ocupam muito pouco espaço. Então, esse tipo, essa gestão de tipo de dados é muito importante na programação. Então, por cima, variáveis são isso. A gente vai reforçar esses conceitos quando a gente entrar em Python.

---

← [Quiz – Algoritmos](../m02-logica-de-programacao/as20-m02-a06-quiz-algoritmos.md) · [Operadores](../m03-variaveis-operadores-e-estruturas/as20-m03-a02-operadores.md) →
