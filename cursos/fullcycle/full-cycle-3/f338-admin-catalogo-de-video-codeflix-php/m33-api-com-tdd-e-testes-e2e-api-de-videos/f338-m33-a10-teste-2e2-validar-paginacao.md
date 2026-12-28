---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 10
titulo: "Teste 2e2 validar paginação"
duracao: "02:03"
status: transcrita
conteudo_id: 9153
video_id: "7bea5ebb-3276-41bc-b68a-b39692ca6a4f"
temas: []
---

# Teste 2e2 validar paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Usar data provider para testar vários cenários diferentes](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a09-usar-data-provider-para-testar-varios-cenarios.md) · [Teste 2e2 validar itens por página e ordenação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a11-teste-2e2-validar-itens-por-pagina-e-ordenacao.md) →

## Transcrição

**[00:00]** O que a gente tem que fazer agora? Nós já temos nosso provider, agora nós podemos testar compaginação. Por exemplo, vou fazer um erro de propósito, então vou vir aqui e fazer um novo teste. Teste aqui, outro exemplo, teste de... Posso usar até esse teste aqui mesmo. TestPageTool. Então, o total de itens por... vou mandar criar 20 itens. A CurrentPage vai ter 10 registros, porque eu vou falar que o total de itens por página vai ser 10. Vou deixar 15, para não mudar. Vou testar a página 2. Só que eu vou estar na página 2. Então, estou na página 2, eu tenho 20, então o total tem que ser 5. Aqui está certo. Ou seja, o meu provider aqui está certo. Então, eu tenho 20 registros, estou na página 2, e a quantidade de itens por página é 15. Então, na página 2 eu tenho apenas 5, que é o que sobrou.

**[00:52]** Esse teste aqui vai falhar. Falhou, exatamente como tem que falhar. No teste em que eu mandei ele errado. Enfim, falhou aqui o nosso teste de PageTool, perfeito. Não é que ele está esperado no total de 15, mas tem apenas 5. Então está ok. E por que que ele passou? Ou seja, ele está indo. Por que? Ele está me retornando 15, porque está na página 1. Minha página atual é 1, e não a página 2. Então, o que que a gente tem que fazer? Tem que paginar. Como que pagina? Eu vou começar fazendo de uma forma mais simples. Eu venho aqui no nosso URL. Cadê o URL? Pagination. Cadê o URL? Aqui é o nosso endpoint. URL. Vou passar para as outras duplas aqui.

**[01:40]** E aqui agora eu vou passar o nosso page, o parâmetro do page, para dizer qual página que vai estar. De acordo com este page que eu recebi aqui. Depois depois vai ser sempre a página 1. Dessa forma. CTRL ALT F de novo. E voltou a passar, porque agora eu estou na página 2. Então deu certo. Perfeito. Então isso aqui já resolve a questão da paginação para a gente.

---

← [Usar data provider para testar vários cenários diferentes](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a09-usar-data-provider-para-testar-varios-cenarios.md) · [Teste 2e2 validar itens por página e ordenação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a11-teste-2e2-validar-itens-por-pagina-e-ordenacao.md) →
