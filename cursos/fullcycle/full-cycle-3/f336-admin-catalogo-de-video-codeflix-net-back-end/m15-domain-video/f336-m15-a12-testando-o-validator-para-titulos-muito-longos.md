---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 12
titulo: "Testando o validator para títulos muito longos"
duracao: "19:51"
status: transcrita
conteudo_id: 9503
video_id: "f2bf1cfc-5502-422f-b1d0-6aedf0993613"
temas: []
---

# Testando o validator para títulos muito longos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando o VideoValidator](../m15-domain-video/f336-m15-a11-implementando-o-videovalidator.md) · [Implementando a validação de títulos longos](../m15-domain-video/f336-m15-a13-implementando-a-validacao-de-titulos-longos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, sejam muito bem-vindos, muito bem-vindas. Bom, é mais uma aula. E bom, então agora que a gente já tem aqui o nosso Validation rodando, o nosso Video Validator, todas as nossas classes bases para a nossa Deferred Validation. Então, agora a gente pode começar a trabalhar aqui nas validações realmente das Constraints que a gente tem aí, das invariantes da nossa classe, na verdade, da nossa entidade de raiz de gravação vídeo. Então, eu vou criar um novo carinha desse aqui. Exatamente igual. Aqui. E ele vai ser que eu não vou aceitar um título acima de 255 caracteres. Então, aqui. Return. Error.

**[00:46]** When title is too long. Ok? Então, bom, é para me retornar aí. Um erro quando o título for muito grande. Ok? Então, beleza. Também, Video Validator. Ok, e eu vou copiar esse mesmo nome aqui. Returns error when title is too long. Beleza. Aqui eu tenho um value de vídeo. Eu vou pegar um value de vídeo. Porém, na verdade, agora a gente não vai pegar um value de vídeo. A gente vai acabar tendo que criar um vídeo com o título muito longo. Então, a gente vai precisar passar aqui o construtor em vez de pegar esse cara, né? Então, vem aqui.

**[01:32]** New. Vídeo. Ok. Aqui eu acho que eu poderia usar, sim, né? Domain Entity. Ah, na verdade, eu vou ter que trazer o Domain Entity para cá. Então, vamos lá. Using Domain Entity. E aqui eu coloco o address. Domain Entity. Igual, né? Belezinha. E aqui eu vou criar esse carinha. Mas acho que a gente já pode até trabalhar ali na nossa fixture para a gente já ter os métodos para criar cada item, né? Então, eu venho aqui.

**[02:18]** Meu Domain Entity vídeo. Ele está reclamando porque aqui a gente tem várias coisinhas para passar aqui. Então, vamos lá. O title. Na verdade, por enquanto, a gente vai fazer aqui trazer os objetos aqui que criam um vídeo-vide, né? Então, aqui eu vou fazer o quê? Vou fazer a nossa fixture.getValidTitle. GetValidTitle. Ok. Bom, o próximo aqui é a description. Vai ser fixture.getValidTitle. Description. Ok. Bom, depois, fixture.get.

**[03:11]** Na verdade, o urbano, né? getValidTitle. Your Launched. Ok. O próximo cara aqui é o Opened, né? Então, vai ser fixture. getValid. Na verdade, nem precisa do getValid, né? Eu posso fazer um getRandomBoolean aqui para ele, né? Ele vai gerar um booleano randômico. E o Published, eu posso trabalhar igual. Posso gerar randômico também o Published. Enfim, vai ser válido tanto se é verdadeiro ou falso, né? E a ValidDuration aqui, eu posso dar um getValidDuration, ok? Bom, então temos alguns métodos aqui que a gente não tem, né? Vou vir aqui, criar esse método.

**[04:00]** getValidTitle. Então, vamos lá. O getValidTitle, posso vir aqui, pegar o nosso Faker, que a gente já tem aqui. Opa, cadê? Será que não tem? Vamos lá, a gente está pegando aqui o BaseFixer, né? E o BaseFixer, a gente tem o Faker. É, tem sim, era para ele estar ali. Vamos voltar lá. Então, esse cara, ele vai retornar. Na verdade, eu vou ter que acabar quebrando aqui. Faker, ponto. A gente pode achar um Product aqui. Vamos ver aqui, eCommerce. eCommerce, ponto. ProductName, o nome de um produto.

**[04:46]** Vamos ver se a gente acha algo ali que faz mais sentido. AdWords, Company, Data, Science, Hacker, Image, Internet. Ok, o Music. Bom, vamos colocar Music e a gente pega um Name, né? Music. Será que a gente tem um nome de música aqui? Music Genre. Acho que a gente vai ter só o Genre, né? Random. Esse cara traz um String. É, acho que em Música a gente não vai ter nomes, não. Vamos tentar achar. A gente vai ter somente o Genre. AdWords, Company, Database, Data, Science, HashIDs, Image, Index Variable, Internet.

**[05:33]** Ok, o Loren, pode ser uma opção, né? Se a gente não achar, pode ser uma opção, né? Ok, o Loren pode ser uma opção, né? Se a gente não achar Pessoa, Telefone, Veículos, é, realmente a gente não vai ter. Então vamos aqui usar o Loren. Loren. Letter, Lines, que acho que a gente pode por... Esse texto aqui, a gente sabe o quê. Mas acho que a gente pode colocar aqui o Letter e aí eu acho que ele vai gerar uma sequência de letras, né? E aqui a gente faça quantos. Bom, o número aí que eu quero, 100 itens aí no nome, já vai ser legal.

**[06:19]** Na verdade, 100 letras, né? Então, bom, por enquanto aqui, pegar um título válido, vai ser esse cara. Faker, Loren, Letter, 100, belezinha. Aqui, na verdade, vai ser Get. Vamos voltar lá pra gente ver se está certinho. Video Validation, é, na verdade aqui vai ser tudo maiúsculo. Get, Get, beleza, os outros a gente já tem, né? Então, Get Value de Título a gente tem, Get Value Description agora a gente vai criar. Então vamos voltar aqui no nosso Video Fixture. Na verdade, a gente pode ver aqui primeiro, né? O nosso Video Validator Test. Então vamos criar todo mundo aqui, criar esse cara. Criar também esse cara.

**[07:10]** E criar também esse cara. Beleza. Vamos voltar aqui. Ok, já criamos todos aqui, então. A Description, a gente pode pegar a descrição de um produto, né? Que vai ter umas frases um pouco melhores aí. Eu posso vir aqui e chamar o nosso Faker, Faker, ponto. Commerce, ponto. Product Description, ok? Aí ele vai pegar o nome Product Description, gente. Beleza. Bom, belezinha esse cara. Outra coisinha que a gente pode fazer aqui. Faker, ponto. O ano, vamos ver se aí no Commerce a gente consegue achar, ponto.

**[08:02]** Tráfico, Categories, Color, Price, Product, Name, Material. Ver se ele tem algo de data. Date, ponto. E Year. Between, aí ele gera uma data randômica, né? Future, FutureDateOnly. Month, PastDateOnly. RecentDateOnly, ok. Bom, aqui eu acho que a gente pode pegar aqui esse Between. BetweenDateOnly. E o que a gente pega? A gente vai pegar, então, o Start aqui, né? NewDateOnly.

**[08:56]** Boa. So, Import Missing Reference here, ok. E a data vai ser de 1960 até 2020. 2023, 2022, né? Ok. Até o começo de 2022. Beleza, que vai ser o range que a gente pode pegar, né? Ao. E aí ele vai gerar uma data nesse range. Só que aí aqui a gente vai retornar o ano. Então, ponto Year, ele vai retornar o ano pra gente, ok? Deixa eu só dar um. Beleza. E aí o GetValueDuration. Aí esse cara aqui, a gente pode gerar um ano inteiro, né?

**[09:45]** Venho aqui, faço NewRandom. Opa, NewRandom. Ok, ponto Next. E esse Next, eu gero um inteiro aqui entre 100 e 300. Belezinha. Então, aqui ele já vai pegar todos os itens ali do vídeo, né? Pra trazer um vídeo válido. Então, vídeo validator test, né? GetValueStart, o GetValueDescription e aqui tudo isso aqui. Vou, inclusive, copiar esse cara aqui pra ver aqui no vídeo validator. Na verdade, aqui no vídeo test fixo. E aqui a gente tem um vídeo sendo gerado que a gente pode usar esses caras. Então, inclusive aqui eu não preciso de fixer. Aqui, nem aqui, nem aqui, nem aqui.

**[10:33]** Beleza. Beleza, então? Bom, vídeo validator test aqui. Agora, né, voltando aqui, a gente tá com esse cara aqui com o vídeo valid title, mas a gente precisa, na verdade, trazer o title, né, em válido. Então, eu vou aqui, GetTooLongTitle. TooLongTitle. É pra pegar um título muito maior do que o que é válido. Então, vamos lá. E o válido aqui pra gente é 255 caracteres, né? Que a gente vai colocar ali já essa regrinha no validator. Então, aqui, GetTooLongTitle. Eu vou fazer o mesmo que eu fiz aqui em cima pra pegar um título bem grande. Opa. Só que aí, a gente vai pegar e gerar de 400 caracteres.

**[11:22]** Que aí vai ser bem, bem, bem maior. Ok? Então, boa. Agora, a gente já tem aqui o GetTooLongTitle. Então, eu tô gerando aqui um invério de vídeo, na verdade, né? Invério de vídeo. E aí, aqui, eu passo o invério de vídeo e verifico, né? Por enquanto, eu vou deixar assim só pra gente fazer o teste, pra eu acabar alterando a nossa criação do vídeo ali. E aí, eu quero ver se continua tudo passando. Vamos lá. Teste aqui. Essas carinhas aqui mesmo que eu preciso testar. Vou dar o run neles. O nosso return error aqui é pra dar errado, né? Porque agora... Na verdade, vai dar certo, né? Porque a gente ainda não implementou. Então, mesmo eu colocando aqui um invério de type, então, GetTooLongTitle, né?

**[12:09]** Ele vai passar, porque ele tá verificando se não deu erro. E não deu erro, de fato, ainda, né? Perfeito. Até aqui, tudo certo. Só de, também, o nosso teste do vídeo. No vídeo... No vídeo teste. Aqui. Vídeo teste. A gente acabou aqui, né? Criando o type e etc. Então, a gente pode acabar fazendo exatamente o que a gente fez ali. Vem aqui. E cria tudo aqui dessa maneira, né? Mas, na verdade, pensando agora, vamos primeiro, então, criar essas carinhas. Eu vou criar aqui, mas vamos trazer pra fora. Deixa eu só apagar isso aqui. Vamos ver se o Copyright entende o que a gente tá querendo fazer.

**[13:00]** Não, não entendeu. Então, ok. Então, primeiro, eu vou criar aqui, né? O ExpectedTitle. Vai ser igual FixedOrGetValidTitle. Ok. Vamos ver se ele gera os próximos. ExpectedDescription. Ok. ExpectedYearLaunch. Ok. ExpectedActive. Não, não é active. Expected... ExpectedOpened. Opened. E ExpectedPublished. Published. Ok. E o Duration também, né? ExpectedDuration. Vamos lá. Expected...

**[13:46]** Duration. Que vai ser o GetValidDuration. GetValidDuration. Ok. E aqui também a data, né? Beleza. Aqui dá essa quebra de linha mesmo, só pra separar. Vamos ver aqui se ele já vai conseguir pegar certinho também. Espero que sim. Ah, bom, acho que não. ExpectedTitle. ExpectedDescription. ExpectedYearLaunch. ExpectedOpened. ExpectedPublished. Ok. E ExpectedDuration. Ok. Bom, consigo criar bonitinho aqui.

**[14:31]** E aí a gente vai substituir aqui também os testes. Vamos ver se ele consegue substituir pra gente. Vamos ver se ele vai ser certinho. Video.Title. Should. Be. E aí a gente põe ExpectedTitle. ExpectedTitle. Na sequência. Vou tentar com esse vermelhinho aqui, será? Boa. A gente segue com então Video. O nosso Description. Description. Should.

**[15:16]** Be. ExpectedDescription. Ok. E assim por diante. A gente vai tentar agora o Launch. YearLaunch. E aí a gente espera que seja o ExpectedYearLaunch. YearLaunch. Ok. A gente vai ter também o nosso Opened. Opened. A gente espera que seja o nosso ExpectedOpened. Opened. ExpectedPublished. Vai ser aqui também, né? VideoPublished. ExpectedPublished. E por fim, o nosso ExpectedDuration. ExpectedDuration.

**[16:02]** Vai ser igual, né? Na verdade o nosso Duration vai ser igual ao ExpectedDuration. Beleza. Só para melhorar um pouco o teste que a gente havia escrito ali. Deixa eu só vir aqui. Rodar novamente para ver se está tudo passando certinho. E aí a gente parte para de fato escrever ali o teste do nosso Validation. Vamos lá. Belezinha, tudo certinho. Então, aqui no nosso VideoValidatorTest, esse cara aqui que tem um título muito grande, ele deveria retornar um erro, né? Então, HasError, ShouldBeTrue, agora. ShouldBeTrue. Ok. E Notification, ValidationRender, Errors, Should.

**[16:50]** HasCount 1, né? E esse 1? Errors, ponto. E aí a gente pode vir aqui e dar um First. First. First for Default. Vamos ver se ele consegue pegar. Ah, é que eu acho que aqui a gente está com um RedOnlyCollection, né? Será que eu consigo dar um TrueList nesse cara? TrueList, beleza. Agora sim eu consigo pegar o First. E aí nesse First eu verifico a mensagem, né? E a mensagem tem que ser True. E a mensagem que a gente vai dar ali vai ser...

**[17:42]** Title. Deixa eu quebrar aqui para baixo. Está mais fácil. Title. ShouldNotBeLongerThan255Caracteres. O que ele está reclamando aqui? Not RelatedForMethodShould. That takes one argument. Ah, boa. Na verdade é Should.Be. Ok. Title. ShouldNotBeLongerThan255Caracteres. Vou só ver como estavam as mensagens que a gente fazia ali antes. Acho que aqui no nosso Validation a gente consegue pegar algumas mensagens.

**[18:30]** Deixa eu ver aqui. ShouldBeAtLeast. Ok. ShouldBeLessOrEqualCharactersWrong. Ah, então vamos fazer igual aqui. ShouldBeLessOrEqualCharactersWrong. Ok. Vou voltar aqui no nosso vídeo ValidatePerTest. ShouldBeLessOrEqual255CharactersWrong. Ok. Bom, beleza. Então, esse aqui é o teste. Está certinho agora. Vamos ver aqui. Realmente não vai passar. É para ele quebrar. Vai ser esse aqui, TitleTooLong.

**[19:16]** É para ele quebrar. E aí a gente entra ali verificando a implementação. A gente entra na verdade implementando para esse teste de fato passar. Beleza. Quebrou então. Conseguimos aí o Reddit, o TDD. E na próxima aula a gente parte para implementar, para fazer esse teste passar e para fazer essa validação de fato existir. A validação que é a verificação se o título é muito longo. Porque o título não pode ser acima de 255 caracteres. E o título não pode ser também vazio, que é a outra validação que a gente vai fazer também na sequência. Beleza. Bom, muito obrigado por estar comigo mais uma aula. E até a próxima. Valeu, abração.

---

← [Implementando o VideoValidator](../m15-domain-video/f336-m15-a11-implementando-o-videovalidator.md) · [Implementando a validação de títulos longos](../m15-domain-video/f336-m15-a13-implementando-a-validacao-de-titulos-longos.md) →
