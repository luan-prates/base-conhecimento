---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Cast Member - Entidade"
aula: 1
titulo: "Criando marcação de AggregateRoot"
duracao: "05:00"
status: transcrita
conteudo_id: 11857
video_id: "1d9cd94f-1642-495d-9447-58e2c9e91377"
temas: []
---

# Criando marcação de AggregateRoot

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Cast Member - Entidade](f344-m14-cast-member-entidade.md)

← [Desafio - Endpoints de Categoria e Cast Member](../m13-sistema-de-migracao-com-sequelize/f344-m13-a06-desafio-endpoints-de-categoria-e-cast-member.md) · [Criando objeto de valor personalizado para o ID](../m14-cast-member-entidade/f344-m14-a02-criando-objeto-de-valor-personalizado-para-o-id.md) →

## Transcrição

**[00:00]** Salve, guys. Beleza? Continuamos a nossa saga aqui no nosso CodeFlix, nosso admin no catálogo. Agora nós viramos a chave para o Cast Member, mas antes disso nós vamos ver algumas mudanças que são necessárias para que a gente tenha uma linguagem do DDD mais bem aplicada ali no nosso desenvolvimento. E a primeira dessas mudanças é uma pequena marcação que a princípio pode não fazer muita importância no momento, mas ela vai fazer sentido na frente quando a gente chegar lá no vídeo. Mas aqui nós estamos adiantando justamente para não ter muita coisa para poder refatorar, porque senão acaba que depois vão ser vários arquivos, apesar que a gente tem testes, mas quanto menos refatoração tiver, é melhor.

**[00:49]** Então, todas essas entidades que nós temos no momento, esse modelo de aplicação, elas são, na verdade, entidades, mas são agregados, pegando o conceito de agregado que a gente viu nos modos de DDD aqui do curso e também dos livros. Então, nós vamos criar uma marcação para deixar clara essa intenção e nós vamos ter benefícios com isso à medida que a gente vai desenvolvendo. Então, vamos aqui para o nosso projeto. Eu acabei criando um aggregate root. Isso, na verdade, é bem um consenso da comunidade de desenvolvimento com o DDD, porque aggregate acaba sendo uma palavra que às vezes pode ser remetida a algum design pattern.

**[01:36]** Então, seria muito genérico. Não seria legal, porque aí impediria da gente usar essa palavra para outras coisas. Então, coloca-se ali a raiz do agregado, porque mesmo que a nossa entidade, categoria, ela não se relacione com outras entidades, ela não tenha ali objetos de valores, porque um agregado é o protetor de um conjunto de objetos, de valores, de entidades e de informações. A categoria é um agregado no final das contas, porque ela tem um repositório. A gente pode colocar sempre que o repositório do DDD tem uma relação de um para um com o agregado. Eu só posso ter o repositório para a raiz do agregado, que continua sendo uma entidade.

**[02:31]** Mas vamos supor que eu tivesse aqui uma entidade filha, eu não crio o repositório para ela, como é incentivado pelos próprios URMs. Então, toma cuidado sempre que repositório do DDD lida com seus agregados. Não lida com as suas sub-entidades. Essa classe aqui, ela está no módulo shared. No final das contas, isso é o que descreve o agregado. Ele acaba sendo uma entidade. E é aqui que pode fazer assim, por que eu estou fazendo uma extensão de entity, que já é uma classe abstrata e ele não tem nada. Ele vai ter, por que o agregado vai lidar com algo, principalmente, que entidades não lidam com os eventos de domínio.

**[03:31]** Então, mais tarde, nós vamos acabar adicionando aqui vários métodos para poder lidar com esses eventos. Enquanto a nossa abstração de entidade não lida com eventos. Então, eu posso ter aqui uma entidade que faz parte do agregado de categoria e ela organiza, tem a sua própria identidade, seguindo as regras do DDD, mas quem gerencia eventos é somente a raiz do agregado. Então, a raiz do agregado trabalha com eventos, tem um repositório à disposição, enquanto uma entidade comum, não. Então, essa marcação aqui, ela deixa claro o que é agregado, o que não é, a gente já sabe. Então, esse cara aqui é a raiz, ele já vai ter certas responsabilidades.

**[04:19]** Eu coloquei também um ponto aggregate no arquivo, tanto faz a forma de trabalhar, eu gosto de colocar para sinalizar justamente que ele é um agregado. Então, apenas mais uma sinalização na legibilidade de código. Então, é uma marcação simples, mas, ao fazer isso aqui, a gente tem que mudar certas coisas ao decorrer do projeto. Bom que a gente está trabalhando com testes. Aí você já pode dar uma olhada no commit que eu fiz, que está no repositório, para ver todas as mudanças. Maravilha, pessoal. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Desafio - Endpoints de Categoria e Cast Member](../m13-sistema-de-migracao-com-sequelize/f344-m13-a06-desafio-endpoints-de-categoria-e-cast-member.md) · [Criando objeto de valor personalizado para o ID](../m14-cast-member-entidade/f344-m14-a02-criando-objeto-de-valor-personalizado-para-o-id.md) →
