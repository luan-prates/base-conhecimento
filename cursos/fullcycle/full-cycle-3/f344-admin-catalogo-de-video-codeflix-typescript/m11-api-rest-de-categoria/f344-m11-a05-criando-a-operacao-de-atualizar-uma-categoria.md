---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 5
titulo: "Criando a operação de atualizar uma categoria"
duracao: "11:17"
status: transcrita
conteudo_id: 11727
video_id: "20c79bd7-8173-42a1-9af2-ef2f8af2919b"
temas: []
---

# Criando a operação de atualizar uma categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Criando camada de apresentação do resultado dos casos de uso](../m11-api-rest-de-categoria/f344-m11-a04-criando-camada-de-apresentacao-do-resultado-dos.md) · [Criando operação de exclusão de categoria](../m11-api-rest-de-categoria/f344-m11-a06-criando-operacao-de-exclusao-de-categoria.md) →

## Transcrição

**[00:00]** Salve, DAS. Beleza? Continuamos essa saga aqui no nosso Code-free, que está ativando o catálogo. Vamos para a próxima operação. Depois do create, vai ser o update, que nós vamos ter algumas pegadinhas, algumas peculiaridades de como que a gente vai lidar com a validação de dados. E também em relação ao ID, que vai vir separado. A gente tem ali o ID separado, que está na rota do REST, em que a gente vai agregar com esse input e fazer toda essa validação. A questão da apresentação vai ser simples, que vai ser só o output e se retorna aquele serializer que a gente fez na aula passada. Mas, bora lá ver essa implementação? Então, nós temos aqui o nosso tão famoso patch, com a atualização parcial dos dados.

**[00:48]** Eu não sou obrigado a passar, na verdade, nenhum dado. Eu posso passar somente o nome, somente a descrição, somente o executive, ou qualquer combinação entre eles. A gente vai ter lá o nosso tão famoso, barra categories, mais um UI de qualquer aqui. Então, partindo do mesmo princípio que a gente fez na aula passada, a gente acaba... Na verdade, quando foi gerado o categoriesMod, isso aqui é o que o Nest faz, o padrão. Ele encende o DTO de atualização do DTO de criação, aplicando essa operação aqui. Isso aqui está na documentação do Nest, chamado de Mapped Types.

**[01:37]** Nós temos vários tipos aqui para poder organizar esses dados de entrada na nossa aplicação. Então, esse Partial Type, ele vai acabar fazendo com que a validação do Nest, vamos supor que a gente tem lá a categoria que é obrigatória, ele vai aplicar o Optional Intuitive para fazer com que eles sejam facultativos. Então, isso aqui é bem legal. Mas aqui a gente já tem um problema, porque a nossa necessidade de DTO, lá do caso de uso, é um outro tipo, não é o tipo de criação. Então, eu não vou usar esse cara. Então, a princípio, vamos testar aqui o input de Update. Ficaria dessa forma aqui, eu vou tirar esses dois. Beleza.

**[02:24]** Então, a mesma lógica lá da criação. Aqui vamos fazer um alinhamento também. Então, a gente está passando esse Update aqui. Nós vamos chamar o Output do caso de uso. Temos o Update Use Case, passando o Execute, e aqui nós vamos passar Update DTO. E aí, eu vou retornar aquele CategoriesController.serialize passando aqui o resultado que eu tenho que colocar em sync-await. Beleza. Deixa eu só ver aqui se eu tenho o dado certinho. O nosso input recebe todos esses dados. Certo?

**[03:12]** Mas aqui eu tenho um problema. Não sei se vocês perceberam. Estou recebendo o Output de DTO, estou recebendo os mesmos dados, por isso que não tem um erro de TypeScript aqui. Mas no Bore da nossa request, eu não recebo o ID. A gente não tem ID, o ID está vindo da rota. Então, isso aqui já daria um shabu, porque ele vai tentar validar, ver se o ID é obrigatório, ele não pode ser vazio. E ele tem que ser uma String. Já não iria satisfazer, então, dessa forma aqui, não vai funcionar. Poxa, então, como eu vou fazer essa minha validação? Primeira coisa, vamos pensar por partes.

**[04:00]** Estou recebendo o meu parâmetro de rota. A gente já conversou lá atrás sobre validações de domínio, Domain Validation versus Syntax Validation. Essa validação do formato do UUID, a gente vai delegar o framework. E a gente consegue fazer a validação desse parâmetro aqui. Então, a gente vai chegar aqui no segundo argumento e vai passar um new parse UUID pipe. Um pipe, eu até não falei na aula de pipes, mas a gente tem aquele seguinte cenário para pegar um Linux da vida, a gente não faz um caching no arquivo TXC.

**[04:50]** Eu quero pesquisar se tem full cycle nele. Então, esse pipe aqui é uma arquitetura que permite que dois comandos diferentes façam a comunicação entre si. Pode ter infinitos pipes. E ele sempre vai filtrando o resultado de um para o outro. Então, essa ideia de pipe vem justamente disso. Então, esse pipe aqui, ele está sendo usado direto no parâmetro, eu posso ter vários. E aqui eu quero falar, olha, ele vai validar o UUID, e caso aconteça algum probleminha, então lança lá um 422 para a gente continuar trabalhando de forma isofórmica aqui. Uma hora retorna 400 para a validação, outra hora 422. Pronto, então aqui eu já tenho a validação para o meu ID, já está totalmente validado.

**[05:40]** Então, aqui para esse update, eu vou fazer uma coisa diferente. Nesse maped types do Nest, eu consigo pegar uma classe e remover uma propriedade dela. Então, aqui eu poderia fazer, olha só que legal isso, commit type, vou passar o input, categoria input, e vou falar para ele assim, olha, eu quero remover, posso passar várias propriedades, quero remover somente o ID. E aqui eu falo que ele é uma constante apenas para poder formular a tipagem necessária aqui. Então, ele vai gerar um novo tipo ao qual eu vou estender, que é a mesma classe sem o ID, para ele não validar aquele ID.

**[06:34]** Mas fazendo dessa forma aqui, como a gente já tem a nossa classe lá, ele vai dar um erro na hora de fazer a validação, então a gente vai separar isso em duas etapas. Então, a gente vai criar aqui um update, categoria input, buildout, ID, extends, dessa mesma forma, a gente vai separar em duas etapas para evitar esse erro. Então, aqui eu vou passar o extends bonitinho, e aí eu estendo dessa classe. E faltou o extends aqui. Beleza. Então, agora eu posso deixar esse update, categoria DTO, que ele vai dar um erro, opa, está faltando ali o ID, agora eu tenho que passar ele junto.

**[07:35]** Então, aqui eu posso simplesmente... Ah, eu quero passar o ID, ou até vamos colocar assim, update, categoria DTO, que a gente não sabe que pode vir lá, apesar que dá para negar campos extras. Eu passo os campos do meu update, categoria DTO, mais o ID. Pronto. Acabou. O nosso método. Então, veja como a gente está reaproveitando. E esse cenário que a gente vê, que às vezes eu recebo alguns dados, eu faço ali a validação deles, mas aqui eu posso pegar, às vezes, uma informação do usuário autenticado, ou alguma coisa nesse sentido que vem ali da própria aplicação, para poder passar para o meu caso de uso, e aqui a gente iria consolidar tudo.

**[08:23]** Então, como nós estamos aproveitando aqui mesmo para poder validar o mínimo possível. Pode ser que muitas vezes não seja viável. Então, aqui eu quero aproveitar para poder continuar a discussão em relação ao DTO aqui. Se o seu DTO da requisição for bem diferente do input, então você coloca as informações mais básicas, somente aquelas informações ali que você quer validar, aplica já as validações nela, e aí depois você montaria o seu input e utilizaria aquele validate. Nós não teríamos aqui um validate para poder validar a consolidação do nosso DTO? De bola, não é?

**[09:11]** Então, aqui ele já lançaria um erro. Mas uma outra coisa que a gente poderia fazer também, isso aqui é um truque do Nest, poderia fazer um new validation pipe passando o DTO também. Isso aqui é muito legal. Esse transform aqui, eu passo... A gente vai usar isso aqui ainda no curso, mas se eu fizer com o transform usando o validation pipe, eu não perco o formato que o Nest já vai trabalhar com a apresentação dos erros. A gente vai usar isso lá no vídeo, mas eu já estou dando um spoilerzinho para vocês. O vídeo vai ser bem complexo na hora de fazer a validação, porque nós vamos ter os dados ali do vídeo em si, título e etc., mas vai ter o payload também que pode vir.

**[10:02]** Então, a gente vai ter aqui um DTO bem diferente do que vai ser usado no caso de uso, e a gente não quer quebrar essa forma do Nest trabalhar, porque imagina só, num endpoint você valida com o formato, com as mensagens de um jeito, aí vai em outro lugar, você valida de outra forma. Então, a gente já começa a ter dois caminhos de retorno desses erros de validação na aplicação, tornando-o muito ruim para poder manter ao longo do tempo. Então, a gente tem que sempre tentar manter a direção das coisas de uma forma única ali. Se eu estou trabalhando desse jeito, vamos tentar sempre continuar trabalhando dessa forma. Mas maravilha. Então, já completamos aqui esse caso do update, resta aqui a exclusão, o find all, que na verdade a gente não vai ter, a gente não tem uma pesquisa para...

**[11:01]** Depois eu vou remover, já poderia remover, a gente fica com a mão coçando para remover, eu não vou remover agora, mas o remove é muito simples, vai restar basicamente o search lá para poder fazer a busca usando a paginação e etc. Então, vamos continuar nossa saga, é isso aí. E até a próxima.

---

← [Criando camada de apresentação do resultado dos casos de uso](../m11-api-rest-de-categoria/f344-m11-a04-criando-camada-de-apresentacao-do-resultado-dos.md) · [Criando operação de exclusão de categoria](../m11-api-rest-de-categoria/f344-m11-a06-criando-operacao-de-exclusao-de-categoria.md) →
