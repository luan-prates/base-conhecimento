---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 7
titulo: "Criando operação de pegar uma categoria"
duracao: "02:05"
status: transcrita
conteudo_id: 11729
video_id: "4d039af4-19da-4231-921b-0edf4dd79f53"
temas: []
---

# Criando operação de pegar uma categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Criando operação de exclusão de categoria](../m11-api-rest-de-categoria/f344-m11-a06-criando-operacao-de-exclusao-de-categoria.md) · [Criando operação de listar categorias](../m11-api-rest-de-categoria/f344-m11-a08-criando-operacao-de-listar-categorias.md) →

## Transcrição

**[00:00]** Continuamos a acessar o nosso CodeFix, o admin do catálogo. Vamos agora para outra operação simples, deixando apenas aquela busca complexa de categoria para a última aula desse trecho. Nós vamos fazer apenas o pegar os dados de uma categoria. Então, vamos lá para o VSCode, vai ser muito simples também. Vamos pegar aqui a validação do ID que é recebido com o parâmetro de rota. Então, eu já valido esse UID. Olha só, é o framework que está cuidando dessa parte, o caso de uso já está recebendo, ele não se importa com essa validação, apesar, se a gente for olhar no final das contas, aqui no caso de uso, a primeira coisa que é feita aqui é a gente está colocando uma validação dentro do objeto de valor.

**[00:48]** Então, se por algum acaso passasse algum outro cliente do nosso caso de uso passar um ID inválido, também ele vai garantir que é sucesso. Então, isso acontece de forma comum, às vezes a gente tem certas validações entre camadas que elas vão se repetir pela conveniência para a gente poder garantir que a informação está correta. Então, aqui nós vamos pegar o output, vou colocar um await, porque isso tem a promessa, e aí retornamos o serialize do output, passando ali para o presenter, pronto.

**[01:35]** Já temos aqui a nossa categoria apresentada. Claro que depois a gente vai garantir todos esses comportamentos, como eu venho falando, com os testes de unidade, integração, e vai entrar aqui na nossa API os testes end-to-end também. Então, agora, pessoal, só falta aqui o find-out, que na verdade vai ser o search, que a gente não vai buscar todas as categorias, sempre vai ter a paginação envolvida. Então, vamos continuar essa saga. É isso aí, e até a próxima.

---

← [Criando operação de exclusão de categoria](../m11-api-rest-de-categoria/f344-m11-a06-criando-operacao-de-exclusao-de-categoria.md) · [Criando operação de listar categorias](../m11-api-rest-de-categoria/f344-m11-a08-criando-operacao-de-listar-categorias.md) →
