---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Video"
aula: 4
titulo: "Finalizando a modelagem da entidade de video"
duracao: "19:27"
status: transcrita
conteudo_id: 9371
video_id: "eb3280ca-bca2-44db-83b6-5e2159070293"
temas: []
---

# Finalizando a modelagem da entidade de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Video](f330-m22-entidade-video.md)

← [Inicio da modelagem da entidade de video](../m22-entidade-video/f330-m22-a03-inicio-da-modelagem-da-entidade-de-video.md) · [TDD das validações de video](../m22-entidade-video/f330-m22-a05-tdd-das-validacoes-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E dando continuidade aqui a modelagem da nossa entidade, do nosso agregado raiz de vídeo, vamos finalizar aqui então os nossos outros queridos value objects e enumerados. Então esse num, a gente vai colocar aqui os status nele, então temos os status pending, deixa eu ver aqui, a gente precisa do pending, processing e completed. Beleza, então isso aqui é isso, agora no rating, acho que a gente também pode colocar o rating aqui, o do rating a gente tem algumas boas opções, a primeira deles, ER, depois L de livre, depois a gente vai ter age 10, 12, 14, 16, 18.

**[01:13]** E não é só isso, esse aqui é o enumerado, mas na verdade a gente vai precisar mapear a label que esse enumerado de fato representa, então a gente vai criar uma propriedade aqui, opa, que é isso? Private final string name, que esse cara é de fato o valor que esse cara representa, então por exemplo, age 10 não vai ser isso que a gente vai mostrar pro usuário final, a gente vai mostrar apenas 10, então L, a gente vai mostrar L mesmo, mas poderia se mostrar livre, então esse cara é o depara.

**[02:01]** Vamos criar aqui um construtor que recebe esse cara, beleza, e a gente vai criar um cara chamado getName, e a gente também vai criar um construtor, um factory method aqui, que é pra instanciar, encontrar o rating com base numa string. Então final string label aqui, a gente já implementa esse cara, vamos colocar aqui ER, L, 10, 12, deixa eu passar aqui pra baixo, e aí vai ser 14, 16, 18.

**[02:50]** Beleza, aqui a gente vai utilizar as artimanhas do string, então return arrays.string, e aí a gente vai chamar dis.values, que seria um rating.values. Ok, agora a gente vai utilizar o filter, então basicamente, it.name="ignore case label", find first, beleza. Então a gente vai iterar sobre os resultados, o primeiro que for igual, ignorando case sensitive, a gente vai retorná-lo.

**[03:36]** Beleza, então rating implementado, vamos ver, por último, falta mesmo o nosso querido imageMedia. Beleza, então bora lá. Esse cara a gente já sabe, ele estende de valueObject, ele vai ser mais simples que o dualDivide, o dualDivide tem tudo isso aqui, ele vai ter apenas 3 propriedades, então string checksum, string name e string location. Como esse cara a gente não vai passar por um encoder pra transformar ele pra nada, não precisamos armazenar como raw location, ou melhor, não precisaria, mas pra manter o padrão você pode colocar, como a gente não vai ter nada, vamos deixar apenas como location mesmo.

**[04:28]** Vamos criar aqui um construtor com os 3 parâmetros, final, final, final, e aqui o object.requiresNoneNull. Object.requiresNoneNull, object.requiresNoneNull, e esse cara vai ser privado porque a gente vai expor, como vocês bem sabem, um factory method aqui, imageMedia, with, que vai ter todos esses valores. Então vamos colocar pra cá, return new imageMedia, checksum, name, location, perfeito. Agora a gente pode colocar aqui os nossos getters, show, vou deixar aqui, checksum, name e location mesmo, e vamos sobrescrever também o equals e o hashCode pra levar em conta apenas o checksum e o location.

**[05:39]** Por que só esses dois? Como eu falei na aula passada, porque se eu usasse apenas o checksum, não seria interessante, porque imagina que a gente possa ter esse cara num ambiente multi-cloud, então eu tenho o mesmo cara na AWS e o mesmo cara na GCS. Então vamos usar o checksum e o location, se a localização for no mesmo lugar e o checksum o mesmo, então a gente sabe que de fato é o mesmo conteúdo que a gente tá falando aqui. Isso aqui não tá numa regra em lugar nenhum, isso aqui eu tirei da minha cabeça, mas é algo que a gente normalmente alinha com o pessoal de negócio, então pra esse cenário tá ok. Beleza, então também temos implementado agora o nosso imageMedia, o nosso audioVideoMedia, agora então nos resta fazer o querido vídeo mesmo.

**[06:33]** Então vamos colocar aqui todas as propriedades dentro do nosso construtor. Vamos precisar agora de um double aDuration, boolean, wasOpened, wasPublished.

**[07:30]** Agora vamos usar o rating, vamos agora instant, então aCreationDate, aUpdateDate. E agora vamos pros nossos recursos, imageMedia, aBanner, imageMedia, aThumb, aThumbHalf. Vamos agora pro audio e vídeoMedia, aVideo, ou aTrailer mesmo, aTrailer e por último aVideo. E agora sim os 3 últimos queridos, que são os 7, CategoryId, Genres e CastMembers.

**[08:40]** É um belo domínio, uma bela raiz de agregação aqui. igual a wasPublished, dis.rating igual a aRating, dis.createdDate, dis.updateDate, dis.banner, estamos quase lá, bora.

**[09:30]** Dis.thumbnail, aThumb, dis.thumbHalf, aThumbHalf, dis.trailer igual a aTrailer, dis.video igual a video, dis.categories igual a categories e dis.genres igual a genres. E por último, mas não menos importante, castMember igual a members, excelente. Então, já temos aqui praticamente o básico da nossa criação. Falta a gente fazer os getters, os setters e o nosso querido FactoryMethod, os FactoryMethods.

**[10:25]** Primeiro de todos, vamos utilizar o PublicAestheticVideoNewVideo. Então esse cara aqui, ele é bastante importante, ele recebe bastante parâmetros. Vamos colocar aqui. ID não recebe, descriptionAlteredInstantOK, imagens, os recursos não recebem, os recursos a gente vai usar depois. ID, então vamos usar aqui, unique, finalVarUnID e finalVarNull igual a InstantUtils.null.

**[11:11]** Show de bola. Vamos fazer o seguinte, vou copiar esses caras aqui, passar para o último e vou passar para cá. A gente vai passar o ID como o primeiro. Description, depois do Published vem o Now, Now de novo. E aí esse cara, antes deles vem tudo NULL, NULL para 5 coisas aqui. Opa, esse cara vem antes. Ah não, peraí. AcreationDate a gente não recebe aqui, esses caras a gente sai fora, sai fora.

**[11:57]** E o Rating está para cima? Agora sim. Então, estamos recebendo, gerando uma nova instância, a instância é um tudo devolvendo, beleza. A gente pode até criar um novo cara desse aqui, chamado o If, que ele vai receber o vídeo. E aí vídeo, então esse é o método clone, que a gente também está fazendo sempre, para gerar uma nova instância do vídeo com base em um vídeo. E aí a gente vai basicamente, aeVideo.getId, aeVideo.getThis. Ah tá, a gente ainda não fez os getters e setters.

**[12:43]** Vamos fazer aqui então os getters e os setters. Primeiro só os getters. É melhor, já dá para fazer tudo junto, vamos fazer aqui, getter e setter, selecionar tudo. E taca-lhe pau, beleza. Agora sim a gente consegue. .title, aeVideo.description, aeVideo.launchedJet, aeVideo.duration. Esse isOpened, vamos renomear esse cara, cadê? Para getOpened mesmo e getPublished mesmo. Poderia ser isOpened? Poderia, mas como a gente não está trabalhando dessa forma, então vamos utilizar o padrãozinho mesmo.

**[13:34]** createdJet, updatedJet, .getBanner, .orElseNull, agora é o Thumb, .getThumbNail, .getThumbNailHalf, .getTrailer e .getVideo. Por que eu coloquei esse .orElse? Porque a gente vai vir em cada um desses e envolver eles num Optional. Como eles podem ser setados depois, é interessante a gente já falar para quem está consumindo esse cara que ele pode estar nulo.

**[14:25]** Assim a gente evita NullPointers. Então Optional, Optional.ofNullable, a mesma coisa aqui para o getThumbNail, então Optional.ofNullable. ThumbNailHalf, então Optional.ofNullable. E aqui no getTrailer, Optional.ofNullable. E esse aqui já foi, beleza. E por último, em Video.getCategories, só que a gente vai fazer NewHashSet, beleza.

**[15:17]** E a gente vai fazer NewHashSet aqui também, getGenerals e NewHashSet aqui no getCastMembers, bacana. O getCategories, Generals e CastMembers a gente também pode mudar. A gente vai fazer o seguinte, Categories, diferente de Null, Collections.ModifiableSetCategories, 2.EmptyCollections.EmptySet. Por que? Porque dessa forma a gente consegue garantir que a gente não vai retornar Null para quem está pedindo e também não vamos retornar a nossa Collection modificável.

**[16:04]** Então assim a gente retorna um cara que ele não é mutável, a gente garante que ninguém vai modificar a nossa Collection de fora do nosso domínio. Uma proteção bem bacana que é importante ter, afinal a gente está tentando encapsular esse cara, encapsular a comportamento. Beleza, então pronto, já estamos aqui clonando esses dois caras, já temos a nova instância aqui. Agora a gente pode fazer o seguinte, que é o que faltou basicamente, fazer os sets, alguns sets importantes que a gente tem que levar em conta aqui.

**[16:50]** GetTitle, SetTitle, Final, Description, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final. SetBanner, SetThumbnail, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final, Final,

---

← [Inicio da modelagem da entidade de video](../m22-entidade-video/f330-m22-a03-inicio-da-modelagem-da-entidade-de-video.md) · [TDD das validações de video](../m22-entidade-video/f330-m22-a05-tdd-das-validacoes-de-video.md) →
