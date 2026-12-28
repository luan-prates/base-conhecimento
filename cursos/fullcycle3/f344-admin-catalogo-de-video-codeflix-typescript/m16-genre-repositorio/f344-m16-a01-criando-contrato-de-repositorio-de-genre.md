---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Repositório"
aula: 1
titulo: "Criando contrato de repositório de Genre"
duracao: "09:11"
status: transcrita
conteudo_id: 11889
video_id: "db6abf4c-702b-4210-9b86-86c9f9c27688"
temas: []
---

# Criando contrato de repositório de Genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Repositório](f344-m16-genre-repositorio.md)

← [Testes de Genre validação e builder](../m15-genre-entidade/f344-m15-a03-testes-de-genre-validacao-e-builder.md) · [Criando repositório em memória de Genre](../m16-genre-repositorio/f344-m16-a02-criando-repositorio-em-memoria-de-genre.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando essa saga aqui em nossos CodeFlix, nosso admin do catálogo, agora vamos para o repositório, começar a trabalhar, na verdade, a gente não vai direto, porque tem muita coisa para poder fazer no repositório. Vamos fazer ali o contrato do repositório de gênero, para que depois a gente implemente a parte em memória e também a do SQLite, que vai ser bem diferente da categoria. Então, bora aqui para o VS Code? Eu já criei a estrutura básica, que é o que a gente já fez aqui no curso, e a gente vai implementar algumas coisas juntos. Então, tem ali o genre.repository.ts, tem o parâmetro de busca do gênero, o resultado da busca e o contrato do meu repositório, que vai ser um repositório com a busca, que vai ter, então, o agregado, o id, o tipo do filtro que está lá em cima, que a gente vai olhar, o parâmetro da busca e o resultado da busca.

**[01:03]** Beleza. Então, no filtro, nós temos uma diferença em relação até ao cast member, porque nós vamos aceitar uma coleção de categorias. Então, a gente vai acabar fazendo uma busca tipo barra genres, a gente vai ter lá esse formato aqui, aí vai-se fazendo outros, posso passar vários ids. Então, quero buscar os gêneros que tenha 1, 1 ou 2, 2, 2, e o nome, talvez, nesse caso, a gente está buscando por like, então, eu colocaria uma letrinha qualquer para poder buscar, enfim.

**[01:52]** Então, eu posso encontrar gêneros baseado na categoria. Então, aqui no create, eu estou usando, prefiro usar ele do que o construtor, e aí eu aceito receber aqui ou uma coleção de strings, ou já os objetos de valores, que vão pensar, vindo de quem quer consumir a gente, não somente o REST, deixar passar uma coleção de strings já está de bom tamanho, mas a gente vai ter que converter, então, para os objetos de valores. Aí aqui, então, eu quero pegar e fazer já essa conversão, eu posso utilizar o props filter, eu não tenho certeza o que vai acontecer aqui, se eu vou ter esse filter ou não, aí aqui eu vou usar o optional chain categories, aí diz optional chain, porque eu não tenho certeza, e aí eu faço o map para cada categoria que eu tiver ali, nós vamos fazer aqui uma avaliação.

**[03:02]** Ah, é uma instância de categoria id? Se for uma instância de categoria id, vai ser o próprio C, senão a gente vai iniciar uma nova. Tá? Então, o optional chain ajuda aqui, porque caso qualquer um desses dois seja undefined, ou seja, nulo, então, a gente vai ter aqui um valor nulo. A gente vai ter um valor nulo que condiz para que a gente possa trabalhar aqui. Então, eu vou retornar um new genre search patterns, passando todas as propriedades que eu recebei ali, o page e tudo mais, e no caso do filter, eu vou passar o nome, que vai ser o props.filter.name, aí eu vou botar o próprio, veja se eu já coloquei o optional chain, porque eu posso não ter o filter, né?

**[04:01]** E eu passo o categories id. Pronto. Aí aqui ele vai chear comigo, pronto. Aí aqui ele vai chear comigo, porque eu posso ter uma coleção, ele tá falando coleção de void? Aqui no final das contas, ah tá, esqueci de fazer uma coisa aqui, né? Return. Aqui eu posso ter um undefined ou uma coleção. Então, de qualquer forma, a gente tá passando aqui, mesmo que o filter nosso fique assim, ó. Não tem problema, a gente trata isso dentro. Mas a questão é essa normalização.

**[04:49]** Deixa eu voltar aqui. Beleza. Então, fizemos essa partezinha aqui. Aí o filtro, eu posso ter o genre filter ou nu. E na hora de fazer aqui o set, eu já deixei essa partezinha aqui, porque eu quero ver se eu não tiver um value, ou se ele for uma string, ou se ele não for um objeto, eu já coloco o nu nele, pra poder normalizar aqui, pra gente poder brincar, senão eu deixo o próprio valor. Aí aqui eu quero fazer uma certa normalização, porque, por exemplo, o value pode ter vindo como um inteiro, então tem que tomar cuidado com isso. Aí a gente pode usar aquele pattern line do JavaScript, eu pego aqui o value, value.name, se eu tiver o value.name, então vai ser um name, e eu forço aqui a conversão dele pra string.

**[05:53]** E aqui faltou o rest aqui, pronto. Então faço essa conversão. Agora, pro caso do category ID, ele até me deu uma sugestão. Se eu tiver o category ID, eu não posso ter ele aqui vazio, tem que tomar esse devido cuidado também. Então eu posso colocar aqui, se eu tiver ele, e se eu tiver alguma coisa dentro do array, que é, se tiver alguma coisa garantida aqui por conta do create, que a gente vai ter um array. Aí a gente vai pegar aqui e colocar o próprio valor que já está. Caso contrário, eu não vou ter nada.

**[06:41]** Então, na hora de retornar, ou melhor, retornar não, na hora que eu fizer um this filter, eu posso usar o object key pra ver. Tem alguma coisa aqui dentro? Porque ele só vai concatenar quando tiver. Ah, não, não tem. É igual a zero. Então, vai ser nu. E a gente garante que é nu. O próprio filter, pronto. Normalizamos aqui. Está um pouco parecido com o que a gente fez lá com o cast member, mas olha só, essas regras já garantem ali um bom comportamento. Inclusive a gente pode até testar aqui passando vários valores, que seria bem aconselhável.

**[07:31]** Eu tenho até um testezinho aqui pra poder agregar. Vamos colocar ele aqui. Genre, traço repository, .spec.ts. Quero testar exatamente o search parameter. Então, se eu passar nada, o filter tem que ser nu. Se a gente passar action e um id qualquer, tem que ter o objeto de valor como resultado. Eu estou usando aqui o toEqual. Aí a gente pode pensar assim, poxa, mas e se aqui foi passado 10 ids de categoria pra gente poder fazer a pesquisa e um deles deu zika, ele vai acabar estourando aquele invalid e o uid.

**[08:29]** Aí não seria lugar pra gente trabalhar com id? A gente até poderia trabalhar com id, mas essa responsabilidade de validar o uid é syntax validation. A gente vai deixar lá pro controller pra poder fazer essa validação. A gente consegue fazer lá com o nosso DTO e tudo mais. A gente já está recebendo aqui, está recebendo esse uid e já está ok. Então, é muito importante a gente separar essas camadas de validação pra não ter muita responsabilidade aqui. Isso aqui é muito importante. Então, ok. Agora a gente pode implementar o repositório em memória e o repositório do SQLite. Então, vamos evoluir a nossa saga. É isso aí. E até a próxima.

---

← [Testes de Genre validação e builder](../m15-genre-entidade/f344-m15-a03-testes-de-genre-validacao-e-builder.md) · [Criando repositório em memória de Genre](../m16-genre-repositorio/f344-m16-a02-criando-repositorio-em-memoria-de-genre.md) →
