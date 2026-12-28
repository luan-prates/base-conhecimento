---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Tests e2e Api cast members"
aula: 7
titulo: "Testar manualmente a api de cast member"
duracao: "04:15"
status: transcrita
conteudo_id: 8160
video_id: "aaeb965c-44cb-42ae-b435-2bcfffa1d296"
temas: []
---

# Testar manualmente a api de cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Tests e2e Api cast members](f338-m19-tests-e2e-api-cast-members.md)

← [Testes e2e deletar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a06-testes-e2e-deletar-cast-member.md) · [Boas vindas ao módulo de vídeos parte mais legal do curso](../m20-entidade-video/f338-m20-a01-boas-vindas-ao-modulo-de-videos-parte-mais-legal.md) →

## Transcrição

**[00:00]** E agora, a gente vai novamente seguir aquele mesmo costume que a gente já tem, que é fazer o nosso teste manual agora, onde nós vamos abrir o Postman, nós vamos utilizar o Postman, você pode utilizar qualquer outra ferramenta, e a gente vai validar agora se os endpoints da nossa API de Cache Members estão funcionando certinho. Então, bora fazer os nossos testes manuais, pra ver se todo nosso teste prático, ou seja, todo o teste real que a gente fez, automatização de testes, realmente cobriu todos os eventuais bugs. Então, bora pra prática. Então, eu estou com o meu Postman aberto aqui, vou no workspace já do nosso projeto, e enfim, histórico, só pra eu pegar algum histórico que já tem, só pra ficar mais fácil pra eu digitar tudo de novo, justamente porque a gente já tem aqueles headers, nosso type de application, JSON, contents de type de application, JSON, e eu vou usar um request com o verbo jtpgatch para Cache Members.

**[00:54]** Em branco eu não tenho nenhum Cache Member, beleza, é isso que eu quero. Então, eu vou lá no nosso projeto, que é aqui, vou acessar o Pinter, PHP Archive Pinter, vou pegar o nosso módulo de Cache Member, então, appmodules, CacheMember, vou criar aqui, confecta, create, e assim vai criar um Cache Member. Nesse meu caso, eu quero que ele crie pra mim 100, criou 100 registros, maravilha, é exatamente o que eu preciso, volto aqui, e está aqui, os primeiros 15, perfeito.

**[01:44]** Os filtros a gente já fez teste, indicando que o indivíduo está pegando certinho. Agora, o que é que eu vou fazer? Vou pegar o pg2, vamos passar aqui um parâmetro, pg2, de maneira que eu posso passar esses parâmetros por aqui também, parâmetros, pg2, vamos ver se eu estou na página 2, um total de 100, comente pg2, perfeito, perfeito, é exatamente o que eu preciso. Agora eu vou testar para mostrar um single registro, ou seja, a nossa volta de show, 100 de ponte de show, passei aqui, mostrou, se eu passo um valor que não existe, perfeito, falando que esse cara não existe, vou agora botar o variável http aqui para host, vou link em body, vou passar os dados com role, marco aqui a opção de json, não vou passar os dados, para ver se está validando, está validando, falando que o name é de conhecimento obrigatório e o type também, então vou colocar um name, colocar dois caracteres, e o type eu vou passar aqui com um 1, que só aceita um e dois, falando que o name precisa ter para mais três caracteres, maravilha, então se eu passo um name válido, inseriu com sucesso, retorna o status code de 201, great, perfeito, então o próximo que eu posso testar agora, vou testar o update, vamos ver se a gente atualiza esse registro aqui, aqui, mudo o variável http para punch, e no name, que é o que eu sou obrigado a passar,

**[03:29]** que é obrigatório passar aqui, vou passar para update, e atualizou com sucesso, maravilha, então já fiz a listagem, testei a paginação, testei os cinco registros, testei o cadastrar, o editar, e agora só falta o deletar, beleza, então vou deletar esse registro aqui, mudo aqui o variável http para delete, não vou passar nenhum dado no body, manda enviar, 204 no content, que já deletou, se eu mando de novo, vai dar um fat14, porque esse registro não existe mais, perfeito, então, veja que está funcionando certinho o nosso endpoint da API de Cast Member, então é isso aí, e bora para as nossas próximas aulas.

---

← [Testes e2e deletar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a06-testes-e2e-deletar-cast-member.md) · [Boas vindas ao módulo de vídeos parte mais legal do curso](../m20-entidade-video/f338-m20-a01-boas-vindas-ao-modulo-de-videos-parte-mais-legal.md) →
