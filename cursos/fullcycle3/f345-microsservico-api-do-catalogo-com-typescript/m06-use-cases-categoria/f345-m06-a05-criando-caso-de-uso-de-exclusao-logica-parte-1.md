---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Use cases - Categoria"
aula: 5
titulo: "Criando caso de uso de exclusao logica - parte 1"
duracao: "10:51"
status: transcrita
conteudo_id: 13801
video_id: "3c308320-56be-4e2f-a9e4-155ab179de87"
temas: []
---

# Criando caso de uso de exclusao logica - parte 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Use cases - Categoria](f345-m06-use-cases-categoria.md)

← [Criando caso de uso de listar todas as categorias](../m06-use-cases-categoria/f345-m06-a04-criando-caso-de-uso-de-listar-todas-as-categorias.md) · [Criando caso de uso de exclusão logica - parte 2](../m06-use-cases-categoria/f345-m06-a06-criando-caso-de-uso-de-exclusao-logica-parte-2.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos a nossa saga aqui, a nossa API do catálogo. Agora, nós vamos trabalhar no use case de exclusão, mas não vai ser uma exclusão simples que simplesmente vai remover o registro do banco de dados. Nós vamos fazer uma exclusão lógica, porque isso vai nos ajudar aqui com esse contexto que nós temos para o Elasticsearch, mas a gente poderia ter implementado também no microserviço anterior. Então, eu já quero ir aqui para o VSCode, porque vai nos ajudar a entender algumas coisas. Primeiro, a gente tem que pensar se realmente a gente fica preso sempre que a exclusão seja somente você fazer remoção física.

**[00:49]** Mas, ressalvada situações de LGPD e coisas do tipo, que a gente tem que fazer a exclusão mesmo, eu gosto da ideia de um artigo, que ele é bem antigo, se não me engano é 2008, a página é bem simples, você pode colocar aí um don't delete alguma coisa, nunca exclua nada, porque isso além de trazer transtornos ali na hora de fazer os relacionamentos, você perde histórico e coisas do seu banco de dados. Então, é algo para a gente poder repensar nos sistemas se de fato a gente tem que ficar fazendo essas exclusões. Claro que exclusões grandes acabam impactando no armazenamento, pode trazer um custo menor, mas de forma geral a gente deveria sempre pensar duas vezes antes de excluir definitivamente um registro.

**[01:47]** Então, como a gente está recebendo os dados lá do MySQL e armazenando no Elasticsearch, e a gente trabalha com o conceito de documentos, então tem lá o documento de categoria, a gente já viu que ele tem um type lá, category, beleza, então tem um nome lá documentário vamos colocar filme ok e aí a partir disso essa categoria aqui ela vai ter relações com gênero eu vou ter um tipo aqui, gênero eu não não quero falar como a gente vai fazer esse armazenamento, vai ter relação também com o vídeo.

**[02:37]** E se eu faço exclusões, o que vai acabar acontecendo no Elasticsearch é que na hora que a gente for fazer relacionamentos vai acabar forçando muita indexação quanto menos indexação a gente tiver melhor vai ser o processamento do nosso banco de dados então a indexação mais leve vai nos ajudar quando a gente faz a exclusão aqui dependendo de como foi o nosso relacionamento ele vai ter que fazer a indexação mudar muitas coisas nos shards. Então, a ideia é que como a gente está sincronizando essas informações, eu mantenha os dados como eles estão e somente desative para não precisar carregar esses dados. Porque a exclusão, ela vai nos atrapalhar em termos de relacionamento.

**[03:32]** Isso vai fazer mais sentido depois. A gente vai trabalhar com uma duplicação de dados e normalmente tem que fazer isso com documentos. Isso vai nos dar mais performance, inclusive, para poder fazer buscas. Eu não queria adiantar, mas vamos pegar aqui um caso que a gente vai ter aqui a relação, a gente vai trabalhar com a duplicação, uma mini versão aqui da categoria. Então, eu vou ter aqui a relação com filme, por exemplo. E vamos supor que eu excluí esse cara aqui, eu vou ter que achar todos os gêneros que estão relacionados com aquela categoria e fazer essa exclusão também enfim é mais fácil uma vez que eu excluí, a gente vai colocar um campo aqui deletedAt igual a uma data que foi excluída.

**[04:32]** Caso ele não esteja excluído, o padrão vai ser NULL. Tem outras formas também de implementar, uma forma mais simplista é se ele está excluído ou não, é bem o valor TRUE ou FALSE. O legal dessa forma é que eu consigo saber quando que ele foi excluído ou não, vem o valor true ou false. O legal dessa forma é que eu consigo saber quando ele foi excluído. Então, a gente vai armazenar essa informação também na sincronização e isso acaba até nos ajudando de forma geral. E aí vem um outro ponto. Em relação ao domínio de design. E quando a gente está falando de exclusão lógica, isso não tem nenhuma relação com o nosso domínio. falando de exclusão lógica, isso não tem nenhuma relação com o nosso domínio. A modelagem dos agregados ali não quer saber sobre essa questão de exclusão. A gente está preocupado com as regras de negócio, com os dados, com as operações, com os eventos. E aí vem a dúvida de como que seria implementado aqui no agregado.

**[05:23]** Inclusive eu já fiz aqui a implementação. Nós vamos colocar aqui no construtor, vou receber no construtor o deleted at que não é obrigatório, mas ele é uma data ou ele é null. Então aqui no construtor, se eu não tiver o deleted at, vai ser null por padrão. E está aqui o campo, ou ele é date ou ele é null. Não é uma informação do meu domínio, a gente tem que ter essa noção. Tem pessoas que podem até separar isso aqui num objeto de valor ou algo assim para metadados. Tem pessoas que já vi fazerem esse tipo de situação, mas isso aqui são inconveniências que a gente acaba adicionando no agregado porque a gente tem que ter controle a partir daqui. Eu não vou delegar essa questão de aplicar a exclusão e pegar da lixeira e ativar novamente para o repositório.

**[06:31]** Nós vamos ter dois métodos que vão lidar com essa regra. Então, eu vou marcar como excluído, eu não vou excluir porque eu não tenho ação de excluir aqui. Quem faz essa exclusão é o repositório. Ou eu marco ele como não excluído. Eu poderia até colocar aqui um restore ou algo do tipo. Mas eu prefiro colocar dessa forma aqui. Não estou excluindo nada. A gente só está alterando o estado aqui do agregado. alterando o estado aqui do agregado. E isso se retorna aqui. E se retorna aqui. Inclusive, eu até fiz aqui alguns testes nessa parte aqui do deletedAt. Então, eu marco ele como incluído.

**[07:17]** O deletedAt aqui não pode ser nulo, não pode ter nenhum erro. E eu desmarco ele. Ele está marcado, eu inicio no construtor dessa forma aqui, porque eu posso recuperar lá do banco de dados. Ele já está excluído, enfim. Fiz também a mudança no test data builder. Na verdade, aqui. Então, nós vamos ter um campo deletedAt aqui, que vai ser nulo, e aí tem um método para poder aplicar o deletedAt ou não aplicar. Por padrão ele não vai aplicar. Então na hora que ele iniciar a fazer aqui o build, ele vai chamar a factory e vai aplicar ali o valor. Temos que acrescentar o campo também e tem, obviamente, o teste.

**[08:07]** Se isso aqui é tudo muito simples, aí a gente vai avaliar aqui a propriedade, fazer a chamada dela, ver se quando eu chamo aqui esse deleted, a gente trabalha ali com o fluent pattern, algo que a gente já está fazendo tem muito tempo. Enfim. Então, essa aqui seria a primeira parte em relação a essa questão da exclusão lógica. Na verdade, tem aqui o Category Output que eu já fiz a mudança. Então, os meus casos de uso que vão retornar os dados de categoria, agora eles vão retornar o Deleted At. E aí, que é a questão. Eu preciso retornar isso necessariamente para a minha API? Ou a minha API precisa retornar a resposta HTTP com essa informação? Ah, é o designer da API.

**[09:04]** Mas o caso de uso retorna essa informação aqui que ela pode ser útil de alguma forma, ela pode estar presente ali na API. Mas isso aí é uma outra preocupação. Mas a gente já pode fazer o retorno aqui que fica mais interessante retornando todas as informações. Vamos até fazer aqui uma... Vou dar os testes, só para eu ter certeza que eu vou fazer o commit aqui pra vocês e não vai ter nenhum problema. Então aqui no getCategory, o que ele deu de errado aqui? Que aqui não está excluído. Então aqui vai ser o deleted exatamente o que o Copilot colocou aqui, a gente não tem mais nada. O retorno ali agora tem o deletedAt, e aqui a listagem também, tem que acrescentar aqui o deleted igual a null. E também aqui o deleted igual a null.

**[10:10]** Mas está dando erro. Aqui no get tem algum lugar ainda que não foi? Ah, aqui. Tinha mais um. É porque tem um teste de unidade, né? Pronto, passou. Tudo bonitinho aqui. Então, nós já temos essa primeira parte implementada. Na próxima aula, a gente vai implementar o repositório, vou ponderar o que é necessário e a gente vai montar o caso de uso para a gente poder implementar essa funcionalidade e depois vai vir os ajustes que a gente vai fazer sobre essa exclusão lógica que vai acabar afetando os nossos casos de uso como um todo. Então, pessoal, vamos seguir nossa saga. É isso aí e até a próxima.

---

← [Criando caso de uso de listar todas as categorias](../m06-use-cases-categoria/f345-m06-a04-criando-caso-de-uso-de-listar-todas-as-categorias.md) · [Criando caso de uso de exclusão logica - parte 2](../m06-use-cases-categoria/f345-m06-a06-criando-caso-de-uso-de-exclusao-logica-parte-2.md) →
