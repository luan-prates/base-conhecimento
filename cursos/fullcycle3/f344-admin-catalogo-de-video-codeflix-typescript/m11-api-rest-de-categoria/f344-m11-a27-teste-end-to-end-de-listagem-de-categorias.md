---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 27
titulo: "Teste end to end de listagem de categorias"
duracao: "08:56"
status: transcrita
conteudo_id: 11796
video_id: "8451d18b-6b4c-406f-999c-ce5a672d7d63"
temas: []
---

# Teste end to end de listagem de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Teste end to end de pegar uma categoria](../m11-api-rest-de-categoria/f344-m11-a26-teste-end-to-end-de-pegar-uma-categoria.md) · [Teste end to end de atualização de categorias](../m11-api-rest-de-categoria/f344-m11-a28-teste-end-to-end-de-atualizacao-de-categorias.md) →

## Transcrição

**[00:00]** Alvo das Belezas, continuamos essa saga aqui no nosso Codefix, nossa admin do catálogo. Agora vamos para o teste Entity-Wind da listagem de categorias que vai envolver todos aqueles filtros, paginação, ordenação e tudo mais. Aqui nós temos uma pequena cilada, justamente porque nós trocamos o banco de dados. A gente não está usando mais o SQLite, está usando o MySQL. Então, vamos para o VS Code. No momento, o teste está passando. Eu fiz uma modificação dentro do repositório do SQLite aqui. Inclusive, será que eu consigo...

**[00:51]** Se eu desfazer, não sei se eu consigo refazer de volta. Vamos pegar a linha conforme ela estava antes. Posso até deixar comentado, né? Opa, espera aí. Não é isso, é essa aqui. Não deixa eu pegar a linha? Deixa eu copiar. Isso aqui eu volto, não tem problema. Então, essa aqui vai ficar comentada. Isso aqui que eu adicionei não tem problema. Agora, vamos fazer aqui o seguinte. Eu vou salvar novamente. A gente vai ver que o list vai dar zebra.

**[01:42]** Vamos só dar uma olhadinha aqui. O erro não é muito... Agora que ele está aqui presente na minha cabeça, é fácil falar isso, mas ele não seria muito complicado de identificar se você tivesse um pouco de atenção. Então, ele está falando, olha, eu tenho a comparação aqui de dois registros de categoria, o esperado e o que veio lá do Response Board. Quando a gente olha para o nome da categoria, eu estou esperando três A maiúsculos, e depois com um A em minúsculo no meio. E o primeiro que ele veio foi com um A minúsculo e depois com um A maiúsculo. E aqui nós temos, obviamente, um problema na ordenação. O que é que ela acontece?

**[02:29]** Porque a forma como o SQL lida com a ordenação em volta de uma string não é como o SQLite está lidando. Então, está vendo como é importante? A gente tem que ter teste do banco de dados de produção e a gente tem que ter teste do banco de dados de produção. Não tem como, é um risco muito grande. Você estaria ordenando aqui, claro que não teria muitos problemas para o caso aqui da categoria, mas vamos supor que fosse outra coisa muito importante, você estaria deixando de ordenar conforme esperado. Poderia trazer vários problemas para o sistema. Então, para a gente poder manter essa ordenação via ASCII, eu criei aqui uma configuração que vai ser um other by, que eu posso passar aqui qual é o banco de dados e dentro os campos como que eu espero ordená-los.

**[03:28]** Então, o name, que é o único campo que a gente está ordenando, eu recebo qual é a direção que eu vou ordenar, se é ASCII ou se é DESCII, e aqui eu estou criando um SQL how, esse literal aqui do SQLizing, permite que a gente passe uma expressão, essa expressão não vai ser interpretada, ela vai ser passada direto para o banco de dados. Então, a gente está passando aqui exatamente o sortedir, eu posso concatenar dessa forma, tem que tomar cuidado, porque a gente já fez todas as validações naquele filtro lá. Se a gente passar qualquer coisa, ele vai sempre ter o ASCII ou DESCII. Então, ele vai acabar fazendo um other by other by name, mas ele vai usar o modo binário.

**[04:22]** Então, no modo binário, a gente continua trabalhando com ASCII. A questão é, se eu não quiser trabalhar com o modo binário, eu tenho que mudar a forma que o SQLite trabalha por padrão, para que o teste de integração e o end-to-end não tenha essa discrepância. Então, com essa tabelinha aqui, temos um método aqui embaixo, que é esse formato sort, que vai receber qual é o campo que eu quero ordenar, qual é a direção, aí ele vai pegar aqui o dialeto do SQLite, para saber qual é o banco de dados que a gente está utilizando, eu vou ver se esse dialeto está presente lá no meu other by. Ele está presente, tem o campo que eu quero ordenar, beleza. Então, eu vou jogar o sortedir, que vai ser uma funçãozinha lá, e aqui ele retorna para mim como vai ser o other by.

**[05:13]** Caso contrário, ele mantém a forma convencional, como a gente tem aqui. Então, eu vou deixar isso aqui comentado, e vou ativar a nossa nova forma agora. Então, salvando aqui novamente e rodando o teste, vai passar tudo. Aqui é o modo binário. A gente pode usar esse modo binário para todas as strings, que é uma forma de trabalhar. Tem muita gente que não conhece que é possível trabalhar dessa forma, aí ele vai usar aqui o ASCII como referência para poder fazer a comparação entre o A maiúsculo e o A minúsculo. Beleza. Já aqui no nosso teste de listagem, nós temos esses cenários.

**[06:01]** Primeiro, quando a gente está... Ele precisa retornar categorias ordenadas pelo created at, quando o request carry é vazio, ou seja, não está passando nada ali, a gente está vendo se ele está retornando com o created at. E um segundo cenário, utilizando paginação, filter e sort. E aí, é a mesma coisa que a gente fez exatamente lá no teste de integração, porém, aqui avaliando para valer a requisição e a resposta HTTP. Então, pega os dados do arrange, tem o mapa de entidades e o arrange passa o arrange para o test hit. Aí, nós vamos passar aqui os parâmetros. Podemos usar o URL certify1 do JavaScript, porque eu passo o objeto para ele.

**[06:49]** Se eu passo um objeto assim, aí ele vai acabar retornando... Ele não coloca a interrogação, ele vai colocar assim, name é igual a xpto e o outro parâmetro é igual ao valor. Com a string, ele já faz essa conversão, a gente está passando ele aqui. E aí, eu quero avaliar se... Aqui tem que tomar o cuidado, porque eu tenho o data e o mirror, eu estou pegando cada entidade aqui do nosso mapa. As entidades esperadas... Ou melhor, na entidade do mapa, não. A entidade do mapa está sendo só para poder criar aqui. As entidades esperadas, porque dentro do arrange eu tenho aqui as entidades esperadas, eu vou precisar pegar cada uma, criar o category output, pegar o presenter e depois fazer a conversão.

**[07:52]** A gente está fazendo essa lógica aqui para não ficar grande a situação de adaptar os dados da categoria que vão ficar no data. Já o mirror vai ser o mirror que está esperado aqui. Então, é dessa forma. Aí tem que ter o 200 ali também. Aqui é a mesma coisa. O teste é idêntico. O que vai mudar é só o método da fixture, porque aqui são os dados não ordenados e a gente faz a avaliação ali. Então, aqui a gente viu um benefício grande da fixture mais uma vez. Porque olha o tamanho do teste, ele tem apenas 80 linhas. Inclusive, dá para otimizar esse trecho de código aqui e porque eles são idênticos, eu poderia criar uma função e ele abstrai mais código ainda, enfim.

**[08:40]** E aí isso favorece que a gente possa ir criando mais e mais cenários aqui para poder fazer os nossos testes. Show de bola, pessoal. Então, vencemos o teste aqui de listagem de categorias. Vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Teste end to end de pegar uma categoria](../m11-api-rest-de-categoria/f344-m11-a26-teste-end-to-end-de-pegar-uma-categoria.md) · [Teste end to end de atualização de categorias](../m11-api-rest-de-categoria/f344-m11-a28-teste-end-to-end-de-atualizacao-de-categorias.md) →
