---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado video"
aula: 8
titulo: "Configurando os beans dos usecases de video"
duracao: "02:12"
status: transcrita
conteudo_id: 12657
video_id: "f53270d9-fae6-41e8-85d8-cf4fbea58c91"
temas: []
---

# Configurando os beans dos usecases de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado video](f334-m19-agregado-video.md)

← [TDD e implementação do caso de uso de delete de video](../m19-agregado-video/f334-m19-a07-tdd-e-implementacao-do-caso-de-uso-de-delete-de.md) · [Enriquecendo output do caso de uso de listagem de video](../m19-agregado-video/f334-m19-a09-enriquecendo-output-do-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Bom, com todos os nossos casos de uso pronto aqui, disponíveis, a gente já pode ir lá e configurar eles, né, para utilizar muito em breve aqui no nosso Infrastructure. Vamos lá no Configuration, Use Cases, vamos criar um vídeo, Use Cases Config, ele tem o arroba configuration com o proxy enabled false vamos injetar aqui o vídeo gateway filiar o construtor final object.requires no nulo e aí vamos lá, então a gente vai precisar do save video use case a gente vai precisar do delete video use case e também vamos precisar do listVideoUseCase aqui. A gente não fez o get de vídeo por id, né? Acho que não vai precisar... Até me lembrei de uma parada que no list ficou faltando coisa aqui então a gente já modifica isso na próxima aula, vamos focar aqui em só configurar os nossos bins então, return new list video use case, opa, video gateway, e return new save video,

**[01:52]** bin, bin, bin aqui. Então, beleza, nossos casos de uso, todos eles já estão aqui configurados bonitinhos, prontos para serem utilizados. Até já.

---

← [TDD e implementação do caso de uso de delete de video](../m19-agregado-video/f334-m19-a07-tdd-e-implementacao-do-caso-de-uso-de-delete-de.md) · [Enriquecendo output do caso de uso de listagem de video](../m19-agregado-video/f334-m19-a09-enriquecendo-output-do-caso-de-uso-de-listagem-de.md) →
