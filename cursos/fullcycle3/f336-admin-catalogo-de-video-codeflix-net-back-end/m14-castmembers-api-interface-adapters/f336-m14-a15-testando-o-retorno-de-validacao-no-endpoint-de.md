---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 15
titulo: "Testando o retorno de validação no endpoint de Update"
duracao: "05:43"
status: transcrita
conteudo_id: 9170
video_id: "8b24a1da-b670-4b8b-9276-d8d5c0f921bd"
temas: []
---

# Testando o retorno de validação no endpoint de Update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Testando o NotFound do Update](../m14-castmembers-api-interface-adapters/f336-m14-a14-testando-o-notfound-do-update.md) · [Primeiro teste do endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a16-primeiro-teste-do-endpoint-de-listagem.md) →

## Transcrição

**[00:00]** Opa! Para o pessoal, seja muito bem-vindo e muito bem-vinda a mais uma aula. E bom, na última aula, né, a gente acabou fazendo aqui o nosso teste do 404 if not found. Porém, se a gente vier aqui no controller, a gente também, né, seria de bom tom a gente vir aqui e alterar, né, também o tipo de resposta que ele pode retornar. Então, vamos lá. Vou adicionar um producesResponse aqui. producesResponse.type, né, e aí eu falo que ele também vai fazer um typeof programDetails com 404, né. statusCode.status404 not found. Beleza? Bom, é isso, só esse ponto que faltou no outro, né, que aí a gente já documenta aqui que ele retorna um 404 também.

**[00:49]** E agora, a gente vai testar outro corner case, que é quando ele não, né, quando ele não validar a entidade, na criação da entidade, né. Vamos lá. Vou colocar aqui um novo cara, né. Vai ser returns 422, né, if there are validation errors. Se existirem erros de validação, né, se haver erros de validação. Erros, ok? Então, ok, vamos colocar aqui também, beleza. E aqui vai ter uma erradicação, porque o newName, na verdade, a gente pode copiar exatamente, na verdade não precisa, mas vamos copiar exatamente o que a gente fez aqui no primeiro, e aí depois a gente altera.

**[01:36]** Vou pegar esse cara, na verdade eu vou até aqui, só até aqui que eu quero copiar, aí essa parte aqui do assertion eu posso tocar. E aqui o que eu vou fazer? Beleza, peguei o exemplo aqui, só que o newName vai ser um newName vazio, não vai ter nada nele, ok? E aí o que eu espero? Espero que ele me retorne, na verdade, um problema de tail, né, porque, poxa, não tem nada, vai dar erro de validação, eu espero que chegue um problema de tail aqui, problema de tails. Beleza. E aí aqui, então, já não vai ter isso aqui, ah, na verdade vai ter sim, né. E o problema de tails vai ser, né, validationsErrors e name, name should be, should not be, né, name should not be empty or new.

**[02:29]** Não sei bem se é essas validações aqui, se é realmente essa mensagem de erro, mas a gente vai descobrir já, na hora que a gente rodar o teste, ok? Vamos rodar. Vamos lá, vamos ver, rodando, ele deu um erro. Perdeu, né, esperava que o código fosse 404, ah, é verdade, novamente não mudei o status code aqui, né, ctrl-c, ctrl-v dá essas, 422, approximately, beleza, vamos lá rodar o teste novamente, provavelmente agora vai dar algum erro ali na mensagem, que eu não me lembro bem se era essa mensagem, mas vamos ver, ah, vai rodar, tchan, tchan, tchan.

**[03:44]** Opa, beleza, o title, era esperado que o title fosse ValidationErrors, mas o que encontrou foi OneOrMoreValidationErrorsForCurrents, tchan, tchan, tchan. Vamos pegar esse cara aqui, OneOrMoreValidationErrorsForCurrents, ok, teste, vamos lá rodar esse cara novamente. Vamos ver, tchan, tchan, tchan, e belezinha, agora bateu, bateu as mensagens, bateu o retorno, certinho, e novamente, na verdade está passando, mas novamente aqui a gente tem uma outra resposta, né, então eu posso pôr aqui, ProducesResponseType, e qual que é o type?

**[04:45]** Type of ProgramDetails, ProgramDetails, e qual que é a resposta na verdade, o status, o code que ele pode retornar nesse ProgramDetails, 422, approximately. Opa, 422, ah tá, status 422, que que deu aqui, status code, status 422, approximate. Boa, não sei o que aconteceu ali, que ele parou de sugerir o nome correto, mas é isso, então, bom, mais esse Corner Case aí do Update, e a gente encerra aí nosso Endpoint de Update, na próxima aula a gente parte pra Vistagem, que é o nosso último Endpoint, e aí a gente já fecha toda a parte de Cast Member também, beleza?

**[05:38]** Bom, brigadão aí pela presença, e até a próxima aula, abração, valeu!

---

← [Testando o NotFound do Update](../m14-castmembers-api-interface-adapters/f336-m14-a14-testando-o-notfound-do-update.md) · [Primeiro teste do endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a16-primeiro-teste-do-endpoint-de-listagem.md) →
