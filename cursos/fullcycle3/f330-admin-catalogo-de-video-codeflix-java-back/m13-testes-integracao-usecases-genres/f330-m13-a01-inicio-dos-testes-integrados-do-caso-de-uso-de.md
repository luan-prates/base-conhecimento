---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração Usecases Genres"
aula: 1
titulo: "Início dos testes integrados do caso de uso de criação de gênero"
duracao: "10:14"
status: transcrita
conteudo_id: 8805
video_id: "91da1f5b-ef70-4460-b414-6ea1f2951152"
temas: []
---

# Início dos testes integrados do caso de uso de criação de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração Usecases Genres](f330-m13-testes-integracao-usecases-genres.md)

← [Injetando implementação do gateway nos casos de uso](../m12-infrastructure-genres/f330-m12-a17-injetando-implementacao-do-gateway-nos-casos-de.md) · [Implementando exists by ids no categoryrepository](../m13-testes-integracao-usecases-genres/f330-m13-a02-implementando-exists-by-ids-no-categoryrepository.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai começar os testes integrados da camada de Use Cases de Genera. Por que os testes integrados são importantes? Eles são importantes porque a gente não vai ter mock algum praticamente, a gente até pode trabalhar com o SpyBeam para verificar alguma coisa, algum comportamento, mas normalmente a gente não faz, não usa o mock, isso não cria classes mock para só testar comportamento. Isso é importante para a gente pegar alguns tipos de bug ou falha e esquecimento de implementação que eu tenho certeza que você já não se lembrava mais do nosso título aqui, por exemplo esse aqui, Implementar o Exist by IDs, que a gente vai implementar na aula de hoje para começar os testes integrados da camada de Use Cases de Gênero, mas se a gente não implementar você vai ver que a gente vai pegar um problema na hora de fazer o TDD dos testes integrados da camada de Use Cases de Gênero.

**[01:08]** Então por isso que eles são muito importantes, é por isso que a gente tem uma boa camada de testes integrados, mas é claro, os testes unitários são muito maiores, são muito mais rápidos de serem executados, é o que deve mais ter no nosso projeto. Mas testes integrados são importantes. Uma vez me fizeram uma pergunta lá no Instagram, se você pudesse escolher um tipo de teste para ter na sua aplicação, qual teste seria? Eu falei que seria os integrados, porque justamente fazer o teste completo sem ficar mockando não acontece esse tipo de coisa de você mockar uma parte e depois esquecer e achar que está tudo bonito. Então por isso que eu irei de integrado. Bom, vamos lá. Antes de começar, a gente precisa dar uma passadinha aqui no integration test para corrigir o MySQL clean aqui, que eu deixei esse teste changeManager.flush aqui, mas ele na verdade não é útil e ele está quebrando algum dos testes nossos.

**[02:03]** Então vamos executar todos os testes da aplicação agora para ver se todos estão passando. Enquanto ele está executando aqui embaixo, a gente já vai criando a nossa estruturinha aqui. Eu já até tinha deixado a estrutura de pastas aqui, mas é basicamente dentro aqui da pasta de application, na raiz do projeto, a gente vai criar a pasta de genre, que antes só tinha de category, e aí a gente tem as estruturinhas aqui igual a gente fez para o do categoria. Vamos começar fazendo com o do create. Então primeiro eu vou fazer o tdd do create, vou mostrar para vocês o quão importante é o teste integrado, porque ele vai mostrar que a gente esqueceu de fazer a implementação, não que esqueceu, mas a gente precisa fazer a implementação, que a gente deixou o todo lá, e aí depois a gente vai lá implementar na próxima aula, beleza?

**[03:02]** Então vamos lá. Então como é que eu vou começar a fazer os testes aqui integrados? Eu vou basicamente copiar os testes que estão aqui na nossa camadinha de application mesmo, só que dessa vez sem moquito. Então eu vou copiar aqui o create-genre-use-case, vou trazer para cá, mas com o nome create-genre-use-case-it, de integration-test. Beleza, o nosso integration-test a gente sabe que é com a anotação integration-test, foi de bola, e aí a gente pode copiar tudo isso aqui, vamos trazer, melhor, tudo vai ser meio confuso, vamos fazer um por um para não ficar tão confuso e a gente poder fazer junto.

**[03:49]** Então vou colar para isso aqui, vamos trazer o primeiro, bacana, já vamos voltar para o método helper lá, o as-string, a gente também vai precisar dele, vamos trazer esse cara também, vamos colar lá embaixo, bacana. Agora é o seguinte, então no nosso caso de uso a gente não vai testar a implementação de fato, a gente vai testar, vamos importar a abstração, porque o Spring vai resolver por debaixo dos funnels para a gente, então vamos usar o create-use-case-genre, e a gente não vai utilizar o inject-mock, a gente vai utilizar o auto-irate, beleza? Vamos injetar de fato esse cara. Category-gate a gente também vai utilizar auto-irate e o genre-gate também vamos utilizar.

**[04:34]** Além desses caras a gente vai precisar do genre-repository, então vamos também injetar aqui esse cara. O category-gate e o genre-gate a gente até pode usar como spy-bin para depois fazer mais alguma verificação de tipo, foi chamado ou não foi chamado, tá? E aí esse cara a gente remonte. Beleza, então temos o nosso primeiro teste aqui. Given a valid command, when calls create-genre should return genre-id. Bacana, para esse primeiro teste, para todos os efeitos do to-do lá que a gente esqueceu, vamos fazer ele já com uma lista de categoria real, tá?

**[05:21]** Então vamos criar uma categoria aqui, category.newcategory, ela vai se chamar filmes, ela não vai conter descrição e ela já vai estar ativa. Aí a gente vai chamar o category-gate.create e assinar lá para uma variável chamada filmes, beleza? Então a gente tem o nosso filme aqui. Esse filmes a gente vai passar ele aqui como um id e aí esse cara a gente vai usar para criar a nossa categoria já associando, criar o nosso gênero já associando a uma categoria. Ó, não vamos usar nada de mocs aqui, então retira tudo que é moc e aqui a gente vai realmente verificar de fato, mas a gente não vai verificar aqui através do gate, a gente vai verificar utilizando o genre-repository.getById, ou melhor, findById, a gente vai passar actualoutput.id e aí chamar o get aqui para que ele retorne o actualgenre, legal?

**[06:34]** E aí a gente basicamente vai fazer esses mesmos assertions aqui, só que aqui embaixo com o actualgenre, então vamos copiar aqui ó, assertNotNull para o actualgenre.getCreatedAt, assertNotNull para o updatedAt, assertNull para o getDeletedAt, beleza? Agora vamos para os equals, então assertEqualsActualGenre.getName e aí a gente vai dar um match aqui com o expectName. Ah, esse cara aqui está expectName, mas a gente vai corrigir. Expect funciona?

**[07:21]** Também funciona, mas normalmente a gente já está colocando expected, então vamos deixar expected para todos. expectedIsActive, então isActive aqui, e por último expectedCategories, então getCategoriesId, e aqui é o seguinte galera, como a gente tem o lance da ordenação, a ordenação pode estar diferente, a gente vai comparar esses caras de outra maneira, a gente vai comparar assim, assertTrue, expectedCategories.size, igual, igual, actualgenre.getCategories.size, então a gente vai comparar o tamanho deles, se tiver o mesmo tamanho, e expectedCategories.containsAll e actualgenre.getCategoriesId, assim que a gente vai comparar se a lista é equivalente.

**[08:32]** Existem outras formas, mas essa é uma forma bastante simples, sem utilizar nenhuma biblioteca. Basicamente, se o tamanho da lista for o mesmo e falar que containsAll, então realmente todos estão presentes ali, e aí a gente já verifica esse cara. Beleza, a gente não precisa mais desse moquito, a gente tinha usado apenas para o cenário lá que é de fato aquele teste, e aí vamos então executar o nosso teste e ver se ele vai passar ou se ele vai quebrar, e se ele quebrar a gente vai entender o porquê. Beleza, o teste passou e a gente recebeu uma NotificationException, que é justamente uma exception de validação no nosso caso de uso, então eu vou colocar um breakpoint aqui, vou executar como debug para a gente ver o que tem nessa NotificationException.

**[09:26]** Beleza, vamos ver o que está sendo lançado aqui, Notification contém um erro, SomeCategoriesCouldNotBeFound, ou seja, ele não conseguiu buscar algumas categorias, e por quê? Vamos ver lá o ExistenceById, não tem, ele sempre retorna vazio. Então, na próxima aula a gente vai corrigir, vamos implementar esse cara, depois a gente vai implementar o nosso teste, depois vamos voltar para corrigir e verificar se o nosso teste funcionou, e fazer os outros cenários de teste para cobrir 100% o nosso caso de uso. Combinado? Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Injetando implementação do gateway nos casos de uso](../m12-infrastructure-genres/f330-m12-a17-injetando-implementacao-do-gateway-nos-casos-de.md) · [Implementando exists by ids no categoryrepository](../m13-testes-integracao-usecases-genres/f330-m13-a02-implementando-exists-by-ids-no-categoryrepository.md) →
