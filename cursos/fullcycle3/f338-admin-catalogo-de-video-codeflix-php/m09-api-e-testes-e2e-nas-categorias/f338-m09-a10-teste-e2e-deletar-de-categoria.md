---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API e testes e2e nas categorias"
aula: 10
titulo: "Teste e2e deletar de categoria"
duracao: "03:33"
status: transcrita
conteudo_id: 7862
video_id: "7cfd396f-427a-4dab-9b64-60f209fd775e"
temas: []
---

# Teste e2e deletar de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API e testes e2e nas categorias](f338-m09-api-e-testes-e2e-nas-categorias.md)

← [Teste e2e atualização de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a09-teste-e2e-atualizacao-de-categoria.md) · [Teste e2e validar quantidade retornos api](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a11-teste-e2e-validar-quantidade-retornos-api.md) →

## Transcrição

**[00:00]** Agora, então, nós vamos fazer o nosso teste de delete, dar uma categoria, nosso teste de end-to-end, para verificar como está o comportamento desse nosso endpoint. Ok. Então, vamos aqui fazer o nosso teste, para verificar. Abrei aqui o nosso teste end-to-end, a nossa categoria API test. Primeira coisa, eu vou testar se está retornando 404, quando eu passo um ID de uma categoria em válido, ponto extremamente importante. A reacção aqui vai ser do tipo delete JSON, para o nosso end-point.

**[00:49]** E eu vou passar um fake válido, ou seja, um fake ID, de uma categoria que não existe. Logo, esse return aqui tem que ser do tipo 404, mod found. Então faço um response, acerto status, e tem que ser do tipo HTTP mod found, perfeito. Ctrl Alt R, beleza.

**[01:38]** Duplico esse cara, e agora eu vou passar uma categoria que somente existe. Então, para isso, eu tenho que persistir uma categoria no banco, através de uma vector. Então a gente tem aqui uma categoria que realmente existe, eu vou escapar essa categoria, e aqui tem que ser um no-content, quando deleta, no-content, então 204, Ctrl Alt R, passou certinho. Mais fácil que tudo. Agora, o que a gente tem que fazer?

**[02:24]** Interessante, verificar se realmente fez o nosso software delete, e o Larvel tem teste para isso. Específico do Larvel, ele vem em cima do próprio PHP, então eu faço um dist, database, dist, asset, database, atualidade é o asset, soft-delete, soft-deleted, então aqui basta simplesmente passar tabela, categoria, e aqui eu passo o ID do registro, para verificar se realmente removeu o registro, cujo ID é esse daqui, que a gente tem no banco. Se ele removeu, removeu a nível de software, então eu falo seja coluna ID, seja igual a categoria ID, então estou verificando se realmente removeu este cara, Ctrl Alt R, e realmente removeu a nível de software, ele está lá no banco, mas a coluna dele foi preenchida com o timestamp atual, então com isso, a gente encerrou esse teste também.

**[03:29]** Então é isso aí, e bora para a nossa próxima aula.

---

← [Teste e2e atualização de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a09-teste-e2e-atualizacao-de-categoria.md) · [Teste e2e validar quantidade retornos api](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a11-teste-e2e-validar-quantidade-retornos-api.md) →
