---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 8
titulo: "Criando operação de listar categorias"
duracao: "14:30"
status: transcrita
conteudo_id: 11730
video_id: "25d3969b-5d56-4038-b12c-66b190d009c8"
temas: []
---

# Criando operação de listar categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Criando operação de pegar uma categoria](../m11-api-rest-de-categoria/f344-m11-a07-criando-operacao-de-pegar-uma-categoria.md) · [Testes com class transformer e collection e pagination presenter](../m11-api-rest-de-categoria/f344-m11-a09-testes-com-class-transformer-e-collection-e.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Conte a nossa, saque nosso CodeFlix, nosso admin do catálogo. Agora vamos fazer a última operação da nossa API REST, que vai ser o search. Vai ser a busca que vai envolver a paginação, ordenação, filtro. Tem todo esse aparato para a gente poder buscar as categorias. E vai ter a questão de validação dos dados de entrada. A gente vai discutir isso aqui no meio da aula e também ver como que a gente recebe esses parâmetros já mastigados ali pelo Nest. Então, bora lá para o nosso VS Code. Esse find all não representa o que a gente quer fazer. Eu vou colocar aqui como o search, que é muito mais representativo.

**[00:45]** E nós vamos precisar receber esses parâmetros de busca. Então, tem esse decorator carry do nestjs common que tem o mesmo efeito do boring, mas ele vai pegar o que tem na URL dos carry parâmetros. Então, se eu tiver um monte de carry parâmetros aqui, a gente consegue pegar ou todos ou apenas um. Se eu quiser pegar apenas o search aqui, eu posso colocar assim, search. Aí, a gente teria aqui um search igual a uma string. Aí, eu posso colocar um outro carry pegando apenas o limite e assim vai.

**[01:31]** Mas, para o nosso caso aqui, é conveniente pegar todos. Então, a gente vai fazer aqui o seguinte. Nós vamos colocar esse carry. E aí, vamos pensar que nós temos aqueles parâmetros lá do list. Quer ver? Nós não temos o list categories use case com esses parâmetros aqui. E, na verdade, a gente nem precisa fazer uma validação deles porque nós estamos deixando que esses parâmetros de busca cheguem de qualquer forma e nós estamos ajustando ali. Nós vamos ter o cenário em outras entidades que, principalmente no filtro, vai ter uma informação que se eu passar algo inválido ele vai lançar um erro.

**[02:26]** Mas aqui, se eu passar qualquer coisa no filtro, ele vai aceitar, no sortedit também ele vai aceitar, no page ou no perpage. Aquele nosso search parâmetro lá abstrato vai acabar, de uma forma ou de outra, gerando ali valores básicos. Se eu passar um valor inválido aqui para o perpage, vai ser 15. Se eu passar um valor inválido para a page, vai ser 1. Então, esse nosso listcategories input ele nem tem aquele DTO com validações envolvidas. E eu poderia pensar em utilizar ele aqui. Vamos supor que eu coloque assim, search parâmetros DTO e aí eu coloque esse listcategories input.

**[03:16]** Por que eu não estou conseguindo importar ele aqui? Será que é porque... Agora sim. Isso aqui não vai fazer o Nest cuidar necessariamente daqueles campos ali, quando eu passo um type do TypeScript. É melhor a gente sempre trabalhar com uma classe. Então, a gente vai criar aqui um searchcategories.dto.ts aí eu vou criar a classe com o mesmo nome. Então, é sempre melhor a gente criar uma classe que vai implementar aquele maradinho. Por que implementos aqui? Porque o type do TypeScript se comporta como se fosse uma classe. E aí eu posso colocar aqui...

**[04:04]** Na verdade, eu preciso colocar os campos, porque esses campos aqui são apenas decorativos. Então, eu preciso declarar exatamente os campos que eu quero lidar aqui, que fica claro também. Aí aqui, no caso, eu tenho que importar o search direction e o filtro aqui vai ser uma string. Eu não quero usar esse category filter para cá. Beleza. Aqui eu não quero deixar claro que a gente pode passar um NULL apesar de lá dentro a gente permitir. A informação está facultativa, mas tendo uma classe, ele ou vai estar com um valor undefined ou NULL.

**[04:51]** Então, isso aqui já vai estar completamente implícito. Então, aqui a gente vai usar esse searchcategories.dto. Aí nós vamos chamar o nosso caso de uso, de listagem, execute, e a gente vai passar esse search para um DTO. Beleza, não deu nem erro, porque é o mesmo tipo que está aceitando lá dentro do caso de uso. Então, aqui vai ser a mesma história. Nós vamos chamar aqui a OHAsync para poder pegar o output. E agora, que é a questão justamente de como a gente vai realizar isso aqui, porque agora é uma coleção de categorias, mas a gente tem que devolver ali metadados que vão ter a paginação, o prepage, a última página.

**[05:41]** Então, nós vamos precisar de um outro Presenter, justamente para poder cuidar dessa parte. Então, a gente vai declarar aqui um Presenter justamente para poder descrever essa coleção. Eu vou chamar ele de CategoryCollectionPresenter. E aí nós vamos descrever essa coleção aqui. Eu vou falar que nós vamos ter um Data, que vai ser uma coleção desse Presenter aqui de cima, que vão ser os dados que vão ser serializados. E aí, no final das contas, depois, a gente vai acabar tendo um retorno assim. Nós vamos ter os dados com a coleção de categorias sendo retornados aqui. E nos metadados, aí que vai vir lá qual é a página corrente, o last page, qual que é a última página, para todo mundo saber, vai ser a 10.

**[06:38]** E a gente vai acrescentando outros metadados. Vai ser esse formato. A gente não está preocupado, no momento, em como organizar isso de uma forma melhor. Mas esse Data aqui já vai nos ajudar com isso. Então, o que eu vou fazer aqui no meu construtor? Eu vou passar aqui o meu output, que vai ser o listCategoriesInput. Beleza. Então, aqui nós vamos ter uma quebra para nos ajudar. Vamos colocar, assim, o output. Eu quero quebrar ele nos itens que nós vamos ter e nas propriedades de paginação. Eu poderia chamar também de pagination ou de search props, porque nós vamos ter os itens que vai ser uma coleção.

**[07:28]** Vamos pegar aqui o caso do listCategoryOutput. A gente tem aqui... Melhor, estou colocando input. Por que eu estou colocando input aqui? Estou colocando input, mas é output. Por isso que, colocando aqui o cursor em cima, itens, vai ser uma coleção dos outputs normais de categoria. E a pagination output é o restante. Total, página corrente, last page e etc. Então, eu posso chegar aqui e falar, assim, que o meu data vai ser os meus itens mapeados para o Presenter. Então, isso aqui é legal, porque a gente vai acabar devolvendo, assim, aqui no controller, um newCategoriesCollectionPresenter passando o output.

**[08:22]** E não interessa que eu tenha subobjetos que têm esses decorators com class transformer, ele vai conseguir identificar tudo e aplicar todas as transformações necessárias conforme a gente colocou aqui. Mas vai ter o caso desses dados da paginação que eu já quero ajustar para deixar pronto as outras entidades também, para a gente não ficar sendo repetitivo nesse sentido. Então, eu quero criar essa parte aqui. Vamos consolidar uma parte de Shared. Inclusive, isso pode ser até um módulo. Vamos fazer aqui, ó. Vou criar o mpx nest-generate-module.

**[09:12]** Vou ter um módulo chamado de Shared. Ele vai criar esse módulo aqui na raiz. A gente vai mover ele para cá. Deixa ele atualizar as referências aqui e tudo mais. Vou fazer um rename de SharedModule. Ele fica como um módulo já pronto. Eu não vou registrar nada no módulo, mas aqui dentro eu vou colocar, assim, um collection.presenter.ts. Eu já tenho esse carinha aqui criado. Então, ele vai ser uma classe abstrata que todo mundo vai utilizar. Então, essa nossa classe aqui vai estender desse collection.presenter.

**[10:01]** Ele vai exigir aqui que eu passe um super, né? Então, eu posso colocar esse super aqui depois, passando as minhas propriedades de paginação. Aqui ele vai enchiar por causa que o super precisa estar antes da gente usar o this. Essa nossa classe aqui de collection.presenter, ela está recebendo um tipo das propriedades de paginação. Então, eu vou criar aqui um outro carinha que vai ser o pagination.presenter.ts. Aí esse cara vai ter as propriedades que vão ser recebidas no construtor.

**[10:52]** Ele vai delimitar todas aquelas propriedades que a gente precisa retornar. Estou utilizando sempre o transform para poder garantir que nenhuma informação por qualquer acidente não seja um inteiro. Então, o transform serve para a gente poder passar o valor e garantir de fato que ele seja um inteiro puro. Então, isso aqui só vai agir quando o class transformer ser aplicado. Enquanto eu tiver o objeto na mão, eu vou ter ali o valor. Se eu quiser armazenar uma string aqui, ele não vai se importar com isso. Aqui agora, então, depois que o VS Code tirar esse erro, a gente recebe essas propriedades.

**[11:40]** Eu gero esse apresentador aqui. Olha que legal isso. Esse apresentador, ele está dentro da minha coleção para poder descrever essas propriedades da minha paginação, mas eu estou utilizando o decorator exclude do class transformer que vai fazer com que esse objeto não seja serializado lá para poder formar a resposta HTTP. Mas no final das contas, a gente vai fazer com que ele vire um meta, que vai ser o alias para esse cara que está combinado lá com o nosso front-end do React. E aqui também, eu forço com que todo mundo que estenda de mim, tem que ter um data para poder especificar quais são os dados.

**[12:31]** Então, no momento que eu estendi aqui na minha... Aqui, no momento que eu estendi, ele vai me obrigar a só não colocar o data. Ele vai chear, ele vai falar ali que eu tenho que ter o data. Isso gera um padrão para todo mundo trabalhar de forma igual e ele já está cuidando dessa parte do mera. Se a gente ficar sendo repetitivo aqui, acaba se tornando não produtivo. Vai ser um comportamento idêntico entre as minhas entidades. A gente ainda vai cuidar dessa questão da serialização, ver se ela está realmente... Se esse data e se esse mera vai ser serializado certinho. Depois, na hora de fazer todos os testes, vai ficar mais claro essa questão. Mas aqui a gente já vê alguns comportamentos interessantes em relação ao Cloud Transform, que às vezes eu posso ter coisas que eu quero excluir.

**[13:24]** Eu não quero que elas sejam serializadas. Eu quero expor de outra forma. O expose permite que a gente exponha ali... Eu posso colocar ele tanto em uma variável quanto em um método. Aqui é justamente para que a gente possa deixar mais claro. Eu poderia colocar aqui em uma variável, mas eu quero fazer um alias para o pagination.presenter. Então, eu crio um getter falando que o nome dele vai ser mera. Isso aqui é importante para como esse dado vai ser serializado depois. Então, show de bola. Já temos essa parte aqui também concluída. Está aqui a nossa API perfeitamente pronta. Olhando no final das contas, ela tem apenas 88 linhas, justamente porque a gente colocou todas as nossas regras de negócio dentro dos casos de uso.

**[14:21]** O controle está sendo apenas um cliente desses casos de uso. Maravilha, pessoal. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando operação de pegar uma categoria](../m11-api-rest-de-categoria/f344-m11-a07-criando-operacao-de-pegar-uma-categoria.md) · [Testes com class transformer e collection e pagination presenter](../m11-api-rest-de-categoria/f344-m11-a09-testes-com-class-transformer-e-collection-e.md) →
