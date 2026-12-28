---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Categoria"
aula: 9
titulo: "Refatorando testes com fluent assertions"
duracao: "13:31"
status: transcrita
conteudo_id: 7581
video_id: "94341693-8160-4dbd-bc71-339b241c1651"
temas: []
---

# Refatorando testes com fluent assertions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Categoria](f336-m03-dominio-categoria.md)

← [Refatorando com SeedWork](../m03-dominio-categoria/f336-m03-a08-refatorando-com-seedwork.md) · [Refatorando testes com fixture](../m03-dominio-categoria/f336-m03-a10-refatorando-testes-com-fixture.md) →

## Transcrição

**[00:00]** Fala pessoal, beleza? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Bom, nessa aula a gente vai refatorar um pouquinho ali os nossos testes. A gente vai começar a refatoração dos nossos testes. Tá ok, tá passando, tá tudo bonitinho, né, como a gente viu aqui. Os testes da entidade de raios de agregação categoria, tá tudo belezinha. Porém, dá pra gente dar uma melhoradinha nos testes, né. Nessa aula a gente vai melhorar a questão mais de leitura. A gente vai trocar esse assert feito dessa maneira para o assert usando o Fluent Assertions, ok? Bom, Fluent Assertions a gente basta vir aqui. Eu vou instalar o pacote da Fluent Assertions. Fluent Assertions.

**[00:46]** Ok, esse carinha aqui mesmo. Instalar. Ok, instalado. Boa. Bom, uma vez que ele está instalado aqui, ele nos proporciona uma maneira mais legível de escrever. Por exemplo, category, aí eu dou um assert not null. Eu vou conseguir escrever esse carinha desse jeito aqui. Category.choose not null. Deixa eu só importar aqui pra gente conseguir. Ele já vai entender que é o Fluent Assertions. Ok, usem Fluent Assertions. Então eu ponho aqui, not be null. Ok, e pronto. Ele já é bem mais legível. E a gente escreve meio que como a gente fala, né? A categoria deve não ser nula, ok?

**[01:34]** Então ao invés de ser assim, assert not null, a gente tem essa maneira que é mais legível. Eu gosto mais e acho que os testes ficam mais legíveis. Assim, talvez a primeiro momento você pense que ah, tá tranquilo, tanto faz. Mas no longo prazo, pelo menos pra mim, faz uma imensa diferença. Eu consigo ler mais fácil, fica mais expressivo os testes. Então, bom, vamos fazer para os próximos aqui. Na verdade, essa aula vai ser refatorando todos os nossos testes dessa maneira. Então, vamos lá. O not null a gente já fez, ok? Aqui ele dá um equals. Então o que eu preciso aqui, na verdade, é category.name should be e exatamente, bom, quase que ele acertou. Só que aqui é name, quase que o inteligente acertou.

**[02:21]** Aí também category.description should be. Então continua. Category.name should be name. Category.description should be description. Vamos ver se ele já entende aqui os próximos também. Id should be, na verdade, o id, o que a gente fez aqui. Vamos lá, o name a gente já pegou. O description já pegamos. O id, ele não deve ser o default guide, né? Id should not be. E aqui, eu tenho um should not be empty. E o default guide já é o guide.empty. Então eu posso fazer de duas maneiras. Posso fazer assim, ou posso fazer um not be default guide.

**[03:06]** E também vai ter o mesmo resultado, ok? Então, acredito que o not be empty ele fica mais vejível, mais fácil, né? Não pode ser um guide empty. Porque a gente tem aqui o nosso guide.empty, né? Então, esse é o valor default, inclusive. Se eu não colocar o valor do guide ali ele pega esse carinha, ok? Então por isso que é o not empty. Aqui o id, então, resolvemos. DateTime. DateTime é o mesmo. Vamos lá pegar o created at should not be not be same date as eu pego esse carinha aqui. É o default.

**[03:52]** Não pode ser o default, ok? Bom, aqui agora a gente tem algumas assertões de true eu só preciso, é, na verdade aqui eu vou acabar continuando tendo que fazer dessa maneira, né? Então, porque aqui eu enfim, outra maneira seria um pouco mais estranho. Então, eu até deixaria o assert. Outra maneira seria assim choose should be true. É, seria isso. Então tem essas duas maneiras de escrever. Eu poderia fazer assim ou assim. É, até que olhando agora não tá tão ruim não. Vamos seguir essa essa maneira. Want should be true, na verdade, não sei porque ele veio pra falsa.

**[04:38]** Should be true também. E vamos fazer a última que é esse carinha aqui. Want should be true também. Ok, então nosso teste aqui é isso que a gente precisa validar. Se mantém igual, só que agora a gente escreveu aqui as assertões de uma maneira mais bonitinha, de uma maneira um pouco mais legível e um pouco mais casada com as melhores práticas de legibilidade. Vamos só garantir aqui que tá passando. Continua tudo passando. Ok, tudo certinho, não mudou. O teste continuou mesmo. Então ok, esse aqui. Vamos para o próximo. A gente também tem o nosso que se transfia, passando o isActive, vai ser exatamente igual até certo momento. Então vou pegar exatamente esses carinhos aqui. E a diferença é que aqui, o isActive na verdade ele não tem que ser true, ele tem que ser o que eu passei. Então esses carinhos aqui vão ser exatamente iguais.

**[05:42]** A gente não vai ter mais esse isActive should be true. A gente vai ter na verdade should be e o should be na verdade é o que eu passei. isActive. O isActive veio por parâmetro, porque é uma theory. É onde eu passo em line aqui. Ok? Então should be isActive. Ok, meu segundo teste também vai ser igual aqui. O terceiro teste é instanciando com o nome vazio, tem que dar exception. Aqui muda um pouquinho a maneira que a gente faz. Então eu continuo precisando ter esse action, que vai ser a ação que eu vou fazer ali. Sigo precisando dele. Esse exception aqui que muda um pouquinho. Ele vai ser dessa maneira aqui. Vai ser action .

**[06:30]** should true, exatamente como está aqui. Aí eu pego a nossa exception, coloco aqui. Então aqui eu já estou falando que ele tem que dar exception. Ok? E aqui eu consigo dar um read message que aí eu vou passar a mensagem que ele tem que me dar nessa exception. Esse carinha aqui. Então a gente escreveu exatamente o que estava antes, porém de uma maneira um pouquinho diferente. A gente vai aproveitar esse carinha aqui pra baixo também. Eu vou dar uma quebra de linha aqui só pra separar o que é a absorção, do que é a range aqui. Ok. Beleza. Então vamos pra próxima. Esse aqui segue exatamente igual, só vai mudar a mensagem. Eu preciso que a action me dê o exception com essa mensagem aqui.

**[07:24]** Continua a mesma exception, que é a entity exception. Então segue com ela. Ok. Belezinha. Então validamos esse aqui também. Aqui exatamente a mesma coisa. Eu preciso ganhar uma exception e dar uma search nessa exception. Então aqui. Opa. Deixa eu pegar de novo aqui. E vai mudar somente a mensagem. Ok. Eu mudo a mensagem. Ok. Nesse debugger aqui segue também. Exatamente igual. Muda somente a mensagem. Ok.

**[08:10]** Esse aqui que é a multiplicação do número de caracteres da description, também vai seguir exatamente igual, mudando apenas a mensagem. Na verdade eu colei errado. Esse carinha aqui. Deixa eu arrancar esse cara aqui. Ok. Então action should, uma entity validation exception com a mensagem. Essa mensagem aqui. Beleza. Também temos aqui a questão do activate. O activate então vai mudar um pouquinho. Vai mudar somente aqui, que na verdade o categoria isActive should be true. Eu posso colocar daquela maneira. Category isActive should be true.

**[08:56]** Ok. Aqui embaixo também. Category isActive. Então eu preciso fazer a mesma coisa. Category. Category.isActive should be. Só que agora é falso. Certo. Aqui a questão do update. A gente segue também exatamente igual. Bom. O CategoryName tem que ser igual esse carinha que eu passei. CategoryName ponto should be esse carinha aqui. Enquanto que também CategoryDescription should be esse carinha aqui. CategoryDescription should be description.

**[09:42]** Isso. Ok. A gente também tem o update somente do nome. Vamos fazer a mesma coisa aqui. Posso fazer assim. É até menos fácil. Should be. Ok. Aqui também. Ponto should be. Ok também. Bom. Esse aqui são os erros do update. Então eu vou fazer exatamente como eu fiz ali em cima. Aqui eu não preciso pegar a exception assim. O que eu preciso fazer é o action action shouldTrue InvertOperationException. Ok.

**[10:28]** E por aqui um withMessage. WithMessage. E aqui eu passo qual mensagem que eu espero. Beleza. Ok. E bom. Agora a gente também tem o erro do update. Quando é menor. Vou fazer igual eu fiz ali nos testes de extensão. Que eu pego esse carinha aqui, só copio e pego a mensagem. Ok. Vou copiar esse carinha pra usar embaixo. Na verdade eu vou dar uma quebra de linha aqui só pra separar. Aqui embaixo exatamente igual. Então vou também fazer aqui só pegar a mensagem.

**[11:18]** Ok. Bom. Copiar novamente pra já utilizar aqui embaixo. Vai ser igual. É o erro quando tenta criar uma descrição muito grande. Então vamos lá. Ok. Também a mensagem. Ok. E perfeito. Alteramos todos os testes. Vamos verificar aqui se continua tudo passando. Se eu não fiz nenhuma besteira ali. Se eu não copiei nada errado e não coloquei nada errado ali vai passar. Eita. Fiz alguma besteira aqui. Vamos só confirmar ali o que foi que houve. Vamos lá nesse cara. Ele está falando aqui que vamos ver. Três falharam.

**[12:08]** Acho que foi a hora que eu deixei o Intellicense. Ele acabou colocando aqui a verdade é o Entity Validation Exception. Acho que o Intellicense que eu confiei nele colocou bastante. Inverted Operation. Vamos ver se tem mais algum. Acho que tem. Vamos rodar todos. Acabei nem me tocando. Pelo menos ele estava colocando certinho o Entity Validation. Vamos lá nesse carinha que deve ser algo parecido. É. Inverted Operation na verdade é Entity Validation Exception. Talvez vocês tiverem percebido ali que já colocaram correto. Perdão. Mas está aí. Bom. Está tudo passando. Na verdade a gente não mudou.

**[12:54]** Não mudou muito em questão funcional. Não mudou nada na verdade. Mas em questão de leitura. Em questão de deixar o teste um pouco mais fácil de ver e entender. Ficou bem melhor. Então essa é a vantagem do Fluent Assertions. Eu gosto bastante. Eu sempre utilizo ele. Na verdade eu começo utilizando ele sempre. Mas aqui eu quis trazer por partes. Então primeiro eu trouxe os testes. A gente fez os testes com um assert normal. E agora com o Fluent Assertion. Espero que vocês tenham gostado. Eu gostei bastante dessa aula. E te espero na próxima aula. Um abração. Até lá.

---

← [Refatorando com SeedWork](../m03-dominio-categoria/f336-m03-a08-refatorando-com-seedwork.md) · [Refatorando testes com fixture](../m03-dominio-categoria/f336-m03-a10-refatorando-testes-com-fixture.md) →
