---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Video"
aula: 2
titulo: "TDD da nova entidade de video"
duracao: "11:18"
status: transcrita
conteudo_id: 9369
video_id: "c4fd8bdd-1f11-4e5b-9471-c3f468a98680"
temas: []
---

# TDD da nova entidade de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Video](f330-m22-entidade-video.md)

← [Boas-vindas ao módulo de agregado de video](../m22-entidade-video/f330-m22-a01-boas-vindas-ao-modulo-de-agregado-de-video.md) · [Inicio da modelagem da entidade de video](../m22-entidade-video/f330-m22-a03-inicio-da-modelagem-da-entidade-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar o 3D do nosso agregado raiz de vídeo. Então, bora lá. Estou aqui com o meu IntelliJ aberto. A gente vai focar nesse módulo exclusivamente no Domain, pra fazer todo o domínio de vídeo. Então, eu vou deixar aberta a parte do Domain. E como a gente já conhece bem, a gente vai começar pelos testes, pelo TDD. Então, eu vou criar um package novo aqui, chamado Video. Beleza. Dentro dele eu vou criar uma nova classe que vai ser VideoTest. Que vai ser basicamente o que a gente já fez aqui pra Gene, no Cast Member, Category.

**[00:49]** Então, vamos focar aqui nos testes do nosso agregado raiz de vídeo. Eu vou colapsar aqui o menu lateral pra gente focar aqui no centro da tela. Então, vamos lá. Não tem muito segredo. Igual a gente fez pros outros, vamos começar com um testezinho dummy, um testinho de bolo, e depois a gente vai melhorando. E como é um TDD, então a gente vai fazer conforme a gente imagina que vai ser a nossa entidade. Então, vamos lá. Given valid params when calls new Video should instantiate.

**[01:34]** Beleza. Então, aqui com um testezinho. Vamos lá. A gente falou de bastante propriedade do nosso domínio, então essa classe de teste vai ser um pouco maior por conta disso. A gente veio trabalhando com os outros domínios que tinham, sei lá, 3 propriedades, 4 propriedades. Essa aqui tem bastante, então vai ser bastante linha porque a gente gosta de fazer um teste bem claro, um teste bem explícito. Então, bora lá. Final var expected title. Então, o nosso querido vídeo tem que ter um título. Então, eu vou copiar aqui um título qualquer. Consistent Design Interviews. Beleza. Final var expected description.

**[02:23]** Então, aqui vai ser uma descrição rica e detalhada. Eu vou aqui pegar uma descrição qualquer que eu já tenho aqui separadinha. Eu peguei de um vídeo mesmo aqui da FullCycle no canal do YouTube. Vocês podem pegar de qualquer lugar, não vai fazer muita diferença isso aqui. Então, próximo cara. A gente falou do título, da descrição. Ele vai ter um ano de lançamento. Final var expected launched at. E aí aqui um ano específico. O ano a gente pode colocar apenas um inteiro direto ou utilizar algum objeto de valor que vai encapsular esse nosso inteiro.

**[03:16]** Simulando aí uma regra específica para ano. Então, vamos simular aqui. O próprio Java já tem uma classe que nos ajuda com isso. Então, ele já tem essa classe Year. Desde quando veio o módulo do Java Time lá no Java 8. E ele é um cara que representa bastante essa notion, essa noção de ano. Só que ele é uma classe muito complexa. Ele é uma classe que, para esse nosso cenário de ano, a gente não vai precisar ficar manipulando muito bem o ano. Mas, entretanto, a gente pode utilizá-lo sim.

**[04:06]** Vamos usar esse ano aqui como uma classe. Mas fica a caráter do desenvolvedor de querer usar esse cara ou usar apenas um inteiro. Ou criar um objeto de valor próprio. Então, esse cara também serve bem. Apesar dele ser muito complexo e a gente talvez não utilizar. Mas, de fato, ele é um cara que nos serve bem. Então, vamos colocar aqui 2022. Final var expectedDuration. Então, quanto tempo de filme? Vamos colocar aqui 120.0, que vai ser um double. Então, 120 minutos. Final var, vamos colocar 10 aqui. Vamos falar que bateu perfeito.

**[04:53]** ExpectedOpened. Falso. Final var expectedPublished. Vamos deixar falso também. Final var expectedRating. Então, o rating é um clássico exemplo de algo que a gente pode usar um enumerado mesmo. Então, quais tipos de rating tem? Livre, acima de 18, acima de 16, acima de 14. Então, ele é um cara de enumerado. Então, vamos utilizá-lo aqui. Se não me engano, a gente não usou o enumerado ainda. Então, vai ser o primeiro lugar. Vamos colocar aqui o rating L de livre. Vamos criar agora o final var expectedCategories.

**[05:45]** Então, categorias vai ser um hashSet. Então, vamos usar um setOfCategoryId.unique. Então, vamos gerar uma categoria aleatória. Gêneros e Gêneras e Members. Vamos abreviar, mas vai ser CastMembers. Então, esse cara aqui é GêneraId e CastMemberId. Beleza. Então, pra criação do nosso vídeo, a gente vai usar apenas esses parâmetros. A gente não vai utilizar os parâmetros de Thumbnail, Banner, tudo que é imagem e vídeo.

**[06:30]** A gente não vai usar na hora de instanciar o nosso vídeo. A gente vai setar eles depois. Então, pra esse teste em específico, a gente não vai precisar deles. Então, beleza. Esse aqui é o nosso Given. E aí, aqui embaixo, a gente vai... Vamos fazer aqui o end, que vai ser vídeo.newVideo. Passando todos esses caras, final var actualVideo. Bacana. Então, vamos passar todos eles pra cá. Title, Description, LaunchedAt, Duration, Opened, Published, Rating, Categories, Gêneras e Members.

**[07:24]** Perfeito. Depois de instanciar, a gente vai pro DEM, que é utilizar os assertions pra verificar se tá tudo correto mesmo. Então, assertNotNull pro actualVideo. AssertNotNull getId. E agora vai vir aquela pancada de assertEquals dos valores. Então, expectedTitle actualVideo.getTitle. Beleza. A gente vai precisar de 1, 2, 3, 4, 5, 6, 7, 8, 9, mais os 5 dos recursos de mídia. Então, beleza.

**[08:09]** 1, 2, 3, 4, 5, 6, 7, 8, 9. Beleza. ExpectedDescription. Vamos fazer um por um aqui. ExpectedLaunchedAt, Duration, Opened, Published, Rating, Categories, Gêneras e Members. Beleza. Agora vamos atualizar esse cara aqui. ExpectedDescription. GetLaunchedAt, Duration, Opened, Published, Rating, Categories, Gêneras, e Members.

**[09:12]** Beleza. CastMembers aqui no caso. Na abreviação, mas só pra variável. Além disso, a gente vai utilizar aqui, ó, assertNull para os outros caras. Então, por exemplo, getVideo, getTrailer, getBanner, getThumbnail e getThumbnailHalf. Quer dizer, na verdade, não é nem assertNull aqui, tá? É assertTrue, porque a gente vai utilizar o opcional aqui. Então, esse cara tem que retornar um isEmpty. Ele vai ser vazio. Como esse cara pode ser nulo, é bom a gente encapsular ele num opcional, né?

**[10:01]** Pra gente evitar qualquer tipo de NullPointer exception. Bacana. E por último, o nosso querido assertDoesNotThrow, actualVideo.validate. E aí a gente vai passar o newThrowsValidationHandler, quem lembra dele? Então, perfeito. Por quê? Porque a gente vai usar a validação depois da criação do objeto. Uma validação que não vai estar acoplada à criação de fato do nosso cara. Então, pra este cenário faz bastante sentido. A gente aprendeu ele lá no domínio de categoria, quem lembra? Então, a gente vai reutilizar e a gente vai precisar aqui do ThrowsValidationHandler.

**[10:49]** Bacana. Então, a gente vai rodar esse teste. Obviamente, ele não vai passar. E na próxima aula a gente começa a implementação deste nosso agregado raiz. Vamos precisar fazer também do Rating e vamos precisar fazer do nosso objeto de valor pra imagens e audio-vídeo. Combinado? Espero vocês, então, na próxima aula.

---

← [Boas-vindas ao módulo de agregado de video](../m22-entidade-video/f330-m22-a01-boas-vindas-ao-modulo-de-agregado-de-video.md) · [Inicio da modelagem da entidade de video](../m22-entidade-video/f330-m22-a03-inicio-da-modelagem-da-entidade-de-video.md) →
