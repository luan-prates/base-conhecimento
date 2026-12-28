---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 11
titulo: "Testando a validação do Create"
duracao: "05:23"
status: transcrita
conteudo_id: 9166
video_id: "b5c6f472-49bd-467f-b8df-f205486444a0"
temas: []
---

# Testando a validação do Create

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Implementando o endpoint de Create](../m14-castmembers-api-interface-adapters/f336-m14-a10-implementando-o-endpoint-de-create.md) · [Escrevendo o teste do endpoint de update](../m14-castmembers-api-interface-adapters/f336-m14-a12-escrevendo-o-teste-do-endpoint-de-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E, bom, dando prosseguimento aí, na verdade, antes de ir para o próximo endpoint, eu estava pensando, o create também tem um cenário de validação que ele pode retornar um erro de validação. E seria legal a gente verificar se os erros de validação estão chegando certinho para fora do endpoint. Então, vamos voltar aqui no nosso teste, fazer um outro teste rápido aqui. Nosso cache member, o nosso create cache member, beleza, puxar esse cara, beleza. Vou duplicar aqui, esse carinha aqui, que é o nosso create. E vou criar um cara aqui, chamado throwWhenNameIsEmpty, que é essa é a validação que a gente tem. Então, eu venho aqui, cache member create, ok, e esse teste vai se chamar throwWhenNameIsEmpty.

**[00:54]** Na verdade, aqui, a gente poderia só colocar uma exclamação para ele parar de reclamar, nesse ponto aqui, e aqui também o mesmo, ok. Mas, na verdade, aqui não vai precisar mais, aqui não teríamos isso aqui. Esse aqui, beleza. O que eu vou fazer? Aqui eu peguei o exemplo, né, só que o name aqui, eu vou acabar passando um name empty, vazio, ok. E esse cara, o que ele tem que me retornar? Na verdade, ele não vai me retornar esse teste aí, que é a response, não, ele vai me retornar um problemDetails. Ok, problemDetails. Ok, problemDetails, belezinha. Então, aqui, beleza, eu vou duplicar se esse cara não é nulo, o response realmente não pode ser nulo. Esse cara aqui tem que me retornar um 422, falando que, opa, alguma coisa aí deu errado, 422 is impossible, beleza. E, bom, o output também não pode ser nulo, né, e aí eu verifico aqui, né.

**[01:54]** Output.type should be Na verdade, nem o type, né, é o title, né. O title should be gradationErrors, eu não lembro se é arte gradationErrors Eu não lembro se arte é isso ou não, mas vamos fazer o teste, né, aí a gente pega o retorno e já vê se é isso ou não aí mesmo. E por que que é bom fazer isso, né, claro, já a validação tá pequena, mas daqui a pouco a validação começa a ficar um pouco mais complexa, as quantidades crescem pra se dar, né, pra dar fit com outras necessidades do negócio, e aí é bom a gente garantir que tá chegando as mensagens bonitinhas aqui, sempre que o erro de validação acontecer.

**[02:42]** Beleza, vamos lá. Bom, vou dar o teste, que deu ruim. Ele falou que o title precisava ser validaçãoErrors e o title veio one or more validaçãoErrors occurred. Ah, boa. Vamos pegar aqui, vai ser esse, né. Opa. Esse aqui é o texto que a gente tem que procurar. Beleza, então é esse aqui. One or more validaçãoErrors occurred. Será que tá errado aqui o occurred? Ah, beleza. E esse cara aqui, a gente pode chamar, na verdade o detalhe, né, o detalhe vai ser name should not be empty Vamos ver se a gente lembra certinho aqui desse cara. E aqui também eu posso pôr exclamação, né, porque eu já garanti que não é nulo. Beleza, vamos lá, vamos rodar esse cara.

**[03:54]** You run. Bom, deu erro, vamos ver aqui o que foi. Falou que o detalhe deveria ser, na verdade a gente esperava, né, name should not be empty or null e o que veio foi name should not be empty or null. Ah, sem o ponto. É, somente o ponto aqui, né. Acho que agora então vai passar bonitinho, vamos lá. Vou mandar esse cara rodar.

**[04:40]** ... Bom, ok, é isso mesmo. Show when name is empty. Beleza, a gente está verificando também se o erro de validação está chegando aqui para fora no create também, que é um ponto aqui que a gente precisava verificar. Beleza, e bom, então o create agora a gente fechou isso aí depois e na próxima aula a gente parte para os próximos. Belezinha? Obrigado por estar comigo mais uma aula e até a próxima. Valeu, hein? Abração.

---

← [Implementando o endpoint de Create](../m14-castmembers-api-interface-adapters/f336-m14-a10-implementando-o-endpoint-de-create.md) · [Escrevendo o teste do endpoint de update](../m14-castmembers-api-interface-adapters/f336-m14-a12-escrevendo-o-teste-do-endpoint-de-update.md) →
