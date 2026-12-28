---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases video media"
aula: 3
titulo: "Implementando o método get resource do mediaresourcegateway"
duracao: "11:34"
status: transcrita
conteudo_id: 10041
video_id: "968a4c2d-12b9-4dbf-9e82-cb6a198a6d57"
temas: []
---

# Implementando o método get resource do mediaresourcegateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases video media](f330-m26-use-cases-video-media.md)

← [Implementando o caso de uso de get media by type](../m26-use-cases-video-media/f330-m26-a02-implementando-o-caso-de-uso-de-get-media-by-type.md) · [Testes unitários do caso de uso de upload media by type](../m26-use-cases-video-media/f330-m26-a04-testes-unitarios-do-caso-de-uso-de-upload-media.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai implementar o nosso querido GetResource do MediaResourceGateway que acabou ficando faltando né, ele faltou mas a gente vai implementar agora então bora lá vamos abrir aqui o nosso project, a gente acabou de fazer o caso de uso aqui né então vai sair um pouco dele, vamos voltar para o infrastructure, main, java, vídeo, default, media, resource aqui a gente vai usar o Alt Enter, implement methods, temos esses dois caras aqui bom basicamente diz.storageService.get e a gente vai criar com base no filePath.naid e type filePath.naid e o videoResource, na verdade esse cara a gente vai até refatorar para receber um vídeoMediaType, beleza, e aqui em cima a gente já passa o getType direto e aqui também o getType direto bom o nosso get, nenhum deles está retornando um opcional né deixa eu ver esse cara aqui, vamos lá, throwsStorageReception onPawnFailed, returns the request or null if not found

**[01:48]** olha que interessante, então ele retorna nulo se não encontrar, ou seja, esse cara aqui pode ser nulo se esse blob não existe, se esse cara for nulo é um nullPointReception, então a gente precisa corrigir isso aqui também e vamos fazer tudo agora nesta aula, então bora lá, primeiro de tudo vamos até a interfaceStorageService, este resource aqui ele vai passar a retornar um opcional, um opcional de resource nas implementações, vamos começar por esta, esse cara a gente vai colocar dentro de um opcional também of nullable, e aí com base nisso a gente vai usar, opa, a gente vai usar aqui o método mapBlob e aí quebrar essa linha aqui, na verdade a gente nem precisa desse cara, a gente pode pôr aqui direto e aí este return a gente vai usar aqui em cima e dar um return nisso aqui tudo e este cara vai ser opcional de resource, Ctrl-Alt-O, Ctrl-Alt-L e é isso, é isso, simples assim então encapsulamos no opcional, se tiver valor presente ele vai cair dentro do map que vai mapear do contrário ele vai retornar um opcional de nulo, vamos até a segunda implementação do InMemory

**[03:28]** que é bem facinho também, opcional.of nullable e aqui é basicamente opcional de resource, Ctrl-Alt-O, Ctrl-Alt-L, beleza, Ctrl-F4, Ctrl-F4, Ctrl-F4, só de arrumar o nosso querido StorageService esse cara aqui já funcionou por padrão, olha que beleza, porque ele já retornou um opcional por padrão então a gente não precisa fazer mais nada, é só isso aqui mesmo agora a gente precisa arrumar os testes do StorageService, tanto do local quanto do impl então, Given Invalid Resource, Given Invalid Resource when calls get should retrieve it então esse cara aqui é get aqui, a gente garante que ele vai estar armazenado aqui o terceiro é o List e o outro é o DeleteAll, então vamos fazer um segundo teste aqui esse aqui é o InMemory, que é Given Invalid Resource when calls get should return empty então a gente está armazenando um resource com esse cara aqui, e a gente vai colocar já já já aqui, e aqui a gente não vai pegar o get, e aqui a gente vai acertar false ActualContent.isPresent

**[05:09]** ou seja, ele não vai existir vamos rodar aqui todos os nossos testes, para garantir que todos eles estão passando é um teste unitário esse cara aqui, se eu não me engano, então deve rodar bem rapidinho e opa, teve algum probleminha aqui ah tá, beleza, a gente vai ter que arrumar o outro antes de continuar com esse aqui esse aqui é o cenário feliz, então a gente pode get aqui direto e aí depois disso a gente vai copiar esse cara e aí Given Invalid Resource when calls get should return empty ou seja, blob aqui, ao invés de ter esse mock de blob, na verdade a gente vai retornar nulo e aí esse cara a gente não vai fazer esse get, vai acertar true e aí a gente vai usar o ActualContent.isEmpty no outro a gente fez o inverso né, deixa eu só ver é, no outro a gente fez o inverso, vamos deixar igual, então acerte true ActualContent.isEmpty beleza, então vamos rodar essas duas classes de teste aqui pra garantir que as duas estão passando e com esse novo cenário coberto e aí enquanto roda a gente vai pro nosso DefaultVideoMediaResourceGateway pra gente implementar, ó lá, todos passaram, tá vendo

**[06:49]** pra gente implementar o novo cenário aqui também que é um teste para o get então vamos copiar esse aqui, ó vamos trazer aqui pra cima e vamos dar uma simplificada nele então Given Invalid Id when calls get resource should return it beleza, então Video1 é, ExpectedValues aqui, vamos colocar esse cara aqui e a gente tira isso aqui, beleza então passamos a persistir esse cara, então a partir daqui já está mocado né, já está mocado e aí é o seguinte ó, vamos pegar na verdade, vamos fazer o seguinte, vamos fazer diferente vamos copiar isso aqui ao invés de fazer assim, a gente faz assim, ó aqui e aí a gente copia isto aqui tá faltando restore, peraí que eu copiei errado vamos voltar aqui, beleza, então aqui a gente tem um resource que é o, vamos colocar esse cara pra uma variável então FinalVarExpectedResource

**[08:31]** igual aqui, beleza aí pra este identificador aqui a gente vai colocar o nosso ExpectedResource beleza, agora foi show de bola, agora vou copiar esse cara e aí para o trailer a gente vai colocar um outro resource genérico recém-gerado e vou dar um CTRL D pra duplicar de novo e para o banner também é um outro resource genérico recém-gerado beleza, a gente espera que ele tenha 3 quando eu passar quando eu passar aqui, ó esse MediaType aqui FinalVarExpectedType quando eu passar esse caboclo aqui esse caboclo aqui para o GetResourceVideo1 e esse Type FinalVarActualResult e a gente vai dar até um ponto Get aqui direto que a gente sabe que ele estará presente ExpectedResource igual ao meu resource aqui esses caras aqui, ó, vala e aí vamos fazer um outro teste igual a esse mais GivenInvalidType

**[10:14]** WhenCalled, ChooseReturn, Empty ou seja, agora esse cara vai ser whatever vamos colocar vídeo aqui vamos colocar um resource genérico aqui e aí, esse cara a gente vai colocar um que não fizemos o mock então, por exemplo, o thumbnail e aí a gente não vai pôr o Get aqui porque ele vai retornar Empty e a gente vai dar um assertTrue ActualResult.IsEmpty e a gente passou o thumbnail mockamos para vídeo, trailer e banner não mockamos para thumbnail, perfeito então vamos rodar aqui todos os testes da nossa classe excelente, todos os testes passaram é isso aí, espero que vocês tenham gostado vejo vocês na próxima aula

---

← [Implementando o caso de uso de get media by type](../m26-use-cases-video-media/f330-m26-a02-implementando-o-caso-de-uso-de-get-media-by-type.md) · [Testes unitários do caso de uso de upload media by type](../m26-use-cases-video-media/f330-m26-a04-testes-unitarios-do-caso-de-uso-de-upload-media.md) →
