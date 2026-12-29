---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Observabilidade com Elastic Stack"
modulo: "Elasticsearch Features"
aula: 2
titulo: "Index Mapping"
duracao: "06:35"
status: transcrita
conteudo_id: 1510
video_id: "b929b858-e355-4279-a66e-86d4ce53a891"
temas: []
---

# Index Mapping

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Observabilidade com Elastic Stack](../dp23-observabilidade-com-elastic-stack.md) › [Elasticsearch Features](dp23-m03-elasticsearch-features.md)

← [Elasticsearch CRUD](../m03-elasticsearch-features/dp23-m03-a01-elasticsearch-crud.md) · [Index Settings](../m03-elasticsearch-features/dp23-m03-a03-index-settings.md) →

## Transcrição

**[00:01]** Fala pessoal, bem-vindos a mais uma aula e nesta aula falaremos sobre Index Mapping e Index Settings. Perfeito, então vamos começar definindo o que seria um Index Mapping. O Index Mapping em Elasticsearch é a definição de quais campos o índice terá e quais tipos de dados cada campo armazena, além de como esses campos serão indexados e pesquisados, por exemplo, Text, Keyword, Integer e Boolean. Nada mais é, o Index Mapping nada mais é do que simplesmente... o esquema de uma tabela em um banco de dados relacional, perfeito? Então, aqui no Elasticsearch é justamente como a gente vai definir os nossos campos e quais tipos de dados serão esperados para serem armazenados naqueles campos, perfeito? Então, se a gente olhar essa imagem aqui em mais detalhes... A gente vai ver que é essa estrutura aqui que a gente segue para definir um mapping no Elasticsearch.

**[00:51]** Então, como eu te disse, tudo é via API REST. Então, para você definir o mapping é via JSON também. E você vai definir aqui, por exemplo, o nome do seu campo e qual é o tipo dele. Se é tipo text, se é tipo keyword. A gente vai explicar mais para frente a diferença entre o tipo text e keyword. Mas, no momento, o que vocês precisam entender é que ambos são strings. Ambos são para armazenar strings. Nós temos o nosso campo integer e nós temos o nosso campo boolean. Então, a partir do momento que a gente define os nossos mappings... Para qualquer documento que a gente for armazenar no nosso index, é esperado que esses documentos respeitem os mappings que foram definidos. Então, a partir do momento que eu faço isso, esse meu documento 1 tem que seguir esse padrão. Então, ele tem que armazenar uma string nesse campo.

**[01:38]** E aqui, por exemplo, ele não poderia armazenar um valor de string no campo quantity. Se eles não fizerem isso, esse documento será rejeitado na hora de tentar inseri-lo no index. Perfeito? A mesma coisa para qualquer outro documento após a definição do mapping. Aí você pode se perguntar, mas poxa, quando é que eu defino o mapping, Guilherme? A gente define o mapping na criação do índice. Então, vamos lá. No nosso exemplo prático, a gente vai aqui no DevTools novamente. E a gente viu na nossa última aula que a gente inseriu um documento automaticamente. Então, vamos fazer isso aqui novamente. O índice ingredients não existe, tá bom? Então, só para mostrar aqui para vocês. Index not found, perfeito. A gente consegue ver que ele não existe no momento. Então, se eu fizer um put ingredients e colocar aqui doc1 nome tomate quantidade 10, ele vai criar o meu índice automaticamente para mim e também já vai inserir esse documento de forma automática.

**[02:43]** E agora que vem uma parte importante, ele vai inserir esse documento de uma forma automática para mim. Como vocês podem ver, ele criou o documento tomate. Mas olha que legal, tem uma API chamada underscore mapping. Ele também já vai definir um mapping automático para nós, Tá bom? Então, se você ver aqui, nesse index ingredients, Ele definiu automaticamente que o tipo do meu campo quantidade é long, Porque ele identificou um valor numérico, e o tipo do meu campo nome é text, E ele tem um subfield chamado keyword. A gente também vai explorar esse conceito mais à frente no curso. Mas o que vocês precisam ver aqui é que o Elastic Search fez isso de uma forma automática. Na maioria das vezes... Isso pode ser bem legal, Mas isso traz muita pouca previsibilidade e isso Pode acontecer alguns erros de algum campo Não ter sido mapeado conforme você esperava e causar Conflitos durante a indexação dos seus dados. Então, Normalmente é recomendado que, para todos os índices, você Tenha um mapping previamente criado para eles, Para que você tenha de maneira clara quais são os tipos de dados Que são esperados de serem armazenados em cada um dos campos.

**[03:50]** E aí, beleza Guilherme, mas como eu posso fazer isso? Então, vamos lá seguir o exemplo que a gente tem aqui. Então, vamos adaptá-lo para cá. Então, a gente vai deletar primeiramente esse índice, tá bom? E, ao invés de criar o índice já inserindo o documento, A gente vai simplesmente criar o índice. Então, se a gente vier aqui em input, ingredients, A gente vai colocar o nome do nosso índice. Só que a gente não vai passar um underscore doc para inserir algum documento. A gente vai simplesmente abrir o corpo da requisição. E aqui a gente vai definir uma chave chamada mappings. No mappings, eu tenho uma função chamada properties, E abaixo de properties é onde eu vou começar a definir meus campos. Então, eu quero definir que o meu campo nome vai Ser do tipo keyword. Opa, perdão. O meu campo nome vai ser do tipo keyword.

**[04:45]** E o meu campo quantidade vai Ser do tipo integer. Perfeito? Então, aqui... Eu estou praticamente dando um create table no SQL E definindo qual vai ser meu esquema. É a mesma analogia do que nós estamos fazendo aqui. Nós estamos criando o nosso índice agora, Definindo qual vai ser o mapping esperado para ele. Então, se a gente executar esse comando, O nosso índice foi criado com sucesso. E, se a gente for tentar olhar o mapping dele aqui agora, olha Só, está bem diferente do que o outro que foi definido automaticamente. O outro foi definido como long e ele criou um campo Do tipo text e um subfield do tipo keyword. Aqui a gente tem o nosso índice respeitando exatamente O que foi definido no nosso mapping.

**[05:30]** O campo nome sendo definido como keyword e o campo quantidade sendo definido como integer. Então agora, se eu tentar inserir um documento, ele vai continuar respeitando o nosso mapeamento, tá bom? Ele não vai mudar isso com qualquer documento inserido. Como a gente pode ver aqui, já foi inserido, mas ele continua com o mesmo mapeamento previamente definido. E se eu tentar inserir um documento fora do padrão, vamos tentar, por exemplo, eu vou colocar doc2 e vou mudar a quantidade aqui para test. Olha que interessante, ele me deu um erro de bad request. Por quê? Na hora que ele tentou fazer o parsing... desse campo quantidade que eu setei aqui, ele não conseguiu fazer o parsing dele para o valor inteiro. Ou seja, porque eu estou colocando uma string, ele não conseguiu mapear isso como inteiro, e por isso ele me deu um erro na hora de armazenar o valor desse documento, me retornando um 404. E isso é esperado nesse tipo de cenário, justamente porque eu estou definindo um documento agora de entrada com um mapeamento que não é o esperado pelo índice.

**[06:29]** Perfeito? É isso que eu tenho para a aula de hoje, pessoal. Aguardo vocês na próxima aula.

---

← [Elasticsearch CRUD](../m03-elasticsearch-features/dp23-m03-a01-elasticsearch-crud.md) · [Index Settings](../m03-elasticsearch-features/dp23-m03-a03-index-settings.md) →
