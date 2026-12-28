---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 22
titulo: "Criando end to end para criação de categorias"
duracao: "10:52"
status: transcrita
conteudo_id: 11762
video_id: "2c67d50e-3ad7-4f01-8b61-4ef76ab8f9e1"
temas: []
---

# Criando end to end para criação de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Criando helper de teste para iniciar um app Nest](../m11-api-rest-de-categoria/f344-m11-a21-criando-helper-de-teste-para-iniciar-um-app-nest.md) · [Fazer debug com supertest](../m11-api-rest-de-categoria/f344-m11-a23-fazer-debug-com-supertest.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuamos essa saga aqui no nosso CodeFix, nossa admin do catálogo. Agora que nós já temos aquele helper ali para poder iniciar uma instância de uma aplicação Nest, se torna muito mais fácil a gente criar os nossos testes, vamos agora mandar ver lá naquele teste end-to-end da criação. Então, nós tínhamos parado aqui na sessão com o data, que agora deu certo, né? Então, aqui no Bory, no primeiro nível, aqui vai ser data, tá? Já que eu sei que tem data, agora eu quero pegar as keys que tem dentro do data ali e ver se tem o ID, o name, a descrição, o isActive. Então, é o próximo teste que a gente tem.

**[00:46]** Pronto, já aconteceu ali para todos os cases. Maravilha. Agora seria interessante que a gente verificasse se a categoria foi criada no banco de dados. A gente está avaliando aqui se realmente ela foi criada no MySQL. Então, vamos pegar aqui o ID que foi retornado aqui da nossa resposta. Então, eu vou ter um res.bory.data.id e aí eu vou consultar via repositório a minha categoria criada. Então, eu faço um await categoryReferenceByID. Aqui, no caso, eu preciso passar com objeto de valor, né?

**[01:33]** Então, aqui eu passo o ID, tá? Então, vamos ver. Já que a gente está com o modo watch, ele fica fácil. Consegui consultar a minha categoria em todos os casos. Maravilha. Então, o que eu preciso fazer agora é avaliar o restante, avaliar aqui a entidade, avaliar o retorno para ver se estão com os dados que eu espero. Então, a gente pode começar pelo Presenter aqui. Vamos pegar o Presenter. Aí eu pego categoriesController.serialize. A gente não tem esse cara. Se eu passar para ele... um categoryOutputMapper.toOutput, passando a entidade ali, eu vou ter o meu output.

**[02:30]** Passando para o serialize, ele vai criar a instância do meu Presenter. O que eu quero da instância do meu Presenter? Porque aí eu posso forçar o que está serializado usando um instanceToPlane do class Transformer. Passando o meu Presenter, ele vai criar aqui o objeto serializado bonitinho. Ele não cria o JSON, apenas a instância do objeto JavaScript. Aí eu consigo fazer agora uma avaliação, já que eu tenho isso aqui. Então, eu posso pegar... eu quero ver aqui o res.bore.data.

**[03:19]** Fazer um toStrictEqual. Eu quero ver, sim, o id, obviamente, é o id da minha serialização. O createdAt também é a mesma coisa. Isso aqui é muito importante, que a gente faça a comparação da data. Agora, o restante é o que a gente espera da nossa fixture. Porque sempre aqui na fixture, a gente não está colocando a data de criação, porque a gente não tem controle sobre ela. A gente não sabe o que pode ser gerado. Então, por isso que a gente fez isso aqui, exatamente para poder ficar simples. E, na verdade, aqui é a expect. E é por isso que é bom usar a fixture, porque se a gente criou correto lá na integração, aqui no end-to-end ficaria fácil também.

**[04:10]** Então, pronto, já temos os nossos testes end-to-end funcionando com uma SQL. Esse detalhe é importante. Mas também agora a gente pode fazer a nossa... Avaliação aqui dos erros. Vamos colocar um describe em cima desse carinha aqui. Vou colocar assim, um describe. Should create a category. Então, aqui vai envolver... A categoria. E aqui vai envolver a categoria. Então, aqui vai envolver uma função. Pego toda essa galera daqui.

**[04:59]** Passando para cá. Então, fica esse nosso novo describe, porque eu vou ter o describe para poder avaliar agora a invalidação. Então, a gente pode colocar aqui... Vamos começar pela request, que é mais... Na verdade, todos vão ser simples, porque tudo já está definido com a fixture. Então, ele precisa... Should return a response error. With 422 status code. When request, Bory is invalid.

**[05:49]** Um monte de JavaScript que você pode colocar um testamento aqui para poder avaliar o teste. Então, eu já tenho aqui a instância da aplicação. Em cima, é basicamente isso aqui. Eu vou pegar o arrange para as invalidações. O arrange para as invalidações. A gente não testou isso lá na integração, porque agora, sim, a gente consegue testar, porque vai ter o pipeline envolvido. Aqui, eu tenho o envio dos dados inválidos. Ele vai bater ali na porta do use case com os inputs. Então, estou enviando vazio, nome undefined, nome nulo, nome vazio. Enfim, a gente tem as nossas mensagens já pré-definidas.

**[06:37]** Então, aqui eu tenho o meu arrange. Por que ele está... Aqui tem um detalhe, porque como eu queria colocar um alias... ali no teste it, então, na verdade, aqui eu tenho um objeto, ele não vai aceitar o formato, porque tem que ser um array. Então, a gente vai ter que fazer uma formatação aqui. Vamos pegar como invalid request. Aí, eu vou delimitar o arrange, que vai ser um object.keys, passando o invalid request, que eu pego as keys. E aí, eu vou mapear cada uma delas. Aí, eu poderia colocar um label com a key.

**[07:31]** Isso aqui vai ficar claro para vocês. E o valor que vai ser o invalid request key. O que eu estou fazendo? Eu estou pegando um objeto e transformando num array. Para cada posição, nós vamos ter o label com o valor da key e o value com o resultado, com esse valor aqui. Então, a gente está transformando nisso aqui. Em cada posição, com label e value. Agora, ele não deu erro mais.

**[08:19]** Aí, aqui eu posso colocar só quando o born is label. E aqui, eu só quero o value. Então, do value, a gente vai pegar value sendeira. Então, eu quero ver se o status code é 422. E aqui, eu já posso encabeçar logo de cara o que eu espero no retorno, que vai ser o value.expect, que são as mensagens. E aqui, isso se torna até mais simples. Aqui, como eu não vou pegar o res, eu posso retornar direto e não preciso colocar o async.

**[09:08]** Só tem várias formas de trabalhar aqui. Beleza. Então, está vendo como que ficou? Ent, nameAndDefined e tudo mais. Maravilha. Agora, eu posso duplicar isso aqui e falar que ele precisa retornar uma resposta de erro com 422 quando ele fazer um throw de EntValidationError. E já são as regras de domínio lá. Aí, aqui já muda para o EntValidationError, que a gente só tem o caso, a única validação de domínio que eu estou colocando aqui, que é o nome com 255 caracteres.

**[09:58]** Aí, vai mudar alguma coisa aqui? Não, é a mesma coisa. Então, olha só. Show de bola. Já tem vários testes. E no final das contas, o total do meu teste, tirando os comentários, nem deu senhinhas. Então, é aqui que a gente começa a perder o software, porque no teste end-to-end começa a virar aquela bagunça. Mesmo que eu tenha aqui mais complexidade, isso aqui vai aumentar muito pouco, o que vai mudar bastante vai ser as fixtures. O teste também tem que estar sobre um código limpo, um código controlável. Agora, vendo isso aqui, fica mais fácil.

**[10:45]** Os outros testes vão ser nessa mesma pegada. Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando helper de teste para iniciar um app Nest](../m11-api-rest-de-categoria/f344-m11-a21-criando-helper-de-teste-para-iniciar-um-app-nest.md) · [Fazer debug com supertest](../m11-api-rest-de-categoria/f344-m11-a23-fazer-debug-com-supertest.md) →
