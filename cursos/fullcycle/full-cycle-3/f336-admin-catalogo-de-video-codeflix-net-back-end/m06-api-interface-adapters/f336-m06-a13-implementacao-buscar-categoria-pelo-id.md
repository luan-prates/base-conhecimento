---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 13
titulo: "Implementação buscar categoria pelo id"
duracao: "05:03"
status: transcrita
conteudo_id: 7991
video_id: "c67bfc6a-f02d-453f-93f7-f57dd38d4dfc"
temas: []
---

# Implementação buscar categoria pelo id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Teste buscar categoria pelo id](../m06-api-interface-adapters/f336-m06-a12-teste-buscar-categoria-pelo-id.md) · [Erro ao não encontrar categoria](../m06-api-interface-adapters/f336-m06-a14-erro-ao-nao-encontrar-categoria.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais essa aula. E, bom, nessa aula aqui a gente vai dar para o segmento aí e implementar de fato o nosso GetCategory, beleza? Só corrigir aqui, né, que o GetCategory aqui foi com um seminúsculo. Vamos colocar um maiúsculo aqui. GetCategory, GetCategory, belezinha? Bom, continua aqui, né? Tá quebrando. Tá quebrando aqui porque a gente ainda não, de fato, implementou, né? Então, vamos implementar agora. Só esperar aqui para quebrar, para a gente ver. Beleza, a gente esperava que tivesse 200 com aquela categoria que a gente está buscando. E, na verdade, veio 404 e nós falhamos, né? Então, vamos lá implementar esse cara. A gente vai vir lá o nosso endpoint. Vamos lá na Category.

**[00:46]** E Controllers, Category, Controllers. Beleza? Vamos criar aqui. Na verdade, eu vou aproveitar bastante aqui desse carinha de cima que a gente já criou. Então, vamos lá. Bom, a resposta que ele produz, né, é um CategoryModel. Esse restante aqui a gente pode deixar para, na verdade, ele nunca vai trazer um Processable. BadRequest também não. A gente vai colocando aqui conforme a gente for criando novos testes, né? Por enquanto, o que a gente está buscando mesmo é o nosso CategoryModelOutput e 200, na verdade, aqui. 200, ok. E um CategoryModelOutput. Ok? Esse carinha vai ser o Get. GetById. E esse carinha aqui vai receber um Id, né, que vai ser um Guide.

**[01:33]** Guide. Id. E aqui eu vou colocar o quê? From. Na verdade, nem From aqui, né? Vai ser FromRoute. FromRoute, ok. E aqui que eu vou passar a rota, né? Aqui vai ser o nosso BarraCategories. Na verdade, já está no BarraCategories, porque a gente já está no Controller aqui, então já vai vir BarraCategories. E aqui eu vou passar somente que eu espero que venha um Id que é do tipo Guide aqui. Ok, então. Um Id do tipo Guide. Perfeito. Que vai vir aqui, no FromRoute. Certinho. E o CancellationToken também eu recebo aqui para eu estar passando. Então, aqui eu vou receber, na verdade, um new GetCategoryInput.

**[02:22]** E vou passar o Id aqui para dentro. GetCategoryInput lá do nosso UseCase. É isso mesmo. Ah, tá. Eu avisei que está errado. GetCategoryInput. Belezinha. E vai receber um Id aqui, né? E vai chamar esse cara, que é para retornar para a gente o Output. E aí a gente vai retornar um OK com o nosso Output. Bom, então, perfeito. Aqui eu só preciso confirmar se está correto aqui. Id, Guide, se não é invertido. Porque aí eu já estou falando que o tipo é um Guide mesmo, para ele já saber. E aqui eu recebo um Guide, FromRoute também. Mas vamos ver, vamos rodar nosso teste aí e ver se vai passar então.

**[03:13]** Bom, na verdade ele quebrou aqui novamente. Está falando que veio 405, na meta do Natural Large. É claro, né? Deixei o Post aqui. É um Get que a gente vai fazer, não é um Post. Vamos novamente. Na verdade eu vou rodar tudo, para a gente ver que continua funcionando os Outputs também. Não aconteceu nada com os Outputs. Opa, perfeito. O nosso GetCategory, então, também rodou, né? Ele realmente trouxe a categoria que a gente esperava que ele trouxesse. Então, beleza. GetCategory, redondo, funcionando. Beleza. E, bom, essa aula aqui foi um pouco mais curta que as outras, né? Já foi bem mais tranquilo, bem rápida para a gente fazer. Mas na próxima aula a gente parte aí para a criação do cenário onde eu não encontre o NotFound.

**[04:03]** Porque, poxa, aqui eu busquei uma categoria que existe de fato. E quando eu buscar uma categoria que não existe, aí eu preciso também mandar o NotFound. E aí é o que a gente vai fazer na próxima aula. Beleza? Bom, espero que você tenha gostado. Foi muito mais rápida a implementação do que o teste, mas é importantíssimo fazer o teste para garantir que os próximos passos, o futuro da aplicação vai continuar tudo de maneira bem íntegra e sem problemas, sem erros, fazer o teste reto. Íntegra e sem problemas, sem erros, fazer o teste de regressão. Porque o teste que a gente escreve agora é para garantir que daqui um ano, daqui dois anos, o nosso software vai continuar confiável. Beleza? Então, ok, aí na próxima aula a gente parte ali para a parte do cenário que não é o cenário certinho, o cenário, entre aspas, com erro, que é, poxa, eu busquei uma categoria que não existe.

**[04:52]** Tenho que voltar 1.404, NotFound, tenho que proceder aí. Beleza? Então, obrigadão por estar comigo nesta aula. Até a próxima e valeu, hein? Abração.

---

← [Teste buscar categoria pelo id](../m06-api-interface-adapters/f336-m06-a12-teste-buscar-categoria-pelo-id.md) · [Erro ao não encontrar categoria](../m06-api-interface-adapters/f336-m06-a14-erro-ao-nao-encontrar-categoria.md) →
