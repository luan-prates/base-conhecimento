---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - API"
aula: 3
titulo: "Registro do servico do unit of work"
duracao: "09:09"
status: transcrita
conteudo_id: 11945
video_id: "3fcb501e-a168-4bab-87ed-5fc24163fc9f"
temas: []
---

# Registro do servico do unit of work

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - API](f344-m18-genre-api.md)

← [Injection scopes do Nest](../m18-genre-api/f344-m18-a02-injection-scopes-do-nest.md) · [Criando controller de genre](../m18-genre-api/f344-m18-a04-criando-controller-de-genre.md) →

## Transcrição

**[00:00]** Salve das belezas, continua a nossa saga aqui no nosso CodeFlix, ou seja, vindo do catálogo. Na última aula, nós vimos ali os três tipos de escopos de serviços do Nest. E nessa aula, nós vamos aplicar um B... Na verdade, todo serviço tem um escopo, não tem como fugir, mas nós vamos aplicar o ScopeRequest no Unit of Work para atender aquela necessidade que a cada requisição, nós vamos compartilhar o serviço no contexto da requisição isolada de outros contextos que vão ter os seus Units of Work. Então, bora aqui para o VSCode. Eu expliquei no finalzinho da aula passada, mas a gente vai ver novamente. Então, nós temos lá o nosso Unit of Work e independente da lib que a gente utilizar, que seja TypeORM, que seja Prisma, a história vai ser a mesma.

**[00:52]** Ele vai acabar gerando ali uma instância de um transaction e isso aqui é um dos motivos que eu tenho que gerar esse serviço por request. É para ter uma transação por request. Eu poderia ter, como eu comentei na aula passada, em questões de contexto, tem outras estratégias também, se eu tiver algo muito, muito agressivo que o request esteja impactando na performance e aí vem um alerta sempre. Às vezes a gente fica com um olhar um pouco futurista de performance, não sei o que e tal, você está com um for ou alguma coisa assim. Essas otimizações de performance vêm baseado em requisitos não funcionais.

**[01:43]** Você aplica testes de stress e outras necessidades que você já conhece. Ah, não, então eu preciso otimizar. A princípio, esse cenário aqui de request, a não ser que a gente estiver, a gente está trabalhando aqui com a aplicação administrativa, o NestJS com o Node, aguenta uma paulada bem grande, então isso aqui não vai ter problema. Mas eu gosto já de deixar esse aviso, porque muitas vezes o problema de performance, o gargalo da sua aplicação, pode ser que você tenha o scope request. Aquele contexto que eu mostrei no final da última aula pode ser uma solução ou a gente pode deixar de usar esse scope request e acabar criando aqui uma instância local que toda vez que eu puxar ela, eu só puxo aquela instância.

**[02:33]** Inclusive, dá para usar um recurso chamado de async hooks. Deu uma olhada também na documentação, eu conseguiria criar uma thread no Node ali para cada serviço que eu fosse criar. Enfim, existem várias políticas, então a gente vai usar esse scope request. Como não tem injectable aqui como a gente fez lá, o que vai acabar acontecendo? Tem que registrar ele no módulo do Nest. Então, eu escolhi, obviamente, o módulo de banco de dados para poder trabalhar com isso. Então, ele vai estar registrado aqui com o provide, apontando para onde for que ficou o live. Aí tem a factory, que ele recebe a instância do SQLite pegando ali do connection token.

**[03:24]** E aqui a gente está passando o scope de forma manual, registrando o serviço de forma manual. Então, agora ele está com o scoped e coloquei uma réplica dele para poder ficar fácil, para não contaminar os lugares que a gente quer usar o Int of Work, chamando a referência da classe e apenas chamando pelo nome. Então, aqui também, eu coloquei como um request. Então, dessa forma, toda vez que eu receber uma requisição, ele vai gerar a instância desse Unit of Work, consequentemente, ele acaba recriando quem depende dele também, é assim que funciona. Então, eu tenho ali o controle, que depende do caso de uso, então, eles são recriados naquele contexto da requisição.

**[04:13]** E aí, nos testes, eu tenho que tomar o devido cuidado pelo seguinte, vamos pegar aqui o teste de integração, unitário não, mas de integração do controller de gênero. Vamos pegar aqui, genre, controller, intspec. Lembra na última aula que a gente tentou pegar com o get e não funcionou o serviço? No nosso teste de integração, nós não temos uma requisição e acaba que a gente não está fazendo um get manualmente aqui, mas o Nest vai tentar fazer essa captura com o get e não tem contexto de request, então, ele vai dar isso aqui, undefined. Inclusive, às vezes, pode até dar um erro no seu controller, no serviço dependente ali, falando que está passando o defined, não conseguiu fazer a hidratação, então, pode ser um indício que na hora do seu teste ali você não fez exatamente isso aqui.

**[05:13]** Então, como eu estou trabalhando com o scope request, nesse teste, eu estou informando para o Nest que eu vou fazer um override no provider e unit of work, em que eu vou recriar ele novamente. Mas aqui, eu estou criando uma instância que vai ser compartilhada no contexto desse teste, simulando esse request que eu não tenho. Então, vamos dar uma olhadinha aqui nos providers de gênero. Toda hora eu estou abrindo aqui o Git. Genre providers. A gente vai ver aqui o caso de uso, de criação.

**[06:03]** Ele depende do WoW, repositório de gênero, repositório de categoria e aquela nossa validação. Então, aqui eu estou passando o nome que eu registrei o serviço. E ele está acessível aqui em Jamas, justamente porque ele é um serviço global. Ele está acessível a qualquer módulo. Não tem por que a gente restringir ele ao database. Então, quando a gente coloca esse arroba global em cima do módulo, é uma das maneiras de tornar esse módulo global. Aqui, de certa forma, os serviços do SQLite já são globais, que o módulo Atelior Routing acaba sendo.

**[06:49]** Então, vai ser difícil a gente ter alguma coisa que vai ser específica somente aqui do database. Então, tem que deixar o exports aqui para que ele seja acessível. Show de bola. Então, isso aqui faz com que toda vez que ele for pegar o Earned Offshore, ele vai tentar capturar puxando daquele registro que a gente fez aqui. Esse Override Provider serve, às vezes, para você poder fazer um mock também. Você pode chegar aqui, não tem só o UseFactory. Nós podemos colocar UseClass, UseValue. Se eu quiser, às vezes, passar só um valor já direto, tem um valor aqui, poder passar até um JestMock, se eu quisesse. E aí, você conseguiria até saber quantas vezes um método foi chamado, com o que foi passado ali para o método.

**[07:42]** Então, isso aqui é muito comum. Muitas vezes, a gente tem algumas coisas na nossa aplicação, como a integração externa, uma chamada HTTP que, nesse teste aqui específico, eu não quero que ela seja feita, então, eu posso fazer o mock ali naquele teste fazendo o Override Provider. A gente consegue fazer o Override de qualquer serviço envolvido, dado o que foi colocado aqui. Então, nesse caso, é essa configuração necessária. Tem um erro que está acontecendo aqui que... Ah, não, é um erro só de... Achei que era alguma coisa que eu tinha feito. Depois, acho que eu quero mudar esse nome aqui. Acho que eu vou voltar isso aqui para Database. Estou no dilema, como diria o Bob lá no Clean Code, mas, então, é isso, pessoal.

**[08:30]** Não tem outro teste aqui que dependa do Unit of Work dessa maneira, porque nós testamos módulos, não tem testes para ele. Aqui vai ter o caso das fixtures. E no caso do end-to-end, que eu vou abordar depois, que eu não coloquei ainda, o end-to-end não é necessário fazer isso, porque ele vai criar a aplicação inteira e a gente vai fazer, de fato, uma requisição HTTP. Então, ele monta a request, então, eu tenho esse escopo da request para fazer esse compartilhamento ali no contexto da request. Maravilha, pessoal. Então, vamos evoluindo na nossa saga. É isso aí e até a próxima.

---

← [Injection scopes do Nest](../m18-genre-api/f344-m18-a02-injection-scopes-do-nest.md) · [Criando controller de genre](../m18-genre-api/f344-m18-a04-criando-controller-de-genre.md) →
