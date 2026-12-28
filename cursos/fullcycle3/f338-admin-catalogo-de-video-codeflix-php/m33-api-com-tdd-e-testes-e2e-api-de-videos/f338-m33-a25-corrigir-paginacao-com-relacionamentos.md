---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 25
titulo: "Corrigir paginação com relacionamentos"
duracao: "07:05"
status: transcrita
conteudo_id: 9217
video_id: "defbb383-64eb-4980-b828-15e035b69f26"
temas: []
---

# Corrigir paginação com relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste e2e validar response de ids](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a24-teste-e2e-validar-response-de-ids.md) · [Teste e2e update de video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a26-teste-e2e-update-de-video.md) →

## Transcrição

**[00:00]** então agora a gente acolheu justamente aquele bugzinho, o bugzinho que tem aqui no nosso pagination, por que? vamos ver aqui no nosso vídeo API test, vamos rodar aqui o nosso pagination só pra gente ver, dou um ctrl alt r e veja que ele tá falhando bonito aqui, ou seja, a gente fez uma implementação que quebrou algo que já estava funcionando, por que? porque a gente tá tentando retornar as categorias, genders e castmembers, porém esses valores a gente não tem aqui, por que que a gente não tem? vou vir aqui no nosso vídeo controller, vamos ver onde tá o nosso pagination, deixa eu dar um debug nesse nosso response, só pra gente ver o que nós temos aqui ctrl, vou rodar aqui o teste novo só pra gente ver, alt r, e veja nós temos os itens no caso rodou o primeiro teste ali, a gente não conseguiu ver os dados em si o test lite da bug também funcionaria pra gente aqui, mas enfim, não tá tudo dando certo por que? aqui a gente espera esses valores, porém esse editor de saída do nosso vídeo controller não retornou isso, então se a gente olhar aqui no nosso use case, nesse use case aqui de output, a gente não retorna esses valores, então veja, nós não temos essas informações, por que que a gente não tem essas informações?

**[01:17]** por que que no itens, a gente não retornou isso? então pra gente conseguir só debugar aqui pra mostrar o que que tá acontecendo, o que que eu vou fazer? eu vou vir aqui nos nossos testes de novo e o nosso primeiro teste, que é esse daqui, eu vou comentar esse cara aqui, ctrl c, e eu vou testar agora esse aqui, que é o que realmente tá dando erro, então volta aqui, no teste em si, se eu for lá no provider ctrl alt r, vai faltar o db lá de novo né, eu vou dar o db aqui no nosso response, o response do use case só pra gente ver o que que vem do use case, baixar onde tá o bug, não bug, mas é algo que faltou implementar ó, veja aqui ó, ele me retorna todas as informações, mas perceba que a gente não tem aquelas informações que são extremamente importantes, que no caso as categorias, genders e cast members, então veja que faltou isso e, o problema disso aqui não tá no nosso use case, porque o use case não tem nada a ver com isso, mas em si quem tem que devolver essas informações, ou seja, essas ids, essas informações relacionadas ao vídeo é justamente o nosso repositório, vamos lá no nosso repositório e vamos ver o que que a gente fez nele aqui ó, o link de app, link de repositório, e-look print, link de repositório, e onde a gente tá fazendo o nosso return aqui, vou baixar aqui o nosso paginate, aqui é o paginate, beleza, a gente retornou as informações aqui mas faltou também, além dessas informações, os outros relacionamentos, como pessoas em categorias faltou cast members, e faltou também o genders, e esses valores aqui ó, se olhar no nosso model visual, no model

**[03:12]** na identidade, a gente tem essas informações, categorias, genders e cast members, faltou retornar esses relacionamentos também, faltou retornar isso, beleza, então estou retornando as informações, vou manter o nosso debug aqui ctrl alt r de novo, só pra gente ver o que que tem agora, não tem nada relacionado, beleza, mas veja que agora a gente tem os valores aqui ó, categorias, cast members e genders, por que não tem nada relacionado? Porque quando a gente tirou esses valores fakes, a gente não gerou com nenhum relacionamento, mas já tá retornando, o que que eu vou fazer agora? a gente já viu que ele resolveu o bug, simplesmente incluindo aqui no xarray, vem aqui no nosso video controller, removo o nosso debug, bota aqui o nosso teste, vou remover esse provider aqui, ou seja, esse window provider, removo os comentários do nosso teste e bota aqui o nosso test change, bota de novo, continua falhando, vamos ver por que, cast members, no nome aqui foi errado, não que no controle vamos ver aqui, cast members, e agora é lá no nosso resource, video resource, cast members, se eu conferir aqui no model, seu nome vai ser cast members mesmo, cast members, beleza, cadê aquele debug que a gente tinha feito antes, acho que não vai aparecer aqui, vou soltar para a gente só para ver o que é o response, não tem, vou dar um render aqui de novo no nosso controller, o video controller tem muita coisa aberta

**[04:57]** vídeo controller, vou rodar aqui o teste de novo, o primeiro obviamente está ok, vou comentar esse cara aqui de novo, ctrl c, ctrl alt r cast members, beleza, não tem problema, quer retornar exatamente como estava o relacionamento, cast members, assim, tudo questão de nomenclatura de nome removo nosso debug no controller, bota aqui, bota esse teste de novo, passou com sucesso, link nosso provider, retiro aqui os comentários do teste o teste empty, vou rodar todos os testes no arquivo, vamos ver, ctrl alt f, opa, tem uma falha, cast members, para evitar esse erro aqui, deixa eu ver qual que está dando erro deixa eu ver aqui, vou mover para cima para a gente ver direitinho, porque lá no nosso create video não está retornando cast member, então faltou essa informação também então veja, a gente pegou outro bug agora, esse teste aqui, veja, esse aqui passou, só que aqui no nosso, veja que a gente tem dois videos diferentes utilizando o mesmo resource, então para cá, um eu vou mandar com cast member dessa forma, e o outro eu vou mandar com cast member assim, então faço disso, cast members

**[06:43]** ou mandar com arre vazio, para evitar qualquer tipo de problema, mas eu sei que é assim, que é para o nosso cognitio, e assim para o nosso create, então veja, os dois são editivos diferentes e cada um mandando o seu padrão, e a gente tem que se virar com isso, então rodo de novo, ctrl alt f, agora acredito que sim, realmente vai passar todos, e passou agora passou efetivamente todos os nossos testes

---

← [Teste e2e validar response de ids](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a24-teste-e2e-validar-response-de-ids.md) · [Teste e2e update de video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a26-teste-e2e-update-de-video.md) →
