---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 26
titulo: "Teste end to end de pegar uma categoria"
duracao: "02:49"
status: transcrita
conteudo_id: 11795
video_id: "238f7f4c-0d8b-4591-b826-cd31172dbadb"
temas: []
---

# Teste end to end de pegar uma categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Teste end to end da exclusão de categoria](../m11-api-rest-de-categoria/f344-m11-a25-teste-end-to-end-da-exclusao-de-categoria.md) · [Teste end to end de listagem de categorias](../m11-api-rest-de-categoria/f344-m11-a27-teste-end-to-end-de-listagem-de-categorias.md) →

## Transcrição

**[00:00]** Salve-das, beleza? Continuamos essa saga aqui no nosso CodeFlix, nosso admin do catálogo. O próximo test-change-to-end que nós vamos ver é o de pegar uma categoria. Então, o que a gente já fez ali na criação, no dia de exclusão, a gente já sabe a lógica, nós já testamos bastante a nossa aplicação, então, bora lá para o VSCode para a gente poder ver a lógica. Então, o mesmo sistema, tem o CategoryController e2e, o Describe aqui, que a gente vai ter um Categories passando o ID, e aí dois cenários, um para o erro, um parâmetro ID, e outro quando se retorna a categoria. Então, aqui no erro, a mesma coisa que a gente viu na aula passada, nós temos um UID válido, mas que não corresponde a uma categoria no banco de dados, tem que retornar um 204 com essa mensagem aqui de categoria Not Found, e se eu passar um UID não válido, aquele lá no Controller, mais uma vez, só para refrescar a memória, aqui no Find1, ele vai fazer a validação ali com o PassUIDPipe, então, beleza.

**[01:09]** Já aqui no retorno da categoria, é um pouco maior que a exclusão, mas apenas porque a gente tem que verificar os dados da categoria. Então, se a gente quer criar uma categoria, também é que não importa os dados exatamente que estão sendo criados, que a gente consegue aferir tudo certinho aqui para baixo, nós vamos iniciar o servidor com um super teste, fazendo a requisição Get com a categoria de UID, e lembrar que nós temos o Data envolvendo os dados da categoria, e isso está na nossa Feature. Então, primeiro, eu verifico se tem o Data, estou pegando aqui as keys do Boring, verifiquei se tem o Data, agora, deixa eu verificar se tem todos os campos lá.

**[02:00]** Agora, é comparar os dados do Data com os dados de uma serialização convencional. Se eu tenho a categoria aqui na mão, a gente pode usar o OutputMapper para converter ela para uma categoria Output, passando para o Serialize do controller, que vai devolver um Presenter. Usando o InstanceToPlaying do ClassTransformer, ele vai criar um objeto JavaScript puro, com todos os dados, e a gente faz a comparação aqui. E o teste já passou. Então, é isso, no mínimo, o que a gente precisa fazer para ter a nossa categoria que é capturada, devidamente testada aqui no End-to-End, sempre levantando toda a aplicação.

**[02:45]** Show de bola, pessoal. Então, vamos seguindo a nossa saga. É isso aí, e até a próxima.

---

← [Teste end to end da exclusão de categoria](../m11-api-rest-de-categoria/f344-m11-a25-teste-end-to-end-da-exclusao-de-categoria.md) · [Teste end to end de listagem de categorias](../m11-api-rest-de-categoria/f344-m11-a27-teste-end-to-end-de-listagem-de-categorias.md) →
