---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 28
titulo: "Implementando o método existsByIds do castmembergateway"
duracao: "03:19"
status: transcrita
conteudo_id: 10388
video_id: "20d302a7-4500-412b-b2a0-4f7983ed0b19"
temas: []
---

# Implementando o método existsByIds do castmembergateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Implementando o método existsByIds do genregateway](../m24-infrastructure-de-video/f330-m24-a27-implementando-o-metodo-existsbyids-do-genregateway.md) · [Introdução ao módulo](../m25-infrastructure-video-media-storage/f330-m25-a01-introducao-ao-modulo.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a implementação do ExistsById para o nosso CastMemberGateway, que a gente acabou também não fazendo, a gente acabou de fazer o do Genera, e aí vai faltar o do CastMember. Então, bora lá, vamos pular para o CastMemberGateway, ExistsById aqui, e ele tá lançando unsupported. Então vamos fazer igual a gente fez aqui, vamos passar pra lá, vamos mudar aqui os parâmetros, então agora é CastMembers, aqui é CastMemberId, aqui também, e aqui é CastMemberRepository, o qual não existe, e a gente vai trazer aqui com base no do Genera.

**[00:56]** Então, muito parecido, vamos apagar o do Genera, não precisamos mais, vamos colar esse aqui, e aqui vamos colocar C, C, C, e aqui basicamente CastMember. Vamos lá na entidade JPA, então aqui já tá bonitinho, beleza. Ok, então tá implementado o método, tá implementado aqui também, agora vamos copiar esse teste aqui, e aí a gente passa lá para o CastMemberMySQLGateway, aqui ó, MySQLGatewayTest. Então, vamos fazer Given, when calls delete, vamos trazer pra cá. Então, Given to CastMembers, and when it persists, when calls delete, the return persists. Beleza. Vamos aqui ó, gera uma instância do CastMember, uma instância válida, Given, a member, pegar no id aqui, beleza, CastMemberRepository, CastMember, CastMemberJPAEntity.from isso aqui, e aí CastMemberRepository, CastMemberId, e o expectedId, que é o emember.getId. Required, ah, ele tá, ele tá demandando uma list, ah, beleza, porque eu coloquei no CastMemberGateway. Agora sim, e aqui é ActualMember. Colar,

**[02:48]** colar. Perfeito. Então, vamos executar o nosso teste. Excelente. Então, nosso teste passou com sucesso, os dois métodos de get implementado, né, de xsvide implementado. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método existsByIds do genregateway](../m24-infrastructure-de-video/f330-m24-a27-implementando-o-metodo-existsbyids-do-genregateway.md) · [Introdução ao módulo](../m25-infrastructure-video-media-storage/f330-m25-a01-introducao-ao-modulo.md) →
