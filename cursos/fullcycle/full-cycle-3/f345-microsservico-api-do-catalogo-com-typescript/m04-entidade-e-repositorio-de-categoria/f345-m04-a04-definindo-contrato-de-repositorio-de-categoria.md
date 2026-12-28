---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Entidade e repositório de Categoria"
aula: 4
titulo: "Definindo contrato de repositório de categoria"
duracao: "05:37"
status: transcrita
conteudo_id: 13774
video_id: "ccfe96e1-3f56-40af-984e-36bca4fc03bf"
temas: []
---

# Definindo contrato de repositório de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Entidade e repositório de Categoria](f345-m04-entidade-e-repositorio-de-categoria.md)

← [Criando contrato abstrato de repositório](../m04-entidade-e-repositorio-de-categoria/f345-m04-a03-criando-contrato-abstrato-de-repositorio.md) · [Definindo implementação em memoria do repositório de Categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a05-definindo-implementacao-em-memoria-do-repositorio.md) →

## Transcrição

**[00:00]** Salve, belaza? Continuando a nossa saga aqui, a nossa API do catálogo, vamos definir agora o contrato de repositório da categoria. Como a gente falou na última aula, que vai ter dois métodos novos, então os repositórios, tanto em memória quanto do Lasticsearch, vão acabar implementando lá aquele findOneBy e o findBy também. o run by e o find by também. Mas no caso da categoria, como eu expliquei na última aula, e é nessa aula que você tem que entender exatamente isso, que na hora de listar as categorias lá para o front-end do assinante, a gente não vai usar aquele método search padrão que foi criado no microserviço número 1, porque o método search tem a paginação, a gente pode jogar ali um per page alto, mas pode causar confusão para poder listar todas as categorias.

**[00:52]** A gente não vai ter muitas categorias, então nós vamos usar o findBy com o isActive igual a true para poder listar tudo. Vai ser exatamente isso que a gente vai fazer. Então, eu posso definir um contrato para a categoria que não tem aquele método de busca. Eu não vou usar. Nós não separamos, nós não criamos dois tipos de contrato de repositório. Um padrão ali que não tenha a busca e outro que é aquele searchable. Então, eu posso usar somente o iRepository na categoria e foi isso que foi feito. Então, bora ver isso aqui. Então, eu acabei criando o category.repository e quando a gente olha aqui pra baixo, inclusive isso aqui a gente vai colocar depois, o iCategoryRepository estende apenas na interface iRepository estende apenas a interface iRepository, então ele não tem o search quem tem o search é quem é searchable e aqui nós temos uma até eu não falei disso na aula passada mas convém falar nessa aula o iRepository também tem os sortable fields porque como nós vamos ter aqui um método findBy, que tem o order, então a gente tem aquele mapinha lá, na verdade isso aqui não é um mapinha, está em outra definição, eu vou habilitar a ordenação, ou seja, que estão permitidos para que possa ser ordenado os registros. Então, tanto ele quanto o socialbot repository. Eu não posso ter, se eu tiver

**[02:39]** alguém usando esse cara aqui e colocar, por exemplo, um number, aí vai dar zica, né? Porque aqui ele vai falar que eu tenho duas definições de tipo para a mesma variável. Então, ficou bem mais simples, eu não preciso implementar aquele método search e tudo mais. Mas como tem o findBy, a gente vai ter a questão do filtro. e tudo mais, mas como tem o find by, a gente vai ter a questão do filtro. Eu criei um filtro como foi feito no microserviço número 1, eu posso filtrar por nome ou por isActive. Então, eles não são obrigatórios, eu posso passar um ou outro na hora de fazer a minha filtragem. Então, o search params, padrão, vai acabar utilizando esse filter, e aí eu desativei o construtor para usar somente o create, e aí eu passo ali as propriedades, aí tem o filtro, o nome pode ser string ou null, no final das contas se cria ali a instância, passando as duas informações, e as duas informações não são obrigatórias, utilizamos optional chaining para evitar qualquer problema aqui de a gente está chamando qualquer coisa de undefined. Aí tem que fazer aquela normalização no filter, porque quando eu recebo as informações vou analisar se tem alguma coisa no nome, então eu forço o nome para string. No caso do isActive, eu até deixei bem flexível aqui, imagina que, sei lá, por qualquer motivo possa vir de um front-end, alguma coisa assim, vem um true em formato de string

**[04:21]** ou a gente pode ter um 1 do ano passado, um string então eu estou fazendo essa conversão, se ele for diferente de undefined ele vai ser true, se ele for igual a true string ou true nativo, ou 1 ou 1 em formato de string caso contrário ele vai ser falso se ele tiver um valor diferente de undefined. Aí eu verifico se tem alguma coisa no filter, caso tenha um objeto vazio, vai ser no caso contrário até o filter. A gente fez isso bastante no microserviço número 1. Então, esse aqui é o nosso contrato. Definido isso aqui, a gente vai definir na próxima aula o repositório em memória para depois partir para o Elasticsearch. Então vejo que tem algumas diferenças, algumas questões. Eu nem vou criar o teste para aquela parte, vou deixar como dever de casa para vocês. É bem simples fazer aqueles testes ali, mas a gente está modelando aqui o sistema com base nas necessidades.

**[05:23]** Adequando exatamente o que a gente precisa para poder satisfazer a API, tanto com o REST quanto com o GraphQL que vai ser construído. Então, pessoal, vamos continuar essa saga. É isso aí e até a próxima.

---

← [Criando contrato abstrato de repositório](../m04-entidade-e-repositorio-de-categoria/f345-m04-a03-criando-contrato-abstrato-de-repositorio.md) · [Definindo implementação em memoria do repositório de Categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a05-definindo-implementacao-em-memoria-do-repositorio.md) →
