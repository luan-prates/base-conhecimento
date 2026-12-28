---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado Genre"
aula: 10
titulo: "Configurando os beans dos usecases de genre"
duracao: "03:02"
status: transcrita
conteudo_id: 12629
video_id: "a77603ae-b990-44ae-9fc2-c6f999a3248d"
temas: []
---

# Configurando os beans dos usecases de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado Genre](f334-m15-agregado-genre.md)

← [Criando o caso de uso de delete de genre](../m15-agregado-genre/f334-m15-a09-criando-o-caso-de-uso-de-delete-de-genre.md) · [Criando o schema do graphql e o genre gateway em memória](../m16-api-graphql-de-genre/f334-m16-a01-criando-o-schema-do-graphql-e-o-genre-gateway-em.md) →

## Transcrição

**[00:00]** Bom, com todos os nossos casos de use aqui funcionando, já vamos trazer aqui o private final genre gateway afinal vamos usar ele em todos os lugares vamos ver só como a gente fez a mesma coisa né, genreGated, genreGated, beleza, show de bola, e aí vamos trazer aqui então o saveGenreUseCaseTest, return new saveGenreUseCaseTest return new saveGenre useCaseTest e ele vai ter aqui o arroba bin vamos também ter o deleteGenre deleteGenre return new deleteGenre bin aqui e o listGenre return new listgenre use case test boa, então é isso, vamos executar nossa aplicação no perfil development Deixa eu só ver aqui, vamos mudar

**[01:48]** Vamos mudar aqui não, deixa eu só copiar para facilitar aqui Ou não, na verdade eu vou fazer o seguinte Vou editar aqui direto Editar direto a configuração para colocar o profile aqui Spring Profiles Active Development ok e aí vamos executar, só tem um único ponto é que a gente ainda não tem um Genua Gateway então a gente vai executar, ele vai falhar porque não tem um gateway ainda implementado e a gente já vai implementar aqui na próxima aula, no próximo capitulo na verdade é isso mesmo, ele até reclamou do castMember Acho que a gente não está...

**[02:48]** A gente não tem a implementação do castMember em memória do que até agora a gente tem Acho que na verdade foi só porque ele falhou primeiro, mas a gente vai corrigir isso aqui nas próximas aulas

---

← [Criando o caso de uso de delete de genre](../m15-agregado-genre/f334-m15-a09-criando-o-caso-de-uso-de-delete-de-genre.md) · [Criando o schema do graphql e o genre gateway em memória](../m16-api-graphql-de-genre/f334-m16-a01-criando-o-schema-do-graphql-e-o-genre-gateway-em.md) →
