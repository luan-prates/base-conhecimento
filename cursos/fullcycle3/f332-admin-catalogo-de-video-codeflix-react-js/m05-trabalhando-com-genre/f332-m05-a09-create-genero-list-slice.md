---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Trabalhando com Genre"
aula: 9
titulo: "Create Genero List Slice"
duracao: "13:41"
status: transcrita
conteudo_id: 9857
video_id: "f7d326e9-ffee-42b6-aef6-6911879aed3e"
temas: []
---

# Create Genero List Slice

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Trabalhando com Genre](f332-m05-trabalhando-com-genre.md)

← [Create Genero List](../m05-trabalhando-com-genre/f332-m05-a08-create-genero-list.md) · [Teste Gênero Tabela](../m05-trabalhando-com-genre/f332-m05-a10-teste-genero-tabela.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma aula. Galera, vamos dar continuidade, né? A nossa criação, a gente está aqui na parte de listagem de gêneros, já quase finalizando o nosso CRUD, a gente vai conectar agora com os dados da API e vai dar continuidade pra gente passar pra parte de testes, belezinha? Então, antes da gente começar, porque eu pulei essa parte, é muito importante, deixa eu me apresentar. Pra você que me conhece e pra você que não me conhece, prazer, meu nome é Victor Lenkar, sou engenheiro de software, mais de 10 anos de experiência, atualmente trabalhando e morando aqui em Berlim, na Alemanha, e agora que todo mundo se conhece e agora que você já está aqui, vamos dar continuidade, beleza? Então, vem aqui comigo. Olha só, pessoal, a gente parou aqui na última aula, onde a gente fez todo o tratamento da nossa tabela, a gente não viu ainda como a tabela vai ficar no mundo real, porque a gente precisa agora conectar a nossa listagem com os dados.

**[00:59]** Então, vamos aqui, dentro do nosso Slice, fazer as chamadas, criar os hooks que estão faltando, tá bom? Então, dentro do nosso Slice, a gente vai ter o nosso Delete e a nossa listagem. Então, vamos criar a nossa função aqui, de getFunction e a getGenders. A gente vai receber como parâmetro aqui as opções, então a gente tem o page, isso vai ser exatamente igual a função que a gente tinha anteriormente, a gente tem page per page e search, como parâmetros, tá bom? E aqui dentro, a gente vai simplesmente fazer a destruturação desses parâmetros, tá?

**[01:50]** Enquanto é que eu vou pegar todo mundo que está isActiveTrue e, no final, a gente vai retornar o nosso parça desses parâmetros, tá? Eu posso até retornar aqui, remover essa linha, pra gente não precisar se preocupar. E aí, a gente vai trazer todos os gêneros. Não só isso, a gente também precisa fazer a parte de deleção. Então, a gente vai criar essa função aqui agora. Hoje está difícil de usar a function. Então, a gente vai ter o deleteGenderMutation, onde a gente vai receber um id e a gente vai retornar o delete passando aqui como opção delete, tá certo? A gente só tem um objeto com o nosso endpoint apontando pro id que a gente vai passar pra essa função. Dito isso, lindo maravilhoso, a gente vai vir aqui agora criar esses dois chamados API. Vou invalidar minhas tags, vou trazer isso pra dentro do meu. E a gente vai trazer a parte de getGêneros. A gente dá o get nos todos os gêneros. Então, agora eu vou vir aqui, confiar, tudo certo, lindo maravilhoso.

**[03:21]** Vou importar os nossos hooks. Aqui a gente tem o nosso useGetGênerosQuery e a gente tem o nosso useDeleteGêneroMutation. Beleza, o que a gente tem aqui agora são só alguns hooks em lazy mode. A gente não vai precisar deles agora, nesse momento. Então, o nosso slides tá feito 100%. Beleza? Com isso, dado que a gente já tem todos os slides prontos, a gente vai vir aqui agora na parte de listagem e a gente vai tratar todos esses dados, todas as chamadas da API aqui dentro. Então, primeira coisa, a gente vai trazer o nosso EnqueueSnackBar, como sempre, pra gente trazer os nossos alertas. Como segunda opção, eu sempre gosto de trazer as nossas options. Então, a gente vai ter aqui options e vai ter o setOptions. E como valor inicial, eu gosto que a gente, não vou precisar passar nada pra esse carinha aqui, que a gente vai inferir o valor desse useState, que eu vou importar, do meu valor inicial. Então, meu valor inicial, a gente tem o nosso número de páginas, as opções por páginas e as opções de search. Eu vou fazer o importe aqui do nosso useSnackBar também.

**[04:45]** Logo em seguida, a gente vai trazer o nosso getGeneralQuery passando essas options. Então, aqui, a gente vai ter o nosso, a nossa função, então, const data, e eu vou ter aqui o nosso status, eu vou chamar de Sfetching e eu vou ter o erro também. Então, a gente vai ter useGetGeneralQuery passando os options e aqui eu vou trazer esses options pra cá. Beleza, lindo, maravilhoso. Aí, então, a gente tem o nosso delete agora pra fazer. Então, a gente já trouxe ele pra cá, eu vou vir aqui e já tem o nosso deleteGener. Mesma coisa, a gente vai ter o deleteGener aqui e eu vou ter o status, vou chamar deleteStatus.

**[05:45]** A gente vai referir ele como a mutation aqui, então, eu vou importar ela também. E aí, a gente já tá quase lá, já tá quase tudo pronto. O que eu preciso fazer agora é criar os meus handlers, né? Os meus handlers é fácil, a gente já fez isso várias vezes, a gente vai ter o nosso onPageChange passando o state e alterando o state, a gente vai ter o nosso randomPageSizeChange, mesma coisa, a gente vai ter o filterChange. O nosso filter, lembrando, ele é um pouquinho diferente, a gente precisa verificar se tem alguma opção no model e se sim a gente muda ela ou não. Então, olha só. Beleza, então, a gente tem o nosso filterModel, a gente vai precisar trazer ele aqui pra cá, então, eu tenho o nosso filterModel.

**[06:36]** E aqui eu tenho o nosso grid, preciso importar o nosso gridFilterModel. Beleza, agora a gente faz o nosso delete, a gente vai dar uma asyncFunction, delete, vou chamar handleDeleteGener, a gente vai passar um id e eu vou simplesmente dar um await. No meu deleteGener, passando o id como objeto, depois a gente vai ter o nosso userEffect, vou ter que importar o userEffect. Dentro do nosso userEffect, a gente vai ter o caso de sucesso e de erro.

**[07:33]** Vou deixar aqui o compilate completado, agora a gente corrige o que foi feito. Então, aqui a gente vai ter se caso eu tiver o meu erro, então, vou dizer que simplesmente nada foi deletado e caso tiver sucesso, a gente simplesmente vai passar, na verdade, o contrário. Então, eu vou vir aqui, agora, trazer o sucesso aqui pra cima. E aqui a gente vai ter o nosso EnqueueSnackBar com o nosso GenuDeletedSuccessfully. E, antes de a gente terminar, a gente tem aqui o nosso, se tiver algum erro, a gente precisa retornar isso também.

**[08:20]** If erro, a gente precisa retornar algo. Então, eu vou dar simplesmente aqui um retorno na tipografia, num typography, dizendo que ocorreu um erro ao tentar carregar os gêneros e aí a gente importa não ter esse componente. E agora, a única coisa que a gente precisa fazer é corrigir o nosso data. E o nosso data, ele não está apontando para o valor correto, ele está reclamando aqui. Então, vamos ver o que pode estar dando errado aqui. Vamos ver o que ele está me dizendo. Então, simplesmente ele está reclamando que data, vamos ver aqui. Então, ele está dizendo que não é do tipo gêneros ou undefined.

**[09:11]** Então, olha só, esse gêneros aqui, cadê? A gente tem uma opção, esse retorno, ele está vindo como results. Então, provavelmente aqui dentro da minha tabela tem alguma coisa errada, a gente pode chamar de results. Vindo do meu gêneros, vamos ver aqui, chamar de results dentro do meu tipo. E eu não vou trazer de categoria, esse port está errado inclusive. A gente vai trazer de gêneros. Então, aqui ele vai trazer como results, e na verdade aqui ele está me dizendo que vai ser de gêneros.

**[10:04]** Correto? Acho que sim. Pode voltar aqui. Acho que estava certo e a gente voltou para o que estava errado. Então, a gente tem aqui o nosso tipo de gênero. Ele está reclamando aqui, duas coisinhas, vamos corrigir esse erro e a gente finaliza. Show de bola, então a gente vai vir aqui e corrigir isso. E o problema está no nosso slice, então a gente vai vir aqui no nosso slice de gênero e corrigir no lugar de results, é gêneros.

**[10:52]** Então, a gente vai trazer o tipo correto, vou salvar e agora quase tudo deve estar pronto. A gente vai vir aqui, está um tipo errado aqui na tabela, eu acho que simplesmente a gente tem o nosso handle delete agora. Está dizendo que o tipo não está correto, então vamos corrigir isso aqui também. Vamos ver qual é o tipo que está vindo aqui do nosso handle delete. Então, a gente tem o promise e é isso que a gente precisa passar aqui para a nossa tabela. De fato, ela precisa de um id como string e o resto é void, vamos ver o que tem aqui na nossa tabela. Deixa eu ver aqui. Ah, beleza, então vou atualizar aqui o nosso handle delete. Nós temos o handle delete aqui também e parece que a nossa tabela aqui está tudo funcionando.

**[11:45]** Vamos ver aqui no mundo real, olha só, a gente trouxe todos esses elementos para cá. Deixa eu ajeitar aqui o meu zoom, está meio ruinzinho. E uma das coisas que a gente pode estar fazendo, ou melhoria, eu posso até adicionar mais colunas. Mas o que a gente precisa testar agora é que a minha filtragem funciona, então vou colocar terror. E olha só, eu tenho aqui a minha categoria, no caso meu gênero. Eu posso vir aqui e modificar o número de elementos por página, eu posso mudar de página. Então se eu vir aqui, olha só, eu tenho uma página trazendo os itens.

**[12:33]** Então eu vou vir aqui e voltar 10 itens por página, vou vir para a página 2. Vou vir para a página 2, página 3, tudo certinho. E vamos clicar aqui no botão de deletação para ver o que vai acontecer. O gênero foi deletado com sucesso. Perfeito, é isso, a gente encerra o nosso CRUD aqui. E agora, recapitulando, a gente conseguiu terminar o create, update, edit, delete. Para gênero, o próximo passo a gente trata dos tests, beleza? Então galera, finalizando aqui a nossa criação dos nossos formulários. A gente já tem tudo o que a gente precisa para o nosso CRUD. O próximo passo que a gente vai fazer é testar todos esses elementos.

**[13:20]** E aí a gente parte para o próximo item ali na nossa lista de entidades para que a gente tenha continuidade. Eu espero muito que você tenha curtido essa aula. Se ficou alguma dúvida, me manda essa dúvida por favor. Me adicione em todas as redes sociais, é vitormlnk em todas elas. Eu vou ficando por aqui, eu vejo você no próximo. Tchau, tchau.

---

← [Create Genero List](../m05-trabalhando-com-genre/f332-m05-a08-create-genero-list.md) · [Teste Gênero Tabela](../m05-trabalhando-com-genre/f332-m05-a10-teste-genero-tabela.md) →
