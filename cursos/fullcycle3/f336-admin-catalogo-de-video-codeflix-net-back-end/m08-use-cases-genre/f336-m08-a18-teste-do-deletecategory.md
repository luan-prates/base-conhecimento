---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 18
titulo: "Teste do DeleteCategory"
duracao: "08:10"
status: transcrita
conteudo_id: 8307
video_id: "faa25738-d664-4946-aee4-7943d8c5f372"
temas: []
---

# Teste do DeleteCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Implementando o GetGentre](../m08-use-cases-genre/f336-m08-a17-implementando-o-getgentre.md) · [Implementação do DeleteCategory](../m08-use-cases-genre/f336-m08-a19-implementacao-do-deletecategory.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos e muito bem-vindas a mais uma aula. Nesta aula aqui a gente vai partir para o nosso Use Case de Delete Genre, né? A deleição aí do nosso gênero. Então, vamos lá! Segundo o que eu ia dizer, vamos primeiro fazer o teste, então. A gente vai ter que criar aquela base ali para os testes que a gente sempre cria. Vamos lá então, Application, Genre. A gente já tem o Update aqui, o Get, o Create. E agora a gente vai para o Delete. Add Folder. Delete Genre, ok? Aqui então a gente já cria duas classes, né? A nossa Delete Genre Test. Delete Genre Test. E a nossa Delete Genre Test Fixture. Delete Genre Test Fixture, ok?

**[00:52]** Então vamos primeiro na nossa Fixture. Ela vai ser Pública. Public. Public Class. Delete Genre Test Fixture. E ela vai herdar para a nossa Genre. Use Cases Base Fixture. O mesmo. Vamos tirar esses carinhas que estão sendo utilizados aqui. E bom, vamos também criar aí a nossa Collection, então. Public. Class. Delete Genre Test Fixture Collection. Implementa aí Collection Fixture. Collection. Fixture. Com o genérico da nossa Fixture ali.

**[01:40]** Importar o XUnit aqui, beleza. E aqui a gente põe o Collection Definition. Collection. Definition, né? Vai ser NameOf. Da nossa Fixture. Bom, beleza. Até aqui, então, tudo certinho. Vamos partir para a nossa classe de testes. Delete Genre Test. Esse carinha vai ser Public. Public. Esses carinhas aqui a gente tira daqui. Nosso Delete Genre Test. A gente já coloca aqui, né, o Collection que ele vai trazer. Vai ser o NameOf. Do nosso Delete Genre Test Fixture. Beleza. Aqui a gente importa esse cara.

**[02:26]** Ok. Aqui ele vai ter um Private. Red Only. Delete Genre Test Fixture, né, que vai ser a nossa Fixture desse cara. Ok. E a gente já cria também o nosso construtor. Perfeito, então. A base dos testes está aí, está feita. Bom, vamos pegar lá do nosso Update uma base para a gente criar aí o nosso teste. Eu vou pegar uma base lá. Ah, pode ser esses primeiros aqui mesmo. Deixa eu anotar. Pode ser esse aqui mesmo, né? Vou pegar uma base desse cara aqui. Ele já criou, já faz bastante coisinhas. Vamos lá. Ok.

**[03:12]** Já vou trazer aqui o Test. Já vamos trazer também o nosso Moqueue. Trazer também o Guide. Cancellation Token também. Beleza, até aí. Vou também já importar o Use Case aqui em cima. Using. Use Case, né? Vai ser fullcycle.codeflix.catalog.application.usecases. Esse carinha é o nosso Delete Genre. Beleza. Não existe ainda, mas ok. Então, beleza. A gente vai precisar do repositório mesmo. Esse cara, como ele vai alterar o estado aí, a gente também precisa do Unit of Words, com certeza.

**[04:02]** E, bom, vai ser esses dois caras que a gente vai precisar. O Example Genre é legal a gente ter ele aqui, né? Porque a gente vai ter um Get e esse Get a gente vai acabar precisando mocar ele, ok? Inclusive o Get a gente vai aproveitar que já está mocado aqui. Esse New Example e New Executive a gente não precisa porque a gente não vai atualizar nada. Ok. Esse Moque aqui do Get, perfeito. Aqui também a gente está com Use Case Update Genre. Na verdade vai ser Delete Genre. Delete Genre. E esse carinha, ele realmente vai receber o repositório do Genre, o Unit of Words. Ele não precisa do repositório de categoria, né? Porque não vai ter aquele relacionamento, não vou precisar verificar.

**[04:49]** Vou só apagar, de fato, o que estiver ali. Então está tranquilo. Use Case, em vez de Update aqui, vai ser Delete Genre Input. Delete Genre Input. E o que o Delete Genre Input tem é apenas o ID. Ok. Então, beleza. É, vamos deixar assim, tá? Está mais vertical mesmo. Ok. Então a gente só tem o ID mesmo que a gente vai passar pela execução. E esse carinha é um carinha que ele não vai retornar nada pra gente. Ele não retorna porque não tem estado, ele excluiu. Então não precisa retornar. Eu vou executar ele. E o que eu vou verificar aqui vai ser se chamou realmente o nosso Update. Ah, e aqui eu vou pegar o Domain Entity também.

**[05:36]** Deixa eu fazer assim. Domain Entity. Cycle, Flux, Catalogue. E aqui vai pra Domain. Domain.Entity. Ok. Então, realmente eu vou verificar se ele deu um Update. Na verdade, não. Eu vou verificar se ele chamou o Get. Ah, e aqui na verdade é o Delete também. Então, Delete. Com o Genre que eu passei ali, realmente. Se o ID está batendo com, por exemplo, o Genre ID. Ok. Até aqui então. Verificar se ele chamou o User For Commit também. E vou verificar se ele chamou o Get também. Que é um carinha também que ele tem que ser chamado.

**[06:25]** Que é nessa ordem. Ele vai dar o Get. Vai ver o que tem ali. Aí ele vai chamar o Delete. E ele vai dar o Commit. Ok. Então o primeiro aqui é o Get. Eu vou até pegar exatamente como está aqui esse Get. Porque é o que eu quero verificar se ele chamou exatamente como está ali também. Verify. Isso aqui. Até aqui. Opa. Isso aí. Ok então. Então aqui na verdade não vai ter retorno. Então eu vou só verificar se ele chamou o Get. Depois chamou o Delete. E depois chamou o Commit. Ou seja, se ele chamou isso aí é para deletar. Ok. Até aqui. Eu não preciso mocar mais nada. Porque o Delete não vai dar retorno. E também o nosso Commit não dá retorno. Então eu só preciso mocar o Get mesmo.

**[07:11]** Ok. Vamos ver aqui então se esse cara que a gente fez é o nosso Delete Genre. Cadê o Delete Genre? Delete Category. Não apareceu ainda. Vamos lá. Ah, também eu deixei Update aqui. Vamos lá. Esse cara é o Delete Genre. Delete Genre. Inclusive esse cara que a gente chamou Delete Genre. Eu acabei deixando Update aqui. Ok. Agora ele vai aparecer. Beleza. E aqui apareceu o Delete Genre. Porém, acho que ele não vai nem buildar. Porque não tem o Delete Genre ainda. E é o que a gente vai criar. Só que aí a gente cria esse carinha na próxima aula também. Para a gente não ficar com aulas muito extensas. Beleza. Nessa aula a gente fez o teste do nosso Delete Genre.

**[07:57]** Já fiz a base e o primeiro teste. Na próxima aula a gente fecha a implementação e os últimos testes. Ok. Bom, então muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Implementando o GetGentre](../m08-use-cases-genre/f336-m08-a17-implementando-o-getgentre.md) · [Implementação do DeleteCategory](../m08-use-cases-genre/f336-m08-a19-implementacao-do-deletecategory.md) →
