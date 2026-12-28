---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 6
titulo: "Criando o teste do caso de uso de listagem de um genre"
duracao: "08:03"
status: transcrita
conteudo_id: 11422
video_id: "e3e36f72-85fd-4c54-9541-b36f2145d231"
temas: []
---

# Criando o teste do caso de uso de listagem de um genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Usar validação do tipo dos itens do array na entidade](../m15-genre/f339-m15-a05-usar-validacao-do-tipo-dos-itens-do-array-na.md) · [Criando caso de uso de listagem de um genre](../m15-genre/f339-m15-a07-criando-caso-de-uso-de-listagem-de-um-genre.md) →

## Transcrição

**[00:00]** Então agora nós vamos para a nossa parte onde vamos criar o nosso use case de listagem por genres. Então, para isso, novamente, a gente não precisa regrar a roda, a roda, a gente já tem os nossos testes aqui para isso, vamos olhar aqui, a gente já tem os nossos testes de core, de categoria, dentro aqui de application, aí nós temos aqui o nosso que recupera a única categoria, eu vou começar por esse, beleza, a gente tem esse cara aqui, bonitinho. Com os mocs, tudo certinho, o que é que eu vou fazer? Obviamente, a gente não é bobo nem nada, mas podemos aproveitar isso, então eu vou criar aqui, dentro de genre, um novo arquivo chamado application, dentro de application nós temos o nosso use case, eu posso chamar de use case, use case, nome que você quiser, aqui nós temos o use case de cat, que vai recuperar o único, genre, use case, e unit, test, plotPageBuffer, beleza, nós temos esse cara aqui, o que é que eu vou fazer?

**[01:09]** Vem aqui, copio aqui, e colo para cá. E vamos trabalhar nesse teste daqui para entender o que é que eu tenho que fazer. A gente tem os nossos inputs, no caso, eu vou dar um replace, então onde tiver categoria, vou separar por maiúsculas e minúsculas, então onde tiver categoria, eu vou colocar genre, onde tiver categoria, eu vou colocar genre, onde tiver categoria, nenhum, nem mudar nada, beleza. A gente tem que criar esses inputs aqui, que ainda não existem, então vamos criar esses inputs daqui a pouco, dar uma conferida aqui geral para ver, a gente tem aqui o nosso mockery, vamos ver aqui o que a gente faz, está dando erro, obviamente, nesse cara aqui, porque não existe ainda esse nosso input, eu uso esse output, para verificar se está retornando output.

**[02:16]** Beleza, então o nosso teste, teoricamente, está pronto, não tem muito o que fazer, é um teste simples, porque basicamente a gente varia os dados de entrada para definir exatamente quais são os parâmetros que a gente espera, que a gente tem que retornar, e é isso, a gente faz aqui o mock do nosso genre, passando um nome, um id, uma descrição não preciso, vou passar um arre vazio, beleza, e é isso, tudo isso, lembrando que já foi explicado lá no nosso módulo de categoria, e esse teste que resume também é bem fácil de entender. Ok, vamos começar então por esses inputs, vai ficar dentro de core, genre, application, dto, vamos criar o nosso dto, o dto também eu posso até copiar, posso até copiar também o dto de categoria, vou copiar esse cara aqui por enquanto, dentro de genre a gente tem o nosso folder application, e dentro de application a gente tem o nosso dto, deixa eu ver o que tem dentro de dto aqui, aqui a gente tem o input categorias, aí eu vou já renomear esses arquivos, vamos renomear aqui 1 por 1, então input genres, dto, vou já renomear aqui, genres, então aqui eu já posso dar um ctrl h, onde fica categorias, eu já coloco genres, onde fica a categoria, eu já coloco genres, então esse show aqui

**[04:03]** está ok, vamos para o próximo, input categoria, vamos criar um input genre, e já faz isso também, perfeito, vamos para o próximo, esse output, tem o dto de entrada, de listagem de categoria e de saída, o genre, output genres, beleza, e para finalizar esse aqui, output genres, dto, então, já que eu renomei os arquivos e os namespaces, na saída desse cara aqui, vai ser region, vai ser um array, aqui na saída desse cara aqui, que vai ser na realidade um array, onde está a description, e a gente coloca categories, uma rede de categorias, aqui a gente passa a nossa entidade, de genre, vou dar um ctrl d aqui, onde tiver categorias,

**[05:49]** a gente passa um genre, aqui a gente não tem distribuir, a gente tem categorias, estou criando um objeto do próprio dto, que é legal, facilita bastante, e aqui a gente passa o nosso categorias, categorias, vou colocar o nome mesmo, categorias, ou um array vazio, lembre-se que não é um array vazio, por default é um valor vazio, beleza, eu posso falar que o valor default é vazio, beleza, esse cara aqui está certo, deixa eu conferir nos outros, esse também está ok, esse também está ok, e aqui está ok, agora vamos ver por que, agora está dando erro, obviamente, porque o nosso genre use case não existe, nosso get genre use case, então a gente vai implementar esse cara justamente para atender esse teste, obviamente se eu rodar esse teste agora, a gente está na nossa etapa red, onde realmente vai falhar, e tem que falhar mesmo, beleza, deixa eu ver o que deu de erro, um erro aqui, mas a gente passou um array, deixa eu ver a posição do nosso genre, então quando eu criei esse embalo aqui, normalmente eu passo o nome, passo o nome, o id, certo,

**[07:33]** depois eu passo as categorias, e é isso, deixa eu rodar aqui de novo, agora tem que dar um erro falando que esse cara não existe, ai, agora sim, não tem erro mais no nosso mock, beleza, então é isso, o nosso teste está criado, agora a gente vai criar o nosso use case.

---

← [Usar validação do tipo dos itens do array na entidade](../m15-genre/f339-m15-a05-usar-validacao-do-tipo-dos-itens-do-array-na.md) · [Criando caso de uso de listagem de um genre](../m15-genre/f339-m15-a07-criando-caso-de-uso-de-listagem-de-um-genre.md) →
