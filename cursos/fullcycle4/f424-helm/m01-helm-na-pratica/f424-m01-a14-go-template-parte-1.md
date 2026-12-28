---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Helm"
modulo: "Helm na Prática"
aula: 14
titulo: "Go Template Parte 1"
duracao: "13:40"
status: transcrita
conteudo_id: 19074
video_id: "e097c36a-43fe-4761-b662-60311c2109b5"
temas: []
---

# Go Template Parte 1

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Helm](../f424-helm.md) › [Helm na Prática](f424-m01-helm-na-pratica.md)

← [Meu Primeiro Chart](../m01-helm-na-pratica/f424-m01-a13-meu-primeiro-chart.md) · [Go Template Parte 2](../m01-helm-na-pratica/f424-m01-a15-go-template-parte-2.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bem? Seja bem -vindo a nossa aula aqui de construção do nosso Charts. Nessa aula a gente vai estar fazendo uma introdução sobre o Google Template e com isso vai estar ajudando a gente a evoluir e estar explorando cada vez mais a criação ali do nosso Charts. Essa introdução faz sentido porque como a gente está evoluindo degrau a degrau, Como a gente já sabe, já conhece a estrutura, os arquivos obrigatórios, como que a gente faz uma validação de um chart. E agora a gente precisa também entender de uma forma profissional como que a gente consegue estar parametrizando e deixando flexível, né? Se tornar parametrizável a criação do nosso chart. Isso vai simplificar tanto no processo de criação quanto no empatamento e publicação do nosso chart.

**[00:52]** Então, dificilmente você verá... um desenvolvimento de um chart que não siga esses padrões, esse tipo de abordagem. Até porque é a versão oficial de uso aqui para construção. Certo? Para o nosso chart, a gente vai estar começando num novo diretório aqui na raiz. Então, eu vou colocar aqui em introdução o template. Vou colocar só template. E com ele... a gente vai estar criando um chart bem simples, para a gente poder estar explorando ali como que é o efeito do GoTemplate sempre que a gente executa o comando de template do Helm. Então a gente vai estar criando ali os arquivos básicos, como a gente viu na aula anterior.

**[01:38]** Então a gente vai ter um chart, lembrando de ser com letra maiúscula, a gente vai ter uma values, esse com letras minúsculas, e também um vetório chamado templates. que vai ser nesse diretório que ficarão todos os nossos templates ali reais que serão melhorados ali com o comando do Helm. Então, a partir disso, a gente precisa agora estar configurando o nosso chart. Então, eu vou vir aqui. Vamos adicionar aqui algumas informações básicas. O API virtual, como a gente viu sempre, é a v2. O name vamos colocar como introdução igual template.

**[02:26]** É a version. Será a 0 1 0. E a epi version. Vamos estar usando. A 0 1 0. Perfeito. Então para cá. A gente vai deixar dessa forma. O charts. E agora. Se a gente voltar aqui para o nosso terminal. Eu vou estar entrando aqui. Na introdução. Opa. cd, que a gente já pode limpar. Se a gente for dar o seguinte comando, realme template, na verdade a gente tem que passar um ponto, que é o nosso chart, que é esse atual.

**[03:14]** Perceba que ele retornou uma linha valia. Então, isso aqui garante que o nosso realme compilou, entre aspas, ele executou ali com sucesso. Porém, a gente ainda não tem nada ali na tela porque não Tem nenhuma informação dentro ali da nossa pasta de template. Então, por isso que ele compilou com o processo. Então, a gente vai estar criando um arquivo lá dentro chamado sandbox. sandbox.client. E dentro dele, a gente vai estar colocando um atributo falando que é test.gotro. Perfeito? Então, quando a gente vem aqui e rodar novamente o Helm template. Pronto. Perceba que ele já executou aqui a validação e a criação do nosso template.

**[04:05]** Ele colocou o nosso source aqui dentro de sandbox e ele tem um valor de teste igual a true. Então, ele consegue identificar todo esse diretório ali e encontrar o nosso arquivo dentro da nossa pasta templates, que é um padrão dele, e vai exibir o resultado gerado ali na tela como a gente esperava. Perfeito? Agora, a gente precisa fazer... o uso de uma funcionalidade muito importante no Helm, que é a interpolação de valores. A interpolação de valores é um conceito apoiado em diversas tecnologias, linguagens de programação, que é quando você, através de marcações especiais, no caso aqui do Helm, é o uso de chaves duplas, você abre duas chaves e fecha duas chaves, mas, por exemplo, no Kotlin, você utiliza ali o cifrão, que é a referência que você quer dentro de uma string.

**[04:59]** Isso se chama interpolação de valores. Então, pra gente começar, a gente pode colocar aqui... Vamos substituir esse 'epi' de teste por... Eu sou uma string. Perfeito? E, na verdade, esse cara saiu aqui. Aqui... A gente vai definir ainda como nome de teste, que é o nosso atributo, que fica dentro do nosso sandbox. E como eu comentei, você vai estar abrindo as chaves duplas e a gente vai estar fazendo a referência a quem? Ao nosso values. Então, por padrão, a convenção no Helm é que começa com a letra maiúscula com um ponto, para ele poder pegar da raiz.

**[05:47]** E o que a gente quer acessar dentro de values? A gente quer acessar a propriedade teste, que é a que a gente vai definir agora. Então, a gente pode colocar aqui teste e eu sou apenas uma string. Perfeito? Então, agora, se a gente vir aqui e fazer um Helm template, perceba que ele exibiu aqui no Sandbox a frase que a gente definiu como de Bellos. Então, ele fez a interpolação de valores. Através dessa referência, a gente consegue capturar por essa chave aqui especial, né? Então, ele acessa o values, que é o nosso arquivo, tá dentro da nossa raiz, e eu quero a referência aqui de teste. Então, se eu colocasse aqui um teste plano, E a gente fizesse um real no template ponto, ele tornaria vazio, por quê?

**[06:42]** Essa referência não existe. Agora, se a gente colocar aqui teste, e vou dar novamente... Ele volta a funcionar, identificando ali a nossa referência. Então, Só vou desfazer para a gente manter o mesmo padrão. Perfeito? Então, dando continuidade, A gente consegue também estar colocando Alguns comentários ali no nosso Go Template. Isso acaba sendo importante quando a gente precisa especificar algum trecho. Então, você quer documentar ali um pouco mais de detalhe. Por que você utilizou aquela lógica, né? Que é utilizar ali alguma tag pra ficar mais legível, Né? Que seja possível ali ficar mais claro o que tá sendo feito naquele trecho.

**[07:31]** Pra isso, eu vou dar um Enter aqui. E a gente pode estar colocando um comentário, na verdade, Dois comentários, né? Tem um do próprio Ian, Que é separado ali com Ser Kiblín, de Jogo da Velha, como você preferir. Eu sou um comentário em YAML e serei exibido. E aqui para o Google Template, a gente consegue também ficar utilizando comentário. A gente precisa abrir aqui as chaves duplas, Barra, asterisco e a gente define a frase. Então, Eu sou um comentário do Google e serei exibido.

**[08:19]** E aqui a gente vem e fecha esse bloco. Perfeito. Então, a gente vai voltando para o terminal. Eu vou limpar. Se a gente fizer o Helm Template ponto. Perceba que a gente imprime o nosso comentário. Só que com ponto. A gente tem uma linha vazia. E a gente tem três linhas do nosso arquivo. Então, por que ele só ilumina o comentário com emu? Que a gente colocou, Nós o comentário do Gol a gente nem conseguiu visualizar. Isso acontece porque a gente tem um pequeno probleminha e isso pode deixar o código confuso. Então, quando a gente faz dessa forma, O Helm não consegue fazer a impressão, Reconhecer que isso é uma...

**[09:14]** É uma função de atribuir um comentário aqui para o nosso chart. Para que isso funcione, A gente precisa estar adicionando um cifrão aqui no início Para indicar que ele possa identificar que aquilo é uma Frase de comentário e está fazendo a exibição no console Quando a gente estiver fazendo a validação ali do nosso template. E ele não exiba ali espaços em branco. Então, quando a gente vai executar aqui novamente o template pronto, Deixa eu só entender aqui porque quebrou. Bom, pessoal, retomando aqui, O problema é que a gente precisa estar definindo aqui um espaço, E agora a gente pode voltar aqui no terminal e fazer um Helm template pronto, E ele vai estar executando aqui sem a nossa linha em branco. Então, Quando a gente utiliza esse hífen aqui logo no início da abertura de chaves, A gente está fazendo esse trim.

**[10:13]** Então, ele entende que isso é um comentário e não vai estar ali exibindo um olhinho branco, um valor vazio. Em contrapartida, a gente não consegue estar vendo ali no nosso log o que a gente gostaria, o nosso comentário. Isso é uma questão de gosto. Há quem prefira dessa forma, mas quando vai escrever algo que possa ali ser consultado, mas também tem gente que prefere assim. Vai de gosto. Normalmente, no jeito que eu trabalho, a gente acaba utilizando dessa forma, é o mais comum, mas também já acabei visualizando arquivos também escritos desta forma. Certo? Show de bola. Então, a gente consegue também estar pegando outros valores aqui, né? Então, vamos ver, não só aqui com o teste que a gente definiu lá no sandbox, mas como também, como a gente pode pegar, por exemplo, o nome da nossa app e qual que vai ser a versão ali do nosso chart ou o nome do nosso chart.

**[11:11]** Então aqui eu vou também definir no outro cara chamado labels, aqui a gente pode estar definindo também um novo bloco de comentário, então aqui será exibido o nome da app e do nosso chart. Beleza. Aqui na próxima a gente pode ter definido aqui como app. E abrir em questão de chave de novo. A gente vai ter aqui release .name. Porque existe também já esse arquivo que a gente referenciou lá no nosso chart. Ele já identifica aqui do nosso chart por conta do nome que a gente definiu ali que vai ser gerado na nossa release.

**[12:04]** Na hora que a gente está fazendo o nosso deployment. Helm chart. a gente consegue estar pegando também direto, então, ponto, chart, é igual a main, se a gente for aqui no console fazer um template, ponto, a gente consegue estar visualizando os nossos dois valores, então, a release name e o nosso chart, que é a introdução ao GoTemplate. Perfeito? Então, com isso, você já consegue estar dominando ali a forma de estar fazendo essa interpolação de valores. A gente evitou de estar aparecendo ali uma linha em branco, né? Utilizando ali o traço, né? Para poder estar definindo que realmente é um comentário em Go Template.

**[12:54]** E isso evita de estar exibindo ali uma linha em branco, mas também a gente consegue estar definindo a tag do labels, né? Então... Tanto a release quanto a introdução ali ao GoTemplate, que é o nome do nosso chart. Ele já consegue estar fazendo tudo via interpolação. Perfeito? Bom, isso é muito importante, né? Que você domine essa estrutura para que você possa estar construindo charts mais robustos. Essa possibilidade ali de estar parametrizando é algo que utiliza demais ali a nossa construção e o uso da nossa aplicação. Então, a gente vai fazer uma pequena pausa. E a gente volta na próxima aula, que a gente está dando continuidade nesse aprendizado. Joia? Bom, te espero na próxima aula.

---

← [Meu Primeiro Chart](../m01-helm-na-pratica/f424-m01-a13-meu-primeiro-chart.md) · [Go Template Parte 2](../m01-helm-na-pratica/f424-m01-a15-go-template-parte-2.md) →
