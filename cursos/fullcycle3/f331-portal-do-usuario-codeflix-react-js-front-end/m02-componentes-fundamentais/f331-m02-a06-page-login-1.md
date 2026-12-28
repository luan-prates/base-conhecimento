---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Componentes Fundamentais"
aula: 6
titulo: "Page Login 1"
duracao: "09:47"
status: transcrita
conteudo_id: 11739
video_id: "262fe01a-70a7-44a8-94fd-28662012f2e9"
temas: []
---

# Page Login 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Componentes Fundamentais](f331-m02-componentes-fundamentais.md)

← [Componente NotFound](../m02-componentes-fundamentais/f331-m02-a05-componente-notfound.md) · [Page Login 2](../m02-componentes-fundamentais/f331-m02-a07-page-login-2.md) →

## Transcrição

**[00:00]** Fala, pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem. Eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindos a mais uma das nossas aulas. Galera, hoje a gente está aqui para dar continuidade aqui no nosso módulo do CodeFlix, onde a gente está criando o client que nós vamos utilizar para fazer todo o carregamento de tudo que a gente criou ali no admin e de todo o conhecimento que a gente também tem dos módulos de back-end que a gente vem fazendo. Na última aula, a gente falou um pouquinho sobre rotas, a gente fez passo a passo como é que a gente cria uma nova rota, quais são os arquivos especiais que a gente tem aqui no app director do Nexus 13, que ele trata de uma forma um pouco mais diferente. E agora o que a gente vai fazer? A gente vai combinar esse conhecimento e, de fato, a gente vai trazer aqui para a nossa aplicação, agora de uma forma um pouco mais prática, onde a gente vai introduzir as rotas que nós vamos utilizar na nossa aplicação e a gente vai fazer isso passo a passo, beleza?

**[00:54]** Então, vem aqui comigo e vamos dar continuidade aqui na parte do código. Olha só, galera, a gente parou aqui na última aula criando um documentozinho que agora já está ali disponível no repositório, inclusive. É muito importante que você acompanhe as aulas porque todo final de aula a gente está comitando tudo o que a gente está fazendo. Então, é importante que você vá lá no repositório, está lá na nossa organização do GitHub, dá uma olhada como é que o código está ficando. Se tiver alguma dúvida, manda para mim em todas as redes sociais, eu vou ficar mega feliz de te ajudar. Então, esse documento aqui é um documento que serviu para a gente ter uma base de como é que está funcionando o esquema de rotas e quais são os arquivos especiais. Então, a gente se ligou do layout, a gente tem page, a gente teve o arquivo de load, not found, erro, template e default.

**[01:40]** Então, uma das coisas que a gente vai fazer agora é pensar na nossa aplicação, tá? Nossa aplicação está aqui. E uma coisa que seria bem legal de a gente já tratar seriam rotas para quando o usuário precisar logar na aplicação. Então, imagine só que eu vou ter, como toda qualquer aplicação, futuramente a gente vai combinar o nosso módulo de login aqui também, mas por enquanto eu queria já ter uma ideia muito simples de como é que a gente vai rotear o nosso usuário. Para isso, a gente pode começar pela rota de login mesmo e, a partir dela, fazer todas as rotas que estão dentro de login. Então, primeiro passo para isso, o que eu vou fazer? Eu vou vir aqui no meu projeto. Dentro do diretório de app, aqui a gente viu que eu posso estar criando arquivos aqui, pastas, para conter certas rotas.

**[02:34]** Então, vamos criar um folder aqui chamado de alpha. E o que eu quero com isso? Se eu vier aqui agora, como a gente já bem sabe, e criar um page .tsx, eu vou poder chegar e criar um componente e chamar de page alpha. E aqui a gente pode simplesmente chamar de alphapage. A gente não vai, de fato, estar utilizando esse aqui. Esse aqui é só para fim de demonstrativos. Então, uma das coisas que eu posso vir aqui agora e fazer depois disso é vir aqui em alpha. E, com isso, a gente já tem uma página que está sendo associada a essa rota específica. Muito bom, muito legal. Deixa eu organizar aqui a nossa tela. Não é exatamente isso que eu quero fazer. Eu quero criar uma rota de login.

**[03:21]** Por enquanto, a gente vai organizar todas essas rotas dentro de alpha. Então, para eu criar uma rota alinhada, uma sub-task da nossa rota principal, nós também já vimos o que é preciso fazer. Então, para que a gente tenha uma rota de login aqui, primeiro passo, eu vou criar um outro folder chamado de login. Então, aqui, folder login. E dentro desse login, agora, eu vou criar o nosso page aqui. Agora, eu vou chamar ele de login page. Ou só login, por enquanto. E aí, eu vou dizer que ele vai ser uma página... Página de login. Vou salvar. Agora, se eu vir em alpha, eu não vou ter absolutamente nada.

**[04:09]** A gente tem aqui o nosso 474. Nessa página, não foi encontrada. Essa é uma página padrão do Next, do default. Mas se eu vir agora em login, nossa rota vai estar presente. E o que eu quero fazer em login? Vamos criar, muito parecido com o que a gente tem ali no próprio Netflix, a rota que vai conter o formulário no qual ele vai servir para a autenticação desse usuário. Então, a primeira coisa que eu vou fazer aqui é pensar como é que a gente vai criar essa página. Nessa página, eu vou querer primeiro dar um background para ela. Então, eu vou vir aqui. Eu já tenho um asset que eu vou adicionar dentro do meu projeto. Então, eu vou vir aqui. Eu tenho esse arquivo de background.

**[04:57]** Olha só, eu vou arrastar ele para cá. Já está lá no nosso repositório também. Por enquanto, eu vou abrir essa imagem um pouco diferente. E agora, a gente vai salvar essa imagem dentro do nosso repositório. Então, aqui, dentro do meu repositório, eu vou chamar essa imagem de background. Vou salvá-la. E aí, a primeira coisa que eu posso fazer é já adicionar esse background nessa página. Então, eu quero que fique bem parecida com a experiência que a gente tem no Netflix em si, onde nessas páginas, eles têm ali uma imagem de background que vai servir para a página inteira. E aí, com isso, a gente vai poder ter uma experiência melhor para o usuário. Então, eu vou vir aqui agora adicionar aqui no meu retorno.

**[05:44]** Nessa minha página de login, a gente vai vir aqui agora no meu container e dizer que eu vou ter um className para esse carinha aqui. Então, esse className, a primeira coisa que eu vou fazer é dizer que eu vou ter um background que ele vai estar cobrindo a página inteira. Então, eu vou ter aqui um bg, que vai ser... No Tailwind, a gente tem a opção de bgCover, ou seja, o nosso background vai estar cobrindo a página inteira. A gente vai, sim, dizer que o nosso background vai estar alinhado pelo centro da página e logo em seguida, a gente vai dizer que esse background não se repete. Então, bgNoRepeat. E aí, o que a gente pode vir aqui e adicionar são alguns elementos, por exemplo, de texto também.

**[06:32]** Então, eu posso vir aqui e dizer que o meu texto é... Eu vou ter o meu texto branco. Eu vou simplesmente apagar o resto aqui que não é necessário por enquanto. Outra coisa que eu posso vir aqui já é colocar dentro desse meu componente uma propriedade agora chamada de file. E aqui, a gente vai ter o nosso atributo backgroundImage. E esse backgroundImage, eu vou ver aqui, ele vai estar apontando ali para o meu... Para o URL public, onde a gente vai ter a imagem de background. E aqui, eu vou voltar o texto...

**[07:21]** Página de login. Vou salvar. Vou ver o que vai acontecer. Beleza. O background está sendo aplicado corretamente aqui na minha página. Então, eu vou simplesmente vir aqui para atualizar um pouco aqui o nosso estilo. Vou pegar esse aqui por enquanto. Perfeito. O que está faltando agora para a gente criar é uma dica interna que vai conter esses elementos, que vai definir qual é a altura mínima para que esses elementos apareçam na tela. Para isso, eu vou vir aqui. E a primeira coisa que eu vou fazer, eu vou ter uma classe. Classe name. Esse class name, a primeira coisa que eu vou colocar nele, vou dizer que ele vai ser um flex. Ele vai ter uma altura mínima.

**[08:09]** Então, minHeight, que vai ser do tamanho da tela. Então, eu vou colocar aqui screen. Logo mais, eu vou dizer que eu vou ter... A disposição dele vai ser o flexAll. Ou seja, os itens vão estar organizados em colunas. E eles vão estar centralizados na página. Então, itemCenter. Justificados pelo centro também. E a gente vai colocar um padding y de 2. Esse padding y de 2 é equivalente a 0.5rem, o que equivale a 8 pixels. Para cima e para baixo. Perfeito. Com isso, vou salvar aqui. Agora eu volto, eu vou ter aqui uma página de login. Eu vou ter aqui uma página de login.

**[08:54]** E aí sim, nós temos aqui a nossa página de login. Lindo e maravilhosa. Já pronta para ser bem trabalhada. Então, é isso, galera. A gente vai dar uma pausa por aqui. Na próxima aula, a gente vai continuar a nossa página de login até que ela já tenha o nosso formulário, a gente vai trabalhar validações. Então, fica ligado que na próxima aula já tem muito assunto para a gente falar também. Beleza? Eu vou ficando por aqui. Se você quiser me achar em qualquer rede social, é Vitor M. Alencar. Se você tiver dúvidas, manda lá o seu feedback, manda o que você está achando. Se você está curtindo, a gente vai estar trabalhando muitas outras partes do Nexus, principalmente com outras ferramentas, como o Zord para fazer validação de formulário. Então, fica ligado aí nas próximas aulas.

**[09:41]** Eu vou ficando por aqui e eu vejo você na próxima. Até mais.

---

← [Componente NotFound](../m02-componentes-fundamentais/f331-m02-a05-componente-notfound.md) · [Page Login 2](../m02-componentes-fundamentais/f331-m02-a07-page-login-2.md) →
