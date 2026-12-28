---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 16
titulo: "Sobre tratamento de erros na API"
duracao: "04:04"
status: transcrita
conteudo_id: 11756
video_id: "2fabab05-95ef-488e-9887-97cc8dc6de5a"
temas: []
---

# Sobre tratamento de erros na API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Criando interceptor para envolver os dados da API](../m11-api-rest-de-categoria/f344-m11-a15-criando-interceptor-para-envolver-os-dados-da-api.md) · [Tratamento erros de not found e validação de domínio](../m11-api-rest-de-categoria/f344-m11-a17-tratamento-erros-de-not-found-e-validacao-de.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando essa saga aqui do nosso CodeFix, nosso admin do catálogo, a gente está ajustando os detalhes para começar os testes end-to-end. Outro detalhe que a gente precisa ajustar são os erros, as exceções, algumas exceções que a gente trabalhou ali na API que vão ser transformadas em erros HTTP. E seria muito ruim que a gente ficasse fazendo try-catch, fazendo os retornos ali, quando a categoria não existir, cria lá um try-catch no método e fica retornando. Isso acaba se alastrando por toda a aplicação, você precisa mudar o texto, mudar alguma coisa, e aí tem que mudar em um monte de lugares. A gente não precisa fazer dessa forma, porque o Nest já centraliza, ele tem ali um gate para poder capturar as exceções.

**[00:50]** Ele captura qualquer exceção que está sendo lançada dentro do código que está sendo executado pelo framework. Então, vamos só ter uma ideia do que a gente precisa fazer aqui, porque na próxima aula que a gente vai fazer essa implementação, nessa aula aqui, eu só queria deixar claro, vamos pegar o nosso projeto e fazer, não aqui um... Um testwatch, mas um npm run dev. Vamos pegar aqui um caso... De... Vamos colocar aqui um invalid, o UID, só para eu poder gerar um UID válido aqui. Se eu fizer um get localhost na porta 3.000 barra categories mais o UID, o que vai acontecer?

**[01:45]** Ele vai retornar um erro 500, mas, no final das contas, ele cuspiu um Not Found Error. Então, a gente precisa colocar um erro mais adequado aqui. Um 500 significa que é um erro do servidor, mas, na verdade, o erro foi meu, passei ali um ID de uma categoria que não existe, ele deveria retornar aqui um 404 com a mensagem apropriada. A gente também vai ter esse cenário exatamente para a validação das entidades. Então, se acabar chegando... O que a gente já tem aqui o cenário, se eu mandar um nome inválido, ele vai retornar aqui um erro de validação que o Class Validator já faz, não chegou a bater nem no use case, só ficou ali no nosso input.

**[02:36]** 4.2.2, unprocessable entity, show de bola. Mas, se chegar ali em regras de negócio, que a gente tem, por enquanto, uma regra de negócio mesmo, que é aquele 255 que a gente valida no nome da categoria, se chegar lá... Vamos pegar aqui um caso desse. Se eu absurdamente colocar aqui um monte de characters, só para desencargo de consciência aqui, estou mandando um monte de coisa, e vamos fazer a chamada. Ele vai dar um erro também, porque ele estourou o Entity Validation Error. Mas, nesse caso aqui, seria apropriado um outro status code. A gente pode manter um 4.2.2.

**[03:24]** Tem pessoas que gostam até de colocar um 400 no Bad Request. Mas, também, a gente precisa de ter um status code melhor. Então, nós precisamos fazer esse tratamento de erros no NestJS. Então, na próxima aula, nós vamos fazer esse tratamento para poder também deixar a nossa API pronta. Vamos tirando aqui... Ah, depois eu tiro. Melhor, eu posso colocar aqui categoria 1. Já ficou bem claro a nossa API aqui. Na próxima aula, a gente já faz a implementação, faz o teste disso, e já deixa essa parte pronta também, a nossa API. Então, é isso aí. Até a próxima.

---

← [Criando interceptor para envolver os dados da API](../m11-api-rest-de-categoria/f344-m11-a15-criando-interceptor-para-envolver-os-dados-da-api.md) · [Tratamento erros de not found e validação de domínio](../m11-api-rest-de-categoria/f344-m11-a17-tratamento-erros-de-not-found-e-validacao-de.md) →
