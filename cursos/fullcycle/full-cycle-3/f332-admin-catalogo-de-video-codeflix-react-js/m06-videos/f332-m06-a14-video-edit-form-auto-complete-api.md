---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Videos"
aula: 14
titulo: "Video Edit Form Auto Complete API"
duracao: "10:39"
status: transcrita
conteudo_id: 10173
video_id: "ed165aa1-a8b7-4785-bea3-05a2d377ecab"
temas: []
---

# Video Edit Form Auto Complete API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Videos](f332-m06-videos.md)

← [Video Edit Form Auto Complete Refactor Parte 2](../m06-videos/f332-m06-a13-video-edit-form-auto-complete-refactor-parte-2.md) · [Video Edit Form Radio Group](../m06-videos/f332-m06-a15-video-edit-form-radio-group.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Pra você que me conhece, pra você que não me conhece, prazer, meu nome é Vitor Alencar, sou engenheiro de software com mais de 10 anos de experiência, atualmente trabalhando e morando aqui em Berlim, na Alemanha. E galera, vamos dar continuidade hoje ao nosso conteúdo. A gente está aqui fazendo a parte de formulário, a parte do vídeo, especificamente na página de edição. Então a gente está aproveitando ali na última aula, como vocês viram, a gente generalizou um dos componentes pra facilitar o teste, pra deixar o componente mais à toa, pra facilitar aqui a nossa arquitetura. E aí agora a gente vai pegar tudo o que a gente já fez até então e a gente vai conectar com a API. O meu objetivo agora nessa aula é a gente trazer o nosso Slice do Edit, conectar com os campos que estão faltando, porque os campos do formário em si, a maioria deles já está conectado com a API, mas esses campos de categoria, de Cast Members, vem e a gente precisa consumir eles pra que eu possa popular eles do outro lado.

**[01:00]** Então a gente vai fazer isso adicionando esses Requests no nosso Slice, né, pra deixar ali o nosso módulo make.atog também. E aí, a partir daí, o nosso objetivo é que agora eu consiga popular eles com os dados que vem da API. Beleza? Então vem aqui comigo e vamos aqui coadar pra que a gente possa chegar nos nossos resultados. Deixa eu vir aqui e mudar minha câmera. Olha só. Então a gente parou aqui na última aula, a gente já generalizou o nosso componente, ficou bem mais fácil, né, a gente consegue atribuir aqui mais informações no nosso componente, no nosso Cursor Component, né, que a gente acabou de criar. Uma das coisas interessantes agora, como o nosso Options já está esperando aqui um array vazio, caso ele não exista, eu posso simplesmente facilitar a minha vida ainda mais e remover eles aqui no meu formulário.

**[01:47]** Então eu vou começar fazendo isso e agora eu vou voltar aqui pra minha página de Edit e o nosso objetivo é trazer essa conexão, trazer esses dados aqui pro nosso formulário. Então agora o que eu vou fazer, eu vou querer trazer, como eu tô trazendo aqui no nosso GetVideoQuery e outros tipos de dados, já conectando com o nosso State, com o nosso Slice. Então vou vir aqui no nosso Slice e aí agora aqui a gente vai criar algumas funções. Então eu vou criar Function GetAllCategories e aí a gente vai ter o nosso endpoint, né, passando por catégorias.

**[02:32]** Aqui a gente tem o nosso All e eu vou colocar aqui como True. Então o que a gente vai fazer aqui, a gente tá retornando uma URL que vai lá na nossa API, lá em Categories, e tá passando como queryString o valor que eu vou retornar pra todo mundo. Vamos testar se isso tá funcionando. Então aqui embaixo eu vou fazer o seguinte, eu vou ter o GetAllCategories e a gente vai ter aqui alguns modificações. A primeira é que esse Results aqui, ele tem que vir de categoria. Então quando eu estiver importando ele, eu tenho que importar de categoria também. Aqui a gente vai fazer o seguinte, eu vou dar o import. A gente vai importar ele de CategoryResults, tá, e aí eu vou vir aqui e a gente só vai verificar se o nosso Category, tá, exato, a gente tem aqui Result e Results.

**[03:44]** Então como a gente tá recebendo todas as categorias, a gente vai importar esse daqui, esse tipo, né, daqui. E aí, aqui dentro da nossa query, a gente vai utilizar isso como resposta. Com isso, já deve ser possível vir aqui e agora a gente ter esse GetAllCategories query dentro do meu Slice. E eu vou fazer isso aqui. Agora a gente vai simplesmente utilizar esse Hook, Data, Categories, e a gente vai ter esse fetinho aqui. E eu vou ter o GetAll, a gente vai importar.

**[04:35]** E aí, o que eu não vou nem precisar, na verdade, do nosso SliceFetch nesse caso. A gente tem aqui o nosso Categories. E agora eu posso vir aqui dentro do nosso formulário e dizer que eu vou ter Categories.Data. Vamos salvar, e aí eu vou vir aqui. E aí, dentro de Categories agora, no nosso formulário, a gente pode simplesmente vir aqui e tentar conectar o form que a gente tem com o resultado que a gente tá vendo aqui. E aí, o que a gente pode fazer, deixa eu vir aqui agora.

**[05:21]** Opa, nosso request deu errado, deixa eu ver o porquê. Ah, ele fez vídeo barra Categories. Vamos corrigir isso no nosso Slice. Delete aqui esse endpoint. E olha só, passando essa informação agora pra dentro do meu formulário, se eu vier aqui eu tenho acesso a todas as categorias. O que é exatamente o que eu quero. Então eu posso vir aqui e deletar elas. E aí, eu tenho acesso exatamente a todas as categorias que estão vindo na nossa API. E eu tenho um autocomplete. Então, se eu vier aqui, eu posso simplesmente adicionar ou remover essas informações. E aí, agora o que a gente pode fazer, a gente pode repetir esse processo para os outros elementos que a gente vai ter no nosso formulário. Então, no nosso caso, a gente vai ter Function.GetAllGenders.

**[06:11]** E a gente vai ter Function.GetAllCastMembers. Seguindo o mesmo padrão. Então, aqui, o que nós vamos fazer, no caso, é alterar o nosso GetAllGenders. E aí, da mesma forma que a gente fez com o Categories, a gente vai fazer com o Genders. E aí, vamos corrigir só o endereço do nosso importe. Então, a gente tem aqui Genders. E aí, dentro de Genders, eu acho que a gente está utilizando uma nomenclatura um pouco diferente. Eu vou utilizar Genders aqui.

**[06:56]** E aí, a gente vai ter a mesma tipagem aqui para os nossos CastMembers. Então, para os nossos CastMembers, eu vou fazer essa mesma coisa. Eu vou fazer essa mesma coisa. E agora, a gente vai ter CategoryResults. E aqui, GenderResults. E, por último, nós vamos ter o nosso CastMembersResults. Agora, a gente vai trazer todos os hooks que estão faltando. E, no formulário, a gente vai ter o mesmo comportamento aqui. Onde a gente vai ter DataGenders e CastMembers. Então, vamos importar aqui os hooks.

**[07:42]** UseGetAllGenderSquare. UseGetAllCastMembersSquare. E não se preocupe de a gente estar repetindo alguns hooks aqui. A ideia é que a gente vai fazer um refactor trazendo eles próximos da entidade de cada um. Adicionando um hook a mais que a gente pode importar e consumir. Por enquanto, o nosso objetivo é finalizar o CRUD para depois a gente passar ali a limpa com todos os outros formulários. Então, aqui agora, a gente vai simplesmente popular a nossa lista. Vou salvar. E aí, agora, dentro do nosso formulário. Deixa eu ver aqui o que ele está reclamando. Ah, ele está reclamando que CastMembers não está assinado no tipo correto.

**[08:31]** Eu vou comentar ali só um pouquinho agora para ver se o gênero funcionou. Então, olha só o gênero aqui está funcionando. Deve ter alguma coisa diferente aqui no nosso CastMembers. Vamos verificar o que deve estar acontecendo. Então, a gente tem aqui Results. Nós temos GetAllCategories. UseGetAllCastMembersSquare. É isso aí. Agora, acredito que o nosso resultado aqui vai ser correto. Deixa eu olhar. Ele está reclamando do meu dado. Deixa eu ver o que pode estar errado nesse dado aqui. Beleza, provavelmente é o nosso tipo que está errado aqui. Então, eu vou vir aqui.

**[09:17]** E, exatamente, o nosso CastMembersResults. Ele está apontando para um CastMember só. A gente quer, na verdade, Results aqui. E aqui, nós queremos CastMembers para deixar correto. Vou alterar o tipo aqui. Isso já deve corrigir o nosso type aqui no formulário. Vamos ver aqui na nossa página. E, perfeito. Se eu vir aqui, agora eu tenho acesso a todos os CastMembers. Eu tenho o autocomplete. E, caso eu queira, eu posso deletar com o meu backspace. Ou, ele já lida quando eu tento adicionar algo que já está adicionado na minha lista. Ele não vai aplicar. Ou, ele simplesmente já vai me mostrar selecionado. E, se eu clicar, ele vai me selecionar.

**[10:03]** Com isso, o nosso formulário já fica bem mais completo. Então, é isso, galera. Eu espero que vocês tenham gostado. Me fala aqui a sua opinião. Me deixa nos comentários o que você está achando. Se você está gostando do curso. Se está sendo legal. Se você está conseguindo aprender. É muito importante que você envie a sua dúvida. Que você me diga e me dê seu feedback. Eu fico muito feliz com a presença de vocês nas minhas redes sociais. Então, vai lá e me adiciona. É vitormlnk em todas elas. Não tem erro. O link é de Instagram, GitHub. Todas elas você vai encontrar com o mesmo rendo. Eu vou ficando por aqui. E a gente se vê no próximo. Até mais.

---

← [Video Edit Form Auto Complete Refactor Parte 2](../m06-videos/f332-m06-a13-video-edit-form-auto-complete-refactor-parte-2.md) · [Video Edit Form Radio Group](../m06-videos/f332-m06-a15-video-edit-form-radio-group.md) →
