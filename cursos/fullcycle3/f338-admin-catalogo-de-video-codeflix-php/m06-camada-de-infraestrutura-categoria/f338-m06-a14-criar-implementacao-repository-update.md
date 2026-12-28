---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 14
titulo: "Criar implementação repository update"
duracao: "06:03"
status: transcrita
conteudo_id: 7740
video_id: "1568369c-e966-4c5b-aaa0-93d1b240e410"
temas: []
---

# Criar implementação repository update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Criar teste repository update](../m06-camada-de-infraestrutura-categoria/f338-m06-a13-criar-teste-repository-update.md) · [Testar e implementar repository delete](../m06-camada-de-infraestrutura-categoria/f338-m06-a15-testar-e-implementar-repository-delete.md) →

## Transcrição

**[00:00]** E agora, então, o que a gente tem que fazer? Fazer a nossa implementação passar pelo teste. Então, a gente fez dois testes aqui, onde a gente valida que só recebe de um caso passe uma categoria com um ID inválido e outro também que verifica se realmente alterou a categoria no DB. No caso, estou verificando se alterou, ou seja, se o retorno que ele me deu realmente alterou. A gente podia até fazer aqui no outro asset database, que a gente já viu que funciona, verificar se no próprio banco de dados em si alterou o dado. Mas, como ele já me retorna os dados que realmente foi persistido, então está ok. Mas perceba que você pode escalar nos testes cada vez mais e mais, aumentando o nível de cobertura. Então, vamos lá no nosso repositor, no nosso esquema de app, repositors, nossa aloquente, categoria aloquente repositor, perfeito.

**[00:49]** Vamos criar o nosso método update, fazer ele passar pelo nosso teste. Implementação. Implementação, método update. Agora é só realmente fazê-lo usar o update. Então aqui eu tenho a categoria que eu tenho que editar, todos os dados da categoria, legal. Então, o que a gente vai fazer? Eu faço disso, model, update. No update eu vou passar um array com todos os dados que é para alterar. A gente consegue fazer um caching desse cara aqui, vou fazer por exemplo um array. Deste dado, como os valores estão semelhantes, daria certo se, por exemplo, se olhar aqui nossa entidade, veja que aqui temos o name dessa forma, está ok, o script está ok, mas o execTV, por exemplo, já não está no padrão, ou seja, é do mesmo jeito que está na coluna do banco.

**[01:48]** Se a nossa coluna do banco tivesse o execTV com esse padrão aqui, ou seja, iniciar maiúsculo, aletar maiúsculo, estaria certo. A mesma coisa com o request e tudo mais. Então o que a gente faz? Manual mesmo, não tem como fugir. Aqui a gente vai passar item por item. Então eu passo o name que é para alterar. O mesmo não alterando o name, a gente altera o name. O que mais que a gente altera? O id a gente não altera, óbvio, porque o id de uma entidade ela é para sempre, acabou. Não é objeto de valor. Description. E eu vou alterar também o execTV.

**[02:44]** Perfeito. Agora a gente fez o update dos dados. Então agora basta simplesmente retornar. Retornar a categoria com os dados que foram atualizados. Então, aqui está faltando uma coisa. Eu simplesmente desmodel update, mas desmodel é simplesmente a instância do modelo. E acaba fazendo o erro aqui. Eu tenho que recuperar exatamente qual categoria que eu quero editar e tem que ele também ter aquele ponto. Ou seja, como eu não olhei para o teste, eu ia acabar passando a partir disso aqui. Por isso que é bom sempre olhar o teste, nunca esqueça. Então desconsidere isso daqui, que eu tenho que passar qual categoria em específico que eu vou editar. Então vamos aqui ó, recuperar a categoria.

**[03:30]** A categoria do meu DB. Vou matar a categoria DB para não confundir. A categoria, a quantidade e tudo mais. Agora se eu faço desmodel, exatamente como a gente fez aqui em cima. Se quiser até copiar para evitar isso. A gente fez isso. Recupera a categoria do DB. Se não encontrar ela, a gente só recebe. O not found recebe. E aqui eu poderia passar uma mensagem. Por exemplo, categoria not found. Podia passar o ID dela. Categoria not found. Categoria ID not found. Enfim. Não vamos mudar esse teste aqui. Como a gente já passou por ele, vamos mudar só no próximo. A gente está usando agora. Mais breve. Categoria DB. Aqui a gente tem o ID da categoria.

**[04:16]** Categoria que vem na entidade. ID. Se não encontrar, a gente só recebe ela. Categoria not found. Feito. Podia até passar aqui o ID. Categoria ID not found. Aqui a gente tem a categoria DB. Essa aqui sim eu vou editar. Feito. Aí o que acontece? A gente pode fazer isso aqui. Um categoria DB refresh. Porque ele atualiza o valor dessa variável. Porque como ele atualizou esses dados aqui, no banco, pode acontecer que essa variável não tenha o valor antigo. Apesar que em alguns testes que eu fiz no Largo, sempre ele já tem essa variável atualizada.

**[05:05]** Ou seja, com os dados que ele atualizou no DB. Mas eu vou fazer um refresh aqui, simplesmente para ter certeza que deu certo. Então, agora o que a gente faz? Aqui eu retorno um. Aqui é o meu atempenho, que é o show whatever. E retornamos a nossa variável que foi atualizada no DB. Feito. Então, teoricamente, deu tudo certo. Salvo aqui. Volto ao nosso teste. Vou dar um Ctrl Alt L. Deixa rodar. Passou certinho. Vou fazer também com o PHPExamTest. E veja que também passou certinho. Acho o PHPExamTest mais interessante. Eu particularmente gosto muito. Ele me mostra aqui exatamente qual class testou, método por método, onde falhou.

**[05:50]** Então, acho a visão dele mais coerente. Muito legal. Enfim, deu certo. Passou pelos testes. Nossa implementação passou. Está tudo ok. Então, teste ok. Implementação ok. E bora para a próxima aula.

---

← [Criar teste repository update](../m06-camada-de-infraestrutura-categoria/f338-m06-a13-criar-teste-repository-update.md) · [Testar e implementar repository delete](../m06-camada-de-infraestrutura-categoria/f338-m06-a15-testar-e-implementar-repository-delete.md) →
