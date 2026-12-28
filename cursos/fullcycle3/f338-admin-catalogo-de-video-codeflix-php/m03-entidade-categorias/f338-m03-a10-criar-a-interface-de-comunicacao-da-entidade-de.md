---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade categorias"
aula: 10
titulo: "Criar a interface de comunicação da entidade de categoria"
duracao: "08:31"
status: transcrita
conteudo_id: 7516
video_id: "ec014468-e771-45a0-96f2-7271991cd4c5"
temas: []
---

# Criar a interface de comunicação da entidade de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade categorias](f338-m03-entidade-categorias.md)

← [Trabalhar com objeto de valor em entidades](../m03-entidade-categorias/f338-m03-a09-trabalhar-com-objeto-de-valor-em-entidades.md) · [Definir data de criação da entidade de categoria](../m03-entidade-categorias/f338-m03-a11-definir-data-de-criacao-da-entidade-de-categoria.md) →

## Transcrição

**[00:00]** Agora entro em um ponto fundamental aqui no nosso projeto, trabalhando nas nossas entidades. Que é o seguinte, um ponto importante é sempre respeitar os limites arquiteturais, ou seja, minha camada aqui não pode comunicar com nada da camada de baixo. Ela não sabe nada do Application, que é os use cases ali, e menos ainda da infra. Mas, eu preciso definir o comportamento para lidar com as minhas entidades. Ou seja, eu preciso criar uma forma que eu fale, olha, para você lidar com as minhas entidades, para cadastrar, editar, deletar, buscar as entidades, paginar. Eu quero que você trabalhe dessa forma. Então, para isso, a gente cria uma interface. Esse ponto aqui vai ser bem importante, a gente vai utilizar bastante. E essa interface vai ser muito útil, tanto para a camada de Application, para ela conseguir também comunicar com a camada de baixo, e também na camada de infra em si.

**[00:49]** Porque na camada de infra, ele vai utilizar essa interface aqui para conseguir comunicar com o nosso domínio. Ou seja, o nosso domínio vai definir toda a regra para trabalhar com ele. Então, como ele é o coração da nossa Application, ele edita o jogo, ele edita a forma que vai trabalhar. Isso é exatamente o que a gente vai fazer agora. Então, o que a gente vai fazer? A gente vai criar um novo arquivo, um novo diretório, chamado Repositor. E aqui dentro, você vai criar uma interface, que é a interface de comunicação com a nossa entidade. Que é justamente o categorio Repositor Interface. Vamos criar essa interface aqui, que vai definir todos os comportamentos da nossa entidade.

**[01:44]** Vou colocar o nome do arquivo, para não ter erro. Então, basicamente, o que a nossa interface vai ter? Nós vamos ter um método para inserir, ou seja, ele vai ter uma opção na camada de infra. Não só na camada de infra, mas no use case também. Então, o use case para cada ação que a gente está determinando aqui. Vamos criar aqui a assinatura, chamado de Insert. E o que o Insert vai receber? Como parâmetro, ele vai receber justamente a categoria que é para inserir.

**[02:32]** Vamos importar aqui a nossa entidade categoria. Ou seja, eu vou passar para o nosso use case, justamente a categoria com os dados que é para inserir. E, basicamente, já adiantando, acho bem interessante. A gente cria aqui, New Category. Beleza, eu criei isso. Então, eu tenho a nova categoria que é para inserir. Ele já me devolve com o ID, ele já me devolve com, por exemplo, todas as informações que eu preciso dessa categoria. Então, percebe que tem isso? Então, o que a gente vai fazer neste cara aqui? Ele já tem esses dados. Ou seja, todos os dados da categoria que é para inserir no banco.

**[03:18]** Então, ele já me dá tudo. É uma coisa meio que financiada. Eu insisto exatamente no que eu estou te entregando. Então, quem definiu toda essa lógica, inclusive qual o ID que é para inserir, é a nossa camada de domínio. É o domínio, é o coração da nossa aplicação. Isso é bem importante. Então, eu não deleguei essa responsabilidade para ninguém. Para insistir no banco de dados. Essa é a categoria aqui. E me retorna aí também a categoria que foi inserida. Próximo, eu vou criar aqui um Find All. Para retornar um array com todas as categorias que eu tenho, por exemplo, no meu banco. E aqui você pode receber, por exemplo, filtros. Então, filtro, um parâmetro opcional.

**[04:05]** Filtrar, pelo valor X. Você pode receber, por exemplo, um parâmetro também de ordenar. Pode deixar uma ordem defaulted de Desk. Por default, por exemplo, ordenar os registros pela ordem decrescente. Você pode passar aqui também um parâmetro, para quando for buscar todas as categorias. Qual coluna quer filtrar? Qual coluna quer ordenar? Aí fica o seu critério. E eu vou ser bem simples, porque é para retornar um array. Vou ter um paginate também. Esse paginate vai ser mais completo. Eu vou receber a string, com os dados que é para filtrar. Ou seja, o filtro. A ordem. Aqui eu também quero receber... A ordem. Qual página?

**[04:50]** Então, unit page. Isso é bem importante, porque traz para mim os itens da página 1, da página 2, da página 3. Por default, traz os itens da página 1. Quando quem estiver utilizando o nosso projeto, falar que quer os itens da página 2, aí passa um parâmetro page 2. O que mais? Posso ter aqui um total page, ou seja, quantidade de itens por página que eu quero. Vou falar que o total de page, por default, é 15. E o retorno aqui, eu vou deixar com array. Depois tem uma pegadinha. Eu não vou resolver isso agora, mas... Depois que a gente trabalhar com isso aqui, vai ficar mais fácil explicar isso daqui. Vou falar que o retorno, por enquanto, de paginate, é um array. Não é um array, mas eu vou deixar assim. Relaxa, que depois eu explico. O que mais?

**[05:36]** A gente tem um inset, ou que busca os dados. Um seu update. Então, quer definir a assinatura do meu update. Ou update. Eu vou receber, por exemplo, primeiramente os processos. Vai ser para recuperar a categoria pelo ID. O find. Coloquei find all. Vou ter também o find by ID. Faltou esse find by ID. E eu vou ter os dados da categoria, que é para atualizar no banco. E no final das contas, a gente deve ver a categoria que foi atualizada. Os dados da categoria que foi atualizada. Eu quero aqui o nosso find by ID. O find, ou seja, encontra uma categoria. Pelo seu ID. Então, basicamente, eu passo um string com o ID da categoria.

**[06:24]** Que é justamente o ID. E ele vai retornar a categoria. Find all. O paginate. Que é basicamente o find all, mas ele tem mais detalhes de paginação. Como, por exemplo, o data, o meta, coisas do tipo. O update. E, por último, o delete. O delete. Então, o delete. Eu posso receber a categoria que eu vou retratar. Ou eu posso simplesmente ter um string, olha aqui. String com o ID da categoria. Eu posso, por exemplo, retornar um boolean. Praticar aqui, deletou ou não? Deu certo? Beleza. Return true. Falhou? Return false. E... Eu vou também ter um cara aqui chamado, por exemplo, true.

**[07:10]** Categoria. Que é simplesmente para o repositório, ou seja, a nossa camada de infra que implementa essa interface. Ele converter. Ou seja, em vez de todos aqui, a gente tem um retorno da categoria. Pelo menos, na maioria. Então, eu ter esse cara aqui, eu vou obrigar a pegar os dados que vem do repositório. E converter para o objeto de categoria. Preciso desse cara aqui? Não precisa. Mas, vou deixar ele aqui. Então, aqui eu vou receber um objeto com os dados que vem do banco. E a minha própria camada de infra tem que pegar esse objeto. Por exemplo, o objeto, o mapeamento dos dados lá do banco de dados. Que está realmente persistido. E vai me devolver isso como um... Categoria. Ou seja, um tipo da entidade. Perfeito. Aí eu posso utilizar esse mesmo true string aqui.

**[07:58]** Em todos. Talvez não precise colocar ele aqui, mas está aqui. E é isso. Acredito que nossa interface está ok. Obviamente, depois tem esse ponto aqui que eu vou explicar quando a gente realmente for fazer o nosso use case de divaginação. Que faz mais sentido explicar lá, para não ficar tão confuso aqui. Para mostrar que os dados realmente tem, então, coerência. Mas, enfim. Nosso repositório. Justamente, nossa interface que vai definir o comportamento do repositório com a nossa camada de infra. Para comunicar com a nossa entidade. Está ok. É isso aí. E bora para a próxima.

---

← [Trabalhar com objeto de valor em entidades](../m03-entidade-categorias/f338-m03-a09-trabalhar-com-objeto-de-valor-em-entidades.md) · [Definir data de criação da entidade de categoria](../m03-entidade-categorias/f338-m03-a11-definir-data-de-criacao-da-entidade-de-categoria.md) →
