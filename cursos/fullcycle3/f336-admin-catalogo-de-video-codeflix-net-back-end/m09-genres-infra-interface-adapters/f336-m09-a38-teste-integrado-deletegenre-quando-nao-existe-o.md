---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 38
titulo: "Teste Integrado DeleteGenre quando não existe o gênero"
duracao: "03:55"
status: transcrita
conteudo_id: 8609
video_id: "59cad737-0da6-4533-9686-bc09d786a87f"
temas: []
---

# Teste Integrado DeleteGenre quando não existe o gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado delete Genre](../m09-genres-infra-interface-adapters/f336-m09-a37-teste-integrado-delete-genre.md) · [Teste integrado DeleteGenre verificando exclusão das relações](../m09-genres-infra-interface-adapters/f336-m09-a39-teste-integrado-deletegenre-verificando-exclusao.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Neto Salva aqui. A gente vai continuar com o nosso teste, né, teste integrado do Use Case do Delete Gemma, porém agora vai ser o Delete Gemma quando o Gemma não existe, né? A gente espera que ele dê uma exception aí e a gente consiga pegar esse exception, né? Vamos lá, então. Vou pegar esse carinha aqui, vou duplicá-lo, trazer aqui para um novo. Beleza. Vai ser o Delete Gemma, né, throws, when. A Delete Gemma vai dar exception, né, when not found. Ok. Tem que dar exception quando não é encontrado, né, o nosso Gemma.

**[00:45]** Beleza, até aqui tudo certo, só que em vez de eu pegar o quinto aqui, né, eu vou fazer aquela questão que a gente fez. Eu vou criar um carinha novo aqui, que vai ser um guide, né? Bom, aqui como eu estou usando o var, salva var, var, né, randomGuide. Esse randomGuide vai ser o guide.newGuide. Guide.newGuide. Beleza. Guide. Ok. Não precisa importar ele. System. Belezinha. Então, randomGuide. Esse cara eu vou receber o randomGuide. Boa. Aqui, beleza, né, o useCase realmente já não retorna nada, mas aí eu vou ter um func, aqui, task, né? Func task vai ser o nosso action igual a isso aqui, esse cara é um exemplo, então, async, e vamos ver, tudo certinho. Beleza. Opa, na verdade é sim. Beleza, né, só vai executar ali. Ok. E o que eu vou verificar, né, aqui, é se ele dá o exception com a história que ele deu.

**[01:59]** Então, vamos lá. Então, action.shouldChose, na verdade é choseAsync, choseAsync, né? .withMessage, com a mensagem mesmo, vai ser o nosso do gênero, aí aqui vem o ID do gênero, notFound. Beleza. E o ID do gênero aqui vai ser o nosso random, randomEasy. Ok. E esse carinha vai ser async, então vou dar um onReach pra esperar ele. Aí, o nosso notFoundException, né, ele vem lá no nosso application, exceptions. Beleza. Bom, então, tudo certinho aqui, em tese tudo ok. Vamos ver aqui se o teste vai passar, os dois testes, a gente já roda.

**[03:09]** Bom, e belezinha também. Então, quando o gênero não existe, né, pegando o exception, tá pegando o exception aqui por fora, tudo belezinha conforme deve ser, né, conforme a gente esperava que fosse e realmente tá sendo. Beleza, então o nosso teste integrado do nosso deleteGênero já tá ok, na verdade, falta somente um caso de uso aí, né, que vai ser o próximo teste que a gente vai fazer na próxima aula, e a gente vai verificar os relacionamentos, a gente vai criar um gênero com os relacionamentos e, ao final, verificar se foram excluídos os relacionamentos que a gente espera também. Beleza? Bom, vou quebrar e terminar na próxima aula só pra também não ficar uma aula muito grande, né, porque a parte dos relacionamentos vai ser um pouquinho maior e também pra gente separar os assuntos certinhos e ficar mais fácil com diferenças futuras. Beleza? Bom, muito obrigado por estar comigo e até a próxima aula, hein. Abração. Valeu!

---

← [Teste integrado delete Genre](../m09-genres-infra-interface-adapters/f336-m09-a37-teste-integrado-delete-genre.md) · [Teste integrado DeleteGenre verificando exclusão das relações](../m09-genres-infra-interface-adapters/f336-m09-a39-teste-integrado-deletegenre-verificando-exclusao.md) →
