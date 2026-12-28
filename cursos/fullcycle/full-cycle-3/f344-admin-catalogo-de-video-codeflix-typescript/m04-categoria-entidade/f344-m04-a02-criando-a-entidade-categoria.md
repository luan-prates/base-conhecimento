---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 2
titulo: "Criando a entidade Categoria"
duracao: "10:38"
status: transcrita
conteudo_id: 11476
video_id: "591ca5fc-0a71-4b07-a947-50cbfa198033"
temas: []
---

# Criando a entidade Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Sobre definição e modelagem de entidades do DDD](../m04-categoria-entidade/f344-m04-a01-sobre-definicao-e-modelagem-de-entidades-do-ddd.md) · [Criando as operações da Categoria](../m04-categoria-entidade/f344-m04-a03-criando-as-operacoes-da-categoria.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuando a nossa saga aqui no nosso admin do catálogo, pela primeira vez agora nós vamos criar a primeira entidade aqui do curso, que vai ser a categoria. Então, tenho certeza que essa aula aqui vai abrir a sua mente como que é fácil, na verdade, principalmente utilizando o JavaScript modelar essas entidades. Eu vou usando a minha abordagem aqui durante o curso, mostrando toda a experiência que eu tive com o DDD no JavaScript, com que a gente pode criar esse modelo que eu falei na aula passada, que é muito simples e também vai ser simples de integrar com os URMs, que, no final das contas, essas entidades aqui no nosso contexto a gente vai querer armazenar no banco de dados. Então, bora para o VSCode aqui. Eu quero fazer uma separação para a gente depois ter os casos de uso, a parte de infraestrutura.

**[00:52]** Lembrando que DDD, essas passas aqui, na verdade, elas não são tão relevantes assim. Não é que você está criando uma pasta domain, que você está trabalhando com o DDD, vai muito mais além disso. Você tem que usar linguagem ubíqua, entender os contextos, entender os fundamentos. A pasta, às vezes, nem precisaria ter domain. Isso é apenas uma forma que as pessoas colocam para deixar claro que o domain está ali e, obviamente, o domain acaba ajudando. Então, eu vou criar aqui o meu category.entity.ts. Eu vou colocar sempre .entity aqui para poder delimitar essa entidade. Então, vai ser nada além de uma classe. E eu já quero colocar os dados aqui. Então, a gente vai ter um ID, que, no caso, a gente tem que pensar sempre no que identifica essa categoria.

**[01:44]** A gente não tem nenhum candidato, nada específico para poder identificar. Então, nós vamos trabalhar sempre com o .uids, que é um formato bem bacana para poder trabalhar com esses IDs únicos. .unique identifier aqui, né? Ele vai gerar aquele hashzinho lá e tal, separado por, se não me engano, são quatro partes. Isso fica fácil para a gente poder gerar um registro único que os microserviços consigam identificar. Eu tenho utilizado uma abordagem de colocar assim, categoria ID. Pode ser do estilo camel case, eu vou usar o snake case. Por enquanto, a gente vai deixar isso aqui como string. Daqui a pouco, nós vamos ver uma outra forma de lidar com esse cara.

**[02:30]** Mas eu não quero colocar ID, tá? Isso aqui ajuda a tornar mais expressivo o nosso código. Eu tenho trabalhado dessa forma. Então, nós vamos ter o nome, a descrição dessa categoria. Essa descrição pode ser nua. Então, string ou nua. Se ela está ativa ou não, que eu posso desativar, aí as pessoas não vão mais conseguir filtrar por aquela categoria ali, etc. E é interessante também ter uma data de criação, porque uma vez que a gente tem aqui um ID que não é ordenável, a data de criação a gente consegue ordenar pelos últimos registros, os mais velhos, os mais novos, enfim. Então, é isso aqui que a gente vai lidar. Então, as variáveis vão ficar aqui, porque vão ser fáceis de acessar.

**[03:18]** E a gente vai criar um construtor que vai receber essas variáveis. Eu poderia colocar uma a uma, mas eu prefiro muito mais colocar aqui um props e receber elas como objeto, porque depois fica fácil pra gente poder manipular. Então, eu vou criar um tipo aqui em cima, que vai ser o CategoryConstructorProps. A gente vai receber aqui o CategoryID, que vai ser uma String, é só passar os mesmos tipos. Será que o Copilot já me ajuda aqui? Beleza. Show de bola. Então, vamos passar essas informações aqui.

**[04:03]** E ele está chameando aqui comigo, porque eu não inicializei essas variáveis. Ele vai falar que o TypeScript está exigindo por conta da configuração que está no TSConfig aqui. Então, a gente está trabalhando com o modo StringIt. Se eu colocasse esse NoChecks aqui como falso, ele não iria chiar. Mas aqui a gente vai fazer a nossa atribuição. Então, vamos lá. Eu vou fazer as atribuições, conforme o Copilot já me ajudou. E aqui já satisfazeu todas as variáveis. Então, fica bem fácil pra poder lidar. Vamos pensar aqui agora em nível de negócio, quando a gente estiver criando essa categoria. Quando eu estou falando criando, eu não estou falando em persistência de banco de dados. Estou falando em gerar o objeto.

**[04:51]** Quando eu quiser criar aqui, o ID não seria obrigatório. Poderia ser gerenciado pela própria entidade, mas eu não quero trabalhar com isso nessa aula. O nome tem que ser necessariamente obrigatório. Toda categoria, pelo menos, tem que ter o ID e tem que ter o nome. Tem que ter o categoria ID e tem que ter o nome. A descrição não seria obrigatória. Então, eu poderia colocá-la dessa forma aqui. O IsActive também não seria obrigatório. E aqui eu quero fazer uma mudança, tanto por Description quanto por IsActive. Você pode colocar aquele operador NULL Callers.

**[05:36]** Ou vai ser o valor que vai ser passado pela descrição, ou vai ser NULL. No caso do IsActive, vai ser o valor ou vai ser TRUE. Então, se eu não passar ele, se eu passar um NULL aqui e UNDERFIND, ela vai estar sempre ativa por padrão. E no caso da data de criação, eu posso também não querer passar. Ela seria gerada aqui de forma automática. Pronto. Então, já temos aqui a nossa entidade criada. Esse construtor, na verdade, ele vai criar a instância, mas a gente vai ter uma diferenciação entre o que representa a operação de negócio de criar do gerar um objeto.

**[06:28]** Imagina que eu estou lá no banco de dados e eu quero recuperar da minha tabela de categorias. Então, eu não estou criando uma categoria, eu estou criando um sentido de fazer a operação de negócio de criar, eu só estou recarregando ela do banco. Então, nós vamos usar o construtor. Aí que entra uma convenção, uma forma da gente fazer essa separação, está bem nítido aqui, o CREATE que vai representar isso. Então, a gente vai criar aqui sempre um tipo, quando for mais complexo, para esse comando, que é o motivo para a mudança que a gente tem.

**[07:15]** Então, categoria CREATE COMMAND, e a gente vai passar aqui o nome, descrição não obrigatória, e o executivo não obrigatório vai ser um boolean. Então, quando eu olho agora para essa entidade, eu sei que tem aqui a construção dela e a criação que é separado. Aí ele está cheando aqui comigo por conta de o CATEGORY ID. O CATEGORY ID também não vai ser obrigatório. Eu vou deixar sempre ele aqui em cima, porque se a gente não passar esse cara, ele vai ser autogerado, mas eu não quero fazer isso exatamente nessa aula.

**[08:05]** Então, quando eu quiser agora criar a minha categoria, eu faço um CATEGORY CREATE. Isso aqui que vai representar, eu posso passar as informações. Ah, eu estou em algum lugar, eu quero brincar com a categoria, eu quero passar ali os dados conforme eu quiser. Então, eu passo um NEW CATEGORY. A diferença é que esse CREATE aqui, a gente fala que ele é uma Factory, ou Factory Method. É uma Factory que vai fabricar essa categoria aqui. E a gente depois lá para frente no curso vai entender que colocar a operação de CREATE no CRIAR, em vez do CONSTRUTOR, vai ter o benefício da gente trabalhar com eventos e outros tipos de controle. A gente pode fazer certas validações aqui para a nossa operação de negócios, enquanto no CONSTRUTOR, é apenas eu aceito os dados para poder reidratar a minha entidade.

**[09:00]** Pensando também num nível de outras operações, que eu tenho o CRIAR, mas depois eu posso querer atualizar nome, descrição, ativar ou desativar essa categoria. Então, a primeira coisa que vem na nossa cabeça, ah, eu vou montar aqui um método UPDATE e vou passar todas as informações. Cuidado com isso aqui, tá? Por quê? Porque esse UPDATE, ele representa a anemia do nosso modelo, justamente porque vai reverter a preocupação de armazenamento. E a nossa modelagem aqui, ela tem que ser mais expressiva.

**[09:45]** O UPDATE é uma operação muito genérica e você vai acabar incluindo tudo, o que depois vai fazer com que você não tenha essas intenções claras do que está acontecendo. Porque o UPDATE está só mudando as informações, mas aí você vai colocando regras de negócio aqui e as coisas não ficam claras, tá? Então, a gente vai fazer as operações de mudança aqui de forma separada. Vai ficar mais claro essas intenções aqui de mudar todos esses campos, tá? Então, nessa aula já está bom que é essa nossa primeira criação. Vocês viram que é muito simples criar os seus campos aqui. E essa entidade já vai poder ser usada daqui a pouco, a gente vai testar também. Mas na próxima aula nós vamos fazer aqui as intenções para mudança fora a primeira que a gente já fez aqui.

**[10:34]** Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Sobre definição e modelagem de entidades do DDD](../m04-categoria-entidade/f344-m04-a01-sobre-definicao-e-modelagem-de-entidades-do-ddd.md) · [Criando as operações da Categoria](../m04-categoria-entidade/f344-m04-a03-criando-as-operacoes-da-categoria.md) →
