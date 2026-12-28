---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Casos de uso"
aula: 1
titulo: "Sobre os casos de uso de genre"
duracao: "02:36"
status: transcrita
conteudo_id: 11894
video_id: "fd02dddd-b4cb-4ccf-9556-db7aeae847ef"
temas: []
---

# Sobre os casos de uso de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Casos de uso](f344-m17-genre-casos-de-uso.md)

← [Explicação do método de busca do repositório de Genre](../m16-genre-repositorio/f344-m16-a09-explicacao-do-metodo-de-busca-do-repositorio-de.md) · [Sobre saída dos casos de uso de gênero](../m17-genre-casos-de-uso/f344-m17-a02-sobre-saida-dos-casos-de-uso-de-genero.md) →

## Transcrição

**[00:00]** Salve das belezas! Continuando a nossa saga aqui no nosso CodeSweep, está se diminuindo o catálogo. Agora vamos para os casos de uso de gênero. A gente não tem tantas diferenças, assim, em relação à categoria, mas tem a questão ali de usar o caso de uso. A gente vai ter que fazer a validação dos IDs de categoria que estão entrando ali no update e na criação. Então, vão ter várias questões pontuais que normalmente acabam sendo dúvidas para quem está utilizando Clean Architecture, Domain-Domain Design. Você acaba chegando nesses pontos que você tem os relacionamentos ali, como que eu lido com essas situações e tudo mais.

**[00:50]** Então, eu vou mostrar aqui no Base Code que eu já tenho os casos de uso pronto, mas a gente vai fazer algumas coisas juntos aqui, principalmente no caso de criação. Fazendo o node de casos de criação, o restante vai ser idêntico. O de listagem vai ter a pequena diferença ali por conta dos IDs de categoria. Tem a validação também desses IDs e a gente vai usar o Class Validator ali também, mas é apenas um detalhe. O Update tem também a validação dos IDs de categoria. A gente também tem o retorno, porque os casos de uso estão consolidando os dados do gênero e um detalhe que a gente vai acabar fazendo é que nós temos lá o gênero com o ID, com o nome, com o IsActive e CreatedAt.

**[01:49]** Mas nós temos o CategoriesId, mas isso é o agregado do DDD. Mas os nossos usuários necessitam que aqui seja uma coleção de categorias. Então, nos Outputs, exceto no caso da exclusão, mas no Output nós vamos retornar os dados de categoria. Então, como lidar com isso ali? A gente vai discutir outras maneiras também de resolver esses problemas. Então, esse módulo de Use Cases também vai esclarecer muito das suas dúvidas com relação ao uso de CleanAttack, de arquitetura diagonal e DDD nessa camada de aplicação. Então, pessoal, vamos seguir a nossa saga.

**[02:34]** É isso aí e até a próxima.

---

← [Explicação do método de busca do repositório de Genre](../m16-genre-repositorio/f344-m16-a09-explicacao-do-metodo-de-busca-do-repositorio-de.md) · [Sobre saída dos casos de uso de gênero](../m17-genre-casos-de-uso/f344-m17-a02-sobre-saida-dos-casos-de-uso-de-genero.md) →
