---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 4
titulo: "Testes e2e e implementar controller de listagem de vídeos"
duracao: "02:59"
status: transcrita
conteudo_id: 9062
video_id: "a8c6c4de-1af1-45aa-9feb-d178717dfe86"
temas: []
---

# Testes e2e e implementar controller de listagem de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste e2e com tdd etapas red green e refactoring](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a03-teste-e2e-com-tdd-etapas-red-green-e-refactoring.md) · [Testes e2e e implementar paginação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a05-testes-e2e-e-implementar-paginacao.md) →

## Transcrição

**[00:00]** Agora no processo de refactor aqui do nosso controller, onde a gente vai efetivamente implementar ele o que que eu vou fazer? Este método index 5 poderia fazer tudo do zero, mas eu vou aproveitar aqui do nosso, de algum outro por exemplo do general, castmember, que está mais completo vem aqui no próprio método index e copio este nosso método index aqui replace aqui e agora então a gente vai começar a trabalhar nele então aqui eu injeto o request, beleza agora aqui eu injeto o nosso use case que eu vou utilizar neste método aqui que é justamente o nosso list list video use case as list videos use case aqui o método exec por o nosso use case lá, a gente passa no método exec um DTO de entrada, que é justamente eu vou abrir aqui para não ter erro, para a gente não confundir então paginate input video DTO importa este cara, beleza aqui o nome deste parâmetro é total page é o per page será que é per page mesmo?

**[01:21]** é o total per page deixou diferente? então definimos o nosso use case certinho a gente já tem a responsa dele dentro do nosso resource, que vai ser o nosso video resource será que é o nosso video resource? oj, abriu o terminal aqui php, artisan, make.resource video resource resource criado importa o nosso resource passa as informações para ele este é o responso simples, sei que ele vai ser desta forma porque a gente tem lá o repositório que lida com este use case ele retorna a interface para garantir que sempre vai ter estes valores aqui, então estou tranquilo em relação a isto mesmo não existir outra lida com isto vamos abrir aqui o nosso resource não sei se preciso mudar alguma coisa nele e aqui a gente faz o retorno do array vou verificar como ficou aqui beleza vamos rodar o nosso teste para ver se está quebrando alguma coisa ctrl alt f, o intervalo volta ao normal, perfeito nosso empty passando certinho porém agora que o nosso controller nossa etapa de refactor não quebrou poderia ter quebrado os testes a gente passaria para a nossa etapa red onde quebraria os testes, a gente depois faria passar para depois refatorar e assim por diante mas ainda tem muito processo de refatoração aqui que a gente vai lidar neste nosso controller é isso aí e bora para a nossa próxima aula

---

← [Teste e2e com tdd etapas red green e refactoring](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a03-teste-e2e-com-tdd-etapas-red-green-e-refactoring.md) · [Testes e2e e implementar paginação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a05-testes-e2e-e-implementar-paginacao.md) →
