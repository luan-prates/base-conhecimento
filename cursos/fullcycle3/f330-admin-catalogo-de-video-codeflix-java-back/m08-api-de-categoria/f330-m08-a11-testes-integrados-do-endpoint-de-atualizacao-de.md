---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 11
titulo: "Testes integrados do endpoint de atualização de categoria"
duracao: "05:53"
status: transcrita
conteudo_id: 8561
video_id: "b7542237-a9d4-4510-b74c-4779faf89143"
temas: []
---

# Testes integrados do endpoint de atualização de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Implementando o error handler para not found exception](../m08-api-de-categoria/f330-m08-a10-implementando-o-error-handler-para-not-found.md) · [Implementando o endpoint de atualização de categoria](../m08-api-de-categoria/f330-m08-a12-implementando-o-endpoint-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai começar o TDD, os testes do update de categoria do nosso endpoint que vamos estar criando. Então vamos lá, vamos aqui direto para o search test, infrastructure API category test. Aqui tem um arquivinho que eu acho que criou sem querer, vou apagar. E beleza, então estamos aqui no nosso teste de infraestrutura, já tem alguns, os últimos que a gente andou criando, e eu vou copiar o valid aqui de create, ou de getPred, e vou trazer aqui para baixo. Assim como os outros, vamos lá no update, category, aqui.

**[00:49]** Vamos pegar o nomezinho bonito, este primeiro teste, cenário feliz, e vamos colocar aqui. Beleza, então o que a gente vai fazer agora? Primeiro de tudo, a gente vai criar um id mock, que é o id que a gente vai fazer o update, o id do recurso que vamos fazer o update. Beleza, então feito isso, agora o que a gente precisa fazer é o seguinte, vamos injetar aqui o nosso binzinho, ele ainda não está aqui, cadê? Temos o create, o getPred, private updateCategoryUserCase, mockbin, beleza, agora a gente pode mockar lá embaixo, que quando vier uma chamada para updateCategoryUserCase com N, aí deveríamos retornar, é um id de updateCategoryOutput.

**[01:48]** Então vamos primeiro fazer o cenário felizão, retornando um write, updateCategoryOutput, e o nosso, vamos adequar aqui para retornar uma string, ao invés do categoryId, igual a gente fez com o createCategoryOutput. Então, beleza, e aí a gente até pode criar uma sobrecarga aqui para ficar um pouquinho mais mnemônico, que é string, unid, e retorna aqui simplesmente o id, e a gente vai usar aqui então o expectedId, show de bola.

**[02:35]** Agora aqui a gente vai usar o put, então é só digitar aqui, o próprio IntelliJ já dá a sugestão de autocompletar para a gente, porque ele já importou estaticamente alguns outros métodos dessa classe. Então, put para esse cara, expectedId, beleza, e aí a gente vai ter que pôr um content aqui. Quem é esse content? O content é o input que a gente vai criar, então newUpdate, ah tá, a gente ainda não tem, então vamos criar, da mesma forma como a gente criou lá para o create, a gente vai vir até o category, models, e a gente vai copiar esse cara, vamos colar aqui, vamos colocar o nome de update, show de bola, agora sim a gente pode usar esse cara, beleza, e aí passando name, description, e o isActive, deixa eu colapsar aqui, beleza, então finalVar, a command, igual a isso aqui, show de bola.

**[03:40]** Então agora a gente tem que passar para cá, com o nosso querido mapper, writeValueAsString, beleza, colocamos o conteúdo na requisição, agora vamos ver, endPerformRequest, endPrint, ok, e aqui embaixo no demo a gente vai esperar um isNoContent, ou um isNoContent, ou o isOk, daqui tanto faz na verdade, e headerContentTypeApplicationJson, beleza, o jsonPath a gente vai remover porque esses caras a gente não vai retornar, se a gente vai retornar um noContent não faz sentido, e aí a gente vai acertar esses valores aqui no nosso querido updateCategoryUseCase, então daquele mesmo jeito que a gente já está acostumado, cmd, quebrar uma linha aqui, e object equals, então equals expectedName igual a cmd.name e expectedDescription igual a cmd.description e por último, expectedExecutive igual a cmd.executive show de bola, assim a gente verifica as três propriedades que a gente passou na requisição são os mesmos valores que o nosso useCase está recebendo, então vamos rodar esse testezinho aqui, ele provavelmente vai falhar,

**[05:20]** porque a gente não implementou aqui no categoryAPI, correto? Correto, então vamos deixar falhar, para garantir que o primeiro passo do nosso TDD está em vermelho, e em seguida a gente parte para criar de fato o nosso método aí show de bola, então falhou, na aula seguinte a gente vai criar o nosso método updateCategory o nosso endpoint, nossa rota de atualização de categoria, então é isso, vejo vocês na próxima aula.

---

← [Implementando o error handler para not found exception](../m08-api-de-categoria/f330-m08-a10-implementando-o-error-handler-para-not-found.md) · [Implementando o endpoint de atualização de categoria](../m08-api-de-categoria/f330-m08-a12-implementando-o-endpoint-de-atualizacao-de.md) →
