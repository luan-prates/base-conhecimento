---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 4
titulo: "Criando a entidade jpa de image media"
duracao: "08:44"
status: transcrita
conteudo_id: 9655
video_id: "8c7b2030-9a9b-4241-b1c5-a6dfd1789871"
temas: []
---

# Criando a entidade jpa de image media

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Criando a entidade jpa de audio video media](../m24-infrastructure-de-video/f330-m24-a03-criando-a-entidade-jpa-de-audio-video-media.md) · [Criando a entidade e o relacionamento jpa de video category](../m24-infrastructure-de-video/f330-m24-a05-criando-a-entidade-e-o-relacionamento-jpa-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer agora a outra entidade do JPA que é a entidade de ImageMedia. Então bora lá, deixa eu expandir aqui o project, a gente já tem o áudio e o vídeo, agora vamos partir para a ImageMediaJPAEntity, aí show de bola. Então arroba table, arroba entity aqui, entity vai ser name JPA, ImageMedia e o nosso querido arroba table vai ser vídeos ImageMedia, aí show de bola, e o primeiro entity aqui.

**[00:56]** Primeiro atributo, string id, a gente vai usar o checksum do conteúdo aqui como identificador. Perfeito, agora private string name, então arroba column name é nullable falsa, agora além disso a gente precisa do nosso file path, então file path também não é nullable. Vamos precisar de um construtor vazio, vamos precisar de um construtor com todos os parâmetros aqui, final, quebradinha final, quebradinha final, aí show de bola.

**[02:01]** E agora a gente pode ir para os métodos, opa, para os métodos helpers, então vamos começar com factory method, ImageMediaJPAEntity.from final ImageMedia, media, return new ImageMedia, e aí media.checksum, media.name, media.location, aí perfeito, agora vamos fazer o outro que seria para converter para um ImageMedia, então toDomain return new ImageMedia.if, autos getters e setters, então vamos criar os getters e setters para tudo, getId, getName, getFilePath, aí show de bola, então do ponto de vista da nossa entidade é isso, agora vamos criar o relacionamento dela com o vídeo, beleza, então aqui a gente tem o áudio e o vídeo, vai ser basicamente a mesma coisa, vamos copiar aqui, e a diferença aqui vai ser ImageMediaJPAEntity, banner, bannerId, thumbnail, thumbnailId, thumbnailRaw, thumbnailRawId,

**[03:54]** aí, então é isso, agora a gente precisa colocar esses carinhas aqui no construtor, então é adicionar ao construtor cheio, adicionar ao construtor cheio, e adicionar ao construtor cheio, vamos quebrar uma linha aqui, final, final, final, aí show de bola, thumbnailId, bannerId, ok, agora aqui a gente vai preencher, então, AVIDEO.GETBANNER, é o banner primeiro, deixa eu ver, banner, thumbnail, thumbnailRaw, ponto map, ImageMediaJPAEntity, ponto front, ponto or else, e aí temos os outros, get thumbnail, get thumbnailRaw, bacana, agora, to aggregate, perfeito, então aqui, optional.of nullable, get, opa, faltou os getters e os setters também, vamos incluí-los lá embaixo, então, generateGetterSetter dos 3,

**[05:38]** bacana, get banner, ponto map, ImageMediaJPAEntity, ponto toDomain, or else, null, agora vamos fazer por thumbnail, get thumbnail, e aqui get thumbnailRaw, perfeito, e agora já está relacionado com essa nossa entidade. Uma coisa que vale a pena ressaltar aqui, tá pessoal, é que, eu não lembro quais as razões pelo qual eu optei dessa forma, não sei se a gente tinha acordado aqui com o pessoal que seria assim, mas uma dica que eu dou, na verdade, é fazer um mapeamento diferente, e eu vou gravar uma aula especial pra isso, que é basicamente, ao invés de mapear um a um, assim com join column, fazer usando a tabela pivô, por que é interessante fazer usando a tabela pivô? Porque com a tabela pivô, isso fica genérico, você vai mapear que o vídeo tem uma lista de imagens, e o vídeo tem uma lista de audio, vídeo, mídia, então, eu posso ter mais de um vídeo, posso ter mais de um trailer, mais de um banner, posso ter mais de um thumbnail, mais de um thumbnailRaw, é que, acho que na verdade foi por conta do propósito educacional, foi feito assim, mas poderiam ter vários,

**[07:23]** poderiam ser feitos de várias outras maneiras, e aí com a tabela pivô, fazendo esse relacionamento, depois a gente só teria que descobrir como pegar o ID do vídeo, o ID do trailer, o ID do banner, o ID do thumbnail e o ID do thumbnailRaw, na verdade, eu lembrei porque a gente fez assim, eu fiz assim porque no frontend estava assim, então já estava meio dessa forma, sem pensar muito num projeto que vai escalar e ter milhões de recursos, a ideia era ser simples e educacional, mas esse é um bom ponto, é importante vocês praticarem, fazendo de uma maneira diferente, depois eu gravo uma aula pra ensinar pra vocês, gravando com tabela pivô, que é basicamente como a gente já faz com entidade de categoria, que é entidade de gênero, usando a tabela pivô aí, pro relacionamento, e diferente do que vocês imaginam, um pequeno diferente, que a gente não precisa ter uma entidade específica pra mapear o ID, vídeo categoria, nesse caso poderia estar direto com o relacionamento, many-to-many, e não one-to-many, já é algo mais interessante, mas chega de divaneios, depois eu gravo uma aula prática ensinando pra vocês isso, e por hoje, por essa aula é só, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a entidade jpa de audio video media](../m24-infrastructure-de-video/f330-m24-a03-criando-a-entidade-jpa-de-audio-video-media.md) · [Criando a entidade e o relacionamento jpa de video category](../m24-infrastructure-de-video/f330-m24-a05-criando-a-entidade-e-o-relacionamento-jpa-de.md) →
