---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 25
titulo: "Teste end to end da exclusão de categoria"
duracao: "04:06"
status: transcrita
conteudo_id: 11794
video_id: "1f1097b1-636c-44f6-95fe-c123f0f9ff10"
temas: []
---

# Teste end to end da exclusão de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Configuração para recriar tabelas a cada teste end to end](../m11-api-rest-de-categoria/f344-m11-a24-configuracao-para-recriar-tabelas-a-cada-teste.md) · [Teste end to end de pegar uma categoria](../m11-api-rest-de-categoria/f344-m11-a26-teste-end-to-end-de-pegar-uma-categoria.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuando a nossa saga aqui no nosso CodeFix, ou seja, vindo do catálogo, o primeiro teste end-to-end após a criação, o teste end-to-end de criação, vai ser o de exclusão. Estou pegando ele sequencialmente dos arquivos. Então, a gente vai repassar esses testes end-to-end. Não é nada diferente do que a gente já fez. Então, eu já trouxe eles ali. A gente vai vendo cada um e os pontos que precisam ser testados. Então, vamos lá ver como que a gente testa aqui a nossa exclusão de categoria. Lembrando o seguinte, que a gente vai rodar sempre o watch com run in band, como eu falei na última aula, para executar de modo sequencial. Mas vamos abrindo aqui o teste de exclusão.

**[00:45]** Então, o mesmo sistema tem um describe ali para colocar lá que é o teste end-to-end do nosso controller. Então, tem um teste para poder avaliar o erro que está justamente ligado ao ID, que eu posso passar um ID inválido que não é o UID, ou passar um UID válido, mas que não corresponde a uma categoria no banco. E o teste, propriamente dito, que vai excluir a categoria, ele tem que retornar o status code 204. Começando aqui pelos erros, eu usei um teste it para poder ficar fácil. Então, tem o primeiro cenário aqui. Se eu mandar um UID válido, ele vai acabar batendo lá dentro do use case.

**[01:32]** Ele vai bater dentro do use case. E no nosso repositório, a gente vai mudando essa questão das aspas por apóstrofe, pouco a pouco. Vamos pegar o nosso repositório do SQLite. Cadê a exclusão? E caso não tivermos linha acetada, que a gente fez dessa forma, então, ele vai lançar ali o not found, que é isso que a gente quer ver. E caso passar um UID inválido, lá no próprio controller já temos um pipe de validação aqui na exclusão. Esse aqui já vai validar.

**[02:20]** Então, nós temos os dados de entrada. E o que eu espero? Vai ser uma mensagem com o status code 404 aqui nesse caso e o outro 422. Então, a gente pega a instância da aplicação, passa ali o HTTP server para o supertest levantar, faz a chamada com o verbo delete, e aqui qual é o status code esperado e o BOR esperado. No caso da exclusão, nós temos que criar uma categoria antes, então, pega-se ali o serviço de repositório da categoria, usa aqui... Está vendo como o testdata builder se tornou muito efetivo? Não importa, não interessa quais são os dados da minha categoria.

**[03:07]** Eu quero só criar um. Então, aqui eu passo o insert, depois faço a chamada, passando o ID correspondente. Quero ver se são 204, mas isso não é suficiente, eu preciso ver se, através desse repositório, eu não tenho lá o meu registro. Então, a gente pode usar o findById e ele retorna um NULL. Beleza, está fechado. Aqui o nosso... Todos os testes estão passando, então, é um teste bem simples e seria isso aqui, no mínimo, para a gente poder garantir a funcionalidade. Então, lembre-se, principalmente, quando você está fazendo a mudança em algum registro no banco, não confie que retornou 204 e está ok. Não, pode acontecer que a sua operação, por algum motivo, com algum teste de integração lá, que você não conseguiu pegar um bug, confira sempre novamente se está criado lá no banco de dados.

**[04:01]** Show de bola, pessoal. Então, vamos evoluir a nossa saga. É isso aí e até a próxima.

---

← [Configuração para recriar tabelas a cada teste end to end](../m11-api-rest-de-categoria/f344-m11-a24-configuracao-para-recriar-tabelas-a-cada-teste.md) · [Teste end to end de pegar uma categoria](../m11-api-rest-de-categoria/f344-m11-a26-teste-end-to-end-de-pegar-uma-categoria.md) →
