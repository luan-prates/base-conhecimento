---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Cast members"
aula: 39
titulo: "Testes cast delete"
duracao: "09:35"
status: transcrita
conteudo_id: 9847
video_id: "8b2b2b0e-f4b2-4e10-add8-5f16d5afc81f"
temas: []
---

# Testes cast delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Cast members](f332-m04-cast-members.md)

← [Testes cast list page change](../m04-cast-members/f332-m04-a38-testes-cast-list-page-change.md) · [Testes cast delete error](../m04-cast-members/f332-m04-a40-testes-cast-delete-error.md) →

## Transcrição

**[00:00]** Olá pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem. Eu estou muito bem. Seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. Para você que me conhece e para você que não me conhece, prazer. Meu nome é Vítor Alencar, sou engenheiro de software com mais de 10 anos de experiência. Atualmente trabalhando e morando aqui em Berlim, na Alemanha. E, galera, a gente está aqui hoje para dar continuidade aos nossos tópicos a respeito de teste, que foi uma abordagem que vocês pediram bastante. A gente está aqui no módulo de Cast Member já finalizando. Então, a gente já está encerrando aqui a nossa suite de teste para que a gente tenha um coverage legal e que a gente possa partir para os próximos módulos com isso. Ficando visível que a gente está finalizando aqui uma base bem sólida para a questão de teste, testando com Redux.

**[00:51]** A gente está sempre de olho ali no coverage para ter certeza que o que a gente está testando está sendo de fato utilizado na aplicação e o objetivo é que a gente finalize. E assim que a gente finalizar, a gente vai partir para o próximo módulo, beleza? Então, sem mais delongas, deixa eu voltar aqui com a minha tela para que você possa ver o meu código. Olha só. Então, a gente parou aqui na última aula pessoal quando a gente fez o teste do Handle Filter Change e aqui vocês podem ver que ficou muito melhor o nosso coverage. Então, a gente tem aqui, mais uma vez, esses números. E se eu quero frisar, eu acho que é bastante importante para a gente entender. Esses números são guias para a gente. O objetivo não é conseguir 100% de teste em tudo, até porque 100% de teste de coverage não quer dizer que você está seguro 100% para tudo que você estiver fazendo.

**[01:39]** Então, uma das coisas que a gente tem em mente é que a gente tem que testar as funcionalidades que são importantes para a nossa aplicação. Dito isso, a gente tem aqui a parte de Delete, que ainda precisa ser testada e é o que a gente vai estar testando agora, entendeu? Então, vamos aqui, já voltar aqui para o nosso teste de coverage e olha só, a gente tem um Handle Delete Cast Member. E aí, a gente vai estar cuidando desses dois elementos de teste agora. E vamos lá, vamos fazer isso. Então, primeira coisa, a gente vai ver aqui na questão de deleção e a gente tem que fazer quando a deleção for correta. Então, eu vou vir aqui e a gente vai ter um Good Delete Category Success Beleza, vou fechar as chaves aqui.

**[02:47]** E aí, como todos os outros testes, a gente começa renderizando com os Providers. Então, na primeira linha, sempre a gente vai ter aqui o nosso Render With Providers. A diferença agora é que a gente vai esperar que um elemento esteja na tela. Então, a gente vai esperar que o meu teste esteja carregado. Então, primeira coisa, a gente vai vir aqui e dar uma Wait For. E esse é o Wait For. A gente vai esperar que o meu Const Name vai ser esse. E ele vai estar na tela. Então, por que a gente faz isso? A gente tem que fazer isso sempre que eu estiver esperando que um elemento assíncrono apareça na tela.

**[03:32]** E então, é boa prática que a gente bote, é como se fosse o Loading, a gente está esperando que algo aconteça. Tá bom. Logo, na sequência, a gente precisa também que o botão de Delete esteja na tela. Só que, novamente, lembrando que a gente pode vir aqui nos componentes. E a gente vai vir aqui na Cast Members Table. E aqui eu tenho as minhas colunas. E dentro aqui eu tenho o meu IconButton com o meu DataTestID de DeleteButton. Ele vai aparecer várias vezes. Então, por conta que ele vai aparecer várias vezes na tela, a gente vai tratar ele de uma forma um pouco diferente. A gente tem que usar o Screen.GetAllByTestID. Então, a gente vai vir aqui e dizer que o meu botão, o meu DeleteButton, vai ser, na verdade, Screen.GetAll.

**[04:24]** E a gente vai pegar o elemento 0. O elemento 0 porque ele vai ser o primeiro item nesse array. Então, a gente vai pegar o primeiro botão de Delete que aparecer na tela. Então, é por isso que a gente faz dessa forma. É por isso que a gente organiza dessa maneira. Com isso, a gente vai vir aqui e agora a gente vai dar um click. Então, eu vou ter um FireEvent. Perfeito. Vou clicar nesse botão. Então, eu vou estar ali deletando o usuário. E, por último, eu quero que a minha mensagem apareça corretamente. Então, a gente vai vir aqui e vai esperar que a mensagem apareça de forma correta.

**[05:11]** A gente vai ter aqui o nosso Screen.GetByTextCastMemberDeleted. E eu espero que essa mensagem esteja no documento. Para que isso seja verdade, para que a gente não fique só testando aqui sem uma base, a gente precisa também modificar o nosso handler. Porque o nosso handler agora tem que se preparar para o caso de delete. Então, eu vou fazer o seguinte. Primeiro, eu vou colocar aqui um caso. Vou simplesmente colocar um... Deixa eu até desabilitar aqui por enquanto para não atrapalhar a gente. A gente vai ter um REST.DELETE.

**[05:56]** E a gente vai ter aqui dentro desse DELETE o nosso Base URL. Eu não sei ainda qual é o Cast Member ID, por isso que ele vai deixar ali por enquanto. E aqui a gente só vai retornar um status, por exemplo, de 200. Ou, como é uma deleção, a gente pode retornar ali o 204. Vou colocar um underline aqui. Questão de convenção. E agora a gente pode testar. Esse ID aqui não é o ID de fato do elemento, mas como eu não sei, uma das coisas que eu posso vir aqui fazer é rodar esse teste. Ver qual elemento que ele está me requisitando. Vai ser o mesmo ID do mock que a gente está criando. Então aqui ele vai dar um errinho. Ele vai dizer que... Deixa eu vir aqui. Eu tenho que, de fato, esperar que esse teste resolva.

**[06:41]** E... Deixa eu vir aqui. Pronto, exato. Então, eu preciso que quando eu efetuar a minha deleção, ele me retorne qual é o ID que ele vai estar procurando. Então vamos vir aqui, rapidamente. Então o que a gente pode fazer aqui é vir aqui e deletar esse ID pra ver qual é o ID que está sendo chamado. Então eu vou vir aqui. E olha só, ele deu erro. E ele está dizendo que o ID que está sendo requisitado nesse caso vai ser o mesmo ID que está vindo aqui do response. Então se eu der um find aqui, vocês vão ver que ele vai estar apontando pro mesmo ID. Pra deixar mais fácil, eu posso vir aqui e simplesmente colocar esse ID aqui. Agora sim, ele vai estar requisitando exatamente esse usuário.

**[07:26]** E ao fazer isso, eu vou vir aqui. E eu vou esperar que o meu teste passe de acordo. Perfeito, vamos analisar agora como é que está o nosso coverage. Agora que a gente fez a tratativa aqui da parte de deleção. A gente já tem 85% do nosso componente sendo testado. O que a gente precisa agora é fazer aquela variante de erro. E aí a gente, com a tratativa de erro, a gente já consegue mais ou menos finalizar o modo. Se a gente vier aqui e olhar agora como é que está a nossa cobertura no geral, nossa cobertura está muito boa. A gente tem basicamente quase todos os statements aqui sendo testados, que é o mais importante, na minha opinião. E aí com isso, a gente consegue sim, de fato, tratar esses elementos e ter uma boa cobertura de teste.

**[08:17]** E aí, no final, a gente pode até olhar como é que está a nossa aplicação como um todo. Mas, por enquanto, a gente vai simplesmente continuar focando aqui no que está faltando. E a gente vai depois fazer a parte da tratativa de erro aqui no quesito da deleção, beleza? Então é isso, pessoal. Espero que você tenha gostado dessa aula. Se você ficou com alguma dúvida, por favor, não deixe de mandar a sua dúvida. Ela é muito importante para mim, ela é muito importante para você. Eu fico muito feliz de responder vocês. É muito importante o feedback para saber dos andamentos das aulas, se vocês estão conseguindo acompanhar, se está tudo sendo certinho. Manda para mim, me adiciona em todas as redes sociais, é vitormlnk em todas elas, está certo?

**[09:02]** Você vai me achar, só tem eu, não tem erro. E não esquece de mandar lá todas as dúvidas que você tem para que a gente possa dar a atenção necessária para todos vocês. Eu sempre fico feliz quando eu vejo dúvidas ali no fórum, tem algumas que a gente já está respondendo. E o feedback de vocês conta bastante, né? Essa parte inteira de teste aqui já foi adicionada, baseada no feedback de vocês. Então não esquece de mandar lá, eu vou ficar muito feliz, tá bom? Então é isso, pessoal. Eu vou ficando por aqui. Mas eu vejo você na próxima. Até mais.

---

← [Testes cast list page change](../m04-cast-members/f332-m04-a38-testes-cast-list-page-change.md) · [Testes cast delete error](../m04-cast-members/f332-m04-a40-testes-cast-delete-error.md) →
