---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 24
titulo: "Escrevendo o teste para o Value Object Image"
duracao: "07:11"
status: transcrita
conteudo_id: 9515
video_id: "fa99f811-f9a4-495b-99f1-900d2048c072"
temas: []
---

# Escrevendo o teste para o Value Object Image

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Criando método que converte de Rating para string](../m15-domain-video/f336-m15-a23-criando-metodo-que-converte-de-rating-para-string.md) · [Implementando o ValueObject Image](../m15-domain-video/f336-m15-a25-implementando-o-valueobject-image.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, vamos dar prosseguimento. Nas últimas aulas a gente fez ali a questão do Rating. O Rating também fizemos as questões de tradução, a String by Rating, Rating by String. E agora a gente vai prosseguir aí para as imagens do nosso vídeo. O vídeo tem algumas imagens, que são a Thumb, conforme a gente já tinha falado, a ThumbHalf, que é uma Thumb metálica da Thumb, e também a gente tem a capa, né? A ThumbHalf, perdão, não é capa, o nome é Banner, que é a capa de fato, mas a gente chama de Banner, né? Então a gente vai ter o Banner, Thumb e ThumbHalf. Estes serão três imagens, beleza? E bom, só que aí, antes disso, a gente precisa pensar, poxa, essas imagens, elas podem ser um componente a parte ali, né?

**[00:49]** Que é um Value Object. Por que um Value Object? Porque eu não preciso ter ID, né? Assim, do ponto de vista desse domínio que a gente está trabalhando, se duas imagens diferentes, duas referências diferentes de memória tiverem o mesmo endereço de imagem, são a mesma imagem, né? A gente pode partir desse princípio. Então, perspectivamente, é um Value Object, porque a sua igualdade, ela se dá através das suas propriedades, e não através de um identificador único, ok? Então vamos lá. Eventualmente, né? Pode ter um identificador único também, as nossas imagens, né? Mas pelo menos, até aqui, não será o caso, ok? Então vamos lá. Vamos criar, então, um Value Object, que vai ser a imagem, e para isso, a gente vai criar o teste dele, né?

**[01:37]** A gente vem aqui primeiro nos testes, vou vir aqui nos testes unitários, Domain, aqui eu já tenho entidades, várias carinhas aqui, eu vou criar um cara novo que vai ser o nosso Value Object. Vou seguir como está na entidade, que está no singular, ok? Então vamos criar aqui um novo carinha, né? Que vai ser o ImageTest. ImageTest. Bom, e por hora, o único teste que a gente vai ter do nosso Image vai ser mesmo a extensão dele. Então a gente pode fazer um teste bem tranquilo aqui, bem simplesinho até.

**[02:24]** Vamos apagar essas carinhas aqui. Beleza. Esse cara vai ser public, public, ImageTest. Por enquanto a gente não precisa de nada, a gente vai só criar um teste aqui, coisa rápida. Opa, o que ele fez aqui? Olha só, não é que ele já fez alguma coisa legal que a gente pode até aproveitar um pouco? Vou trazer aqui o Import, beleza. Vou dar aqui o DisplayName pra ser o Instantiate, né? DisplayName igual, NameOf, Instantiate. Isso vai ser só pra instanciar mesmo, ver se ele está instanciando ali tranquilinho. A gente vai ter um Trait aqui também, esse Trait novamente. Domain é a parte que a gente está trabalhando. Aí aqui vai vir Image primeiro, né?

**[03:12]** Image, traço, ValueAddress, beleza. E esse cara vai ser o Instantiate mesmo, só pra ver se ele está instanciando tranquilinho, ok? Beleza. Vamos remover essa galera daqui, não precisamos deles. Belezinha aqui, então o Image vai ser igual, um NewMediaTypes. Ah, aqui ficou meio estranho, né? A gente não precisa desses caras não. Aqui, até então a gente nem precisa, não precisa de uma fixer pra esse cara, porque ele vai ser bem simples. Então vamos criar aqui um, public ImageTest. Na verdade eu vou herdar, esse próprio cara já vai herdar o BaseFixer, ok?

**[04:01]** BaseFixer. Por que eu fiz isso? Porque agora eu vou ter um Faker aqui. Então eu posso vir aqui, fazer o Faker.internet.url E aí vai me gerar um URL de imagem. Deixa eu ver se eu tenho Image aqui. Image, não, vai ser o URL mesmo. URL of path, URL of path. URL. Deixa eu ver se eu passo algo aqui. Não, beleza. Deixa eu ver se eu tinha outra coisa que eu poderia usar aqui, Image. Vamos ver. Random. Data URL. FixedURL.

**[04:48]** Vou gerar isso aqui, vamos ver se... O que acontece? Vai ser melhor? Então aqui, o que eu vou fazer, né? Na verdade já vai ser o... Vou colocar aqui var, né? Na verdade não é bem o URL, né? É o path que eu vou colocar aqui. var path, igual, né? E aí eu vou chamar o Faker, né? Criar um path ali. No fim eu trouxe aqui esse cara, mas não adiantou muita coisa, não. Então agora eu vou dar um var, né? Image, igual a new Image. E aí a gente realmente já não tem esse Image aqui. Passando o path ali pra dentro. E o que eu quero verificar no final é se... Image... Could not be null, mas bom, não vai ter como ser null, né? Com a instância aí ali. Então, image.path.

**[05:33]** Truth. Opa. Eita. Could be... E aí vai ser o path ali em cima. Should be path, ok? Bom, é isso então. Não tem muito aqui. Por enquanto a gente vai ter só o path no nosso value object aqui. É mais só pra gente, né? Evitar ali a objeção por tipos primitivos, né? Usar string pra tudo. Esse cara vai representar uma imagem. Então, o ideal é que a gente crie um value object de Image aqui. Ok? Vou só trazer aqui os carinhas, né? Ah, não precisa desse cara. Aquele eu tô usando com um ali, beleza. Também vou usar o nosso... Domain, ponto... Gente, não tem nenhum value object ainda. Vai ser value object.

**[06:19]** E também o nosso fluent assertions. Using... C, ponto. Codeflix, quer ver? Codeflix, catálogo, ponto... Ah, tá viajando aqui, né? Fluent assertions. Vou achar o fluent assertions. Boa, fluent assertions pra gente usar o Shoe. E aí a gente precisa só implementar o nosso Image aqui. Belezinha? Bom, teste fez então. Bora lá implementar esse cara, esse Image. Na verdade pra aula não ficar muito grande. Esse Image vamos implementar na próxima aula, beleza? Já estamos passando aí, chegando em 7 minutos de aula. Então, quebrar só pra ficar certinho. Essa aqui a gente foi como teste do Image. Na próxima aula a gente pega ali e implementa mesmo só pra ficar algumas aulas, um pouco mais 7 minutos, por exemplo. 7 minutos por aí a média, beleza?

**[07:07]** Bom, muito obrigado por estar comigo nessa aula e até a próxima. Abração, valeu!

---

← [Criando método que converte de Rating para string](../m15-domain-video/f336-m15-a23-criando-metodo-que-converte-de-rating-para-string.md) · [Implementando o ValueObject Image](../m15-domain-video/f336-m15-a25-implementando-o-valueobject-image.md) →
