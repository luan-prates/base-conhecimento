---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase de gêneros"
aula: 8
titulo: "Refactor unit test create genre usecase"
duracao: "18:14"
status: transcrita
conteudo_id: 7944
video_id: "5066cb49-aeee-4bdd-925c-bd3e5751ffa1"
temas: []
---

# Refactor unit test create genre usecase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase de gêneros](f338-m11-usecase-de-generos.md)

← [Usecase de cadastro de genre testar exceptions](../m11-usecase-de-generos/f338-m11-a07-usecase-de-cadastro-de-genre-testar-exceptions.md) · [Criar teste de update usecase genre](../m11-usecase-de-generos/f338-m11-a09-criar-teste-de-update-usecase-genre.md) →

## Transcrição

**[00:00]** O que que eu vou fazer agora? O que que nós vamos fazer agora? Vou fazer uma melhoria nas nossas exceptions, ou seja, quando não encontrar categoria. Ou seja, a categoria que a gente está recebendo, lá do nosso DTO de entrada. Se não tivesse a categoria no banco, ao invés de falar simplesmente exception found, categoria found, eu vou passar o ID de qual ou quais categorias que não foram encontradas no banco, acho interessante isso. Esse nível maior de detalhamento para o usuário depois saber, apresentar o problema disso, é justamente porque eu não passei as categorias X, Y, Z, ou passei as categorias erradas. O importante é esse feedback para depois que a gente vai consumir essa API. Ok, então, o que que nós vamos fazer? Vamos entrar aqui dentro de Search, User Case, General, vamos em nosso Create General.

**[00:48]** Vou diminuir esse som aqui que está muito grande. Aqui já tem um bug, não é um bug, mas é porque eu estou fazendo o commit e depois o return. Eu pensei que eu ia pegar isso aqui no teste de integração. Certo? Agora sim, estou fazendo o commit antes do return, agora funciona. E o que a gente vai trabalhar efetivamente é aqui. Eu não vou simplesmente tratar dessa forma aqui, eu vou usar algo mais completo. Vou comentar, não, contra o Cacheio. A gente tem que explorar a exception sim, mas não só a exception genérica. Antes disso, deixa eu só voltar aqui no nosso repositor. Vou abrir aqui. Aqui eu fiz dessa forma, basta simplesmente fazer o plug, que não precisa do get. Mas, ainda assim, mesmo utilizando o plug dessa forma aqui, ele ainda me retorna o collection.

**[01:36]** Então, o que a gente pode fazer? Como eu quero um array, está bem claro que eu quero um array, embora ele não vai gerar uma exception em si, porque a collection é um array no final das contas, a gente pode fazer aqui. Então, array, para ter um tipo específico de array. Isso aqui já resolve para a gente, agora eu sei que está funcionando. Exatamente o que a gente tem que ser. Então, vou rir desse bug, que a gente vai pegar depois, no teste de integração, assim eu espero que eu vá pegar. Agora, então, o que a gente vai fazer? Eu vou comparar essa lista de IDs que eu recebi lá do nosso input, ou seja, que veio do usuário. Aqui para a gente tem o que a gente tem no banco, eu vou fazer o count dessa forma, mas tem várias maneiras de a gente fazer isso. Uma delas é utilizar esse array diff.

**[02:21]** Cadê? Diff, este. Aqui a gente pode passar os dois arrays, ou seja, o array de entrada, com o array com os IDs que eu tenho no banco. Então, o que estiver diferente, esse é o cara que me retorna. Aqui tem uma variável chamada array diff, ou seja, o que estiver diferente, ele me retorna. Ele vai me retornar um array com tudo que estiver diferente, por exemplo, esse aqui tem vários IDs a mais, então retorna apenas esses IDs a mais. Então, agora o que a gente pode fazer? Eu passo um if, seCount, ou seja, se a quantidade de itens diferentes for maior do que zero, ele já vai entrar no nosso if, e aqui a gente faz uma lógica. E nessa lógica, o que nós podemos fazer?

**[03:07]** Eu vou criar uma mensagem, e essa mensagem eu vou falar assim, por exemplo, se for uma categoria diferente, eu vou pular categória, passo o ID da categoria, not found. Se for várias, eu vou passar categorias, as categorias, os IDs delas, separado por vírgula, e com isso, então, eu passo not found, da mesma forma. Então, eu vou criar aqui a formatação, criar aqui a nossa mensagem. Eu vou utilizar o sprintf para a gente criar a nossa string de formatagem. Vou só instalar a section, com a nossa mensagem. E no sprintf, eu vou passar assim, porcentagem, string, para receber, por exemplo, o cadegor, que vai ser o texto, depois a gente vai passar aqui uma string com as strings, ou seja, com os IDs que estão diferentes, e no final, not found.

**[04:04]** E agora a gente passa estes parâmetros, ou seja, para esse primeiro aqui, eu vou verificar se essa quantidade é maior do que 1, estou usando a linha de baixo, para visualmente melhor, então, para esse primeiro string que eu quero formatar aqui, eu pego aqui o nosso countArrayDiff, se for maior do que 1, então, a gente retorna categorias. Caso ao contrário, se for igual a 1, eu retorno categoria. E para essa outra daqui, a gente passa o ID com todas as categorias que estão diferentes, ou seja, que estão diferentes de um array para o outro.

**[04:50]** Aqui eu posso usar o implode, para transformar isso aqui para um string. Então eu faço implode, implode, pego o nosso array, aliás, eu coloco aqui o separador, na verdade, em vírgula, e aqui eu passo o nosso array. Então eu quero formar um código, passo o array em C. Vou transformar esse array em um string, separando por vírgula. E é isso. Agora a gente pode testar. Se eu abrir o nosso teste aqui, vamos abrir o nosso teste, o nosso teste de WaitGeneratedCase e UnitTest, venho aqui, vou rodar, vai passar da mesma forma, mas agora eu vou testar a nossa acceptance, só para ver mesmo o que vai acontecer.

**[05:39]** Então aqui, eu vou passar um ID a mais no nosso input de TIO, ou seja, um ID que não está no banco. FakeID, trouxAcceptance, tem que estar na mesma, aí eu faço a mesma categoria, FakeIDNotFound, esse é o passo 12. Lembrando que você pode fazer um teste específico para testar isso, para validar, justamente, esse teste que a gente está fazendo aqui. FakeIDTroux. Olha só, categoria, FakeID, FakeIDTrouxNotFound.

**[06:24]** Perfeito. Agora ficou muito mais líquido o porquê que a gente estourou essa acceptance. Aí só para melhorar aqui então, já para zerar isso, já que está ok, aqui a gente já viu que está ok, criou e não tem nenhum bug mais, cogimos isso daqui, o commit, o backtack certinho, melhoramos bastante essa mensagem, lembrando que você pode pensar outras lógicas aí também, talvez seja até mais simples. Então o que nós vamos fazer? Deixa eu remover esse comentário aqui. Eu vou só criar um outro teste. É como a gente está fazendo o teste, que eu vou simplesmente copiar e colar os testes, só para testar aqui essas questões de NotFound e etc. Aí você pode reaproveitar, você jogar cada um entre eles aqui para um método específico, para não ter que ficar criando um mock duas vezes em dois métodos diferentes.

**[07:14]** Como eu já vou ter mais de um teste nesse cara aqui, eu vou... utilizar o paired up, fazer um mock reaproved. Vou duplicar esse cara aqui e depois a gente vê o que é que eu posso aproveitar. A gente vai fazer um teste createExceptions. A gente testou justamente a exception.

**[07:59]** Nesse caso aqui a gente está passando os valores fakes, a gente poderia estar fazendo dois testes para pegar, e aqui eu vou deixar a pasta certinha. Só que nesse caso aqui a gente fez a exception. Então eu faço aqui um list, um gif, setException. Então qual é a excepção que a gente espera? É justamente a nossa NotFoundException, que está lá no nosso tamanho. Então a gente espera que estoure essa excepção aqui. Vou só pastar aqui e depois a gente pensa como a gente reaproveita esses carinhas aqui, ou seja, esses mockers que a gente criou.

**[08:51]** Passou certinho, então está esperando a nossa excepção. E agora você pode, por exemplo, a gente está criando aqui um mock da entidade da mesma forma. Então eu pego isso daqui, dou um ctrl c, crio aqui abaixo, um private function mockTest. E aqui a gente retorna isso. mockTest. Eu venho aqui, onde a gente mocou a entidade, faço simplesmente um gif. mockTest.

**[09:39]** Como eu utilizo ela apenas aqui, eu já posso ir direto. Eu vou tentar dar uma enxugada interessante aqui. Até essa ideia a gente poderia jogar em um método específico para fazer isso, não ter que duplicar. Próximo vamos pegar aqui o nosso mockRepositor, já que era o mesmo nos dois métodos. mockRepositor. Eu estou utilizando aqui, como estou utilizando apenas aqui, eu já jogo direto, faço um gif, mockRepositor.

**[10:30]** Vou teletar isso daqui também, já estou dando uma enxugada bem interessante. Vamos agora mocar a nossa transição. Aqui eu já jogo um gif, mockTransaction. Vamos implementar a nossa mockTransaction. Perfeito. O que mais a gente pode melhorar?

**[11:29]** O nosso mockCategoryRepositor também, a gente pode jogar ele para um método, já que eu estou utilizando ele em ambos os lugares, eu que deixo o nosso mockCategoryRepositor. Já que eu preciso desse UID, eu vou jogar esse UID também, para um método específico. Apesar que o UID, eu vou precisar comprar ele depois, então eu vou recebê-lo aqui.

**[12:29]** Vai precisar comprar ele depois, então eu vou receber ele aqui. Vou usar o mesmo UID. Vou gerar o UID aqui mesmo, o próprio método. Vamos ver aqui, o nosso mockRepositor. Perfeito. Até o nosso useCase aqui, como ele vai ser bem semelhante, a gente poderia jogar ele para um método específico, mas aqui está tranquilo. O que é que eu faço agora? Eu vou fazer isso aqui, antes de jogar esse teste. Vamos ver aqui, vamos ver por quê. Bem, o nosso mock recebeu o UID.

**[13:33]** A gente está utilizando o nosso mockEntity. O nosso mockRepositor está recebendo o nosso mockEntity. Eu também vou ter que receber o UID, porque eu preciso passar aqui. Eu passo esse UID. Agora eu volto lá, que está dando erro. E aqui a gente passa o nosso UID. Depois é até gerar no construtor, é jogar ele no atributo aí. É de cada caso. A gente vai passar ele em cada método, mas o importante é ir enxugando bastante esse cara daqui. Não tem nenhum erro aqui, pelo menos no 1.8. Volto o teste. Falhou. O importante é por quê?

**[14:19]** MockTransaction. DefinePropertyMockTransaction. O nosso MockTransaction. Pode jogar para depois, para outro método, mas vamos ver. Aqui, MockTransaction. É um método. E está passando. Perfeito. E só para zerar aqui, tem esse mock que eu vou jogar ele para um outro método. Vamos colocar aqui o nosso...

**[15:29]** A gente também precisa do UID. Que bela reduzida, hein? Modo de novo. Vou copiar agora aqui. Para cá. Tudo isso. Deixa a nossa set lá em cima. Antes de criar aqui nosso class. Perfeito, perfeito, perfeito.

**[16:15]** Até aqui eu vou copiar também. Neste caso. Não precisa acerte aqui no final. O importante para a minha história é se acerto, é o que está valendo. Neste input de show, a gente só vai passar aqui. A gente está passando um... MockCreateInputShow. Esse id aqui, eu vou chamar de Ids, categoria Ids. Vai ser um array. Ele me permite passar de forma fake esses valores.

**[17:01]** Então aqui eu passo um array. Deu erro lá no nosso primeiro. Aqui eu mudei o formato dele. A gente tem que passar um array. Modelo aqui de novo, só para ver. Está passando. Beleza. Neste daqui, para a gente conseguir fazer a nossa exception. E eu tenho que passar. Eu tenho que passar aqui. Um array diferente. Fake Valid A gente poderia até fazer duas vezes, mas como ficou mais fácil, um para testar para uma categoria e o outro para duas.

**[17:53]** Mas enfim. Passou também. Estão passando todos os testes. Porém agora a gente dá uma reportada bem interessante aqui na nossa class de teste. Olha só, o nosso create ficou bem chuto. E o nosso createNotFound também ficou bem chuto. Está bem? Estou feliz.

---

← [Usecase de cadastro de genre testar exceptions](../m11-usecase-de-generos/f338-m11-a07-usecase-de-cadastro-de-genre-testar-exceptions.md) · [Criar teste de update usecase genre](../m11-usecase-de-generos/f338-m11-a09-criar-teste-de-update-usecase-genre.md) →
