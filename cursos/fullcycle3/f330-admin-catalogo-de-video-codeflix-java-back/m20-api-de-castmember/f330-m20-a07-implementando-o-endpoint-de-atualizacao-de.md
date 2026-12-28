---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 7
titulo: "Implementando o endpoint de atualização de castmember"
duracao: "04:48"
status: transcrita
conteudo_id: 9276
video_id: "3e05fb79-7f98-446e-a632-6528d492a419"
temas: []
---

# Implementando o endpoint de atualização de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Testes integrados do endpoint de atualização de castmember](../m20-api-de-castmember/f330-m20-a06-testes-integrados-do-endpoint-de-atualizacao-de.md) · [Testes integrados do endpoint de delete de castmember por id](../m20-api-de-castmember/f330-m20-a08-testes-integrados-do-endpoint-de-delete-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer a implementação do nosso UpdateCastMemberById Então, bora lá, a gente precisa já criar o modelzinho aqui de request, das coisas que vamos receber no payload, então já vamos criar ele aqui javaclass record UpdateCastMemberRequest, ok, então esse cara vai ter o name e esse cara vai ter o CastMemberType ponto, ou melhor, type, show de bola é simples e bem parecido com o que a gente está recebendo ali no create exatamente, então beleza, já fizemos aqui a adequação agora a gente tem que vir aqui no API, na nossa interface e declarar esse novo recurso de entrada, então deixa eu copiar isso aqui, trazer aqui pra baixo e vamos atualizar aqui, ele vai ser o UpdateById, ele vai retornar um ResponseEntity de qualquer coisa aqui vai ser o PutMapping, e aí a gente vai, vamos quebrar uma linha aqui Produces, e tem também o Consumes, beleza, Operation, o Operation vai ser o UpdateCastMemberById, ResponseCastMemberUpdated

**[01:45]** CastMemberWasNotFound, e aí vamos ter mais um aqui que é o 422 EvalidationErrorWasThrown, beleza, então a gente vai receber aqui na URL, vai vir da URL, passVariable e vai vir do Payload um RequestBody que vai ser no caso o nosso querido UpdateCastMemberRequestBody, beleza, então já declaramos o nosso recurso aqui no nosso API, agora a gente precisa criar a implementação aqui no Controller, vamos trazer aqui justamente o nosso caso de uso, então UpdateCastMemberUseCase, e vamos aproveitar a IDE pra injetá-lo aqui no nosso construtor, Final, não podemos deixar sem Final, e vamos também fazer aqui o lance do ObjectsRequiresNull, beleza, então o nosso Update está injetado e pronto para usar, assim como no Create, a gente vai criar, instanciar aqui o comando .ifid, abody.name, abody.type, finalvar a command, um comando final nos parâmetros, isso aqui vocês já precisam estar tirando de letra, final nos

**[03:25]** parâmetros, e agora a gente vai chamar o dis.updateCastMember.execute passando um comando ifinalvar output aqui, a gente vai retornar um responseEntity, ok do output, o output é um cara que só tem o identificador, bacana vamos até o CastMemberAPITest agora pra ver como que tá esse esse cara aqui é o NotFound, esse cara aqui ele não está muito adequado né o NotFound, na verdade, a mensagem de erro é outra, não é esse do could not update aggregate, a mensagem de erro do NotFound é essa aqui, vamos colocar lá NotFound, beleza, bom vamos agora rodar todos os nossos testes para ver se eles estão passando, ou se precisa fazer alguma pequena adequação, e excelente todos os nossos testes passaram, adoro TDD, adoro, bom espero que vocês tenham gostado, vejo vocês na próxima aula

---

← [Testes integrados do endpoint de atualização de castmember](../m20-api-de-castmember/f330-m20-a06-testes-integrados-do-endpoint-de-atualizacao-de.md) · [Testes integrados do endpoint de delete de castmember por id](../m20-api-de-castmember/f330-m20-a08-testes-integrados-do-endpoint-de-delete-de.md) →
