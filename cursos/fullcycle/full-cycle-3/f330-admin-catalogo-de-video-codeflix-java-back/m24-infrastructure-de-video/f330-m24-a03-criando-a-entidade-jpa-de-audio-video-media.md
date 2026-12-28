---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 3
titulo: "Criando a entidade jpa de audio video media"
duracao: "11:47"
status: transcrita
conteudo_id: 9654
video_id: "9b7a4c4b-2cba-409b-8f51-2be93c9591d9"
temas: []
---

# Criando a entidade jpa de audio video media

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Criando a entidade jpa de video](../m24-infrastructure-de-video/f330-m24-a02-criando-a-entidade-jpa-de-video.md) · [Criando a entidade jpa de image media](../m24-infrastructure-de-video/f330-m24-a04-criando-a-entidade-jpa-de-image-media.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer agora, cobrir a entidade AudioVideoMedia, né, vamos dar uma olhadinha nela, AudioVideoMedia, cinco atributos principais, né, checksum, name, raw location e encoded location e o status e aparentemente todos são obrigatórios, bacana, então, bora lá. Vamos abrir aqui, né, dentro do Persistence ainda, agora a gente vai criar uma nova classe que é AudioMediaVideoJPAEntity, ficou comprido, né, poderia ser só JPA ou só FinalEntity, depois a gente faz um módulo refatorando alguns nomes que merecem uma atenção melhor.

**[00:55]** Vamos lá, class, famosinho, né, table, name, videos, video, media, né, escolhemos esse nome aqui, na verdade, porque é interessante que fique claro que esse relacionamento, essa entidade em si, ela pertence à entidade de vídeos, né, da nossa infraestrutura de vídeo, não é muito para ser reutilizada para outras entidades que venham a existir por aí. Então, videos, video, media e o entity, name, audio, media, video, show de bola, então vamos lá, private, o id, né, a gente já aprendeu isso na última aula, id, javax persistence, private, string name, vamos primeiro colocar todas as propriedades, depois a gente vem colocando o querido column, então, file path, a gente vai ter agora o encoded path e o status, então, audio, video, media, ponto, cadê aqui, ah não, tem um media status, media status

**[02:36]** está fora, status, eu acho que escrevi errado aqui o nome, vamos lá, vamos renomear, é, na verdade, audio, video, media, JPEntity, perfeito, tinha um typo, vamos lá, então agora, column, name, name e nullable false, column, name, file path, nullable false, encoded path e status, nenhum deles podem ser nulos, e lembrando que o status é um enum, então ele precisa do enumerated string, bacana, a gente vai precisar de um construtor vazio e um construtor cheio de atributos, construtor select none, aí, vamos fazer aquele mesmo truque de quebrar a linha aqui, quebrar a linha, vamos quebrar uma linha aqui também pra ficar cada um na sua linha, e aqui a gente anota com final, aí, perfeito, agora a gente vai criar aqui o nosso factory method, né, pra converter um audio, video, media para um audio, video, media, JPEntity, audio, video, media, JPEntity, pronto, from, final,

**[04:20]** audio, video, media, audio, video, ou só media, return new audio, video, media, JPEntity, media, ponto, aqui a gente vai receber, vamos usar o checksum como um id, media.name, media.raw location, media.encoded location e media.status, o checksum é verdade, então aqui a gente tá marcando como o id, mas ele é uma string, né, ele é um checksum, e não o id, perfeito, agora a gente vai criar o método que converte a nossa JPEntity num, neste nosso valet object, então toValet, vamos usar toDomain, faz mais sentido, os outros está escrito toAggregate, mas poderiam ser todos toDomain também, que daí fica um nome mais unificado, né, na verdade é with, e aí get, opa, faltou os getters e os setters, né, então vamos criar aqui embaixo, getters e setters para tudo, agora sim, getId, getName, getFilePath, getEncoded, getStatus, e aí, perfeito, show de bola.

**[06:03]** Agora que a gente tem a nossa entidade de áudio, vídeo, mídia, a gente pode voltar lá na entidade de áudio e vídeo, e fazer um relacionamento entre elas, né, a gente precisa de dois caras que são áudio e vídeo, que é o trailer e o banner, né, então vamos lá, private, áudio, vídeo, mídia, JPEntity, e a gente tem o próprio vídeo, o trailer e o banner, eu tinha falado, né, o trailer e o vídeo, e o banner, né, temos esses dois caras. Nós vamos colocar de anotação neles aqui, arroba, one, two, one, cascade, all, vamos colocar FetchType, eager, né, porque normalmente quando a gente vai buscar o vídeo, a gente já vai buscar todo o vídeo dele, como o trailer, a gente já busca todos os recursos, vamos também colocar aqui OrphanRemovalTrue, que é caso a gente faça uma deleção da entidade do vídeo, a gente também quer que faça a deleção dessa row pertinente na tabela de áudio, vídeo e mídia. Além disso, vamos usar um JoinColumn, né, então name, videoId, o JoinColumn é só pra falar que o relacionamento da entidade aqui de vídeo com a do áudio e mídia não vai ser através de uma tabela pivô, ou através de uma propriedade dentro do áudio, vídeo e mídia, e sim

**[07:46]** através da própria propriedade da própria entidade de vídeo, né, que a gente vai ter uma coluna a mais chamada VideoId. Beleza, a mesma coisa aqui pra baixo, só que a coluna a mais é TrailerId. Show de bola. Tem um detalhe aqui que é importante, que é o seguinte, essa é uma maneira de ser feita, tá pessoal, é uma das maneiras. Existe também a outra maneira, onde a gente faz essa tabela pivô e deixa a tabela de áudio e vídeo genérica, e a tabela de vídeo também genérica, né, o relacionamento que seria de muitos pra muitos através da tabela pivô, igual a gente faz com todos os relacionamentos de categoria, gênero, da mesma forma. Existe também uma outra possibilidade de fazer todo esse mapeamento dentro da áudio, vídeo e mídia, né, e aí ter lá o JoinColumn, mas também não é efetivo.

**[08:41]** E uma outra ideia seria fazer desta forma, mas ao invés de ter esse cara em uma única tabela, né, ter uma outra tabela que seria VideoResources, que nessa VideoResources tem o mapeamento para os recursos e também para os relacionamentos de categorias, gêneros, castmembers e afins, né. São várias maneiras de serem mapeadas, no caso a gente está usando essa abordagem aqui, mas fiquem à vontade para testar outras abordagens. E bom, já colocamos aqui o mapeamento, agora a gente precisa, né, adicionar essas propriedades, AddConstructor, vamos adicionar só no de baixo, na verdade, Refactor, aí, e vamos adicionar esse cara aqui também no Constructor, que está cheio de parâmetros aqui também. Beleza, agora a gente precisa colocar aqui esse cara, que seria AVIDEO.GET VIDEO.ORELSE NULL e AVIDEO.GET TRAILER.ORELSE NULL, e a gente precisa pôr um MAP AudioVideoJPageEntry.from aqui, né, para mapear o áudio e o vídeo para o JPageEntry, e agora sim a gente consegue persistir.

**[10:22]** O Cadê Trailer e o Vídeo aqui a gente também já consegue obter, né. Acho que a gente não criou o Getter e o Setter, vamos criar o Getter e o Setter para eles, que faltou, opa, coloquei no lugar errado, vamos cortar ele aqui e colocar lá embaixo, beleza, então agora vamos voltar aqui e a gente já consegue setar, né, então GET TRAILER.TODOMAIN, só que tem um detalhe, né, esse trailer aqui ele pode ser nulo, então OPTIONAL, vamos converter ele, OPTIONAL OF NULLABLE.MAP TO DOMAIN.ORELSE NULL, sem segredo aqui, se for presente ele mapeia, se não, coloca nulo, é a mesma coisa que para o GetVideo, né, perfeito, então já estamos setando esses dois caras, já temos o Getter e o Setter, já temos aqui o Setter não está sendo usado, ok, já temos aqui neste nosso construtor, construtor vazio, então é isso galera, o relacionamento está feito, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a entidade jpa de video](../m24-infrastructure-de-video/f330-m24-a02-criando-a-entidade-jpa-de-video.md) · [Criando a entidade jpa de image media](../m24-infrastructure-de-video/f330-m24-a04-criando-a-entidade-jpa-de-image-media.md) →
