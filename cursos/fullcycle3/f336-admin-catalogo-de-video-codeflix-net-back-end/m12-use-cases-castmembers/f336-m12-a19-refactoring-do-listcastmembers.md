---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 19
titulo: "Refactoring do ListCastMembers"
duracao: "07:26"
status: transcrita
conteudo_id: 8900
video_id: "ac5ecc89-2d5a-4814-a4cd-3a20e70e88ed"
temas: []
---

# Refactoring do ListCastMembers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Testando o retorno vazio do ListCastMembers](../m12-use-cases-castmembers/f336-m12-a18-testando-o-retorno-vazio-do-listcastmembers.md) · [Introdução ao capítulo](../m13-infra-castmembers/f336-m13-a01-introducao-ao-capitulo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, nessa aula aqui a gente só vai dar uma repassada, né? Bom, fizemos aí os dois testes, né? O teste quando estiver vazio, o teste para verificar se ele está passando os dados certinhos para o repositório, né? O nosso use case list cache members. Então, está tudo certinho. Só nessa aula aqui, eu voltei recentemente para a gente fazer um refactoring. Refactoring rápido aqui, no nosso use case. E se a gente ver aqui no use case, list cache members, esse cara aqui, né? Acabou ficando um pouquinho grande aqui, sendo que é até um pouco difícil a leitura. Sendo que ele faz pouca coisa, né? A maioria aqui é instanciando o input, instanciando o output. Então, coisas aí que são mais triviais acabaram tomando conta do nosso método e dificultaram a leitura dele.

**[00:48]** Então, a gente pode fazer um refactoring rápido aqui para a gente melhorar essa leitura. Então, como que eu posso fazer esse search input aqui? Em tese, eu poderia, do meu próprio input aqui, fazer um tuple search input. Vamos fazer aqui, só para exemplificar. Eu vou lá no nosso input do repositório. Perdão, o input, na verdade, do use case. E aqui eu vou fazer um public. Vai retornar um search input. E eu vou chamar ele de true search input. E aqui o que eu vou retornar vai ser isso.

**[01:34]** Vou fazer isso aqui. E aqui eu já não preciso desses caras. Na verdade, eu posso até, vou colocar na visão aí. E, bom, é isso. Então, o true search input, a gente pode só vir aqui e dar um new. Inclusive, eu posso até testar esse cara aqui. Só ver o que ele está reclamando verde aqui. List cast members true search input hides nearest member by native list input true search input. Eu não acho, até que a gente já tem um search input. Então, deixa eu só ver aqui no nosso real. A gente já tem um search input. Então, melhor ainda.

**[02:19]** A gente não precisa nem desse refactoring aqui. A gente pode vir direto no nosso item aqui. Para o nosso use case. E dar um true search input, então. Então, eu venho aqui, faço o request. True search input. E pronto, ele já vai me trazer o input certinho que eu preciso. Então, aqui eu posso até colocar na mesma linha esses caras. Já ficou bem fácil aqui de ver. Então, aqui a gente já tem um true search input aqui. Que já vai facilitar a nossa vida. E agora, também é o nosso output. Vamos ver se a gente já tem algo ali implementado também. Vamos lá na base. Não, esse carinha a gente não tem, né? Então, eu posso fazer aqui um true output, né?

**[03:07]** Na verdade, um true listCastMemberOutput. Então, vamos... Na verdade, eu vou fazer um from, né? No listCastMemberOutput, eu vou fazer um from search output. Seria o ideal. Então, eu vou pegar esse carinha aqui. Na verdade, eu vou pegar todo esse carinha. Vou tirar daqui, né? Vou lá no nosso output. ListCastMemberOutput. Vou fazer um public. Um static mesmo. Public static. E esse cara vai me retornar ele próprio, né? O listCastMemberOutput. Que vai ser o from search output. Search output.

**[03:53]** Que vai receber, né? Um search output aqui. Que vai ser um search output. Ok, então esse cara, ele vai me retornar... Esse cara aqui. Só trazer aqui o search output. Ok, só ver o que ele está dando de novo. Use the generic type search output. Ah, na verdade, a gente precisa passar aqui, né? Qualquer entidade de raiz de agregação, né? E aqui é o nosso cast member. Cast member. Vamos ver se ele já consegue pegar aqui. Não, me parece que não. Deixa eu ver se tem um domenio aqui.

**[04:39]** Não. Então vamos lá. Domain. Entity. Cast member. E aqui eu trago para o domenio. Venho aqui, faço um domenio. Entity. Vai ser igual, né? Catalog, application. Na verdade, não application, né? Domain.Entity. Beleza. Agora está tudo certinho. Entity, né? Eu vou receber um search output. E vou retornar um novo list search output. Eu posso fazer assim. E vou retornar fazendo exatamente o que a gente fez. Lá no nosso... No nosso output.

**[05:25]** Perdão, né? No nosso use case. Então aqui no use case, eu venho aqui e faço isso. E aqui eu passo o search output. Então, a gente meio que melhorou aí a legibilidade, né? Melhorou bastante a legibilidade desse código. Porque, bom, aquilo que é a criação de objeto ali, instanciação e etc, a gente jogou para esses métodos, né? Para esses métodos de mapeamento. E assim ficou bem mais fácil. Agora a gente consegue ver de maneira muito mais legível e entendível aí o que está acontecendo, né? Primeiro eu peguei o search, passando o nosso request para um search input, na verdade. Aí ele me deu o output. Esse output eu transformei em listCachedMembersOutput e retornei. Vamos só rodar o teste novamente para ver se continua tudo belezinha.

**[06:11]** Vou rodar o teste aqui desse carinha todo. Vamos lá. Opa, um ponto e vírgula faltou em algum lugar. Sempre vamos ver aqui. Bom, vamos rodar novamente. Aqui, run. E bom, belezinha. Tudo passando, né? Aí a gente fez um leve refactor para melhorar a legibilidade e está tudo certo. E bom, a gente fecha então aqui o nosso listCachedMembers, fecha todos os use cases referentes ao CachedMembers. Nas próximas aulas aí a gente parte para um novo capítulo, onde a gente vai tratar da parte de infra, né? Na verdade, da camada de infra.

**[07:07]** A gente vai partir para o repositório, implementar e aí a gente vai seguir como a gente seguiu nos outros. Fazendo ali também o teste, já vai ser um teste integrado, né? Mas a gente vai partir para matar essa parte de infra agora. Beleza? Muito obrigado por estar comigo nessa aula e até a próxima. Abração. Valeu! Legendas pela comunidade Amara.org

---

← [Testando o retorno vazio do ListCastMembers](../m12-use-cases-castmembers/f336-m12-a18-testando-o-retorno-vazio-do-listcastmembers.md) · [Introdução ao capítulo](../m13-infra-castmembers/f336-m13-a01-introducao-ao-capitulo.md) →
