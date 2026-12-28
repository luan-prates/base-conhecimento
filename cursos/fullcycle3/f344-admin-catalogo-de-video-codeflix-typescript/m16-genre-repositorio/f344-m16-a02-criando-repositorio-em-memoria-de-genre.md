---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Repositório"
aula: 2
titulo: "Criando repositório em memória de Genre"
duracao: "03:15"
status: transcrita
conteudo_id: 11890
video_id: "5f6211fe-4ad9-44f7-a714-1de9d803a948"
temas: []
---

# Criando repositório em memória de Genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Repositório](f344-m16-genre-repositorio.md)

← [Criando contrato de repositório de Genre](../m16-genre-repositorio/f344-m16-a01-criando-contrato-de-repositorio-de-genre.md) · [Criando model Sequelize de Genre](../m16-genre-repositorio/f344-m16-a03-criando-model-sequelize-de-genre.md) →

## Transcrição

**[00:00]** Salve, Daz. Beleza? Continuamos a saga aqui no nosso CodeFix do catálogo, avançando agora para o repositório em memória. Nós já vimos ali como funciona na categoria. Então, aqui eu só vou repassar, e também já trouxe os testes. A gente vai se preocupar mais com o repositório lá do SQLite, que tem várias questões diferentes que a gente não viu ainda aqui no curso. Então, bora para o nosso VS Code. Aqui a nossa implementação em memória. A diferença é em relação a como a gente vai fazer o filtro com categorias id. Então, eu tenho aquela cláusula, esse contém categoria id. Eu vou pegar cada... A gente tem aqui o método de filter.

**[00:49]** Então, fazendo o filter. Eu quero ver se a posição ali, o gênero, quer esse i. Inclusive, eu acho que eu vou até colocar aqui gênero. Vai ficar um pouquinho melhor. Ele vai pedir para descer. Então, eu quero ver se o gênero tem algum dos categorias id que eu estou passando para cá. Então, eu posso usar o som, que isso aqui vai ser um array. Quero ver se algum deles existe. Está vendo como o res aqui do map ajuda para poder fazer a comparação, porque a gente está olhando somente pelo valor da string. Eu tenho um mapping, então com o res eu consigo...

**[01:35]** Então, não preciso fazer duas vezes igual, que não teria nenhum problema também. Mas se algum deles estiver presente, beleza. Eu guardo aqui. Aí eu quero ver se eu tiver nome e o categoria id. Aí vai ter que ser o filter pelos dois. Se eu tiver nome apenas pelo nome. Se eu tiver apenas o categorias id, vai ser apenas por ele. O sort também não se modifica. Em relação aos testes, o que é interessante de a gente fazer é testar com os id. Então, aqui a gente tem um pouquinho do que é usar o Test Data Builder. Vai ter uma pequena diferença na hora que a gente trabalhar com banco de dados, porque se eu estou fazendo aqui o relacionamento, a gente vai ter que criar a categoria também.

**[02:23]** Por isso que o Test Data Builder vai ajudar para não ficar ali fazendo uma bagunça, ficar um código enorme e ficar depois difícil de mudar. Então, se a gente acaba criando aqui, eu tenho que criar uma categoria com esse id. Aqui no caso, memória não. Então, a gente cria aqui dois gêneros e eu quero filtrar apenas pelo categoria id 1. Então, ele vai ter que devolver o gênero 0, que é esse que a gente está usando aqui. Então, tem que ter esse tipo de teste. A gente vai fazendo variações, com várias variações. Usar o Test Sheet vai ser bem eficiente também. Então, agora eu estou testando com nome e categoria id. A gente vai criando os cenários, fazendo os testes. Fica aí para vocês também.

**[03:08]** Show de bola, pessoal. Então, vamos avançando, que agora a gente vai começar com os clicolares. Então, é isso aí e até a próxima.

---

← [Criando contrato de repositório de Genre](../m16-genre-repositorio/f344-m16-a01-criando-contrato-de-repositorio-de-genre.md) · [Criando model Sequelize de Genre](../m16-genre-repositorio/f344-m16-a03-criando-model-sequelize-de-genre.md) →
