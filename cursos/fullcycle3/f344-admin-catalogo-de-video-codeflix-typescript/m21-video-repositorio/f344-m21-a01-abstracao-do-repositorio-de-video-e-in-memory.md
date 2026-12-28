---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Repositório"
aula: 1
titulo: "Abstração do repositório de Video e in memory"
duracao: "09:02"
status: transcrita
conteudo_id: 12056
video_id: "4854388c-5ab3-491a-98ec-99379b1ed733"
temas: []
---

# Abstração do repositório de Video e in memory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Repositório](f344-m21-video-repositorio.md)

← [Implementando testes do agregado do video e test data builder](../m20-domain-events/f344-m20-a06-implementando-testes-do-agregado-do-video-e-test.md) · [Criando modelo sequelize para Video](../m21-video-repositorio/f344-m21-a02-criando-modelo-sequelize-para-video.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuamos aqui no nosso CodeFlix, nosso time do catálogo, partindo agora para o repositório de vídeo. Nós vamos responder, inclusive, várias dúvidas comuns quando a gente está trabalhando com o DDD. Agora que nós temos um agregado complexo, como que a gente vai lidar ali com os objetos de valores? Vai ser uma nova tabela? Vão ser novos campos e etc.? Isso são dúvidas muito comuns e que o domênio do design não vai responder nem o clean architecture. Como a gente fala que essas literaturas não têm todas as respostas. Por isso que elas são mais conhecimentos agregadores para a nossa carreira do que algo que a gente deva venerar.

**[00:48]** Isso tem que ficar bem claro na sua mente. Então, nesse capítulo, nós vamos montar ali o repositório, montar o modo do SQL Live, discutir como que seria interessante modelar ali no banco de dados, as tabelas, se é tabela, se é campo e tudo mais. Então, você vai sair desse capítulo já com várias dessas dúvidas esclarecidas. Nessa aula, eu quero mostrar aquela abstração básica do repositório, que a gente acaba criando uma interface para os parâmetros, tem aquela questão do filtro e também tem o repositório em memória. Então, eu já quero deixar tudo isso pronto na aula. Então, bora aqui para o VS Code, pessoal. Então, aqui está o nosso vídeo repositório que está lá dentro de domain e dado que o que a gente tem em domain, se a gente quiser começar a quebrar em pastas, não seria ruim.

**[01:45]** Mas no nosso repositório, nós vamos conseguir filtrar os vídeos e isso a gente está com o intuito aqui na parte administrativa. Se eu estivesse lá na aplicação do assinante, o nosso filtro tinha que ter uma descrição, poderia ter outras coisas, na verdade, seria bom ter mais campos para que o cliente conseguisse encontrar o que ele precisa. Mas a gente vai filtrar contendo qualquer coisa no título, se eu digitar a letrinha A, ele vai pesquisar e eu posso pesquisar também pelos relacionados, que é interessante para a gente poder lidar principalmente no SQLite. Então, nós temos aqui o vídeo Search Patterns, que é a mesma coisa que a gente já fez aqui no curso, mas agora com os relacionados, lembrando que o filtro não é obrigatório, então a gente coloca a interrogação aqui em Todos, a interrogação, se eu quiser filtrar por todo mundo, estou restringindo cada vez mais a minha busca.

**[02:44]** Eu vou filtrar pelo filtro contendo o Categories IDs, o General IDs e o Cast Members ID. Como nós estamos validando com o input os GIDs que estão vindo para cá, então, a gente não precisa fazer nada aqui, eu só hidrato, e ainda assim, se correr o risco de chegar alguma coisa inválida, ele vai lançar um erro aqui que a gente trata lá com o exception filter que a gente já viu aqui no curso. Então, no final das contas, a gente pega aqui, converte todo mundo que eu posso receber como string, eu quero sempre tratar com objeto de valor para a gente poder ter o nosso domínio sólido, passa ali tudo para o filter, então, sempre a gente vai ter o filter na hora de criar ali o vídeo Search Pattern, como a gente já fez para os outros.

**[03:37]** Na hora de estabelecer aquele setter para poder normalizar todas as informações, a gente verifica ali se ele não veio como vazio, se ele é diferente de objeto, porque, nesse caso, se a gente não tiver alguma coisa, ele vai ser nulo, caso contrário, a gente vai testar todo mundo. Agora, como eu tenho muitas propriedades, a gente usa aquele Pattern, eu costumo esquecer o nome dele, é o Circuito Evaluation, Short Circuit Evaluation. Aqui fica fácil, não precisa ficar fazendo um monte de ifs, então, verifico ali se tem alguma coisa na categoria, então, a gente vai colocar, caso contrário, eu vou descartar a mesma coisa para o gênero, para o Cast Member e o título a mesma coisa.

**[04:40]** Aí, eu verifico se eu tenho alguma coisa, se eu não tiver, vai ser nulo, se eu tiver, vai ser o próprio filter que eu estou gerando aqui para poder facilitar na hora de fazer a verificação. E na hora de fazer aqui o Search Result, a gente vai retornar o vídeo mesmo, então, não tem nada muito de novo do que a gente já não viu aqui no curso e tem ali a interface do Ivy de repositório. O que vai ter de diferente no repositório em memória, que, inclusive, eu já até criei a pastinha aqui, infra, db, memory, vai ser a parte do filtro. Como eu tenho várias coisas a serem analisadas para poder filtrar, então, dentro do método filter que eu estou passando todos os itens, a gente vai ter as cláusulas.

**[05:29]** Então, tem o ContainsTitle, ContainsCategoriesIDs, ContainsGenresID, então, aqui, na verdade, até é plural, não coloquei. E aqui também está faltando. Então, a gente vai pegar cada item e vai fazer a devida análise, claro, vendo se eu estou querendo filtrar por aquilo, caso contrário, ele nem vai fazer, porque a gente está usando aqui o end. Então, estou vendo se o termo que eu estou querendo pesquisar está contido no título, fazendo lowercase, e aí, os relacionados, a gente verifica se aquele item ali tem algum dos categories IDs, ou GenresIDs, ou CacheMembersIDs no vídeo em questão.

**[06:16]** Aí, como são muitos, eu fiz uma organização, isso é que permitiria que o nosso filtro aumentasse, e não é uma preocupação em ficar fazendo um código muito bom em memória, mas nessa hora que a gente vai testando o nosso conhecimento, eu criei aqui um mapa, que vai ser uma coleção que vai ter o valor do filtro, e o resultado, que vai ser um true ou falso, que vai ser um booleano. Então, eu vou filtrar pela posição zero, ou seja, todo mundo que for true aqui, significa que eu estou querendo filtrar. Filtrei pela posição zero. Aí, eu quero ver se o item que eu estou querendo filtrar, que ele tem que retornar true, eu posso usar o Avery do JavaScript, porque vamos supor que somente esse aqui e esse aqui foram passados.

**[07:17]** Então, só vai retornar true aqui, se a posição um for true aqui e aqui. Então, ele varre ali somente se for true para todo mundo que foi passado. O Apply Sort não mudou nada, então nós temos isso aqui, e no teste em memória, que eu acrescentei, é mais do que a gente viu também no curso, apenas o test data build ali, porque aqui eu não estou muito preocupado com as mídias, então não tem filtro por mídia também, então a gente pode criar sempre, por isso que é interessante ter aquelas variações ali. E eu tenho um método para poder filtrar ali por categorias IDs, poderia criar para cada relacionamento, porque o relacionamento acaba adicionando uma certa complexidade.

**[08:06]** Eu fiz aqui uma filtragem por título e por categorias ID, então a gente passa os dois somente no Apply Filter. Tem um método também para ver dois relacionados. Estou criando quatro categorias, um gênero. Aí, a gente cria ali os vídeos, veja que somente esse aqui vai ter o gênero que a gente passou, os outros vão ser gerados pelo próprio test data builder, então quando eu filtrar pela categoria e pelo gênero, ele vai ter que retornar somente o 2, que é 0, 1 e 2. Então, aqui já dá para a gente poder ver, aí tem ali o Sort Param Null, que é a questão de ordenar pelo created at de forma decrescente, enfim.

**[08:52]** Então, aqui está o nosso repositório já pronto para a gente poder chegar agora com o SQLite, pessoal. Então, vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Implementando testes do agregado do video e test data builder](../m20-domain-events/f344-m20-a06-implementando-testes-do-agregado-do-video-e-test.md) · [Criando modelo sequelize para Video](../m21-video-repositorio/f344-m21-a02-criando-modelo-sequelize-para-video.md) →
