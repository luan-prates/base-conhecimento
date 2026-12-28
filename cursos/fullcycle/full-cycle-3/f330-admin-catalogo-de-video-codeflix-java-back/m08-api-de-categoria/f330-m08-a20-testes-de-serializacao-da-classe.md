---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 20
titulo: "Testes de serialização da classe updatecategoryrequest"
duracao: "02:17"
status: transcrita
conteudo_id: 8586
video_id: "20565b8d-aa94-458c-bbe5-42fa673e8616"
temas: []
---

# Testes de serialização da classe updatecategoryrequest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Testes de serialização da classe categoryresponse](../m08-api-de-categoria/f330-m08-a19-testes-de-serializacao-da-classe-categoryresponse.md) · [Testes de desserialização da classe categorylistresponse](../m08-api-de-categoria/f330-m08-a21-testes-de-desserializacao-da-classe.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai continuar fazendo os testes de serialização e desserialização, né, a gente vai fazer agora o UpdateCategoryRequest, né, a gente vai dar a request em si. Então, vamos lá, né. Primeiro vamos lá no modozinho, vamos ver aqui, ó, UpdateCategoryRequest. Vou copiar o nome dele aqui, coloco aqui embaixo. Beleza, assim como a gente fez pra esse cara, né, então eu vou trazer aqui, ó, a nossa annotation, JacksonTest, e aí a gente vai injetar aqui, ó, JacksonTester com o UpdateCategoryRequest, chamar ele de json e injetar. De bola. Então, como ele é um request, ele só tem a parte do unmarshal, né, que é converter do json da entrada pro objeto da nossa request, né, do nosso payload.

**[00:53]** Então, eu vou criar apenas esse teste, tá, então, unmarshal, testezinho aqui, né, eu vou até copiar um pouco do que a gente fez aqui, que esse aqui tá bem completinho, né, então, esse aqui de baixo, ele só vai ser um pouco mais simples, porque não tem tudo isso de propriedade. E aí a gente, deixa eu ver aqui, ó, o CreateCategory, ele tem NameDescription e o IsActive, então, NameDescription, vou tirar o id, vou tirar as datas, vou tirar o id, vou tirar as datas, tiro essa vírgula do final, tiro o id, tiro as datas, aí até pode ficar na mesma linha aqui, ó, beleza, tiro a id, tiro as datas, ponho aqui.

**[01:40]** Surround, não, põe no método mesmo, né, então, ele fica aqui, Deception, e vamos executar esse testezão aqui maroto, aqui eu tô falando que é Active, e tudo visto, é Active também, né, passou, vamos ver aqui, Active também, beleza, mas aqui vamos fazer como True, né, fazer diferente. Vamos garantir aí que tá funcionando, e excelente, passou, né, agora a gente vai seguir para os próximos models, vejo vocês nas próximas aulas.

---

← [Testes de serialização da classe categoryresponse](../m08-api-de-categoria/f330-m08-a19-testes-de-serializacao-da-classe-categoryresponse.md) · [Testes de desserialização da classe categorylistresponse](../m08-api-de-categoria/f330-m08-a21-testes-de-desserializacao-da-classe.md) →
