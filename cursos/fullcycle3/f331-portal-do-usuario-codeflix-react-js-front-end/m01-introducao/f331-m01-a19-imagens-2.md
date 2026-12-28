---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Introdução"
aula: 19
titulo: "Imagens 2"
duracao: "09:51"
status: transcrita
conteudo_id: 11434
video_id: "0234b31a-aaa0-439c-bb6b-b7d9f508e634"
temas: []
---

# Imagens 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Introdução](f331-m01-introducao.md)

← [Imagens 1](../m01-introducao/f331-m01-a18-imagens-1.md) · [Movies Row 1](../m01-introducao/f331-m01-a20-movies-row-1.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Pra você que me conhece, pra você que não me conhece, prazer, meu nome é Vitalen K. Engenheiro de Software com mais de 10 anos de experiência, atualmente morando e trabalhando aqui em Berlim, na Alemanha. E galera, vamos dar continuidade aqui a nossa aula. Na última aula a gente começou a trabalhar ali com a parte dos filmes e da visualização em lista desses filmes. E o que eu quero trazer pra vocês é esse pensamento da gente construir aqui passo a passo. Então, só recapitulando o que a gente fez na última aula, a gente pegou e separou as imagens pra trazer pra uma lista, e agora a gente vai, de fato, com essa lista de imagens, sair criando a nossa linha ali de filmes, e aí, mudando esse componente até que ele fique parecido com o que de fato é o que a gente está procurando, beleza?

**[00:51]** Então, vamos vir aqui comigo e vamos pôr a mão na massa. Olha só, a gente parou aqui na última aula e a intenção nossa era, de agora, entender um pouquinho como é que a gente vai criar essas iterações e como trabalhar esse componente agora da parte de listagem dos filmes. Então, vamos vir aqui no nosso código. A primeira coisa que eu vou fazer é, essa div aqui, por enquanto, ela não está limitando a imagem de nenhuma forma. Ela não está limitando como a imagem vai ser demonstrada para o nosso usuário. Ela não está limitando qual é o espaçamento, qual é a disposição dessas imagens. Então, isso seria a primeira coisa que eu atacaria. Pra isso, a gente tem que definir qual vai ser o className que eu vou colocar aqui.

**[01:45]** Então, a primeira coisa que eu vou falar, ela vai ser uma flexCol, ou seja, vai ser uma coluna de flexbox. E com isso, a gente garante que a disposição vai ser fixa em coluna. Depois, a gente pode dizer que eu vou ter um espaço. Eu vou ter um espaço entre esses elementos. E a gente pode pensar um espaço aqui, 4, acho que é um bom número, vamos ver aqui. 4, olha só, a imagem já começa a se mexer, boa. E aí, com isso, a gente pode trabalhar, na verdade, pensando em containers. Então, esse seria o primeiro container.

**[02:31]** Eu vou criar um novo container aqui. E nesse container, eu vou começar a ditar como essa imagem vai aparecer. Então, vamos lá, className pra eles. A primeira coisa que eu vou dizer é que as imagens vão ser flex, vão utilizar do flexbox. Show de bola. E agora, a gente vai dar, no lugar de espaço no Y, no vertical, a gente vai dar um espaço na horizontal. Então, vai ter um space, 4. E eu vou dar um overflow, scroll. Mas só no eixo X. Então, eu vou dar um overflow, X, scroll.

**[03:24]** Show de bola. Você viu aqui que a imagem já começou a se mover e a gente tem algumas imagens agora com o nosso overlap aqui. É basicamente isso que a gente queria mesmo, tá bom? E aí, agora a gente pode pensar no próximo container. O próximo container vai ser relacionado ao tamanho dessa imagem. Então, eu não vou editar o tamanho da imagem diretamente na imagem, porque a gente quer que isso tenha uma div em caso. Então, vamos pensar aqui comigo. Primeiro eu vou dizer qual vai ser um tamanho bom pra essa imagem. Eu acho que eu vou dar um className aqui e vou dizer que o tamanho vai ser 28.

**[04:12]** O tamanho máximo da imagem vai ser 28 e a gente precisa definir a largura. Então, eu posso vir aqui e dizer que a maior largura, na verdade a menor largura vai ser 200 pixels. E aí, eu vou simplesmente agora. Beleza. E aí, o que a gente tem que fazer? Esse container aqui, na verdade, ele tem que vir pra cá, porque a gente quer que seja o tamanho da imagem em si e a imagem ela tá aqui dentro do meu map. E aí, a gente tem que jogar esse aqui agora pro level de cima, eu vou salvar. E agora, vamos ver aqui o que acontece. Por enquanto a gente ainda tá com a nossa imagem ali. Beleza.

**[04:58]** Agora a gente vai trabalhar bastante na parte de estilização desse container aqui. Por quê? Eu quero que algumas coisas aconteçam. Eu quero que a gente lide com a parte de hover. Eu quero que a gente lide também com a parte de scroll no eixo X. Então, a gente até colocou esse overflow scroll justamente pra isso. Então, vamos pensar aqui as coisas que eu quero que aconteçam. Primeira coisa, eu vou agrupar esses elementos. E isso aqui é extremamente importante. Eu quero dizer que esses elementos aqui, eles vão fazer parte de um grupo. Então, pra isso, no Tailwind, tá certo? No Tailwind, nós temos o que a gente chama de group. Então, eu tenho uma classe aqui, olha só, chamada group.

**[05:47]** E aí, o que esse group faz? Vamos ver aqui na documentação. Então, o group, ele serve pra que a gente agrupe elementos pra que eu possa adicionar a esse grupo de elementos algum estado, como se fosse o hover, o focus e qualquer outro estado que você possa colocar como um pincel do elemento aqui no CSS. Então, olha só, a gente, se eu tiver vários, deixa eu ver aqui, eu posso ter um modificador que eu, por exemplo, vou dar exemplo aqui de, olha, eu vou ter essa tag A e aí dentro dela eu vou ter um grupo e aí dentro desse grupo eu faço aqui, olha, quando eu estiver com hover ativado, eu quero que você tome, você fique com stroke white aqui, no caso, o meu texto vai ser branco.

**[06:33]** Então, olha só, eu atribuo isso ao grupo inteiro. Então, essa vai ser a primeira modificação que nós vamos fazer aqui. Eu vou salvar, vamos voltar aqui, esses elementos agora eles estão num grupo, tá certo? E aí, pra ficar mais visível agora, o que é que eu vou fazer? Eu vou adicionar nesse cara aqui um relativo, tá, pra gente saber de onde é que eles estão vindo, tá, por enquanto aqui a posição dele tava fixa aqui, né, então por isso que ele tava bem grande isso na tela e aí pra que a gente possa modificar eles eu vou colocar um relativo, posicionamento relativo pra ele, vou salvar, e aqui a gente tem os nossos itens. Então, com grupo eu posso agora dizer que eu quero que eu tenha um estado de hover e nesse estado de hover eu faça alguma coisa.

**[07:30]** Então, vamos dar uma olhada aqui quais são as opções que eu tenho dentro da documentação do Twinwindow, eu vou vir aqui em hover, e eu posso modificar o estado, eu quero que ele tenha uma interação muito parecida com a que tá descrita aqui, tá, de que quando eu vier aqui no meu figma, por exemplo, quando eu fizer um hover dos elementos eu quero que aliás, deixa eu voltar aqui, quando eu fizer o hover de algum desses filmes, né, como já tá aqui na nossa versão, eu quero que ele tenha a escala dele aumente, então vamos vir aqui no nosso código e agora eu posso colocar aqui, simplesmente, que eu vou ter no hover, eu vou até utilizar esse aqui, olha só, eu vou modificar, tá muito pequenininho aqui por enquanto, mas já a gente vai melhorar esse aqui, por enquanto a escala tá 105, eu vou colocar a escala 110, mas o que que eu tô dizendo assim, olha, eu vou ter uma classe transform, eu vou ter essa classe transition, a duração, né, eu vou tá aqui dizendo que no meu hover, o que que vai acontecer, o meu z-index vai pra 50, eu vou dar esse scale de 110, né, e aí essa classe a gente nem precisa dela, na verdade eu não vou mexer no z-index também, por enquanto, vou deixar mais simples pra gente, mas olha só que legal, os ícones já estão se maximizando, beleza, então, por enquanto, a gente pode parar aqui, dar uma continuidade na próxima aula, mas recapitulando o que a gente fez até então,

**[09:14]** nós começamos a criar alguns containers aqui, pra organizar o nosso elemento aqui da lista de filmes, e a gente já começou a trabalhar o comportamento dele de quando eu estiver fazendo uma transição no CSS, quando eu estiver agora com um elemento hover, beleza? Então é isso, pessoal, eu espero que você tenha curtido essa aula, me fala aí se ficou alguma dúvida, tá certo, me adicione em todas as redes sociais, é vitormlnk, me manda lá seu feedback, eu tô sempre respondendo as perguntas de vocês, e eu vou ficar muito feliz de saber o que você tá achando das nossas aulas, beleza? Eu vou ficando por aqui, mas eu vejo você no próximo, até mais.

---

← [Imagens 1](../m01-introducao/f331-m01-a18-imagens-1.md) · [Movies Row 1](../m01-introducao/f331-m01-a20-movies-row-1.md) →
