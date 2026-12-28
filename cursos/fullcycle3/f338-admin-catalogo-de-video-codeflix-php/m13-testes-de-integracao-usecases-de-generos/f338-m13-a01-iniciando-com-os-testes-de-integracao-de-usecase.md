---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração usecases de gêneros"
aula: 1
titulo: "Iniciando com os testes de integração de usecase"
duracao: "10:12"
status: transcrita
conteudo_id: 8033
video_id: "fa81beab-4cbf-4f24-9cc9-2b6e183001ce"
temas: []
---

# Iniciando com os testes de integração de usecase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração usecases de gêneros](f338-m13-testes-de-integracao-usecases-de-generos.md)

← [Testar e implementar o delete genre](../m12-infrastructure-genres/f338-m12-a13-testar-e-implementar-o-delete-genre.md) · [Testes de integração usecase de criação de gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a02-testes-de-integracao-usecase-de-criacao-de-genero.md) →

## Transcrição

**[00:00]** Neste capítulo a gente vai usar algo bem importante para pegar alguns pequenos detalhes. Justamente o teste de integração do nosso Use Case. Primeiramente a gente fez nossa camada de depositor, bem importante isso, justamente para a gente ter algo concreto para testar mesmo. E agora nós vamos trabalhar no nosso Use Case. E tem pontos bem importantes, especialmente na criação, que tem agora questões de pegar aquelas exceptions, a gente tem que verificar se realmente está estourando as exceptions. Então vamos lá. Vamos criar o nosso teste, vou criar através do meu terminal, que é o que eu já roto aqui. PHP, Hatsan, make response-test, nosso teste vai ficar dentro de Feature, dentro de Core, Use Case, Genre, então vai ficar dentro de Core, Use Case, Genre, e eu vou chamar esse cara aqui de Create, Genre, Use Case, com o sufixo teste, não esqueça o sufixo teste.

**[01:02]** Vira aqui para mim, agora a gente tem os de categoria separado por Genre e Perfeito. Vamos trabalhar nestes aqui. O que é que nós vamos testar? Vamos testar primeiramente um insert padrão, verificar se realmente está persistindo o banco, essas informações. Então, o que é que a gente faz? Pega o nosso Use Case, 7new, a gente vai pegar o nosso Use Case de Create, tem que importar ele, se importou certo, importou, beleza. Esse cara aqui no construtor, ele espera duas coisas, ou seja, a gente executa duas interfaces, que é a nossa de, primeiramente, o Repositor e a de Transaction.

**[01:50]** No meu caso aqui, a gente já pode retar a implementação concreta, ou também podia fazer aqui, usar o Help App, ele faz o bind de alguma situação, no caso a interface. Posso seguir essa linha de desvantagem aqui presente, se um dia eu mudo o bind lá no nosso Provider, aí eu teria que reescrever esse teste aqui, mas é interessante quando você faz uma operação, quebrar o teste, então não vou utilizar o app para fazer isso não, mas saiba que tem essas opções. Ok, a gente já passou o Repositor, vou pegar o Repositor aqui, é o nosso pequeno Repositor, e aqui eu tenho que passar no construtor dele o Model, justamente o nosso Gems, o primeiro parâmetro aqui é o Repositor, e o segundo é a Transaction.

**[02:57]** Mas é que eu posso jogar aqui direto, fica mais fácil, aqui é o NewDBTransaction, que é o nome da classe que a gente tirou. Aqui se importou o nosso Transaction, cadê, cadê, cadê, aqui, nosso DBTransaction, perfeito. Ainda porque estou dando erro, só porque aqui faltou um ponto e vírgula, beleza. Vou abrir esse cara aqui para ver, porque não tem nenhum construtor, espera, 3, ah tá, porque a gente também injeta aqui o de categoria, sim, sim, porque a gente faz a verificação no Repositor de categoria também.

**[03:46]** Vou fazer isso aqui, e a gente vai ter o nosso Repositor de categoria. Vamos pegar o nosso CategorEloquentRepositor, vamos importar ele aqui, sim, e eu vou importar aqui também o módulo de categoria, e aqui eu injeto o nosso módulo de categoria. Então, vamos só ver a sequência dos parâmetros, então primeiro é RepositorGener, Transaction e Categoria, beleza.

**[04:31]** Então aqui eu passo a nossa categoria. Agora sim, já para de dar erro, vamos chamar o método Execute, o Execute ele espera um DTO de entrada, a gente pode passar esse DTO aqui, o meu, o nosso Germ, CreateInputDto, e nele a gente passa as informações, ou seja, o primeiro parâmetro é o nome, o segundo é os IDs da categoria e o terceiro é ativo ou não. Vamos passar aqui, o nome, vamos passar teste, eu não vou passar nenhuma categoria, eu vou fazer vários testes aqui, beleza.

**[05:23]** Então isso daqui, já tem que ter persistido isso no banco, vou colocar ele aqui no nosso Response, ResponseUseCase, aí sobra o retorno, o tipo que ele retorna, eu preciso verificar? Não exatamente, porque se a gente olhar aqui, o próprio assinatura do método já garante um tipo de retorno, então se eu retornar qualquer coisa de franquia, eu estou recebendo a própria implementação, então não preciso verificar o retorno. A gente pode verificar dados, verificar se realmente persistiu, então para verificar se realmente persistiu, a gente faz um teste, AssertDatabaseHas, e eu vou verificar se lá no banco de dados, na tabela de genres, existe um genre cujo nome é este daqui, se existir passou, e sigo em paz, coloco aqui, tem um erro, vamos ver por aqui, notFound, vamos ver por aqui então, ele é 27, retorno 0 com notFound, certinho, certinho, vou rodar de novo, tem um espaço ali, estou rodando aqui na classe, notFound, transaction, beleza, executor, queria ensinar o TBM em transaction, commit,

**[07:10]** vou ver o que está faltando aqui, executor importante certinho, repositor, transaction, o nome do arquivo está certo, o nome do arquivo está errado, como a classe está errada, a gente já pegou um erro aqui também, transaction, agora sim, lá no nosso provider execute transaction, import errado, tem vantagem de trabalhar com o teste, a gente já pegou um erro que só pegaria depois quando realmente estivesse testando, e para pegar esse transaction aqui é um bom trabalho, fazer por teste, rodo de novo, agora não encontrou a interface, mas agora esse erro aqui é lá no próprio DBTransaction, vamos ver porquê, vamos abrir

**[08:55]** aqui o nosso DBTransaction, ele não encontrou essa interface, transaction interface, vamos ver se o nome está certo, não está certo, comprei só o arquivo que está com o nome certo é que o arquivo está com o nome errado, transaction interface, agora sim, vamos abrir o nosso App Service Provider de novo, transaction interface está ok, está certo agora, rodo o teste novo, e passou, veja que persistiu certinho no banco neste caso aqui, a ideia é realmente verificar quando eu pego meus dados, recebo de um DTO, que é o que a gente passou aqui, criou um DTO, posso testar os dados da repositor, está persistindo, lá no repositor já tem a cobertura de testes, agora estou verificando essa integração entre o meu repositor, ou seja, entre o meu use case e o repositor, que são as camadas de baixo, então, viu que deu certo, a gente vai fazer obviamente mais testes em relação a esse crate, que ele tem pontos extremamente importantes, e nós vamos solidar tudo isso.

---

← [Testar e implementar o delete genre](../m12-infrastructure-genres/f338-m12-a13-testar-e-implementar-o-delete-genre.md) · [Testes de integração usecase de criação de gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a02-testes-de-integracao-usecase-de-criacao-de-genero.md) →
