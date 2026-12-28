---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 40
titulo: "Alterando os demais testes para lidar com meta e data na listagem"
duracao: "03:58"
status: transcrita
conteudo_id: 8199
video_id: "1ca2d9d9-eb23-4198-857f-c990f68f5790"
temas: []
---

# Alterando os demais testes para lidar com meta e data na listagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Alterando o endpoint de listagem para responder com meta e data](../m06-api-interface-adapters/f336-m06-a39-alterando-o-endpoint-de-listagem-para-responder.md) · [Recapitulando](../m06-api-interface-adapters/f336-m06-a41-recapitulando.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E essa aula aqui é apenas repassando, na última aula eu fiquei de atualizar os instantes dos testes para o novo padrão ali do LISC, com DEIRA e com MERA. E aqui é só trazendo o que atualizei, tudo ali que eu tinha feito. Então agora está todos os testes passando. Belezinha, redondinho, LISTA usando MERA e DEIRA, o restante dos endpoints que necessitam usando somente DEIRA. Então está tudo certinho. Somente trazer aqui, eu vou comitar logo após essa gravação, eu só vou trazer aqui o que foi necessário de alteração. Ali a gente continua com o nosso API Models como estava antes, aqui no response. O response, o API Response List também, e também o nosso API Response List MERA.

**[00:46]** Tudo igualzinho como estava antes, sem alteração nenhuma. As alterações ficaram lá nos testes, eu acabei alterando bastante os testes. Se eu vier aqui no Git, dá pra gente ver que eu alterei bastante os testes. Na verdade é esse aqui, né? Os testes aqui que eu alterei. Mudei sempre ali para trazer, para pegar o DEIRA e o MERA em todos os testes que precisavam. Beleza, fiz bastante alteração nos testes e também, trazendo também, eu tive que criar esse carinha aqui. Esse carinha aqui nos testes, end-to-end. Eu criei um Models aqui para ter o nosso Test API Response. Esse cara é praticamente um clone, até um pouco redundante, mas eu já vou explicar o que foi necessário criar. Eu tenho o Test API Response List, Test API Response List MERA, Test API Response, onde tem o DEIRA.

**[01:37]** Eu fiz mais ou menos um espelho dos Outputs de API que a gente tem lá na API. Porém, eu precisei desse carinha porque na hora de eu desserializar aqui, o JSON que me vem, como os nossos construtores aqui na API são, digamos, irregulares, quer ver, eu vou mostrar melhor aqui no Response. No Response List, eu recebo o CurrentPage, PerPage, Total e eu tenho o MERA aqui. Então, acabou que o JSON ali, o JSON Serialize, o texto JSON, na hora de desserializar, ele se perdeu. E aí, ele estava dando erro, falando que, poxa, não tem um construtor com os parâmetros que dê em média com as propriedades. E também, aqui na nossa API, a gente deixou bem encapsulado.

**[02:25]** Então, por fora, a gente não conseguia alterar depois do construtor. Então, para eu não ter que ir lá e quebrar esse encapsulamento que ficou legal, eu criei um clone aqui, onde esse clone é todo aberto aqui, eu tenho o construtor vazio, coisa que eu não posso ter lá na minha API, porque é sempre que eu vou retornar os dados aqui, eu preciso ter ali os dados para eu retornar, mas aqui eu criei esse construtor vazio porque o nosso text.json precisava para ele conseguir converter e, na verdade, serializar e desserializar, desserializar, que é o caso aqui, desserializar de maneira correta, sem dar erros. Então, por isso que eu criei esse clone, esse carinha está todo... eu fiz um espelho deles aqui, somente para a gente utilizar nos testes esses caras, e não utilizar os da API, porque o nosso text.json acabaria não conseguindo desserializar de volta.

**[03:12]** Beleza? E, bom, dito isso aí, os nossos testes aqui fechou, todos aqui a gente matou eles. Então, a questão da nossa API, API referente à categoria, está ok. Os endpoints estão rolando, todos os testes aqui rolando bonitinho, as nossas demandas aí, o nosso escopo aí está tudo ok, os endpoints ali, inclusive as questões de contrato com o Snake Case, com o Mera e com o Deira, tudo bonitinho. Então, bom, está até rolando um teste aqui, parece. Então, beleza, acho que aí a gente fecha a nossa API aí da parte de categorias, beleza? E é isso aí, então, espero que vocês tenham gostado. Muito obrigado por estar comigo mais essa aula e até a próxima, hein? Abração, valeu!

---

← [Alterando o endpoint de listagem para responder com meta e data](../m06-api-interface-adapters/f336-m06-a39-alterando-o-endpoint-de-listagem-para-responder.md) · [Recapitulando](../m06-api-interface-adapters/f336-m06-a41-recapitulando.md) →
