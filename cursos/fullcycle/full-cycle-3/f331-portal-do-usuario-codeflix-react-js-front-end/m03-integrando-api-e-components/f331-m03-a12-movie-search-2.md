---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Integrando API e Components"
aula: 12
titulo: "Movie Search 2"
duracao: "08:44"
status: transcrita
conteudo_id: 12000
video_id: "62524656-cdf4-485e-8aef-2c1256790a8c"
temas: []
---

# Movie Search 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Integrando API e Components](f331-m03-integrando-api-e-components.md)

← [Movie Search 1](../m03-integrando-api-e-components/f331-m03-a11-movie-search-1.md) · [Movie Player 1](../m03-integrando-api-e-components/f331-m03-a13-movie-player-1.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem. Seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. E vamos lá galera, agora em velocidade record a gente está dando continuidade aqui ao nosso projeto, onde a gente fez ali na última aula a parte de header, que a gente criou o nosso componente de busca, nosso search, mas a gente precisa criar uma página que vai lidar com isso. Por quê? Porque a ideia é que a gente consiga acessar essas informações para a nossa URL, e a nossa URL na verdade é que vai conter o estado. Isso é muito importante que você entenda, então a gente vai dar uma pausa aqui para discutir sobre isso. A forma que a gente está buscando no Next 13, como esses componentes são server-side, eu preciso ter uma maneira de salvar o estado.

**[00:47]** Porém, o estado eu não posso salvar ele com o hook ou com o useState, por exemplo, porque isso vai rodar do lado do cliente. Como é que eu faço isso? Uma das maneiras é a gente tratar a URL, a nossa barra de navegação ali, como um mecanismo que a gente possa guardar estado através de query strings. Então, quando eu for enviar uma requisição para o meu servidor, eu quero que ela apareça lá, o meu servidor faça a busca e me retorne a página já computada. Então, vamos entender isso melhor na prática, agora criando a nossa página de busca. Então, vamos lá e pôr a mão na massa, sem mais delongas. Olha só, a gente parou aqui na última aula e a gente criou esse componentezinho de busca aqui no nosso header e ele já está redirecionando a gente para uma página de busca que ainda não existe, com o resultado da nossa busca.

**[01:32]** Então, vamos dizer que eu vou pesquisar aqui sobre Batman. Vou apertar Enter, ele me trouxe para uma página e ele trouxe essa informação aqui. Então, o nosso estado agora está na barra de navegação. Show de bola! Vamos agora criar a nossa página de busca. Então, para isso, eu vou vir aqui e dentro do meu app eu vou criar uma pasta chamada Search. Dentro desse Search, a gente já sabe o que vai ter, vai ter um page.tsx e aqui a gente vai criar a nossa página de busca. Então, eu posso vir aqui, criar esse page, por exemplo. Eu vou chamar de Search Results. E aí, a gente tem acesso aos parâmetros de busca dentro dessa página.

**[02:18]** O Next, ele traz para a gente aqui Search Params e eu posso dizer aqui que eu vou ter, por exemplo, um interface aqui, um type. E aqui a gente vai ter... Ela vai ter o nosso Search Params. Eu posso simplesmente dizer aqui que vamos limitar esse tipo para um título e gênero. Eu acho que vai cobrir perfeitamente a nossa aplicação. E o que é esse tipo? São as opções que eu possa ver aqui dentro da minha barra de navegação. Então, para isso, eu vou vir aqui agora, tipar corretamente o meu componente e agora a gente pode tentar pegar aqui ou título ou gênero vindo da barra de navegação.

**[03:09]** Então, vamos fazer isso agora. Aqui eu vou colocar que eu vou ter título ou gênero e aqui eu vou simplesmente... Eu vou carregar, vou dar um H1 aqui. Só para a gente ver. Então, aqui a gente vai ter Search Results e aí agora a gente vai ter título ou gênero. Fui de bola. Vamos navegar aqui para a nossa página. Olha só. Nossa página, por enquanto, não tem muita coisa. Nós temos um título aqui chamado Batman. Se eu mudar o título para gênero, ele vai passar o gênero Batman, mas aqui poderia ser, por exemplo, Ação. E talvez a gente poderia ter até os dois ao mesmo tempo.

**[03:58]** O que já... A gente já pode pensar lá na frente como filtrar esses dois, utilizar essas duas propriedades ao mesmo tempo. Então, muito legal. Vamos dar continuidade agora à nossa página porque a gente não quer apresentar a página dessa forma. Primeira coisa que eu vou fazer é já colocar, pensar aqui como é que a gente vai recuperar esses filmes. Então, a gente já criou a função que faz isso, que é a função de busca. Então, vamos aqui no nosso Service. No Movie Service, a gente tem Search Movies. E olha só, a gente já passou título e gênero. Olha que legal. Então, para isso, a gente só precisa, de fato, pegar aqui e fazer o quê? Const Movies vai ser igual Search.

**[04:45]** Vamos dar o Await. Search Movies. Passando o quê? Passando título ou gênero. Para que a gente possa usar o Await, a gente precisa que essa função seja assim. Com isso em mente, a gente já tem aqui o nosso Movies. E aí, aqui eu posso simplesmente criar a nossa página de não encontrado. Então, vamos fazer isso agora. Eu vou copiar e colar aqui uma pequena página que a gente tem aqui já pronta para o não encontrado. Então, quando eu não tiver nenhum resultado, eu vou colocar, olha, não encontrei nenhum filme. E quando houver algum resultado, a gente vai fazer o display desses filmes aqui.

**[05:32]** E para isso, a gente pode simplesmente copiar boa parte da página que a gente já tinha criado para a grade de Movies. Então, eu vou vir aqui e vou copiar e colar ela. E olha só. Aqui a gente vai estar utilizando um header. A gente vai colocar aqui o resultado do nosso Search Results, passando o título que foi buscado. Eu vou ter o mesmo grid que eu tenho ali na página de Cards, do Roll, Movie Roll. E aqui eu posso simplesmente passar um card, por exemplo. Movie Card. Show de bola. Como eu tenho acesso ao filme aqui, da mesma forma eu posso passar ele, e aqui a gente está reutilizando vários componentes. Se você quiser, a gente pode simplesmente também mudar, na verdade, o Movie Roll depois para mostrar o Section Title, mas como a gente só está interessado nessa parte específica, um pouquinho de Ctrl-C, Ctrl-V não faz mal.

**[06:27]** Então, a gente vai vir aqui e olha só. Deixa eu voltar aqui para o tamanho normal. Aqui a gente já tem... Olha, não encontrei nada. Vou voltar aqui para a minha página inicial. E aí a gente vai adicionar aqui alguma busca. Por exemplo, eu vou vir aqui agora. Spider. E eu vou dar um Enter. Olha só. A gente já está trazendo os resultados da busca. Caso eu faça uma busca vazia, por exemplo, ele vai me trazer todos os filmes que estão dentro de algum tipo, por exemplo. Então, aqui a gente está buscando por títulos de uma forma geral. Nós temos ali também a quantidade de filmes que a gente pode trazer de uma vez.

**[07:14]** Então, o nosso search aqui tem um valor padrão e a gente pode mudar isso também. Porque aqui, como vocês podem ver, a gente está tendo o nosso options aqui. E a gente tem um limite, justamente. Como default, a gente tem um limite de 10, mas a gente pode passar algum outro limite, caso você queira também, para que a gente tenha mais resultados de busca. Então, com isso, a gente vai dar continuidade agora. Então, vindo aqui, o que a gente pode fazer agora é simplesmente vir aqui no nosso search e já passar um default aqui para esse request options. A gente pode dizer que uma das opções padrões vai ser o limite, o underline limit. E aí a gente pode colocar aqui, olha, me traga até 100 resultados, acho que ainda é um valor bom.

**[08:03]** Justamente porque agora a gente pode pesquisar de forma mais genérica. Se eu vir aqui e só dar um search, ele vai me trazer todos os resultados de filme que a gente pode ter. Se eu pesquisar aqui, por exemplo, Star, nós temos os Star Wars, né? Os filmes do Star Wars. Se eu pesquisar Spider, nós temos aqui os filmes do Homem-Aranha. E isso tudo vindo aqui do nosso back-end. Como vocês podem ver, a gente está fazendo pesquisas aqui diretamente. Beleza? Então, com isso, galera, eu vou ficando por aqui. Eu espero que você tenha curtido essa aula e fale aí o que você está achando do curso. O seu feedback é super importante. E adicionando nas redes sociais, Vitor e Nelenka, em todas elas, você já sabe. Eu vou ficando por aqui, mas eu vejo você na próxima. Valeu!

---

← [Movie Search 1](../m03-integrando-api-e-components/f331-m03-a11-movie-search-1.md) · [Movie Player 1](../m03-integrando-api-e-components/f331-m03-a13-movie-player-1.md) →
