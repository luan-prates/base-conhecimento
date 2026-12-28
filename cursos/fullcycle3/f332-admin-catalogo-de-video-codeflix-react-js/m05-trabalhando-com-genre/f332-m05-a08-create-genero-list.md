---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Trabalhando com Genre"
aula: 8
titulo: "Create Genero List"
duracao: "13:12"
status: transcrita
conteudo_id: 9856
video_id: "c22e96da-411d-4129-ad47-4cf2ea0669db"
temas: []
---

# Create Genero List

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Trabalhando com Genre](f332-m05-trabalhando-com-genre.md)

← [Edit Genero Slice](../m05-trabalhando-com-genre/f332-m05-a07-edit-genero-slice.md) · [Create Genero List Slice](../m05-trabalhando-com-genre/f332-m05-a09-create-genero-list-slice.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Pra você que me conhece, pra você que não me conhece, prazer, meu número é Vitor Alencar, sou engenheiro de software com mais de 10 anos de experiência. Atualmente trabalhando e morando aqui em Berlim, na Alemanha. E galera, vamos aqui continuar com o nosso projeto do Codeflix. A gente fez a criação de gênero e a edição de gênero, agora a gente precisa fazer a deleção e a listagem dos gêneros, tá bom? Então, vem aqui comigo, a gente vai modificar algumas coisas, a gente vai trabalhar mais uma vez nos nossos likes, a gente vai trabalhar mais uma vez nos nossos componentes, e com base nisso a gente vai estar criando o que está faltando, antes da gente partir para os testes e deixar tudo rodando maravilhosamente bem, beleza?

**[00:46]** Então vem aqui comigo que a gente vai dar continuidade agora. Olha só, a gente fez o edit e o que eu vou fazer aqui é a gente vai criar agora a nossa listagem. Então aqui a gente vai ter o gênero list, vou já começar criando ele aqui dentro do nosso gênero, tá? Então vou vir aqui, vou colocar ele .tsx, vou dar um create Functional Component, a gente vai deletar aqui tudo que for de default, tá? Não gosto de exportar default, deixa as coisas ficarem um pouco difíceis de testar. Vou colocar aqui um h1 só para a gente ter um olá, olá mundo, e aqui a gente vai fazer o nosso import agora.

**[01:32]** Então gênero list, agora a gente vai importar ela dentro da nossa feature para testar se está tudo ok. Olha só, vou salvar aqui, e agora a gente já tem um elemento sendo mapeado de forma correta. Logo após, o que a gente vai precisar fazer é alterar a UI para que a nossa UI fique de forma correta, a gente tem aquela tabela, aquela lista, né? E aí para isso agora o que a gente vai precisar fazer aqui é... a gente precisa tratar como a gente estava tratando nos outros elementos, então eu vou ter que importar logo o meu botão e o meu box. Vai ser igual das outras páginas que a gente estava trabalhando, então vai ser algo mais ou menos assim, eu vou começar fazendo os imports de botão e do meu link.

**[02:33]** O meu link vai vir do react-router-dom. Vou salvar aqui e vou ver o que está acontecendo. Aqui a nossa página está criada de forma correta. O que a gente vai ter aqui dentro, agora, é o nosso tabela. Então vou ter aqui... Table. Então vou ter a tabela de gêneros. E aqui a gente pode marcar mais ou menos como ela vai funcionar, então a gente tem aqui o nosso General Table. Dentro dela eu vou ter o nosso data, que vai ser igual a data, eu vou ter o isFetch, eu vou ter o perPage, eu vou ter também roles perPage.

**[03:24]** Vou tirar esse Options aqui, não quero esse Options agora não. A gente vai ter aqui o nosso handleDelete, a gente vai ter o handlePageChange, handlePageSizeChange, a gente vai ter handleFilterChange. Boa, boa, boa. E, por último, a gente vai ter também aqui o nosso handlePageSizeChange. Boa. Eu vou ter o... Vou ter aqui o handlePageSizeChange.

**[04:11]** Inclusive, eu vou fazer o seguinte, vou fazer melhor, vou copiar aqui do que a gente já tem, e eu vou ordenar pra deixar ele mais organizado. Beleza, beleza. É isso. Perfeito, perfeitamente. Agora, a gente precisa, de fato, criar esse elemento. Então, eu vou vir aqui, e dentro de componentes, a gente vai criar um novo componente aqui, a gente vai chamar de... A gente vai chamar ele de GenderTable. Boa. E aí, agora o que a gente vai fazer é... Vou exportar aqui a minha função, vou ter uma função no GenderTable, a gente já sabe que ela vai receber alguns elementos.

**[05:02]** E aqui, dentro dela, a gente pode dizer que, por enquanto, eu vou simplesmente marcar o que a gente vai estar fazendo. Eu sei que a gente vai puxar tudo que já estava ali. Então, eu vou trazer esses elementos pra cá. O nosso data, perpage, filters e tudo mais. E eu vou criar o nosso type. Então, aqui dentro do nosso type props, eu vou colocar tudo que eu preciso pra definir o meu tipo. Então, aqui eu vou ter um gênero, ou posso ter também um undefined. Então, pra isso, agora eu vou ter que vir aqui e importar o tipo de gênero. Eu vou ter também o nosso perpage. Perpage vai ser um número. Eu vou ter o nosso sfetch.

**[05:51]** Vai ser booleano. Eu vou ter o rows. Perpage vai ser um número também. E aqui a gente vai ter os nossos handlers. Aqui, inclusive, é data. Aqui a gente vai ter o nosso handleOnPageChange. A gente vai ter o nosso handleOnPageFilesChange. A gente vai ter o handleOnFilterChange. A gente vai ter o nosso handleDelete também. Todas elas vão ser funções que vão retornar alguma coisa. E a única diferença é que o nosso filterChange, ele tem o tipo do filter do GridFilterModel. Vai ser importante a gente lembrar, porque isso vai ser preciso a gente trabalhar.

**[06:42]** Fora isso, tá tudo certinho. O que a gente vai fazer agora é criar os nossos elementos. A primeira coisa, lembrar, eu vou copiar aqui da nossa tabela antiga. A gente tem o elemento aqui do toolbar, porque o mais importante é que a gente tem uma mega dataGrid pra trazer do outro componente. Então, eu vou já importar aqui do mesmo jeito que a gente tinha feito na última vez. A gente vai ter esse componentezão aqui. A gente precisa trazer esses imports pra cá. Primeira coisa, a gente vai importar o nosso box. Eu vou importar o nosso dataGrid do dataGridX. A gente vai ter que criar rows, columns e component props. Então, vamos fazer isso. Começar com component props.

**[07:27]** Component props vai ser exatamente igual. Vou copiar ele também. A gente vai poder reutilizar muita coisa. E o que vai ser um pouquinho diferente é a questão das nossas colunas. Então, eu vou definir aqui columns. E dentro de columns, eu vou dizer que ela vai ser do grid. E aqui a gente vai ter uma rede de objetos. Então, o primeiro vai ser o nosso name. E aqui eu vou colocar o renderNameCell pra gente tratar a renderização do nome. E eu vou fazer essa função aqui. Então, eu vou ter uma função chamada renderNameCell. E essa função vai ser igual à função que a gente tinha ali dentro das outras tabelas.

**[08:16]** Que ela simplesmente vai ter um link. E o link vai apontar para o botão de edição. Então, a gente já tem mais ou menos essa função preparada. Eu vou importar aqui o nosso link. Do ReactorRouterDom. Aqui a gente está dizendo que o tool vai ser o GenerousEdit. E eu vou importar o tipo de tipografia também. Com isso, a gente já tem uma renderização. Eu vou importar ali também a nossa função de mapping. Então, aqui a gente tem as nossas rows e as nossas row counts. Eu tenho que criar essa função agora mapDataToGridRows que a gente tinha criado. E que a gente vai simplesmente copiar e colar e fazer a mudança de nomes. Pra vocês verem que agora fica muito mais confortável pra gente ficar trabalhando com esses elementos.

**[09:04]** Porque a gente já tem o know-how. A gente já sabe de como fazer as coisas. Então, eu vou importar aqui os nossos tipos. E vou criar a nossa função aqui. Vou colocar essa função aqui. A gente vai fazer o nosso map. E eu vou importar do tipo Generous primeiro. Agora, a gente já está fazendo aqui. Já está trazendo data, gêneros. E a gente está mapeando ID, nome e categorias. Isso é o que a gente vai querer apresentar. Dito isso, a gente vai precisar também ter essas colunas dentro aqui do nosso mapeamento. Então, a gente tem aqui como segunda coluna. A gente vai ter o nosso ID.

**[09:49]** Então, eu vou fazer aqui. Vou trazer o nosso ID pra cá. Como actions, tá? Beleza. E aí eu tenho a função de renderizar esse action cell aqui. A gente vai copiar igual como está no outro. A gente tem o IconButton. DeleteIcon. Esse DeleteIcon está vindo do nosso ViewIcons aqui. Vou trazer ele pra cá. E, basicamente, o que está faltando agora é o nosso GridToBar.

**[10:37]** Então, eu vou vir aqui e a gente vai adicionar o nosso GridToBar. O nosso import. Ele está vindo do DataGrid. Então, eu vim aqui e vou adicionar manualmente. Beleza. O que está faltando? Boa. Vamos ver o que está faltando aqui. A gente precisa passar essas props pro nosso componente. E, a gente precisa tratar aqui o nosso RowsPerPage.

**[11:25]** Então, ele está reclamando aqui das opções do RowsPerPage. A gente vai tratar elas agora. Então, a gente, na verdade, não vai passar um número pra ela. Vai ser um array de números. Vai ser um NumberArray. E essa é opcional. Essa própria aqui é opcional. Com isso, a única coisa que está faltando aqui é o nosso Meta. A gente tem o nosso Data aqui passando pra esse elemento. E, como ele pode ser ou não visível, a gente precisa também tratar o nosso Meta. Então, olha só. Ele está reclamando que essa propriedade Meta não existe em gênero. Então, deixa eu dar uma olhadinha aqui.

**[12:10]** Porque, na verdade, esse tipo está errado. É de gênero. A gente vai ter um Array. Então, vamos fazer o seguinte. A gente vai trazer ele pra cá. Não vou precisar copiar. Copiar só um. E, agora, a nossa tabela está quase pronta. Beleza? Então, é isso, galera. A gente vai ficando por aqui pra essa aula não ficar muito extensa. A gente já terminou de mapear a nossa tabela. A gente, daqui a pouquinho, vai ver como é que ela está, de fato, no mundo real. E... Vou trocar aqui de câmera. E a gente já tem tudo que a gente precisa pra dar continuidade, passar pra próxima aula e, de fato, fazer a implementação agora da listagem e conectar com os dados da API. Beleza? Então, galera, se ficou alguma dúvida, não deixe de me mandar.

**[12:55]** A dúvida é muito importante pra mim, é muito importante pra você. Vou ficar mega feliz de responder todos vocês. Me adicione em todas as redes sociais. Não tem erro, só tem eu. Vou ficar mega feliz com o seu feedback. Eu vou ficando por aqui e vejo você no próximo. Até mais.

---

← [Edit Genero Slice](../m05-trabalhando-com-genre/f332-m05-a07-edit-genero-slice.md) · [Create Genero List Slice](../m05-trabalhando-com-genre/f332-m05-a09-create-genero-list-slice.md) →
