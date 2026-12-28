---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 45
titulo: "Teste do Refactoring do useCase ListGenres"
duracao: "05:48"
status: transcrita
conteudo_id: 8669
video_id: "c4e4e002-8197-42a6-ba5c-d965d8b11111"
temas: []
---

# Teste do Refactoring do useCase ListGenres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Implementando o novo método do repositório de categoria](../m09-genres-infra-interface-adapters/f336-m09-a44-implementando-o-novo-metodo-do-repositorio-de.md) · [Refactoring do UseCase ListGenre](../m09-genres-infra-interface-adapters/f336-m09-a46-refactoring-do-usecase-listgenre.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E na última aula, a gente alterou o nosso Category Repository. A gente já tem o método que a gente vai precisar. Então, nessa aula aqui, a gente vai partir para o nosso Use Case novamente e a gente vai refatorar ele. Porém, primeiro, a gente vai refatorar o teste. Mas vamos abrir o nosso Use Case, só para a gente ver como que ele está aqui. No Genre, List Genre. Vamos abrir também os testes desse cara. Vamos voltar aqui. List Genre, List Genre Test, List Genre Test Fixer. Ok. Nosso List Genre, ele está só fazendo o Search e retornando o Search. Porém, aqui a gente precisa hidratar, digamos assim, colocar as informações da categoria também nesse meio-tempo. Então, o que a gente vai fazer aqui no meio-tempo? Vamos pensar.

**[00:45]** A gente vai trazer também o repositório das categorias. Fazer um Get By IDs das categorias. Ele vai me trazer as categorias por aqueles IDs. Então, eu faço um For Each para estar colocando os Names. Eu posso fazer um For Each. Eu poderia também já criar o List Genre Output com esses caras. Vamos pensar. Mas, bom, vamos lá. Então, a gente já faz o teste ali e depois a gente vem aqui e refatora esse cara. Então, a gente já consegue pensar que o teste a gente vai trazer mais um repositório. A gente vai precisar chamar esse repositório com certos IDs. A gente também vai precisar depois verificar, simular o retorno e verificar se o retorno trouxe aqueles nomes que a gente colocou.

**[01:31]** Ok? Então, vamos lá. Ok, List Genres Test. Nosso teste aqui, a gente vai alterar esse mesmo teste, que é o List Genres Verify Relations. A gente testou apenas os IDs aqui, até aí tudo bem. E agora a gente verifica também os nomes, se ele vai ter a ver com os nomes corretos. Então, para fazer isso, o que eu vou fazer aqui, na verdade, eu vou acabar fazendo um forEach em cima desse cara. Em cima, na verdade, do nosso Categories, aqui. Pega esse cara. Categories.forEach. Na verdade, eu preciso desse carinha ver um readOnlyList. Output Item, ele é um readOnlyList. Então, eu vou dar um toList aqui só para... toList.

**[02:17]** Para ele realmente ficar como lista. E eu vou dar um forEach aqui para eu executar ele. E aqui, na verdade, vai vir um... São os Models, os Output Models. Vai ser um General Model Output Category. Então, eu vou dar aqui Output Category, para cada Output Category que veio. Eu vou verificar se está batendo o teste. Eu vou verificar, então, se, na verdade, está batendo o Name e o ID. Mas, para isso, eu preciso ir lá no meu Category aqui e buscar o Category do meu Exemplos Categories referente a... a esse Model que veio. Então, o que eu farei? Eu vou fazer aqui o nosso Categories.ExemplosCategories.

**[03:05]** Vai ser igual aos nossos ExemplosCategories.Find. E aqui, eu tento achar um carinha onde o ID dessa categoria vai bater com o meu Output Category ID também. OutputCategory.ID. Ok. Então, vamos ver se ele vai encontrar, né? Aqui, vou dar um Find nesse cara. Na verdade, eu faria assim, para ficar mais fácil de ver. Beleza, vou dar um Find ali. E aí, eu preciso garantir que esse cara... Na verdade, aqui é o Entity... Entity... Domain Entity, né? Aí, agora, ele vai conseguir achar. Eu preciso garantir que esse cara não veio nu. Antes de fazer qualquer assert nele, qualquer assertão, eu vou colocar should not be nu.

**[03:55]** Ok, não deve ser nu. Opa! Not be nu. Ok, should not be nu. Não deve ser nu. Aí, o próximo passo, então, é o meu... Na verdade... Ok, esse ExemplosCategory não deve ser nu. É o que eu acabei de puxar. Ele está reclamando desse cara. Convert nu. Vamos só falar que ele pode ser nu. Ok. E o próximo passo, então, vai ser verificar se o ID que veio está batendo. E, bom, na verdade, está batendo, porque eu escrevi pelo ID. Então, se o ID não batesse, não ia trazer nada. Então, o ID está batendo. Preciso verificar o name, né? name.should.be O name deve ser igual ao nosso ExemplosCategory.name para a gente ver que trouxe certinho. .name Beleza.

**[04:41]** Mas quem está reclamando desse cara? Porque pode ser nu, não é? Então, eu vou vir aqui e vou dar uma exclamação para falar, não, eu garanto que não vai ser nu, se fosse nu, ele ia ter parado aqui em cima. Então, ok, os names têm que bater. Vamos ver se esse carinha vai dar certo. Então, agora a gente volta lá para o nosso ListGerms. Cadê? ListGerms. GetGerms. ListCategory. ListGerms. Ok. Voltamos aí para ele. É isso aqui, com relações, né? A gente executa novamente. A última vez que a gente executou, não estava com essa parte. Deu certo. Vamos ver. É para quebrar. Eu acho que realmente vai quebrar esse carinha. Vamos lá. Quebrou, né? Por quê? Porque ele esperava que o name fosse jardim, mas o que ele encontrou foi um belo de um nu ali, né? Então, agora... Por que nu?

**[05:27]** Porque a gente não está trazendo esse name ainda, né? A gente tem que trazer. E perfeito, então. Nessa aula aqui, a gente ia somente ajustar o teste para a gente testar o name aqui também. Na próxima aula, a gente parte ali para o use case para de fato implementar ali e dar um refactoring e colocar o name para ser inserido também. Beleza? Bom, muito obrigado. Até a próxima aula. E abração, hein? Legendas pela comunidade Amara.org

---

← [Implementando o novo método do repositório de categoria](../m09-genres-infra-interface-adapters/f336-m09-a44-implementando-o-novo-metodo-do-repositorio-de.md) · [Refactoring do UseCase ListGenre](../m09-genres-infra-interface-adapters/f336-m09-a46-refactoring-do-usecase-listgenre.md) →
