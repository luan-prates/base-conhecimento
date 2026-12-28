---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de cast member"
aula: 7
titulo: "Testes de regressão manual com postman"
duracao: "04:18"
status: transcrita
conteudo_id: 9291
video_id: "2a3ebd10-b847-403a-b849-e1b7a54bd566"
temas: []
---

# Testes de regressão manual com postman

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de cast member](f330-m21-testes-e2e-de-cast-member.md)

← [Testes e2e de delete de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a06-testes-e2e-de-delete-de-castmember-por-id.md) · [Boas-vindas ao módulo de agregado de video](../m22-entidade-video/f330-m22-a01-boas-vindas-ao-modulo-de-agregado-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, para a gente fechar aqui o módulo, tanto de Entity-Oriented como Cast Member, mas o módulo do domínio de Cast Member como um todo, faltou agora a gente fazer os testes de regressão manuais, que é basicamente subir aqui a nossa aplicação localmente e fazer os testes via Postman. Então, certifique-se de que o seu Docker está de pé, então o docker ps, ele deve estar aqui de pé. A gente vai rodar a aplicação, eu não vou nem rodar com debug, o nível de confiança aqui está alto, então vamos rodar com o simples run, vamos dar uma olhada aqui no log, start application, undertow started na porta 8080 com o contexto barra API aqui.

**[00:53]** Bacana, então está de pé. Vamos até o Postman, eu já tenho aqui alguns caras prontos, vamos chamar o listar aqui, 8080 Cast Members, e ok, retornou vazio, então vamos criar um Cast Member aqui, 8080, name Vin Diesel, e ele é um ator. Beleza, então deu 201 created, retornou um ID aqui pra gente, eu vou usar esse ID pra recuperar por ID aqui, parece que nem tem esse cara, vamos recuperar por ID, get, ó, excelente, retornou aqui, vou até fazer o seguinte, vou até salvar esse cara, dentro aqui de Cast Member, chamado getCastMemberByID, então não tinha. Beleza, eu vou fazer o seguinte agora, ele está aqui, tá vendo, eu vou alterar esse cara, vamos alterar, vamos passar o ID aqui dele, vamos mudar o nome de Vin Diesel para Jason Momoa, e agora o Jason Momoa na verdade ele é diretor, então vamos fazer o putzinho, beleza, ok, retornou o ID, vamos fazer o get desse recurso que antes era Vin Diesel, e agora ele é Jason Momoa, diretor, e até mudou aqui pra 1 minuto e 10 segundos depois, legal. Agora vamos fazer o seguinte, vamos deletar esse cara, vamos deletar ele, ok, no content, se a gente mandar várias vezes aqui, sempre no content, se eu listar agora, lista vazia, vamos criar de novo esse cara, se eu listar agora, lista

**[02:40]** presente com um ator, legal, então se eu colocar aqui ó, page, opa, page igual a 1, current page 1, lista vazia, se eu tirar o page né, e usar o, era terms, igual a V, igual a D, igual a A, igual a S, era terms ou era search, agora não me lembro, search, A, é search, A, buscou, filtrou aqui, vamos buscar por Vin, Vin D, beleza, então é isso né galera, tá funcionando aqui, vamos fazer o seguinte, vamos ver como é que tá o nosso Swagger, mas vamos trazer aqui ó, deixa eu abrir aqui, local host, 8080, barra API, barra Swagger, vou trazer aqui pra cá, deixa eu centralizar aqui na tela, ok, então temos aqui o nosso Swagger, ele cast members aqui bonitão, criando todos os recursos né, todas as, o exemplo, todos os responses preenchidos bonitinho aqui, legal, então vamos ver aqui ó, update cast, cadê, create cast member, não, essa é a categoria, create cast member, o type é o menu né, que pode ser esses dois caras, excelente, então, então é isso, espero que vocês tenham gostado, em breve vamos começar aí o novo domínio de vídeo que esse tem muita coisa, e vejo vocês na próxima.

---

← [Testes e2e de delete de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a06-testes-e2e-de-delete-de-castmember-por-id.md) · [Boas-vindas ao módulo de agregado de video](../m22-entidade-video/f330-m22-a01-boas-vindas-ao-modulo-de-agregado-de-video.md) →
