---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 51
titulo: "Recapitulando"
duracao: "02:25"
status: transcrita
conteudo_id: 8675
video_id: "a6114f01-7d15-4c7a-b1a3-2c1ed95361d4"
temas: []
---

# Recapitulando

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste da ordenação do ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a50-teste-da-ordenacao-do-listgenres.md) · [Introdução ao capítulo](../m10-genres-api-interface-adapters/f336-m10-a01-introducao-ao-capitulo.md) →

## Transcrição

**[00:00]** Opa! Pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Essa aula aqui é só pra gente recapitular o que a gente fez nesse capítulo, né? O capítulo 8 aí do nosso módulo, do catálogo de vídeos, né? O admin do catálogo de vídeos, o back-end do .NET. Bom, nesse capítulo, se a gente lembrar aí, a gente trabalhou ali no repositório, né? O nosso general repository, que ele trouxe aí algumas novidades frente ao categório de repositório que a gente já tinha feito, né? Que foi a questão dos relacionamentos, né? E como a gente trabalha com a nossa agregação relacionando através de IDs, então, a gente teve bastante pontos aí que foram novidades, né? Esses relacionamentos através dos IDs. Beleza? Foi isso aí também. Também, o que mais a gente viu aí de legal? A gente depois partiu para os nossos use cases ali, né?

**[00:47]** Na verdade, a gente já fez o use case no capítulo passado, mas nesse capítulo a gente partiu para os testes, né? Tanto os testes de integração do nosso general repository quanto os testes de integração dos nossos use cases. A gente partiu refazendo ali. Aí, a gente chegou naquele ponto onde a gente precisava retornar um nome também, né? Da nossa categoria relacionada. Então, a gente acabou fazendo ali um refactoring também. E aquela maneira, se a gente seguir o que o Val Vernon prega no livro ali de realmente somente referenciar agregações, né? Fazer a referência entre elas apenas por ID, não tem muito como fugir de fazer daquela maneira, né? Se a gente estiver trabalhando com referência direta entre agregações, aí a gente pode até fazer direto ali no inner join ou direto pelo entity framework, dar um include ali e já incluir o outro agregado.

**[01:34]** Mas, de maneira geral, fica mais organizado, mais fácil delimitar os nossos agregados ali. Bom, agregação é uma maneira de delimitar o domínio de um agregado ali. Fica mais fácil através do ID, como a gente fez mesmo. Beleza? E, bom, aí a gente fez os testes também. Tanto os testes integrados do nosso repositório quanto os testes integrados do nosso use case. Também foi bem legal. E, enfim, foi o que a gente fez aí. A principal novidade foi essa questão do racionamento através do ID. Foi bem legal de fazer. Espero que vocês tenham gostado também. E, nos próximos capítulos, a gente vai indo para os próximos agregados, indo para as próximas agregações ali. Vai ter a parte do próprio vídeo, vai ser muito legal. Daqui a pouco a gente vai entrar nos cache members também. Então, bom, vamos que vamos aí.

**[02:20]** Espero que vocês estejam curtindo assim como eu estou curtindo. E até a próxima aula. Valeu. Abraço.

---

← [Teste da ordenação do ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a50-teste-da-ordenacao-do-listgenres.md) · [Introdução ao capítulo](../m10-genres-api-interface-adapters/f336-m10-a01-introducao-ao-capitulo.md) →
