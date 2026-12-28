---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Trabalhando com Genre"
aula: 1
titulo: "Create Genero"
duracao: "09:56"
status: transcrita
conteudo_id: 9849
video_id: "5963d7d1-0d85-41da-8f18-8c662902be02"
temas: []
---

# Create Genero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Trabalhando com Genre](f332-m05-trabalhando-com-genre.md)

← [Testes cast delete error](../m04-cast-members/f332-m04-a40-testes-cast-delete-error.md) · [Create Genero form](../m05-trabalhando-com-genre/f332-m05-a02-create-genero-form.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem. Eu estou muito bem. Sejam muito bem-vindos, sejam muito bem-vindas a mais uma aula. E galera, hoje a gente vai começar um novo modo, né? A gente vai começar agora a trabalhar com cadastro de gêneros. A gente percorreu ali categoria, membro de elenco e a gente vai fazer a mesma coisa agora para os gêneros. A diferença é que os gêneros, na verdade, eles tem uma dependência ali porque um gênero, ele contém categorias. Então se você já fez a API, você vai saber que a gente sempre dentro de gêneros, a gente tem algumas categorias. E agora a gente vai replicar isso no modo aqui, que a gente vai trazer tudo isso para o nosso micro front-end. E a gente vai continuar fazendo a mesma questão lá do CRUD para que a gente possa dar continuidade, beleza?

**[00:48]** Então, sem demorar muito, vamos aqui que eu vou mostrar para vocês. Esse está sendo o resultado da minha API, tá? Deixa eu vir aqui. E como a gente conversou, a gente vindo aqui em api.gêneros, a gente vai ter o nome do gênero, o ID, se ele está ativo, a data de criação, as categorias que compõem esse gênero, né? E tudo isso mais a nossa paginação, entre outras coisas, tá bom? Então, beleza, vamos dar uma olhada aqui como está a nossa aplicação do CodeFlix. E o que eu quero fazer agora, a gente vai ter que criar uma nova página, novo CRUD, agora para gêneros, beleza? Então vamos começar aqui, sem mais delongas, eu vou vir aqui dentro da nossa aplicação, tá?

**[01:34]** Vou fechar tudo que eu tenho aberto aqui. Eu vou fechar aqui também. Beleza, e a gente pode começar do zero. Então eu vou vir aqui, a primeira coisa que eu vou fazer aqui dentro de Features, eu vou criar o meu folder e eu vou dar o nome dele de gênero. Gênero em inglês, gênero. E aí aqui a gente vai fazer igual como a gente está fazendo para categorias e membros do Elenco, a gente vai sair criando o nosso CRUD a partir daqui. Então, para dar início, uma das primeiras coisas que a gente pode estar fazendo aqui é vir aqui no nosso app e criar uma rota para ele. Então vamos começar com a rota de criação, né? Vamos começar ali com a rota do create.

**[02:21]** Então eu vou vir aqui, gêneros, e eu vou colocar create. E aqui no meu elemento eu vou, só vir aqui e deixar a tipografia, vamos fazer assim então. Deixa eu fechar aqui o meu Slack, minhas coisas. Perfeito, vindo aqui agora e vindo no nosso gênero create, eu tenho aqui apenas a minha tipografia, beleza? Show de bola. Vamos vir aqui agora e dentro de gênero, agora eu vou criar um novo arquivo, eu vou chamar ele de gênero create.txt Esse vai ser o arquivo que nós vamos utilizar para fazer a criação do meu gênero.

**[03:07]** Então aqui já, logo de início, o que a gente pode fazer, eu gosto de ativar, export, const. E aí a gente vai ter o nome do nosso componente, ele vai ser uma função. Por enquanto, deixa eu ver aqui, perfeito. Copilot já me ajuda aqui, a gente vai vir aqui, fazer os nossos importes de lei. E agora a diferença é que dentro do meu element eu vou importar o componente que eu acabei de criar. Então vamos ver aqui, gênero, create. Perfeito, isso vai acontecer, a gente tem aqui o mesmo texto, boa. Deixa eu aumentar aqui o tamanho da minha fonte para ficar mais visível, tá? E agora a gente vai começar a trabalhar nessa página.

**[03:55]** Então a primeira coisa que eu vou fazer aqui, eu vou simplesmente imitar o layout que a gente tem nas outras páginas. Então eu tenho aqui, por exemplo, dentro de box, eu tenho paper, que eu tenho que importar também. E aqui dentro eu vou ter um create.genre. E aí, logo após, a gente vai ter um formulário aqui que vai ter que ser criado. Então vai ser o nosso formulário de gênero. Por enquanto a gente vai só começar aqui na parte do create mesmo. E com tudo, a gente vai evoluir para deixar da mesma forma que a gente está fazendo todos os outros projetos.

**[04:44]** Então eu vou vir aqui e olha só, eu tenho o meu create.genre. Logo, o que a gente precisa fazer é criar o nosso formulário. Então eu vou aqui meio que mocar como é que seria o nosso formulário. Eu sei que, por exemplo, eu vou vir aqui, baseado no que a gente já fez, a gente vai ter um gênero.form. Perfeito. Dentro desse gênero.form, o que a gente vai fazer? Eu vou até fechar ele aqui, a gente não vai ter nenhum children dentro dele. A gente vai ter... Opa! O Pebe aqui não está me ajudando. Beleza. Então aqui a gente vai ter um gênero. Um gênero. Por enquanto nada, não vai ser nada. A gente vai ter também as categorias, que é como eu falei.

**[05:32]** A gente vai ter um list de categorias, então a gente vai ter categories. E por enquanto também não é ninguém. A gente vai ter o nosso isLoading. A gente vai ter o isDisabled. A gente vai ter o handleSubmit. E aqui a gente vai ter também o nosso handleChange. HandleCancel. HandleChange. Beleza. E aqui eu já estou passando as funções meio que abertas. Só pra gente ter uma básica do que vai ser feito. Então agora o que falta fazer? A gente vai criar o nosso componente de formulário.

**[06:17]** Então eu vou vir aqui. E dentro de gênero agora eu vou criar um novo folder. Eu vou chamar de Components. E agora aqui dentro eu vou criar exatamente o GeneralForm.txt. E eu vou criar o nosso componente. E agora a gente vai vir aqui e vai de fato criar o nosso formulario. Então dentro do nosso formulário a gente vai se basear também em tudo que a gente já fez anteriormente. Então vai ser muito parecido com os outros formulários que a gente tinha dentro do projeto. E pra começo eu vou simplesmente apagar esse default.

**[07:05]** Eu não gosto de exportar as coisas de default. Deixa muito difícil da gente testá-las. A primeira coisa é que aqui dentro eu já vou desestruturar o que eu vou estar recebendo. Baseado aqui no que eu acabei de receber. Então eu vou ter propriedades ali como o General, o Categories e RenderChange, RenderSubmit. Beleza. E agora eu vou tipar elas. Então eu quero que eu tenha o meu Type. Então eu vou vir aqui, Type Props. Esse Type Props agora ele vai me representar aqui. Por enquanto eu não tenho nenhum tipo pra Gênero. Eu vou colocar N. A gente não tá preocupado com isso. Nesse exato momento a gente vai ter Categories. Esse sim eu já posso vir aqui e dizer. Primeiro, eles vão ser opcionais.

**[07:51]** Eu posso ou não ter categorias quando eu estiver na minha estátua de Gênero. E por enquanto eu vou vir aqui e criar Category. Eu tenho um Category Array que tá vindo de Categories. A gente já tem esse tipo dentro da nossa aplicação. Olha só. E eu posso dizer que eu vou ter um Array de Categorias. Vou dizer que o Slotting e o Disable eles são opcionais. Eu tenho o RenderSubmit e eu tenho o RenderChange como funções void. Beleza. Agora só falta dizer que o meu tipo de propriedade aqui vai ser exatamente o que a gente tá marcando aqui. O IsDisabled ele tá aqui... Ah, deixa eu ver o que ele tá reclamando. Ah, ele tá dizendo que IsDisabled não existe no tipo Props.

**[08:36]** Porque a gente colocou minúsculo, tá bom? Beleza. E aí, com isso, agora a gente vai começar a trabalhar no nosso formulário. Que vai servir tanto para o Create como para o Edit. Então, aqui dentro, agora a gente vai começar a fazer tanto a parte de rotas como a parte de tratar o formulário em si. E, a partir dele, a gente vai dar continuidade à nossa tela de Create. Beleza? Então, só para lembrar que a gente fez padrão, bem padrão por enquanto. A gente criou aqui o nosso Create. E aí, eu posso vir aqui e simplesmente agora importar o nosso form. Para finalizar, vamos até fazer isso. Então, aqui agora o nosso componente tá certinho.

**[09:21]** Eu vou, inclusive, corrigir o IsDisabled. De fato, precisa estar com a letra maiúscula. Então, agora tá tudo certo. E aí, agora a gente já tem tudo o que precisa para na próxima aula a gente partir para a criação do nosso formulário. Beleza? É isso, galera. Eu espero que você tenha curtido. Se ficou alguma dúvida, não deixe de me mandar. Me adicione em todas as redes sociais. É Vitor, MLK e todas elas. Tá bom? Eu vou ficando por aqui. Se você tiver alguma dúvida, manda para mim. Vou ficar mega feliz. Eu vejo você na próxima e até mais.

---

← [Testes cast delete error](../m04-cast-members/f332-m04-a40-testes-cast-delete-error.md) · [Create Genero form](../m05-trabalhando-com-genre/f332-m05-a02-create-genero-form.md) →
