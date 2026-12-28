---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos API - Interface Adapters"
aula: 10
titulo: "Implementando a persistência de videos e relacionamentos para testes"
duracao: "07:15"
status: transcrita
conteudo_id: 10951
video_id: "37fcdcda-0e48-44e3-a1b2-9b17026bb5e3"
temas: []
---

# Implementando a persistência de videos e relacionamentos para testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos API - Interface Adapters](f336-m20-videos-api-interface-adapters.md)

← [Implementação do endpoint de criação de video](../m20-videos-api-interface-adapters/f336-m20-a09-implementacao-do-endpoint-de-criacao-de-video.md) · [Teste do endpoint de listagem de videos com relacionamentos](../m20-videos-api-interface-adapters/f336-m20-a11-teste-do-endpoint-de-listagem-de-videos-com.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. E hoje nós começaremos a trabalhar com a listagem de vídeos. Porém, como nós trabalhamos com TDD, nós começamos primeiro com os testes. Como nós estamos trabalhando na camada de interface adapters, lá nos nossos controllers nós estamos falando dos testes end-to-end. Certo? Bem antes de nós começarmos de fato a criar os testes end-to-end, nós precisamos pensar no que nós Necessitamos, em termos de infraestrutura, em termos de configuração, para nós criarmos esses testes. E bom, eu só consigo listar vídeos se eles já estiverem cadastrados no nosso banco de dados, certo? Então, se eu não tiver nenhum vídeo cadastrado no banco de dados, a minha listagem vai retornar numa lista vazia. Faz o menor sentido. Para isso, nós iremos trabalhar lá na nossa classe VideoPersistence, onde nós já temos alguns métodos, porém são métodos para obtenção de dados, para obtenção de registros, não para inserção. Nós iremos criar ali um método Insert List. Já estou aqui com o Visual Studio aberto. Eu vou acessar a minha solução Explorer. E aqui no projeto End-to-End Testes, na pasta API, na pasta Vídeo, na pasta Common, nós iremos abrir Vídeo Persistency. Aqui estão os métodos que nós já temos implementados para a consulta. E nós iremos agora adicionar um novo método. Método também assíncrono, que retorna somente uma task sem nenhum outro dado.

**[01:26]** E nós iremos aqui chamar esse método de insert list. Nós iremos receber uma lista de vídeo. Domain Entity e vídeos. Certo? Bom, para inserir o vídeo propriamente, os vídeos propriamente ditos no banco de dados, nós vamos dar um await context videos.addRangeAsync Vamos sempre aí priorizar os métodos a cinco vídeos. Porém nós não queremos salvar simplesmente os vídeos, né pessoal? Nós queremos também salvar os relacionamentos. Então nós temos ali relacionamentos de vídeo com categoria, de vídeo com gênero e de vídeo com cash members. Todos esses relacionamentos aí n pra n. Bom, então o que nós vamos fazer é iterar sobre cada um desses vídeos. Teremos aqui um for it, for var vídeo e vídeos. E aqui dentro, do nosso for it, nós iremos criar as instâncias desses relacionamentos e adicionar no nosso contexto. Mas antes que a gente se esqueça, nós iremos chamar aqui no final, depois do for it, o saveChainsAsync. Por isso nós precisamos usar um await aqui. Certo? Um, nós iremos primeiro salvar os relacionamentos de vídeos com categorias. Então o que nós iremos fazer é criar aqui um vídeos, categorias, Onde nós iremos selecionar, a partir do vídeo, todas as categorias. Eu tenho o Category ID, certo? Esse Categories aqui é uma lista de Guide. Isso eu estou chamando aqui de Category ID. E eu vou instanciar o New Videos Categories, passando o meu Category ID no vídeo.id.

**[03:28]** Vamos verificar aqui qual que é o problema. Categories pode ser nulo. Beleza, a gente coloca aqui. Category ID does not exist. O que que não existe? Vamos tentar entender aqui o que... O que que o computador está tentando nos dizer? Ah, sim. Bom, faltou eu colocar aqui um sinal de maior. Perfeito. Agora nós já temos aqui um enumerable de vídeos categores. Com isso, nós vamos verificar o seguinte. Se videos.categories não for uma lista vazia, ou seja, se tiver algum elemento dentro dessa lista, nós vamos dar um await no nosso contexto, chamar videos.categories, certo? E dar um add range async, usando esse videos.categories.

**[04:28]** Perfeito. Bom, aqui nós temos só um warning. O seguinte. Se vídeo categores for diferente de nulo e tiver algum elemento, aí sim nós adicionamos. Nós vamos fazer a mesma coisa para os demais relacionamentos, né pessoal? Então vamos lá, vídeos. Vídeos gêneros. Onde nós vamos projetar aqui todos os gêneros. Nós vamos aqui dar um select no January ID. Nós vamos instanciar um novo vídeos January, passando o nosso January ID e o nosso vídeo.id. Perfeito. Vamos verificar se os vídeos January são diferentes de NULL. E se temos algum elemento dentro dessa lista. Nesse caso, nós precisamos adicionar esses relacionamentos lá no nosso contexto, chamando vídeo genris. Vamos dar um edge range async e vamos passar o nosso vídeo genris. Vídeo genris. Beleza. Agora nós temos também que salvar os relacionamentos de vídeos com castmembers. Por isso nós vamos projetar aqui Todos os Cast Members. Vídeo Cast Members. Pode ser nulo. Vamos dar um Select. Cast Member ID. Nós vamos criar uma nova instância de vídeos Cast Members. Passando claro o ID do membro de elenco e o ID do vídeo. Agora nós precisamos fazer as mesmas verificações que nós fizemos para os outros relacionamentos.

**[06:28]** Precisamos verificar se videosCastMembers não é nulo. E se nós temos, pelo menos, algum item dentro dessa lista. Caso afirmativo, nós vamos salvar esses relacionamentos dentro do nosso contexto. Vamos usar um AddRangeAsync em todos os videosCastMembers. E é isso, pessoal. Então, agora nós já temos aqui um método preparado para inserir todos os dados, banco de dados relacionados a vídeo e todos os seus relacionamentos. E com isso, antes de nós testarmos de fato a listagem de vídeos, nós precisamos inserir uma lista de vídeos válida no nosso banco de dados. Nós faremos isso na próxima aula. Espero vocês lá.

---

← [Implementação do endpoint de criação de video](../m20-videos-api-interface-adapters/f336-m20-a09-implementacao-do-endpoint-de-criacao-de-video.md) · [Teste do endpoint de listagem de videos com relacionamentos](../m20-videos-api-interface-adapters/f336-m20-a11-teste-do-endpoint-de-listagem-de-videos-com.md) →
