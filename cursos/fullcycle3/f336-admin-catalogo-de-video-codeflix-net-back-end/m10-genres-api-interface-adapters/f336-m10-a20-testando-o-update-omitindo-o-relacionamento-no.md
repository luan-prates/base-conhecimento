---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 20
titulo: "Testando o update omitindo o relacionamento no payload"
duracao: "05:13"
status: transcrita
conteudo_id: 8770
video_id: "748de224-a958-4805-afdd-05ae585f98e3"
temas: []
---

# Testando o update omitindo o relacionamento no payload

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Testando o update com um id de categoria inválido](../m10-genres-api-interface-adapters/f336-m10-a19-testando-o-update-com-um-id-de-categoria-invalido.md) · [Criando o primeiro teste do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a21-criando-o-primeiro-teste-do-listgenres.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E nessa aula aqui a gente vai partir aí pra testar o nosso relacionamento ainda, né, aqui do Update. Porém, agora vai ser um teste diferente, vai ser... Eu vou fazer a mesma coisa que eu fiz aqui, nesse carinha aqui, que eu testava o relacionamento. E vou testar esse relacionamento, porém, sem alterar nada, né, do que eu já tinha. Então aqui, Update Genre, Without Relations, né. Na verdade, Update Genre, Persists Relations, né. Persists... Persists Relations... When... After... Not Informed, né. Quando não é informado.

**[00:45]** Not Present. In Input. Beleza, quando não tiver presente no Input. In Input. Update Genre, Persists Relations. Na verdade, eu acho que já não precisa do Update Genre aqui, né. Persists Relations, When... When Not Present in Input. Quando não tiver presente no Input. Bom, até aqui tá tudo certo. Talvez, depois a gente pense num nome melhor pro nosso teste aí, né. Mas o que eu quero é que ele persista o relacionamento que já tem, né. Quando eu não passar no Input, não, no relacionamento, né. Então, aqui. Bom, aqui eu criei todo o relacionamento, né. Aqui eu criei um New Relations, porém agora eu não quero usar New Relations, né.

**[01:34]** Eu quero atualizar e manter o mesmo Relations que ele já estava. Então, vou tirar esse cara daqui. Eu deixo aqui ele fazendo o que ele já estava fazendo, né, o relacionamento. Na verdade, o Input certinho como já estava, sem a lista de novos IDs, ok. E aqui, então, nesse carinha, eu quero que seja equivalente ao nosso Target, né. O que a gente já tinha passado mesmo. TargetError.Categories, ok. Opa, volta ali. Isso, TargetError.Categories. E aqui também, eu quero que esse de baixo aqui também seja equivalente a esse cara, né. O que vem do banco e não se mantém. Ou seja, mesmo eu não passando aqui os IDs, eu quero que ele não atualize nada e mantenha o que já estava. É isso aí que a gente está buscando aqui. Então, vamos ver se é isso mesmo que ele vai fazer. Bom, esse teste que eu escrevi aqui já está testando isso.

**[02:21]** Então, vamos lá. Vamos só ver aqui o nome, né. Então, Persist Relations when not present in Input. Ok, vamos lá. Acho que aqui... Ah tá, é que eu não coloquei o nome, né. Cadê nosso carinha? Esse cara aqui. E vamos lá. Então, vamos ver se ele vai manter. Se ele manter, fechou. Fechamos aí as questões do Update também. Só verificar. Ah, perfeito, perfeito. Manteve mesmo. Então, fechamos aqui. Vamos só lá na nossa implementação, né. Aqui nos Solutions.

**[03:07]** Source, API. Lá na nossa API a gente tem os Controllers e aqui o Genre, né. Então, vamos ver aqui o Update. Delete. GetById, ok. Create. E o nosso Update Genre. Beleza, aqui no Update Genre. A gente marcou que ele pode retornar um 400, Bad Request, ok. E um 200, quando atualizado. Perfeito. Só que aqui a gente viu que ele também pode retornar um 422, né. 422. Um próximo, que bom, né. E um 404, né, quando ele não encontrar também. 404. Not Found. E o Bad Request, a gente acaba não retornando o Bad Request, né.

**[03:54]** A gente não fez nenhum caso ali que retornasse o Bad Request certinho. Então, era 422 ou 404. Então, em tese, esses dois que a gente espera que ele retorne. Bom, aqui então, o tipo de retorno, no caso de erro, vai ser um Problem.Details. Problem.Details. E também um tipo de erro aqui, no caso de falha de não encontrar, Problem.Details também. Só para atualizar esse carinha. Bom, nossos testes aqui estão todos passando no nosso Update General. Vamos rodar todos aqui só para garantir, né. Nada que a gente fez quebrou. Mas, por enquanto, a gente só fez testes, então, para garantir o que a gente já havia feito. Então, está tranquilo. Vamos só ver aí se está certinho mesmo. E aí a gente já parte para o próximo. Perfeito, então.

**[04:40]** Bom, tudo resumidinho com o nosso Update General. Então, na próxima aula, a gente estarta aí o nosso próximo Endpoint, né. Que vai ser o de listagem, ok? Bom, espero que vocês tenham gostado. Espero que vocês estejam curtindo, assim como eu também estou curtindo aqui. E, na próxima aula, a gente estarta aí a parte de listagem que vai ser interessante pra caramba, né. E vai ser um pouco parecida com o que a gente fez lá no nosso, no Category. Porém, agora, a gente tem relacionamento, né. O que vai trazer algumas complexidades a mais ali. Mas a gente já estarta ele aí, já fecha ele, beleza? Bom, obrigadão por estar comigo e até a próxima aula. Abraço, hein. Valeu!

---

← [Testando o update com um id de categoria inválido](../m10-genres-api-interface-adapters/f336-m10-a19-testando-o-update-com-um-id-de-categoria-invalido.md) · [Criando o primeiro teste do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a21-criando-o-primeiro-teste-do-listgenres.md) →
