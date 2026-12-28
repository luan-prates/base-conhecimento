---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Integrando API e Components"
aula: 9
titulo: "Movie Card Info 2"
duracao: "05:01"
status: transcrita
conteudo_id: 11997
video_id: "c357b9ad-3864-41e4-bfe3-b307492d469e"
temas: []
---

# Movie Card Info 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Integrando API e Components](f331-m03-integrando-api-e-components.md)

← [Movie Card Info 1](../m03-integrando-api-e-components/f331-m03-a08-movie-card-info-1.md) · [Movie Card Info 3](../m03-integrando-api-e-components/f331-m03-a10-movie-card-info-3.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. E vamos dar continuidade, galera, no CodeFlix. A gente estava melhorando os nossos cards de filme, né, e agora a gente está refatorando um pouco para deixar eles mais simples. Então vamos dar continuidade para a gente deixar esses elementos um pouco mais fáceis de serem testados também. Então vamos aqui comigo, sem mais delongas, já vamos pôr a mão na massa. Olha só, a gente tem aqui o nosso MovieRoll, que na verdade ele está encapsulando vários componentes. Então a primeira coisa que eu vou fazer, eu vou primeiro quebrar esse MovieCard, e isso é uma funcionalidade que eu adoro no VS Code, é que ele permite que a gente faça refactoring de uma forma bem mais simples. Então olha o que eu vou fazer, eu vou selecionar essa função, e aqui eu vou apertar Command ou Control, dependendo do sistema que você estiver utilizando, ponto.

**[00:51]** Ele vai me dar algumas opções, então a primeira coisa que eu vou fazer é Move to File. Então a gente tem a opção de mover para um novo arquivo, mover para um arquivo já existente, eu vou criar um novo arquivo com isso, e olha só, o VS Code já atualizou os imports e já passou todo esse meu MovieCard para um componente aqui no mesmo nível. Então a gente tem um MovieCard agora com as informações desse próprio movie. E olha só que legal. Outra coisa que é interessante ver é que, olha só, essa imagem aqui, a nossa imagem pode futuramente até virar um outro componente, mas eu acho que um outro candidato para deixar esse componente um pouco mais simples é a gente separar toda essa parte de info dentro de um outro componente. Então eu poderia vir e fazer isso aqui, e eu vou fazer a mesma coisa agora, eu vou simplesmente vir aqui e criar aqui uma outra função, que eu vou chamar de MovieInfo, e aqui a gente vai fazer da mesma forma.

**[01:48]** Então eu vou dar um export, aliás, eu vou chamar só const MovieInfo, e eu vou receber Movie, e a gente vai retornar uma marcação aqui também. Olha só que da hora. E aí, para simplificar o nosso card, olha só, eu vou vir aqui, e tudo que tiver aqui dentro do meu container de info, eu agora vou simplesmente dizer que vai ser MovieInfo passando Movie. Olha só, já facilitou bastante. E o que a gente pode fazer agora é passar esse arquivo para o seu próprio, passar esse componente para o seu próprio arquivo, né? Então eu vou vir aqui, vou selecionar ele, vir aqui em extrair, e a gente extrai para o novo arquivo. Olha só, o nosso import já foi executado.

**[02:35]** Então, temos aqui agora a possibilidade de salvar o nosso arquivo, e tudo vai continuar funcionando como já estava dentro do nosso projeto, sem a gente ter tido nada, sem a gente ter precisado fazer esse import em si. Então, eu vou vir aqui agora, e o que a gente pode fazer é continuar quebrando, à medida que a gente vai evoluindo aqui o projeto, a gente pode sim continuar quebrando esses arquivos menores, mas eu acho que já ficou bem legal essa divisão. E aí, com isso, a gente consegue ter uma facilidade maior de testar, porque eu posso simplesmente vir e modificar o meu card ou modificar o meu info, e esses componentes têm uma independência entre si. Então, o próprio React recomenda que a gente quebre eles em arquivos menores para que a gente possa compor outras UIs, e aqui fica muito fácil da gente, mais na frente, vir até e separar esses elementos aqui em pedaços menores, né?

**[03:31]** Então, quando a gente vier e modificar agora a parte onde a gente está mostrando as informações do filme, já fica muito mais fácil para a gente entender que isso aqui é um componente, um container separado, que tem todas essas informações de movie. E aí, fica muito mais tranquilo para a gente ler esse código e dar uma anoteção nesse código também. Bom, com isso, eu acho que a parte de filmes aqui já está muito da hora, uma das coisas que a gente pode estar vindo fazer agora, no futuro, é fazer a parte de busca e a parte do player, que vai ser quando eu vir aqui em um desses filmes, clicar em Play, ou quando eu vir aqui e mostrar aqui para o usuário esse Watch Now, eu deveria também já ir para a parte do player para mostrar todos os arquivos para a gente poder, de fato, assistir o filme, né?

**[04:22]** Então é isso, galera. Só para revisar aqui o nosso código no mobile, está funcionando bem direitinho, bem legal. E aí, agora a gente pode partir para as próximas páginas, né? Então, as próximas páginas vão, inclusive, compor esse nosso movie. E agora que ficou muito mais fácil de testar e da manutenção, a gente pode incorporar ele sem precisar se preocupar de estar trazendo elementos de arte, beleza? Então, eu vou ficando por aqui. Espero que você tenha curtido essa aula mais curtinha, só para a gente ver ali algumas das funcionalidades do VS Code, tá? Novamente, se ficou alguma dúvida, vai lá dar uma olhada no código e adicione em todas as redes sociais, vitormlnk. Eu vou ficando por aqui e eu vejo você no próximo. Até mais!

---

← [Movie Card Info 1](../m03-integrando-api-e-components/f331-m03-a08-movie-card-info-1.md) · [Movie Card Info 3](../m03-integrando-api-e-components/f331-m03-a10-movie-card-info-3.md) →
