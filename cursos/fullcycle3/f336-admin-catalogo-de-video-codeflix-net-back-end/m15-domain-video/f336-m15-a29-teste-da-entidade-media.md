---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 29
titulo: "Teste da entidade Media"
duracao: "12:40"
status: transcrita
conteudo_id: 9520
video_id: "1e7590a9-8c5d-43ec-b8d6-3cc8832bb7db"
temas: []
---

# Teste da entidade Media

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando UpdateThumbHalf e UpdateBanner](../m15-domain-video/f336-m15-a28-implementando-updatethumbhalf-e-updatebanner.md) · [Implementando a entidade Media](../m15-domain-video/f336-m15-a30-implementando-a-entidade-media.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, beleza? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E bom, nessa aula aqui a gente vai dar para o seguimento aí, né? Com a nossa entidade e raiz de agregação vídeo. A gente já colocou as imagens e agora a gente vai colocar as mídias, né? E a gente vai ter dois tipos de mídia, na verdade, duas propriedades mídia no nosso vídeo. Uma das mídias vai ser a própria mídia do filme, o filme em si, que a gente vai chamar de mídia também. E a outra propriedade que a gente terá aqui vai ser o trailer, né? O trailer também é uma mídia ali de vídeo, beleza? Mas a gente precisa de uma entidade. E dessa vez será a entidade porque a gente vai acabar precisando desse carinha em alguns momentos, né? Vai precisar identificar esse carinha por um ID para a gente fazer o trabalho de processamento ali, de retorno do processamento para marcar ela como processada. Porque, enfim, né? Quando a gente subir o vídeo ali no nosso use case, a gente vai acabar mandando um evento para o nosso encoder, para ele encodar aquele vídeo e aí daqui a pouco ele vai retornar no evento dizendo que encodou o vídeo, ok?

**[00:55]** Então bora lá! Bom, então aqui a gente já tem as thumbnails. Vamos então para a nossa mídia. Mas a gente vai precisar criar a mídia e para criar a mídia a gente precisa primeiro criar o teste, né? Então vamos lá no teste. Unit tests, domain, entity. E aí, a mídia, eu vou colocar ela dentro aqui ainda do vídeo, né? Igual a gente colocou o Validator porque ela está intimamente ligada ao vídeo, é a mídia do vídeo. Então eu vou colocá-la aqui dentro, o nosso teste. Que vai ser... Mídia, testes, ok? Teste, na verdade, né? A gente vai estar colocando no celular, ok? Vai ser public aqui, public. Vou remover todos esses carinhos aqui. E aqui um negócio que eu posso já colocar é que vai ter, né?

**[01:43]** Ela vai usar a collection. Name of, opa, name of. E aqui vai ser o vídeo test fixer, ok? Então ela vai receber a fixer do vídeo test fixer aqui. Porque a gente vai precisar usar algumas coisinhas da fixer, né? Vai ser um pouquinho mais complexo, por isso que a gente vai... Nesse aqui a gente vai trazer, né? A fixer do vídeo mesmo. Então aqui esse cara vai ser um private. Read-only, opa, read-only. Vou chamar de fixer. E vou receber esse cara no construtor, né? Vamos retorne aqui. E vou receber esse cara no construtor. Vou só... opa. Só transformar no expression aqui. E belezinha, tudo certo. Vamos para o nosso primeiro teste aqui então, né?

**[02:29]** Primeiro teste, né? Como a gente vem fazendo, vai ser o instante A. Só pra instanciar e pra ver que tá tudo certo na instanciação ali. Ok? Então vamos lá. Esse cara vai ser um fact mesmo. E aí nesse fact aqui a gente vai pôr... Name of instante A mesmo. Instante A, ok. E aqui a gente vai ter um trade, né? Trade, opa. Trade. E aqui esse trade vai ser do domínio também. E aí o próximo passo que a gente coloca vai ser o valor, né? E a gente pode pôr, né? Entity. Na verdade... Media. Entities. Ok. E aí aqui dentro a gente cria de fato o nosso public void instantiate.

**[03:20]** Instantiate. Beleza. Aqui ele tá reclamando aqui. Constructor fact attribute has... Não tem parâmetros, né? Mas é invocado com um parâmetro. Ah tá. Explain name aqui que eu deveria ter colocado. Beleza. Ok, então. Até aqui tudo belezinha. Instantiate, beleza. Fechou. Agora a gente vai de fato criar a nossa media aqui então. Eu vou acabar trazendo aqui. Como a gente tá na namespace de vídeo, então... O media não vai ter problema, né? Using. Lá no entity. Media.

**[04:10]** Beleza. Using. Ok. E aqui eu vou então fazer uma media, né? var media igual a new media. Ok. New media. Isso. E aí o que eu vou receber na media? Eu vou receber o file path. Vai ser um path também. Ah, ok. Também eu vou receber o encoded path. Que vai ser o path encodado ao final. E também eu acabo tendo o status da media. Então eu vou ter essas três carinhas. E lembrando que o encoded path pode ser nu. Porque... Às vezes eu não vou receber. E às vezes eu vou receber também. Às vezes eu vou estar instanciando uma media que vai estar encodada. Então às vezes eu vou acabar recebendo ele.

**[04:56]** Ok? Então, beleza. Então aqui eu vou acabar passando os três, né? Então vamos lá. Eu vou precisar, na verdade... Aqui eu vou usar var expected path. Expected file path. Vou chamar assim. Expected file path. Vai ser igual a nossa fixture. Ponto. GetVariedMediaPath. Ok. Aqui eu vou pegar também um expected... Um expected... Encoded path. Vai ser igual. Mesma coisa. Eu pego um media path.

**[05:41]** Que vai ser encoded assim como para o normal. Porque o file path é o arquivo origem. O encoded path é o arquivo encodado. E aí a gente vai ter aqui também um var. ExpectedMediaStatus. Que vai ser aqui. A gente vai pegar o fixture. Ponto. Get... GetRandom. Na verdade pode ser. RandomMediaStatus. Minto, né? Na verdade, na criação da mídia, a gente não precisa de status aqui. E também a gente vai acabar não colocando o expected encoded path mesmo. Na criação da mídia a gente só vai precisar do nosso file path.

**[06:26]** Ok? Por ora. Se a gente assistir surgir a necessidade de criar a mídia já com a URL encodada, a gente cria. E por que eu não vou pôr o status? Porque o status, na hora que eu crio, ele já vai internamente setar o status ali para... Para pendente, né? Pending. Que é tipo, eu acabei de criar, mas ainda não enviei para encodar. Ok? Então, vamos lá. E aí é o final aqui. Então, eu preciso checar, né? Fazer a minha mídia. Aí vai ter o file path. Tem que ser igual ao expected file path. E para eu usar esse should, eu preciso ter o front validation aqui. Vamos lá. Front validation não, né? Front assertion. Belezinha. Front assertion está aqui.

**[07:12]** Então, ok. Também eu vou precisar verificar mídia.status, né? Pode ser status mesmo. Status.shouldB mídia.status.pending É, exatamente isso. mídia.status.pending Que a gente vai criar ainda esse mídia.status. E aí, para a gente criar esse mídia.status, eu já vou vir aqui também. Ih, já está na escala. Eu vou vir aqui, arrancar esses frames aqui. Na verdade, é que eu não preciso de mídia, né? É só int. E aqui também é só... Opa. Ah, int não tem. Então, int.checkSessionValidation. Cadê o enum? A gente já tem o enum criado aqui. Está aqui.

**[07:57]** Deixa eu ver se está alguma coisa errada ali. Deixa eu voltar lá. Ah, está pegando o do int.test. Esse cara está errado. Aqui a gente deixa pegar o int mesmo. Beleza. E aqui a gente pega o do enum. Belezinha. Ok, então? Então, bom. A parte de teste está ok, né? O teste da mídia é isso. Esse cara aqui, na verdade, vai ser um getValidMediaPath. Aí eu vou criar a mídia. Mas, ok. Bom, aqui na nossa fixture, a gente já pode criar esse cara, né? Vamos lá, então. Aqui vai ter o getValidMediaPath. E aí, eu posso puxar aqui, fazer o nosso faker. Faker.

**[08:43]** Vamos ver se tem um mídia aqui. Movie? Não. Parece que até tinha algo de movie, né? Mas, não. E-commerce. Address. Company. Database. Finance. Hacker. Vamos ver o que tem. Internet. Location. Music. Vamos pegar aqui o internet, ver o que temos nele. Avatar. Domain. Example. IP. Password. URL. É, não vamos ter aqui. Mas, a gente pode pegar aqui o... Vamos ver no music, se a gente consegue. Music. Gênero. É, na verdade, aqui também não vai ter o URL, né? É, aqui a gente vai acabar não tendo algo que vai se encaixar certinho no nosso...

**[09:46]** no nosso URL do filme. Mas, algo aqui que a gente pode fazer, então, vai ser um var. Example. Mídias. Igual. E aqui a gente cria uma... uma... uma array. Vamos lá. New. Vou criar uma lista mesmo. New list. Opa, o que aconteceu aqui? New list. Vai ser uma lista de strings. Na verdade, nem precisava ser assim, né? Pode ser New string. Assim. E aí... Puxa aqui. E o compadre já estava criando algo ali pra gente. Que é exatamente o que a gente precisa. Só que...

**[10:31]** Só que aqui, ele acabou pegando do YouTube, né? Não vai ser bem assim que a gente vai fazer, não. Deixa eu ver aqui se está fechando certinho. Está fechando certinho. Volta aqui. Fecha essa. Só que aqui, em vez de ser YouTube, a gente pode... criar algumas coisas aqui, né? Vamos lá. A primeira, né, a gente vai salvar ali no Google Cloud, né? Então... Google. Storage. Tal, tal, tal. File. Example. SP4. Beleza. Aí aqui a gente pode usar Storage.

**[11:19]** Aqui pode, sei lá, S3 aqui. .com.br. Aqui a gente põe Storage.lg. Beleza. .io. E aqui, só File. Aqui, Example. Aqui é... Another. Example. Vídeo. E boa. Aqui só pra gente criar algumas coisinhas aqui, né? Por exemplo, vai desse GetMediaValue que vai ser um String. GetMediaValue de MediaPep, né? E aqui eu só gerei um cara aqui com alguns, né? Com alguns Strings. A gente pode colocar mais umas, mas aqui já tá ok. Aí eu vou gerar, então, Random aqui. Random.

**[12:04]** Igual a New Random. E vou chamar, pegar uma daquelas mídias, né? Exemplo, Mídias. Random. Next. Isso. Pelo tamanho das mídias. E aí eu vou pegar uma de exemplo aqui e retornar ela. Beleza? Então ele vai retornar por esse cara aqui. Vamos voltar lá no nosso MediaTest. E aí ele vai retornar pra cá e aí vai usar ele. Beleza? Só pra simplificar o nosso teste aí, então. Então, beleza. E agora, na próxima aula, a gente vai partir, então, pra implementar de fato o mídia, que vai ser uma entidade. E também esse enum aqui de status. Beleza? Bom, muito obrigado, então, por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Implementando UpdateThumbHalf e UpdateBanner](../m15-domain-video/f336-m15-a28-implementando-updatethumbhalf-e-updatebanner.md) · [Implementando a entidade Media](../m15-domain-video/f336-m15-a30-implementando-a-entidade-media.md) →
