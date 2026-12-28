---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 11
titulo: "Teste 2e2 validar itens por página e ordenação"
duracao: "03:46"
status: transcrita
conteudo_id: 9154
video_id: "4262f7b2-92b6-49ed-9a9e-ea05f44dbc0f"
temas: []
---

# Teste 2e2 validar itens por página e ordenação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste 2e2 validar paginação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a10-teste-2e2-validar-paginacao.md) · [Teste 2e2 filtros api](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a12-teste-2e2-filtros-api.md) →

## Transcrição

**[00:00]** Beleza, a gente resolveu a questão da paginação, mas agora tem a questão de quantidade de itens por página, tem outras questões também que a gente tem que passar aqui. Então, o que eu vou fazer? Nós temos aqui o per page, então eu vou passar esse valor também. Vou criar um teste para falhar. Vamos aqui, teste page 3 ou 4. Então, vou ter um total de 60, 40 registros. Vou falar que vai ter 10 registros por página e eu vou estar na página 4. Então, se eu estou na página 4 e tem 10 registros por página, vou ter 10 registros aqui. Vou fazer passar para ver se meu raciocínio está certo.

**[00:46]** Falhou? Então, na página 3. Vamos ver se vale a pena isso mesmo. Falhou, certo? Então, estou na página 4, tenho um total de 40. Quantidade por página, na página atual vai ter 10, está certo. Está certo o meu provider, mas obviamente faltou a gente implementar esse per page. É justamente o que eu vou fazer agora. Então, a gente tem que falar aqui para o nosso endpoint, esse per page. Então, veja aqui que o nosso controller já pega aqui o nosso per page. Então, vou passar o per page.

**[01:33]** Per page. E o per page vai receber justamente a nossa variável per page. Perfeito? Ctrl Alt F e passou. Então, veja que agora a gente está testando com a página e o per page. E veja que nós temos outros panos também, como o filter, que eu vou deixar por último. Nós temos o order, que eu posso passar para mudar a ordenação. O page e o per page. Então, a gente já resolveu o page e o per page e eu já vou incluir o order também. Veja que esse carry string aqui está ficando bem chato de fazer. O que a gente pode fazer para ficar até mais dinâmico com essa questão aqui? Eu vou criar uma variável chamada params. E nela eu vou receber um array com esses params.

**[02:18]** Então, eu pego o nosso page. Recebei o page. E eu estou passando o per page também. Perfeito. Pronto. Só que eu vou converter esse array aqui para carry string. Então, para isso, tem uma função do PHP chamada carry. Carry. Params. A verdade é. HTTP. Filter. Carry. Ela converte o array para carry string. Ou seja, vai converter para esse formato aqui. Eu passo o nosso array. Ele converte esse para carry string. E agora eu passo o nosso endpoint. E passo assim. O que eu vou passar também aqui? Eu vou passar o desk.

**[03:05]** A gente espera que não é desk, que é order. O order. Desk. Default desk. Perfeito. Não estou recebendo ele via provider. Porque eu não preciso testar essa ordenação. Não sei o que você queira. Vamos dar um ctrl alt F. E vamos ver. Continua funcionando da mesma forma. E agora a gente está testando também um cenário. Onde nós temos um. Ou seja, eu estou na página 4. E eu estou testando também a quantidade de per page. Então veja que isso aqui também funcionou. A gente limitou a quantidade de itens por página. Então é isso aí. E bora para a nossa próxima aula.

---

← [Teste 2e2 validar paginação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a10-teste-2e2-validar-paginacao.md) · [Teste 2e2 filtros api](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a12-teste-2e2-filtros-api.md) →
