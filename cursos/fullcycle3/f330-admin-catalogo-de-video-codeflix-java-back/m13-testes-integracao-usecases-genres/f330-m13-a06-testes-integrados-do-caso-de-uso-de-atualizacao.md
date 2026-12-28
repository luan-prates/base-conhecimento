---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração Usecases Genres"
aula: 6
titulo: "Testes integrados do caso de uso de atualização de genero"
duracao: "07:52"
status: transcrita
conteudo_id: 8810
video_id: "cbe74374-e1a0-4d36-b209-5aa7891cf168"
temas: []
---

# Testes integrados do caso de uso de atualização de genero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração Usecases Genres](f330-m13-testes-integracao-usecases-genres.md)

← [Testes integrados do caso de uso de delete de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a05-testes-integrados-do-caso-de-uso-de-delete-de.md) · [Testes integrados do caso de uso de listagem de gêneros](../m13-testes-integracao-usecases-genres/f330-m13-a07-testes-integrados-do-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer o teste de atualizar gênero integrado. Então, bora lá! Assim como nos demais, vamos abrir aqui o update. Vamos utilizar essa classe para copiar aqui o nome dela, trazer pra cá, mudar o sufixo pra aiki e colocar já a anotação. Beleza! Eu já vou passar aqui. Nessa a gente já faz ela como um todo e depois vai corrigindo tudo. Então, eu vou copiar aqui os métodos e depois a gente até verifica se o método faz sentido estar lá ou não. Então, vamos trazer tudo pra cá.

**[00:46]** Beleza! Eu vou colapsar aqui pra gente poder focar aqui no centro da tela. Então, esse cara vocês já sabem que é auto wired, porque a gente vai testar de fato a implementação. Esse cara auto wired também. Esse cara auto wired também. E esse aqui a gente remove. Beleza! Given a valid command, when calls looped date should return general id. Então, esse cara aqui a gente vai criar de fato ele. Então, general gateway.create. Beleza! Temos um gênero aqui. Ele tá com o type, a gente vai atualizar aqui pro nome correto. Esse aqui já não tem nada. Então, beleza! Vamos tirar esses mocks e aí em vez de usar o verifier aqui, a gente vai chamar o general repository. Então, vamos injetar aqui o general repository, para que a gente possa testar se ele foi corretamente persistido.

**[01:56]** Então, vamos lá! general repository.findbyid id.agenera.getid.getvalue.get Então, final var updated general, melhor, actual general, né? Fica um pouco mais claro, mais simples de entender. Então, vamos colocar aqui os assertions, então. Assert equals expected name com actualgeneral.getname. Assert equals expected isActive com get isActive. E assert equals expected categories com getcategories.ids. Bacana! Como esse cara é o esquema da lista, a gente já vai fazer da forma como a gente já aprendeu. Então, assert true expectedcategories.size igual, igual, ponto, size. E aí, expectedcategories.containsAll, actual, actualcategories. Bacana!

**[03:12]** Agora, vamos para a parte de auditoria. Então, assert equals created com updated. Então, agenera com actualgeneral. Assert true. Então, agenera updated yet é antes do actualgeneral updated yet, o que faz todo sentido. E assert null o nosso querido actualgeneral.deletedyet. Então, actualgeneral.deletedyet. Bacana! Então, temos aqui o primeiro testezinho. Esse cara vai reclamar porque a lista está vazia. Não tem problema. O importante é que a gente está usando aqui o expectedcategories. Bacana! Vamos agora para o de baixo. Então, deixa eu copiar isso aqui, que provavelmente a gente vai precisar. Então, given a variable comando if categories. Beleza!

**[04:16]** Então, deixa eu pôr esses caras aqui neste lugar. Vamos tirar todos os moocs. E aí, agora a gente vai persistir aqui o nosso gênero. E a gente vai precisar criar categorias também. Então, category .create, category.newcategory. Vamos criar aqui filmes. Null com true. Então, final var filmes. E vamos criar séries também. Então, séries, séries, séries, filmes. Beleza! Aqui a gente vai passar filmes.getid, séries.getid. E aí, já temos a nossa listinha aqui bonita. Beleza! Então, vai chamar o caso de uso.

**[05:06]** Provavelmente vai atualizar e vai retornar aqui com o valor correto. Show de bola! Bom, vamos para mais um aqui. Então, tira o mooc. Faz a verificação. E esse aqui é para inativar. Então, ele criou o gênero ativo e inativou o gênero. Então, aqui a gente vai esperar acertar equals e acertar not null. Show de bola! Agora, vamos para o próximo. Então, give invalid name. Beleza! Então, esse aqui como é nome inválido, vamos fazer a mesma coisa.

**[05:55]** Então, generate.create. Beleza! Vamos tirar o mooc. E aí, aqui a gente nem precisa mexer. Esses caras aqui, a gente pode fazer o seguinte. Vamos mudar eles para spybin, para que a gente possa fazer esses acerts aí, de que não foi chamado. Show de bola! Então, foi esse aqui o último que a gente mexeu. Beleza! Give invalid name and calls update categories from categories that do not exist. Tá bom! Esse último teste, então, é aquele que ele testa dois erros de uma única vez. Então, vamos lá!

**[06:42]** Vamos criar o gênero, create. Vamos criar, então, aqui o category gate, os filmes. Então, filmes, null e true. Quebrar uma linha aqui para vocês enxergarem melhor. E a gente vai criar também, na verdade, 4, 5, 6, 7, 4, 5, 6 filmes. Beleza! Então, o filmes, ele vai estar persistido e os séries e documentários não estarão. Beleza! Beleza! Vamos tirar aqui, então, os moocs. E esses caras, ok. Show de bola! Então, vamos rodar aqui todos os testes para ver se todos estão passando corretamente.

**[07:33]** Deixamos esses caras com spybin para poder verificar o quantas vezes foi chamado. E todos passaram corretamente. É isso aí! Então, o nosso cenário já está coberto com testes integrados. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de delete de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a05-testes-integrados-do-caso-de-uso-de-delete-de.md) · [Testes integrados do caso de uso de listagem de gêneros](../m13-testes-integracao-usecases-genres/f330-m13-a07-testes-integrados-do-caso-de-uso-de-listagem-de.md) →
