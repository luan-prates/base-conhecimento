---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Integrando API e Components"
aula: 15
titulo: "Env Deploy"
duracao: "05:18"
status: transcrita
conteudo_id: 12003
video_id: "dd84dbe9-7429-436c-812e-9e9104ee8b6d"
temas: []
---

# Env Deploy

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Integrando API e Components](f331-m03-integrando-api-e-components.md)

← [Movie Player 2](../m03-integrando-api-e-components/f331-m03-a14-movie-player-2.md) · [Montando servidor GraphQL](../m04-graphql/f331-m04-a01-montando-servidor-graphql.md) →

## Transcrição

**[00:00]** Fala, galera, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem. Sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. E, galera, vamos daqui, continuidade do nosso projeto, que já está muito bem encaminhado. E aí, o que eu quero falar pra vocês agora nessa aula é dar uma dica de como é que a gente vai fazer o deploy da nossa API. Se você tentou fazer o deploy do projeto Cometa, agora você vai ver que vai dar erro lá na Vercel, porque você não tem um local host. Então, quando o JsonServer, ele é muito bom pra você trabalhar localmente, fazer mocks do seu loco de dados, de ter ali seus resources sendo interpretados como Json, uma das coisas que a gente precisa fazer, na maioria das vezes, é literalmente ter uma API pra que você possa, quando fazer o deploy da aplicação, você dar um hit naquele endpoint. Então, pra isso, eu quero dar uma dica muito legal pra vocês, que é esse template aqui do JsonServer Vercel, que é um template muito legal, que eu utilizei pra fazer essa API.

**[00:56]** E, basicamente, aqui você simplesmente pode clicar no botão e aí você vai ter uma cópia desse template. A única coisa que a gente precisa fazer é modificar o nosso db.json. Então, você pode fazer um deploy já dentro da Vercel pra que a sua API esteja rodando. Eu fiz isso, eu criei aqui uma API do CodeFlix, então você pode usar ela também, fica à vontade, tá? Que é o CodeFlix-api-vercel.app E aí, se a gente acessar ele aqui, olha só que legal, a gente tem o JsonServer rodando. Não só isso, eu preparei pra vocês os endpoints. Então, aqui o Feature, ele já tá retornando 6 registros aqui de filmes que você pode estar colocando aqui no seu banner. A gente tem Movies, que tem os 106 filmes mais bem ranqueados no IMDB. A parte de gênero também, a gente criou alguns gêneros e a gente criou categorias e castmembers, caso você queira utilizar ele em algum outro projeto, tá bom?

**[01:46]** Fica aí à vontade. Aqui tem a explicação de como a gente vai estar, que você pode fazer qualquer ação aqui dentro desses métodos. E aí, qual é a parte melhor? A parte melhor é que a gente pode vir aqui dentro do nosso projeto agora, e aqui dentro da nossa API, dentro da nossa API Request aqui, a gente pode simplesmente colocar essa URL aqui já dentro do nosso projeto. Então, a gente pode vir aqui dentro do nosso env, né? Então, env local. E eu posso dizer que a minha API URL vai apontar agora pra versão. E isso é legal, porque aqui agora a gente tá lidando tanto do localhost, quanto a gente tá lidando agora com valores que a gente pode estar substituindo, utilizando variáveis de ambiente.

**[02:31]** E aí, com isso a gente consegue ter uma configuração melhor. Caso você queira, você também pode colocar aqui dentro desse API URL. Você já pode colocar aqui direto, tá? Mas para o projeto ficar um pouco mais escalável, a gente pode utilizar dessa forma. E as vantagens disso é que uma vez a gente criado essa conexão com o nosso endpoint, a gente consegue, de fato, trazer aqui esses arquivos. Eles já estão vindo do API externo, então a gente já pode, na verdade, inspecionar aqui o nosso terminal. E vocês verem aqui, eles já estão trazendo aqui do CodeFlix na Vercel, né? Então, se eu vier aqui agora e tentar acessar um desses endpoints, ele tá até me trazendo que o endpoint está apontando pra Moves, né? Então, se a gente vier aqui em Moves, por exemplo, e passar um número que ele está requisitando, 06, a gente vai ter acesso a todos esses filmes aqui também.

**[03:24]** O que já facilita muito a nossa vida, porque agora a gente pode fazer o deploy e ver como é que a nossa aplicação vai estar sendo reproduzida, né? Como é que o build da nossa aplicação vai estar acessível dentro do próprio Vercel, tá certo? Então, a gente pode fazer isso, e pra isso é muito fácil. Agora a gente vai comitar as nossas modificações aqui, e com isso a gente gera um build já otimizado dentro da plataforma. Então, a gente comitou tudo aqui. Uma das modificações que a gente vai ter que fazer também é adicionar aqui essa variável de ambiente. Então, eu entrei aqui no nosso projeto, vim em Settings, tá? Coloquei aqui essa variável de ambiente pro CodeFlix. Então, aqui a gente tem... deixa eu voltar aqui. Beleza. Então, aqui é o nosso Project Flow Change, a gente tem as nossas variáveis de ambiente, e aí aqui eu já coloquei a nossa API URL, tá?

**[04:16]** Então, com isso, a gente fez o deploy da nossa aplicação, a gente já tem o preview aqui, e agora se eu acessar a nossa URL, né? No vercel.app, olha só, a gente já tem agora rodando em produção. Olha só que legal, já funcionando tudo, e se a gente vier aqui, o nosso player também tá funcionando de forma muito boa. Perfeito, galera. Então, com isso, a gente já tem o nosso projeto rodando, rodando os testes, com o CI, CD aqui integrado dentro da Vercel, já trabalhando aqui com as nossas variáveis de ambiente. Agora a gente já tá muito bem encaminhado para dar os próximos passos, que é fazer a parte de testes e autenticação. Beleza? Eu espero que você tenha curtido, galera. Eu vou ficando por aqui, mas se você tiver alguma dúvida, você sabe onde me encontrar, me adicione em qualquer rede social, vitormlk, manda lá a sua pergunta que eu vou ter o maior prazer do mundo de responder.

**[05:08]** Por enquanto, se ficou faltando alguma coisa, dá uma revisada do código, manda o seu feedback de como é que tá as aulas na plataforma. Eu vou ficando por aqui, mas eu vejo você na próxima. Até mais.

---

← [Movie Player 2](../m03-integrando-api-e-components/f331-m03-a14-movie-player-2.md) · [Montando servidor GraphQL](../m04-graphql/f331-m04-a01-montando-servidor-graphql.md) →
