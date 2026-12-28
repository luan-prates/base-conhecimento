---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra - Interface Adapters"
aula: 10
titulo: "Implementando o delete do CategoryRepository"
duracao: "04:47"
status: transcrita
conteudo_id: 7844
video_id: "ade1d30f-6ad3-46c4-9f1a-5dc4861af7aa"
temas: []
---

# Implementando o delete do CategoryRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra - Interface Adapters](f336-m05-infra-interface-adapters.md)

← [Adendo sobre o tracking do EF Core](../m05-infra-interface-adapters/f336-m05-a09-adendo-sobre-o-tracking-do-ef-core.md) · [Implementando Search do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a11-implementando-search-do-categoryrepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, nessa aula aqui a gente vai dar para o segmento, né? A gente fez o update ali na última aula. Também falamos aí sobre as questões de tracking do Antity Framework, que é bem legal a gente ficar atento, né? Porque pode ter o Threshold e algumas coisinhas. E bom, vamos partir para o nosso Delete, então. O update aqui está legalzinho. Vamos partir para o nosso Delete. Vou pegar esse carinha aqui mesmo. A gente já está inserindo aqui um exemplo categórico que é um bom candidato a ser deletado. A gente não vai precisar desse New Category Values. Ok em uma lista, aí adiciona aquele carinha nosso na lista. Adiciona todo mundo, salva as operações e cria um novo repositório.

**[00:46]** Até aí tudo bem, perfeito. Aqui no update, vamos por Delete. Delete. E aqui também, Delete. Ok. Bom, a gente não precisa fazer esse cara. Na verdade aqui não vai ser um Update, vai ser um Delete. Delete. Ok. Vamos passar o canceleiro de um token, a gente continua. Após eu dar o Delete, eu dou um Save. Change Dating. E nesse carinha aqui, o que eu preciso testar é de fato, em vez de Not Be Null, tem que ser Null. Be Null. Ok? Porque eu espero que não exista mais, né? Que seja Null. E eu vou já utilizar o que a gente falou, eu vou usar um novo contexto para bater lá e procurar para limitar qualquer tipo de Caching, qualquer tipo de Tracking.

**[01:33]** Ok? Então vamos lá, o que a gente fez? A gente tem um Category aqui, colocou numa lista, salvou ele. Viemos aqui no nosso repositório, demos um Delete nesse cara. Salvamos ele as operações e batemos com outro contexto, buscando o carinha que a gente já pagou. Esse carinha aqui, exemplo do Category. Entende? Tem que ser retornado em Null aqui. Beleza? Então é isso aí que a gente vai testar. E vamos rodar o nosso teste para ver. Delete. Bom, ele não vai passar, já sabemos disso. Vai passar no Acception, mas é sempre bom a gente rodar para a gente seguir o fluxo do PDD bonitinho, né? O Red Green Refactoring. Ok. Deu ruim aqui, né? Falou, poxa, soltou no Acception lá e eu esperava que fosse o Category Null.

**[02:21]** Então, ok, vamos lá. Aqui o nosso Category, a gente tem aqui o Delete já. Vou trazer ele aqui para baixo. Vai ser bem parecido até com o carinha de cima. Eu vou dar um teste também, .from isUlt, porque no nosso framework o Delete a gente ainda não tem ele Async, né? E não sei se a gente vai ter em algum momento. O Cancelation Token aqui, então, a gente deixa ele meio que em Standby, realmente deixa ele aqui sobrando. Se a gente quiser, a gente pode colocar aqui um caracter.discard, para mostrar que a gente não está usando ele. Aqui vai ser um test.from isUlt, Categories, .delete, remove, na verdade, né? Remove. Eu posso dar um removeRange ou remover um cara só. Vamos remover no agregado aí.

**[03:07]** Agregate. Ok, removemos aí. E teste.from isUlt para fazer como se fosse retornar uma teste mesmo, como se fosse Asynchronous, mas tem que ser Asynchronous mesmo, só para quando a gente precisar utilizar o Asynchronous vai estar no jeito aqui. Beleza? Então é isso. Deu o Delete, deletou. Em tese é isso aí que a gente precisa. Vamos rodar para ver se os testes estão passando. Belezinha, tudo passou. Ok, mas eu quero só confirmar aqui para garantir que a gente não está tendo nenhum tipo de onTracking, nenhum tipo de Cache ou de Tracking aí. Então, o que eu poderia fazer aqui? Poxa, e se eu não der o Save Changes? Será que ele vai excluir? Vamos rodar.

**[03:57]** Não excluiu, né? Falou aqui, opa, eu esperava que fosse NULL, mas eu encontrei alguma coisa. E bom, os dois contextos realmente batem no mesmo banco em memória, banco entre aspas, enfim, a hora que o processo acaba ele morre, mas vários contextos podem bater nele. Então a gente confirmou realmente que ele está indo lá na nossa persistência, que no caso aqui é a memória, mas é persistência, ele está indo lá na memória e está alterando, ou seja, ele está apagando na verdade, deletando. A gente confirmou que ele está fazendo isso de fato. Então, bom, Delete também, fechamos essa parte. Bom, na próxima aula a gente entra no carinha que está faltando aqui, que é o nosso carinha e o nosso Search realmente, a nossa busca, que ele vai ser um pouquinho mais complexo, vai ser bem legal de fazer, e a gente entra nele na próxima aula. Beleza?

**[04:42]** E bom, muito obrigado por estar comigo mais uma vez, até a próxima aula, abrações!

---

← [Adendo sobre o tracking do EF Core](../m05-infra-interface-adapters/f336-m05-a09-adendo-sobre-o-tracking-do-ef-core.md) · [Implementando Search do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a11-implementando-search-do-categoryrepository.md) →
