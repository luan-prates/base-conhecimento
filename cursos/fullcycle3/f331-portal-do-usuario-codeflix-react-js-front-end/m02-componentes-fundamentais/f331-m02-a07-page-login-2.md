---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Componentes Fundamentais"
aula: 7
titulo: "Page Login 2"
duracao: "09:38"
status: transcrita
conteudo_id: 11740
video_id: "cffccf9f-dcbf-4e6f-a368-89da5f130339"
temas: []
---

# Page Login 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Componentes Fundamentais](f331-m02-componentes-fundamentais.md)

← [Page Login 1](../m02-componentes-fundamentais/f331-m02-a06-page-login-1.md) · [Page Login 3](../m02-componentes-fundamentais/f331-m02-a08-page-login-3.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Eu espero que vocês estejam muito bem. Eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Vamos dar aqui continuidade na página de login que a gente começou na aula passada, onde a gente viu como começar a implementar as nossas rotas para a nossa aplicação. O ideal aqui, o que a gente está querendo fazer de fato, é que agora a gente trabalhe a parte de login, e para isso o primeiro passo é criar as rotas e criar o estilo da página. Na aula passada a gente já conseguiu colocar um background na nossa página, e agora a gente está utilizando o ThinWind para fazer toda a parte de estilo. Depois disso a gente vai de fato tratar de elementos de formulário, de elementos de validação, como é que a gente faz as chamadas para o nosso formulário, até que a gente consiga ter todos os flows da parte de login preparados.

**[00:51]** Então, vem comigo e vamos pôr a mão na massa. A gente parou aqui na aula passada, onde essa página de login já está mais ou menos pronta para a gente. E aí, o que a gente quer fazer aqui agora? Aqui a gente tem todo o conteúdo da nossa página de login, que vai ser posto aqui dentro dessa div principal que nós criamos. Então, aqui a gente tem algumas classes que estão, basicamente, dizendo como é que a nossa interface vai ser apresentada. E agora o que falta a gente fazer é continuar evoluindo aqui para que a gente tenha até o nosso formulário. Então, vamos lá. A primeira coisa que a gente vai fazer, eu vou ter aqui na minha página de login agora, uma das coisas que a gente vai estar trabalhando.

**[01:45]** Meu texto aqui está um pouquinho difícil de ler. Então, uma das primeiras modificações que eu queria fazer é colocar um opacity aqui. Então, a gente vai ter um opacity nesse background um pouquinho, a gente pode botar um 80 para dar essa diferenciação do texto em si com o background. E aqui, logo em seguida, o que a gente vai tratar, de fato, é como é que a gente vai escalar essa página. Na minha página de login eu vou querer ter um formulário super simples, mas um formulário repetitivo, porque a gente vai estar trabalhando os campos que são pertinentes para a parte de login. Então, a primeira coisa, como eu falei para vocês, a gente vai ter um formulário. Por questões semânticas, a gente vai estar utilizando a tag form da HTML.

**[02:40]** E dentro desse formulário a gente vai estar estilizando esse formulário também. Então, a primeira coisa que eu vou aqui é adicionar meu class name. E só uma informação para vocês, caso você esteja se perguntando, Vitor, o que está acontecendo com as classes CSS? Estou vendo só esses três pontinhos aqui. A gente está utilizando aqui uma extensão, essa extensão não é obrigatória, simplesmente para facilitar a explicação de quando a gente tem muitos elementos aqui na tela. Eu quero que vocês percebam a extensão do que eu estou fazendo. Então, tem uma extensão do Tailwind que permite que a gente faça isso. Eu posso mostrar essa extensão para vocês. E ela simplesmente é a extensão que permite que eu esconda algumas classes para que a gente consiga focar nos elementos que eu estou selecionando.

**[03:28]** Eu vou botar aqui o nome da extensão. A extensão que a gente está utilizando é essa chamada aqui, Tailwind Float. Se você quiser utilizar ela, fique à vontade. Ela simplesmente serve para esconder ali as classes para que quando tem muitas classes no jogo, fica um pouco mais difícil de a gente explicar aqui porque a questão da tela está um pouco limitada. Mas ela não é necessária para o desenvolvimento, é simplesmente caso você queira utilizar. Então, dando continuidade, a primeira coisa que eu vou fazer, eu vou dizer que a gente vai ter um container flex. E aí a gente vai dizer que eu vou ocupar toda a largura do meu container. Eu vou dizer que largura width vai ser full. Logo em seguida, eu vou colocar o meu container. Logo em seguida, a gente vai dizer que ele vai ser disposto em uma coluna.

**[04:15]** A gente vai ter um space aqui. Na verdade vai ser um space Y, ou seja, um espaçamento vertical de 4. E novamente, esses valores aqui, se você quiser saber quais são os valores reais, você dá aqui um hover e você vai ver que, olha só, eu tenho aqui um RAM, ou 16 pixels. E, para complementar, eu vou colocar um background. E eu vou passar um valor específico, que é de acordo com o background que a gente está utilizando na nossa aplicação. Então vai ser esse valor aqui, tá? Mas lá pra frente a gente vai pegar esses valores e vai criar, de fato, variáveis para que eu não precise estar declarando um valor aqui dentro do formulário.

**[05:02]** E a gente pode dar uma opacidade também pra esse background. Então vamos ver aqui. Vou continuar, vou dizer que BG opacity vai ser 90. A gente vai ter um padding de 4 pixels. E aí a gente vai ter um padding vertical de 8 pixels. Beleza? Na verdade, não pixels, né? Um padding de 4, que é 16 pixels, é um range. E aqui, de 8, que é, consequentemente, 32. Pra isso, eu vou colocar uma borda. Então eu vou ter um shadow. E eu vou ter um... uma borda... larga.

**[05:50]** E, acho que, por enquanto é só. Esse vai ser o estilo do meu formulário. Eu vou salvar aqui. E olha só que legal. Eu vou... colocar um texto dentro dele pra gente ver o que está acontecendo. E, olha só, a gente criou um formuláriozinho aqui super simples. Que ele vai denominar aqui um espaço pra gente. Show de bola. Vamos dar continuidade. Pra isso, a gente vai criar uma outra div aqui agora, aqui dentro. E eu vou centralizar esse formulário. Então, vamos aqui. Então eu vou ter uma div. Aqui. E pra essa div, a gente vai simplesmente dizer que os itens vão estar alinhados de forma centralizada.

**[06:36]** Então a gente vai ter, ele também vai ser flex. Vai ser flex-col. Eu vou ter aqui o item center. E eu vou ter um espaçamento aqui vertical de 4. E aqui que vem a parte mais interessante. A gente vai definir aqui já um... o título do nosso modal. Então, eu vou colocar aqui. Olha só, a gente vai ter um h1. Com texto. 3xl. Conte bold. E aqui, eu vou ter login. Show de bola. Então aqui, o nosso elemento está centralizado de forma correta. Logo em seguida, eu quero ter uma descrição pra esse meu... formulário de login. Então eu vou ter um p. Nesse p, eu vou ter um class name aqui agora nele. Onde eu vou ter o meu texto, ele vai ser small.

**[07:21]** Então tá certinho aqui. Então eu vou dizer que eu tenho um texto pequeno, texto small. E aqui, como ponte, eu quero colocar um gray 500. Aí, dentro dele, eu vou colocar algumas informações que são pertinentes a esse formulário. Então aqui a gente vai dizer. Caso você... seja novo. Ou seja, se você não tiver uma conta, clique aqui pra fazer uma conta. New to the app. E aí, eu vou aqui... colocar um espaço. Beleza. Aqui eu vou colocar um spawn, ou um ma. Na verdade, eu vou colocar um ma. Já dando uma dica de como é que a gente vai fazer esse esquema de fluxo, né. Entre uma página e outra.

**[08:08]** E aí, como class name, eu vou colocar já nas cores aqui que a gente vai estar utilizando pro CodeFlix. Então, eu vou dizer que ele vai ser um text. Red 500. Um vermelho, um pouco mais chamativo. Eu vou colocar um hover. Underline. Perfeito. E aí, eu fecho aqui. Vou salvar. Perfeito, perfeito. Então, nós temos aqui o nosso texto agora. Já colocando que, se você for novo no aplicativo, se registra. Então, só pra demarcar o que a gente pode estar fazendo aqui agora, eu vou vir aqui. E eu vou adicionar alguns campos, como esse campo de e-mail. Vou fechar aqui o nosso di. Só pra gente ver como é que vai estar ficando.

**[08:55]** Aqui também, com o underline um pouquinho mais vermelho. Então, a partir de agora, a gente vai trabalhar campos, né. E no final dessa marcação, a gente vai ter um formulário completo. Beleza? Então, vou salvar aqui. Vamos dar uma pausa. E é isso, galera. A gente vai ficando por aqui. Fica ligado que na próxima aula, a gente vai terminar esse formulário inteiro. Pra que a gente consiga, né, já fazer algumas validações e conectar com algumas ações no back-end. A ideia aqui é que a gente estilize todos esses campos e torne eles reutilizáveis. Então, de forma progressiva, a gente vai melhorar essa aplicação. Beleza? Se ficou alguma dúvida, me adicione em todas as redes sociais. Você vai me achar em todas elas, como vitormlnk. Eu vou ficando por aqui. E eu vejo você na próxima. Até mais.

---

← [Page Login 1](../m02-componentes-fundamentais/f331-m02-a06-page-login-1.md) · [Page Login 3](../m02-componentes-fundamentais/f331-m02-a08-page-login-3.md) →
