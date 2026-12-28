---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Cast Member - Entidade"
aula: 3
titulo: "Domínio de CastMember"
duracao: "10:07"
status: transcrita
conteudo_id: 11859
video_id: "8d6cb500-4196-4d9b-96a1-c03e9e8a6e72"
temas: []
---

# Domínio de CastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Cast Member - Entidade](f344-m14-cast-member-entidade.md)

← [Criando objeto de valor personalizado para o ID](../m14-cast-member-entidade/f344-m14-a02-criando-objeto-de-valor-personalizado-para-o-id.md) · [Repositório de Cast Member](../m14-cast-member-entidade/f344-m14-a04-repositorio-de-cast-member.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continua a nossa saga aqui no nosso Codeflex, o nosso admin do catálogo. Agora nós viramos a chave aqui para a próxima entidade barra agregado do nosso projeto, que é o Cast Member, que vai descrever os membros de elenco. Então, quando a gente tiver o vídeo lá na frente, o vídeo vai ter a categoria, se é documentário, se é filme. É sério, a gente não está trabalhando aqui. E o Cast Member vão ser os membros. Então, nós vamos ter dois tipos de membros, atores e diretores. Então, eu cadastro um Cast Member ali com um nome, pode ser, por exemplo, Tom Cruise, George Clooney, qualquer um, e aí eu coloco se ele é um ator, se ele é um diretor.

**[00:45]** É uma modelagem simples, mas ela tem o ponto de a gente lidar com ator e diretor, que vem a dúvida. Eu crio um objeto de valor para isso ou não? Se eu criar um objeto de valor, como eu vou lidar com isso? Através das camadas que a gente tem, as validações envolvidas. E isso é fase de projeto também. Uma dica que eu já dou logo de cara, o commit também já vai ficar aí, porque é uma fase de projeto. Eu já fiz uma solução diferente do que foi pedido, porque nós vamos usar essas estratégias para gênero e para vídeo também. Eu aconselho que você entregue desenvolvendo do zero, porque você vai gerar esse caleamato de arquivos, de testes e tudo mais, sem fazer essa implementação ali, que eu estou preocupado em não lançar exceções e fazer outras coisas que a gente vai ver aqui durante as aulas.

**[01:45]** Isso aí que vai fundamentar, que vai fazer você solidificar esses conceitos de DDD, de key attachment, de testes com TypeScript. Então, determine um tempo para isso. Se você copiar o que eu estou passando ali e mandar para a gente, não vai ser você estudando, vai ser simplesmente você querendo passar para a próxima fase e não é isso que a gente quer. Então, vamos lá, pessoal. A gente vai... Eu não vou focar muito aqui em testes, porque está disponível aí no código-fonte, mas vamos dar uma olhada aqui na entidade. Então, o Cast Member vai ser um agregado. Nós vamos ter o ID personalizado para descrever o ID do Cast Member, Cast Member ID que estende do UUID, o nome.

**[02:41]** Aqui, o objeto de valor que descreve o tipo, se é diretor ou se é ator, e a data de criação. Então, bem simples, a mesma história que a gente já viu para os outros, que tem o True JSON em volta. Vamos dar uma olhada no objeto de valor. Esse objeto de valor vai descrever o tipo que eu acabei criando com um enum ali para poder descrever e ficar fácil de fazer comparações e etc. Porque uma vez que a gente decide ou trabalhar com armazenamento ou mesmo pensando em string ou número para poder descrever essa faixa de valores, não é muito bom a gente trabalhar diretamente com um enum.

**[03:31]** O TypeScript ajuda demais. Aqui nós vamos ter algumas coisas que eu não vou explicar nessa aula, como esse IDer aqui. Esse IDer é uma implementação que eu vou reservar uma aula para poder explicar o motivo dele. É justamente para a gente não forçar lançamento de exceção quando as coisas forem inválidas. Mas quando eu atribuo aqui um valor, vai ser executado um método validate, ele verifica se é um diretor, se é um ator, se caso não for válido, lança-se um erro que está descrito aqui embaixo. E aqui mais abaixo tem um método para poder gerar passando um valor. E um método para já criar direto um diretor ou um ator.

**[04:18]** Ele está usando o create passando aqui e esse ok que descreve aí com o IDer. Mas a gente não tem que se preocupar com o IDer agora. A questão é, eu preciso ou não de um objeto de valor para esse cara. Pensando nesse nível de aplicação, que é uma aplicação simples que a gente está implementando com o DDD, em princípio, não teria motivo. Nós poderíamos ter apenas um enum aqui, já seria mais que suficiente para poder fazer essa descrição. Então, a gente precisa ser sincero nessa modelagem. Mas eu estou colocando o objeto de valor justamente para que a gente tenha mais situações diversas e como a gente resolveria essas situações para poder fazer as operações de domínio.

**[05:06]** Mas eu poderia descrever também? Poderia. Poderia ter um objeto de valor. Mas sem objeto de valor é que tornaria o uso, a princípio, mais simples, apesar que a validação acabaria vindo para cá. A gente tem que lembrar que tem uma validação que precisa ser feita nesse objeto de valor, justamente porque eu posso passar qualquer valor inteiro. Então, um inteiro acaba sendo aquela validação de sintaxe. Mas a validação de domínio, eu estou interessado somente no 1 ou no 2, ou na faixa de valores correlacionada.

**[05:55]** Então, a gente tem também o FakeBuilder, que vai lidar com esse cara que você pode dar uma olhadinha também. Ele está tudo no commit. Aqui no repositório, nós vamos ter uma situação também diferente, porque eu acrescentei no filtro de Cast Member. Ao invés de ter somente um filtro como string, que era o caso de categoria, nós vamos poder filtrar por nome ou pelo tipo do Cast Member. Então, aqui eu passei o enum. Então, eu vou poder passar esses valores, mas olha que o search patterns dele vai ter um método create com o construtor privado, fazendo com que a gente seja compelido sempre a usar esse método para poder passar as opções.

**[06:52]** E aqui nós estamos validando essas opções. Eu estou vendo com esse id, se o tipo que está sendo passado aqui acaba sendo válido, porque nós temos o objeto de valor, ele não valida. Então, aqui, sem instaurar exceção, eu consigo capturar o erro ou o valor. E com isso, se eu tiver um erro, eu já instauro aqui um search validation erro, que é um novo tipo de erro que a gente tem. Inclusive, erros também foi um lugar que eu acabei mexendo, porque a gente tem o Entity Validation Error, o Load Entity Error, quando a gente está carregando lá do repositório, e agora para poder fazer as validações ali do search.

**[07:43]** Como todos eles acabam tendo aqui o mesmo padrão de ter ali a faixa de erros, eu acabei criando uma classe abstrata que vai receber o erro, a mensagem pode ser personalizada, e aí eu posso... Eu acho que, inclusive, esse carinha, eu acho que eu nem estou utilizando ele. Ou eu estou utilizando em algum lugar? Acho que eu vou até remover isso aqui, se depois a gente precisar. Eu acho que não estou utilizando esse cara. Aí tem um carinha aqui para poder contar, então as classes ficam simples. Base Validation Error. O que acontece aqui no meu search pattern? A gente já faz com que o type que seja passado para o construtor privado que está sendo usado, já receba o objeto de valor.

**[08:33]** Então, lá dentro do repositório, eu já recebo o objeto de valor, já tenho certeza que já está validado, já está certinho, e a gente só usa para poder fazer a consulta. Então, isso aqui é uma boa prática. Na verdade, eu nem precisava necessariamente colocar isso aqui privado, mas às vezes eu gosto de utilizar para não deixar aqui o construtor disponível ali, e aí eu tenho que ficar passando o objeto de valor criando formas, também não seria um problema, poderia deixar ele aqui público. Aí vai do design da aplicação, no final das contas. Eu estou fazendo dessa forma aqui justamente para poder forçar a pessoa a usar o Create.

**[09:22]** Então, em termos de domínio, nós temos isso e validação para Cast Member, é a mesma coisa de categoria, não tem fora o objeto de valor que a gente já está recebendo ele validado, então estou confiando para quem está usando a entidade que são os Use Cases, a única regra de validação de domínio que a gente tem no nome, 255 ali, e faz a mesma validação que a gente fez para a categoria, tem aquele mesmo método lá. Os testes também já estão aqui, mas a gente ainda vai acabar voltando aí por conta do ether para poder analisar e a gente também vai dar uma olhadinha no repositório. Show de bola, pessoal. Então, vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Criando objeto de valor personalizado para o ID](../m14-cast-member-entidade/f344-m14-a02-criando-objeto-de-valor-personalizado-para-o-id.md) · [Repositório de Cast Member](../m14-cast-member-entidade/f344-m14-a04-repositorio-de-cast-member.md) →
