---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Sequelize"
aula: 2
titulo: "Criando model de Categoria"
duracao: "12:14"
status: transcrita
conteudo_id: 11536
video_id: "0d6116ad-b99c-4351-a543-d6bdd8e1ee9e"
temas: []
---

# Criando model de Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Sequelize](f344-m07-categoria-sequelize.md)

← [Introdução do Sequelize](../m07-categoria-sequelize/f344-m07-a01-introducao-do-sequelize.md) · [Criando testes para o model de categoria](../m07-categoria-sequelize/f344-m07-a03-criando-testes-para-o-model-de-categoria.md) →

## Transcrição

**[00:00]** Qual que é a beleza? Continuando essa saga aqui do nosso CodeFlix, nosso lindo catálogo, agora que nós já temos o C-Colize, já sabemos os motivos da gente utilizar ele aqui no projeto, porque ele é um dos projetos mais importantes de ORM da comunidade Node, nós vamos criar a modelagem da nossa categoria, que vai representar a tabela do banco de dados, mas dentro do nosso projeto. Esse é o nosso objetivo, depois a gente vai pegar esse modelo e traduzir para a entidade. Esse é o nosso desafio, a gente não teve que fazer isso lá no repositório em memória, que a gente já está armazenando a entidade diretamente, mas vai ser esse desafio aqui que a gente vai entendendo isso também no meio do processo. Então, bora lá! A gente vai fazer aqui dentro desse infraDB, porque isso faz parte de infraestrutura, não faz parte do nosso domínio, então aqui eu quero criar a pasta em memory, então a gente vai mover esse cara pra cá, esse cara pra cá, porque a gente vai separar o SQLite aqui.

**[01:12]** Então, a gente quando olha pra DB, vê que tem implementação em memória e também tem implementação do próprio SQLite. Então, a gente vai criar aqui um category.model.ts, category.model.ts Estou usando essa notação de model pra lembrar sempre que vai ser o nosso modelo anêmico. Outra palavra que eu poderia colocar aqui é um persistence também, que tem que ser um nome que a gente não confunda com a própria entidade. Então, a gente vai exportar esse category model, como o SQLite trabalha com ActiveRecord, a gente vai ter que estender de model. Então, eu faço o extend model, porém cuidado que é um model do SQLite TypeScript, ele que vai ser a base pra gente poder fazer a nossa modelagem.

**[02:06]** Aí a gente vai declarar aqui as nossas variáveis. Então, eu tenho o category.id, não vou trabalhar com id diretamente, eu vou continuar usando esse nome aqui pra também ter essa linguagem ubíqua no banco de dados. Então, eu tenho o meu category.id que vai ser uma string, o nome vai ser uma string também, a descrição vai ser uma string ou nu, porque ele é facultativo. Temos o created yet e o isActive. São essas as os campos que a gente tem na nossa entidade. Uma coisa que acontece no SQLite é que na verdade esses campos aqui são criados no momento que você carrega ali a entidade, eles não existem a princípio, então a gente vai usar o declare, do TypeScript, pra falar que esses campos na verdade eles não existem, eles vão ser apenas decorativos, pra deixar o SQLite fazer a mágica. Então, a gente vai fazendo aqui a nossa modelagem, eu vou falar que isso aqui é uma coluna, então a gente importa lá o decorator column do SQLite TypeScript. Qual que vai ser o tipo de dado aqui? Eu posso colocar um tipo com data type UUID, que a gente vai armazenar esse UUID lá, eu não tenho que colocar valor padrão nenhum, porque é a gente que está gerando. Então, pro caso do nome, a gente tem um colon,

**[03:48]** que eu posso colocar aqui que ele não é nulo, alá o nulo igual a falso, e o tipo dele vai ser uma string, e esse data type string aqui, ele vai acabar permitindo que a gente coloque o tamanho importante a gente colocar aqui, que é 255. Na descrição, eu quero um armazenamento de texto para o isactive e seu boolean. Então, é assim que a gente vai fazendo, como é feito em vários URMs. Fica muito claro tudo que está sendo feito aqui. E por último, a gente tem a data.

**[04:36]** Aqui, o tipo date, a gente pode colocar com 3, isso aqui é justamente o tamanho da data, porque aí ele vai trabalhar com o formato UTC, que acho que é o... se eu não estou enganado aqui, e aí a gente tem essa normalização que data sempre é um problema para poder trabalhar. Então, tem todas as colunas, ele vai saber mapear e vai saber recuperar e mandar para o banco de dados, o que está faltando aqui é falar que esse cara é um primary key para ele poder criar a chave primária. E nesse caso aqui não é um decorator, às vezes, tem alguns decorators que você não passa como uma função. Então, maravilha! Está aqui o nosso model.

**[05:32]** E aí eu tenho que falar aqui qual é a minha tabela lá. Então, vou ter um arroba table, em que eu passo o table name, isso aqui não é obrigado de passar o nome, é só colocar um table, ele vai colocar o nome do próprio model, ele vai ser ruim, eu quero sempre trabalhar no plural. Então, vou colocar categories e uma outra informação com timestamps falso, porque ele trabalha, por padrão, já com o gerenciamento das duas datas, de quando criou e quando atualizou. Eu só quero a data de quando criou, para tornar mais simples aqui o nosso exemplo. Então, maravilha! Uma vez que a gente fez isso, vamos trabalhar então com testes. Hoje eu vou criar uma pastinha de testes, porque a gente vai ter outras coisas aqui.

**[06:18]** Então, a gente pode ter aqui um category model, e aí eu vou chamar de intspec. Isso aqui é muito importante, porque é o primeiro teste de integração. A gente precisa, de fato, de banco de dados. Não tem porque a gente ficar testando isso aqui de forma unitária, no caso do SQL Live, nem tem jeito. Então, a gente vai ter que agregar banco de uma maneira ou de outra. Então, eu vou fazer um describe do category model, deixando claro o teste de integração, que não é um teste unitário. Se eu esquecer, às vezes, de colocar o integration quanto a unit, aí você pode fazer uma PR também, se eu esquecer em algum lugar. Então, vamos ver aqui se o nosso model, a gente consegue fazer alguma coisa.

**[07:08]** Vou usar o teste em vez do int aqui. Should create a category. Então, a gente vai iniciar aqui uma instância do SQL Live TypeScript, e eu quero passar aqui o dialeto, que vai ser o próprio SQL Light. O storage pode ser em memória, a gente vai falar disso daqui a pouco. Então, eu tenho aqui o meu SQL Live, e agora eu quero adicionar os meus models. Ele precisa saber quais os models vão ser rastreados para ele poder habilitar o suporte de banco de dados. Então, beleza, isso aqui vai criar a instância, e aí eu quero que ele faça a sincronia com o meu banco de dados.

**[08:00]** Esse sink aqui, ele vai acabar fazendo um create table, e se eu fizer um sink com force="true", ele mata o que tiver lá no banco de dados e recria de novo, isso aqui vai ser muito útil para testes, porque todo momento a gente quer limpar e fazer tudo lá. Então, eu quero ver aqui se o meu category create... Inclusive, uma coisa que eu tenho que fazer, que eu não posso esquecer, é que esse sink aqui, ele é uma promessa, então tem que esperar. E o que ele está cheando aqui? Ah, que eu não instalei o pacote do SQL Light 3, né? Pra gente poder trabalhar aqui... SQL Light... Opa! Pera, eu estou escrevendo isso errado? Por que eu estou escrevendo isso errado?

**[08:48]** SQL Light... Deu um nó na minha cabeça. SQL Light 3... Vamos lá... Está demorando um pouquinho, né? Então, agora... Vamos fazer aqui a criação? Eu preciso passar um category... A gente pode fazer aqui um category igual... Lembra lá do Terceira Builder, né? Agora que vai vir a vantagem aqui da gente usar esse cara. Então, tem category.fake Quero criar uma categoria e aí eu passo os campos para cá.

**[09:40]** O isActive... Aqui está errado o isActive dessa forma. Aí tem a descrição que eu vou passar aqui pra cima e a data de criação também. E aqui o categoryId. E o categoryId do nosso modelo rico, ele é um objeto de valor. Então, aqui precisa ser .id. Então, beleza. Vamos fazer aqui o nosso teste. Até o Octade Ashley agora já deu certo, né? Vamos rodar todos os testes aqui. E como eu não coloquei pra ele poder esconder os logs, olha que legal o que ele vai mostrando aqui pra gente. Isso aqui é um recurso bem interessante pra testes.

**[10:26]** Ele faz o drop de categories. Aí ele criou a nossa tabela. Então, tem lá o categoryId invés de id. Isso aqui ajuda muito na hora de fazer joins. Ele está criando um campo UUID específico lá do SQLite. Ele vai acabar criando também um campo específico pra qualquer banco se existir. E aí todos os campos. O único nulo, na verdade que eu não coloquei aqui, o que pode ser nullable é aqui. Então, ele faz esses pragmas ali que é pra poder ativar determinadas coisas no banco de dados e temos um insert. Ele não mostra aqui os dados, se tivesse dado qualquer problema aqui, ele iria lançar um erro, não iria passar com sucesso.

**[11:14]** Eu não quero fazer a reflexão necessariamente aqui nessa aula pessoal. A gente vai ver um teste de integração pra poder avaliar muito bem aqui o módulo permitindo que a gente tenha certeza de fato com o nosso mapeamento. É muito importante que o mapeamento esteja consistente com o que a gente tem. Não basta somente você olhar, não tá ok aqui. As coisas vão se mudando e você precisa ter documentado no seu teste que os campos são nulos, que não é nulo, que é tal tipo e etc. Pode ter outras informações aqui que elas são importantes da gente agregar. Mas a primeira questão que a gente atira aqui a lição é que é muito difícil trabalhar com testes unitários quando a gente envolve banco de dados mesmo ali com o RM.

**[12:02]** A gente vai tender sempre a trabalhar com o teste de integração mesmo. Daqui a pouco a gente vai falar sobre o SQLite nos testes também. Então vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Introdução do Sequelize](../m07-categoria-sequelize/f344-m07-a01-introducao-do-sequelize.md) · [Criando testes para o model de categoria](../m07-categoria-sequelize/f344-m07-a03-criando-testes-para-o-model-de-categoria.md) →
