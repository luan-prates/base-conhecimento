---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 6
titulo: "Refactoring da verificação dos IDs"
duracao: "06:01"
status: transcrita
conteudo_id: 8295
video_id: "9bea1c2b-6dff-4aa4-adee-c23c36098322"
temas: []
---

# Refactoring da verificação dos IDs

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Verificando os ids de categorias passados](../m08-use-cases-genre/f336-m08-a05-verificando-os-ids-de-categorias-passados.md) · [Verificando exceções de domínio no CreateGenre](../m08-use-cases-genre/f336-m08-a07-verificando-excecoes-de-dominio-no-creategenre.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai apenas fazer um pequeno refactoring, né? Do que a gente fez aqui na última aula. O teste continuou passando. Deixar ele carregar aqui, na aula de Unity Testes aqui. Se eu for aqui no Genre, Create Genre, continua tudo passando, belezinha. Vamos lá, 1, 2, 3... Ok, tudo passando, bonitinho, né? O Create, o Create com categorias relacionadas, né? O erro quando a categoria relacionada for uma categoria que não existe, né? Pelo menos o Mochado ali, por enquanto, a gente já consegue fazer isso. E, bom, só que aqui, o nosso Use Case, ele acabou ficando aqui com um carinha, bem grandinho aqui, que é referente apenas à validação, né?

**[00:49]** A nossa validação das categorias aí, se as categorias realmente fazem parte, né? Adicionar as categorias ao nosso Genre. Então, o que a gente pode estar fazendo aqui? O que eu penso é a gente criar um método para facilitar a leitura, né? E para deixar um pouco mais, digamos, a responsabilidade de cada método bem melhor aí. Não é separadinha, né? A gente vai criar um método que vai ter como responsabilidade testar, de fato, se essas ideias existem, né? E aí a gente deixa esse método mais só por conta de orquestrar, ok? Bom, o Use Case, a gente sempre tem um render, um execute, algum método para, de fato, executar o que o Use Case executa, mas aí, no império, a gente cria outros métodos para a gente conseguir separar a responsabilidade, deixar mais legível, deixar mais manutenível o código.

**[01:41]** Então, vamos lá. Nosso código aqui vai ser um private mesmo, private. A validPageCategoriesIdeas. Até que vai ser isso. O que eu posso fazer aqui? Ele pode receber o meu request, né? Igual a gente recebeu aqui mesmo. Deixa eu passar o request para lá. Também vai precisar do CancelationToken, né? Então, vamos lá. Ok. Vai receber o request e o CancelationToken. Ok, aqui. IdeasInPersistence, esse carinha aqui, a gente vai passar para lá. IdeasInPersistence. Até aqui, na verdade.

**[02:28]** Isso aqui tudo é parte da validação. Vamos lá. Ok. O que está falando aqui? Aqui tem que ser Async e retorna uma peça. Ok. O que esse carinha aqui está falando? É que ele pode ser nu. É que, na verdade, aqui eu posso garantir que ele não é nu. Porque aqui em cima, antes de chamar esse cara, a gente vai fazer essa verificação. Ou essa verificação que eu faço lá dentro, né? Vamos só pensar o que poderia ser melhor. Se eu fizer, mas o ForEach lá dentro, ele vai acabar ficando oculto um pouco do que acontece, né?

**[03:17]** Esse gênero, AddCategory, é legal ele ficar aqui no carinha que eu orquestra. Então, aqui, por enquanto, vamos só trazer esse cara aqui. Então, ficou bem mais legível. Request e o CancelationToken, eu passo para esse cara. Request e nosso CancelationToken. Ok, então. Perfeito. O que ele está reclamando aqui é? Because this call is not awaited. Opa, vamos dar o Await. Beleza. E vai validar essa categoria de fato. E se validou, se deu tudo certinho, ele vai fazer um ForEach e adicionar as categorias. Até aí tudo bem? Perfeito. Se existe, ele vai entrar aqui e fazer isso.

**[04:03]** Perfeito. Com um pouco menor, é um pouco mais fácil de entender. Ele entra e faz tudo o que tem que fazer. Se não existe, ele só segue aqui, adiciona e boa. Ok. E aqui a nossa validação também ficou. Ficou bem tranquila, né? Bom. Esse carinha aqui, ele está reclamando aqui, mas ele não reclama aqui. Aqui eu já passei o... Bom, vou garantir aqui que tenha. Já que eu vou chamar ele aqui, após eu já ter verificado, eu vou dar uma exclamação aqui, porque se eu chamei esse cara, eu garanto que tem. Ok, então, vamos rodar o teste, só pra gente garantir que está tudo ok. Esses dois aqui que cadastram com categorias relacionadas, então vamos rodar eles e ver se continua tudo passando. Ah, e é legal, né?

**[04:50]** É legal a gente fazer um Refactor ali só pra continuar deixando o código de fácil leitura aí, fácil manutenção também. Quebrar bonitinho esse ValidateCategoriesIds. Aqui a gente trabalha mais orquestrando os outros métodos, ou orquestrando o que vem externo. Os outros métodos até aqui eram bem pequenos, então não precisava disso. Mas esse carinha aqui, ele acabou ficando... A validação ocupou mais espaço do que a orquestração de tudo o que acontece no use case. Então, acaba que pode acabar deixando aí um pouco a leitura depreciada, digamos assim, um pouco mais difícil de ler. Também pode deixar a manutenção uma vez que chegou mais difícil, se daqui a pouco tiver uma outra lógica um pouquinho mais complexa. Isso aqui vai ficando cada vez mais complicado.

**[05:38]** Então, é assim. O Refactoring era esse aí mesmo. Na próxima aula, a gente parte pra finalizar os testes do nosso Create Genre que vai ser os testes aonde a gente tem sessões de domínio. Mas, na próxima aula, a gente fala sobre isso e faz esses testes. E não só os testes, como também a implementação. Beleza? Bom, muito obrigado por estar comigo mais uma aula e até a próxima. Valeu!

---

← [Verificando os ids de categorias passados](../m08-use-cases-genre/f336-m08-a05-verificando-os-ids-de-categorias-passados.md) · [Verificando exceções de domínio no CreateGenre](../m08-use-cases-genre/f336-m08-a07-verificando-excecoes-de-dominio-no-creategenre.md) →
