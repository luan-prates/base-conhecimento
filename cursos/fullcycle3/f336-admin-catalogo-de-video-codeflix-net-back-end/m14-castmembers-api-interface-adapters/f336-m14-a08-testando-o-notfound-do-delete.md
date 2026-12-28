---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 8
titulo: "Testando o NotFound do Delete"
duracao: "03:01"
status: transcrita
conteudo_id: 9163
video_id: "0f2bee3c-27fe-4b29-b86e-3ebf0ddb06bb"
temas: []
---

# Testando o NotFound do Delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Implementando o endpoint de Delete](../m14-castmembers-api-interface-adapters/f336-m14-a07-implementando-o-endpoint-de-delete.md) · [Teste do Endpoint de Create](../m14-castmembers-api-interface-adapters/f336-m14-a09-teste-do-endpoint-de-create.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Bom, na última aula, né, a gente fez ali o nosso delete. A gente rodou o teste, deu certinho, rodou, testou, né, validou que está deletando de fato. Vamos pegar aqui, está deletando de fato. Ok, vamos voltar lá no nosso teste agora e verificar, fazer aquele teste e quando não encontrar, né. Quando eu mandar deletar um item que aquele ID que eu mandei não representa nenhum item que exista na persistência. Como que procede? E, na verdade, o que deve fazer é, deve retornar um 404 também, né. Então, vamos lá. Eu vou, na verdade, aqui, vai ser muito parecido com o que a gente fez lá no get. Então, a gente pode até vir aqui no get e pegar uma boa zambada. Vem aqui.

**[00:48]** O not found. Só para garantir que também está acontecendo o not found aqui no delete. Beleza, né. End to point. Aqui, na verdade, delete. Delete. O nome do método ser not found pode se manter. Aqui a gente vai precisar de um delete. Ok. Aqui também ele vai retornar para o random detail. Já buscamos ali, né. Beleza, vou cadastrar essa galera toda. Random delete. E mando aqui um delete. Um delete no random delete. Ok. E aí, o que eu espero? Espero que ele não delete, que retorne um 400. E calma, se ele é not found, cache member, tal, not found. Ok. Então, vai ser bem rapidinho. Vamos ver, né. Se der tudo certo aqui, vai ser bem rapidinho mesmo. Vamos só executar aqui o teste, então. Not found. Not found do delete.

**[01:34]** Vamos ver se está tudo certo aqui mesmo. Opa. E boa, passando também, então. Então, beleza. Not found aqui deu certo. Uma única coisinha aqui no controller, né. A gente vem aqui. Adiciona, né. Um novo produced response type. Produced response type. Response type. E aí a gente coloca aqui, né. Type of. O nosso program details. Program details.

**[02:19]** E também, né. O nosso status, né. Que é status. Opa. Status codes. Ponto. Status 404. Not found. Ok. Beleza. Aqui era só para a gente colocar já na documentação, no Swagger e etc. Esse carinha aqui também. Já retorna um status de 404. E daí pode retornar. E bom. E é isso, então. Fechamos aí o nosso teste not found do delete. Porque ele já acontece conforme a gente precisava. Então tá belezinha. E na próxima aula a gente parte para o próximo endpoint. Beleza? Muito obrigado por estar comigo e até a próxima aula. Valeu, hein.

---

← [Implementando o endpoint de Delete](../m14-castmembers-api-interface-adapters/f336-m14-a07-implementando-o-endpoint-de-delete.md) · [Teste do Endpoint de Create](../m14-castmembers-api-interface-adapters/f336-m14-a09-teste-do-endpoint-de-create.md) →
