---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 7
titulo: "Criando a entidade e o relacionamento jpa de video castmember"
duracao: "07:18"
status: transcrita
conteudo_id: 9658
video_id: "dff53e52-0ac3-4717-8d29-b2043cce4186"
temas: []
---

# Criando a entidade e o relacionamento jpa de video castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Criando a entidade e o relacionamento jpa de video genre](../m24-infrastructure-de-video/f330-m24-a06-criando-a-entidade-e-o-relacionamento-jpa-de.md) · [Criando o jpa repository de video](../m24-infrastructure-de-video/f330-m24-a08-criando-o-jpa-repository-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e nesta aula vamos criar o relacionamento que falta, que é o relacionamento de vídeo com Cast Members. Então bora lá, vamos expandir aqui, agora da mesma forma que fizemos para a categoria, da mesma forma que fizemos para a gênero, a gente vai fazer para o Cast Member. Então vídeoCastMemberId, esse cara é um Embed Table, este cara ele implementa Serializable e ele tem String uuid, vídeoID, private uuid, CastMemberId, arrobaColumn com o name vídeoID, e arrobaColumn, CastMemberId, inulable false.

**[01:06]** Este cara, assim como os demais, ele vai precisar aqui de um construtor vazio, vai precisar de um construtor completo e privado apenas para construção, através do FactoryMethod public static, vídeoCastMemberId, from final uuid, vídeoID, final uuid, CastMemberId, return new vídeoID, passando esses dois carinhas aqui.

**[01:54]** Beleza, a gente vai precisar aqui dos getters e setters, vamos precisar do equals e hashCode, e é isso, tá feito o nosso vídeoCastMemberId, show de bola, agora a gente vai para o nosso vídeoCastMemberJPAEntity, perfeito, vamos colapsar esse cara aqui para a gente focar no centro da tela, private vídeoCastMemberId, EmbeddedId, ele é um arrobaTable que tem um nome que é vídeosCastMembers, e ele tem um arrobaEntity que tem um nome que é vídeoCastMember, perfeito, então embedamos o ID e agora vamos trazer o vídeoJPAEntity, esse cara mapsId pela propriedade vídeoId que foi embedada e é um ManageOne cujo fetchType é lazy.

**[03:23]** Bom, construtorzinho público, vazio, construtorzinho completo, cheio, privado, final e final aqui também, e aí vamos criar o static, o nosso FactoryMethod, vídeoCastMemberJPAEntity.from final vídeoJPAEntity e finalCastMemberId, legal, return new vídeoCastMemberJPAEntity passando vídeoCastMemberId from entity.getId e uuId.fromCastMember.value e também depois a entidade, beleza, instanciamos corretamente, a gente vai precisar dos getters e setters e vamos precisar aqui do equals e hashCode, aí perfeito, então tá implementado, bora lá na nossa entidade principal pra implementar o relacionamento, então vamos copiar e colar esse cara aqui, castMembers, vídeoCastMemberJPAEntity,

**[05:05]** vamos aqui instanciar esse cara, castMembers, castMembers, e aqui a mesma coisa, getCastMembers, getCastMember, vamos criar aqui, primeiro vamos adicionar o getter e o setter lá embaixo, a gente sabe que a gente vai precisar, legal, agora vamos colocar ele aqui e a gente já termina lá em cima, getCastMembersString, castMemberId, getCastMemberId, tira esse cara e agora a gente vai fazer o addCastMember aqui embaixo, recebendo um castMemberId e gerando um vídeoCastMember, castMemberJPAEntity para os castMembers, show de bola, bom, vamos revisar aqui então, colocamos o mapeamento, castMembers, é um set com o vídeoCastMemberJPAEntity, inicializamos aqui o castMember, esse cara aqui, a sinalização não poderia nem existir na verdade, o próprio Hibernate já vai setar a bag de set correta aqui pra gente, no private, ok, tá inicializando ele como 3 mesmo, porque a gente vai usar o private a partir do factory method,

**[06:48]** e a gente usa sempre com o add aqui, porque o add faz o vínculo da entidade com o castMemberId que ele tá passando, e é isso, o toAggregate também já tá completinho aqui, instanciando o castMember e setando os castMemberIds corretamente, show de bola. Bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a entidade e o relacionamento jpa de video genre](../m24-infrastructure-de-video/f330-m24-a06-criando-a-entidade-e-o-relacionamento-jpa-de.md) · [Criando o jpa repository de video](../m24-infrastructure-de-video/f330-m24-a08-criando-o-jpa-repository-de-video.md) →
