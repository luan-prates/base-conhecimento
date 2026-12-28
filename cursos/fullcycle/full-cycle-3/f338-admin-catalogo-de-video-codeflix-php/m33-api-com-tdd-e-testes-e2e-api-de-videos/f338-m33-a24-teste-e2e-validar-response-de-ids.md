---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 24
titulo: "Teste e2e validar response de ids"
duracao: "04:19"
status: transcrita
conteudo_id: 9216
video_id: "b13d7674-8bdf-4447-a6c3-17898f13a46f"
temas: []
---

# Teste e2e validar response de ids

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste e2e enviar ids válidos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a23-teste-e2e-enviar-ids-validos.md) · [Corrigir paginação com relacionamentos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a25-corrigir-paginacao-com-relacionamentos.md) →

## Transcrição

**[00:00]** Em relação a esses IDs que a gente passa aqui, ou seja, as categorias, gêneros e que as membros do vídeo, eu posso verificar, não só posso, mas eu devo verificar se esses valores que ele me retorna também nesse response JSON, eles batem com os valores que eu enviei. Por exemplo, mandei 3 categorias pra lá, será que ele realmente cadastrou as 3 categorias que eu espero? A gente já tem outros testes que garantem isso, mas aqui no teste a gente achou também interessante verificar se realmente retornou isso, porque talvez nesse processo, ou seja, em todo esse loop que acontece, pode ser que esses dados foram violados de alguma forma, tem algum bug perdido por aí, então, o que é que eu vou fazer? Vou usar as novas acerções pra verificar isso também, então eu vou fazer aqui um this, acerte equals, então equals, o que é que é esperado?

**[00:46]** Eu vou pegar os nossos categorias IDs, então é o que eu espero que tenha isso, e agora que eu pego o nosso response, JSON, eu vou verificar se dentro de data, nossos categorias, se vai ser categorias mesmo que eu vou retornar, será que nosso response aqui não tem ainda os categorias, ou seja, não está retornando esses valores ainda, cadê o nosso resource? Então veja, não está retornando categorias, genders, etc, então eu vou retornar esses valores, então eu espero que retorne o categorias, vou usar a mesma verificação para genders, vamos esperar que retorne o nosso genders, e por último eu quero que retorne também nossos castmembers, aí diz, dentro de castmembers, então agora vem aqui o nosso resource e retorna esses valores também, então eu vou retornar as categorias, eu só vou verificar que o nosso DTO de saída, do useCase, verificar se ele realmente retorna isso, é importante a gente verificar aqui para evitar erros, categorias, genders e castmembers, perfeito, então se não tiver nada já retorna um array vazio, que é o que eu preciso, vamos fazer o nosso resource, não precisa nem fazer um safe operator, então faço categorias, genders, e por último eu retorno nossos castmembers, que vai retornar nesse padrão, faz mais sentido.

**[02:31]** Vamos verificar se deu certo, CTRL ALT R, passou, CTRL ALT F para rodar todos os testes do arquivo, já está dando um outro erro, ou seja, aquilo que a gente acabou de resolver deu certo, mas agora tem um outro erro, vou voltar aqui para cima e a gente vai ver o que é esse erro, é o nosso pagination, o teste pagination full, na página 2 ele deu bug, mas interessante porque o nosso store funcionou, mas esse aqui quebrou, CTRL ALT F, CTRL ALT R, quebrou e quebrou bonito, embora a única coisa que a gente fez foi mudar o nosso response, é porque ele não está encontrando categorias, porque lá no nosso pagination a gente não retorna as categorias, então é por isso, veja que a gente acabou de pegar um bug, não um bug, mas algo que faltou retornar, então uma coisa levou a outra, porque a gente está utilizando o nosso resource, a gente está utilizando esses valores, mas no pagination a gente não passou isso, então mesmo que tenha categorias, mesmo que tenha gêneros

**[04:11]** etc, a gente não utilizou esses dados aqui, então não está certo, não está ok, faltam essas informações, então na próxima aula a gente corrigir isso.

---

← [Teste e2e enviar ids válidos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a23-teste-e2e-enviar-ids-validos.md) · [Corrigir paginação com relacionamentos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a25-corrigir-paginacao-com-relacionamentos.md) →
