---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 3
titulo: "Localstorage - login"
duracao: "07:33"
status: transcrita
conteudo_id: 15733
video_id: "020ea88b-c3da-4c1d-813c-074e04562909"
temas: []
---

# Localstorage - login

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Overview da aplicação Single Page Application](../m06-jwt-em-clientes-frontend/f428-m06-a02-overview-da-aplicacao-single-page-application.md) · [Localstorage - validação e renovação da autenticação](../m06-jwt-em-clientes-frontend/f428-m06-a04-localstorage-validacao-e-renovacao-da-autenticacao.md) →

## Transcrição

**[00:00]** Nós vamos começar pelo login e eu vou fazer com local storage, depois nós vamos para o cookie, nós vamos discutindo sobre o armazenamento desses tokens utilizando essas duas formas de armazenar que nós temos no browser. Então aqui nós temos o login view.view, que é um componente do view.js que vai renderizar uma página. Todo esse roteamento é configurado nesse router aqui, eu tenho ali o path apontando para o componente. Então no componente tem a parte do template que eu delimito todas as tags, todo o design do componente e na parte de scripts a parte lógica dele. E aí tem toda a configuração ali de setup, com lang e ts, e eu posso acrescentar então aqui o meu código.

**[00:51]** Nesse formulário de login, quando eu clicar no botão de submeter, esse arroba submit aqui, que é algo do próprio Vue, vai chamar esse handle submit. Então aqui está um código básico para a gente poder lidar com esse formulário sem que ele fosse um atualizar da página, para que a gente faça ali todo o procedimento sem recarregamento. Então eu cancelo o evento de submeter para ele não atualizar e aqui conforme data eu extraio e-mail e password. O que nós vamos fazer aqui agora? A chamada lá para a API. E nós já temos um serviço que nós podemos usar. Daria até para poder fazer essa aplicação reconhecer esse TypeScript que está aqui nessa, mas eu não quero fazer essas mudanças nesse projeto didático que nós temos.

**[01:54]** Eu vou apenas duplicar o ClientTokenBasedHttp, que nós já usamos bastante aqui no curso. Então, agora, eu vou criar o meu HTTP baseado nessa minha classe. Então ela recebe o base URL que vai usar o método login que já faz parte dele aqui. Então eu passo o e-mail e password, certo? Então aqui eu coloco a wait e eu tenho os tokens já disponíveis. Antes de fazer aqui o redirecionamento para o Protected, vamos fazer um console login, só para ver se os tokens chegaram, tudo certinho.

**[02:52]** Então agora, primeira coisa, eu vou deixar essa parte aqui para o SPA Front-End, tenho que entrar aqui no JWT App e fazer o npm run dev para levantar a minha API. Então aqui eu faço o npm run dev para poder rodar o meu single page application. Então vamos aqui para o login, ok. O que importa é ver tudo isso funcionando, né? Vamos ver se a gente tem aqui o login. E aqui tem a ser o primeiro problema, porque quando a gente está trabalhando com single page application, a maior parte dos problemas vai envolver o browser.

**[03:38]** Então aqui já tem o course, obviamente são duas aplicações diferentes, então o browser vai exigir que a API implemente a política de CORS, ela só vai deixar fazer as manipulações se a gente tiver de fato autorizado. Então aqui eu vou ter que chegar e instalar a biblioteca do CORS, a biblioteca do CORS é importada aqui em cima.

**[04:33]** E aí ele já faz a liberação do CORS totalmente, que não seria recomendado. Acho que a biblioteca separa de página do TypeScript, então vamos jogar aqui também. separa de página do TypeScript, então vamos jogar aqui também. Ok. Inclusive essa política do CORS acaba influenciando determinadas coisas aqui também da nossa autenticação na hora que a gente estiver trabalhando com os tokens. Vamos rodar de novo aqui a API. que é API. Agora é só recarregar aqui e eu vou fazer o meu login. Então a gente vai ver inclusive que na resposta ele já tem pelo menos o yellow, orange aqui, asterisco, então todos os endereços estão permitidos de manipular essa API, faz com que o browser não xie, o que interessa é que no console log eu tenha os dois tokens.

**[05:28]** Aí o que eu tenho que fazer agora para poder fazer o armazenamento, nós vamos começar com local storage. Muito simples. item, aí eu coloco aqui vamos colocar access token dessa forma aqui eu coloco tokens, access token, faço a mesma coisa para o refresh. Pronto, aí aqui está o nosso armazenamento e depois eu faço o redirect lá para o meu barra protect, meu loginra Protector. O meu login é exatamente isso. Então agora novamente vamos fazer o login.

**[06:16]** Seria bom recarregar aqui. Fiz o meu login. Tem uma propriedade no template desse barra-protector que eu uso, que eu não... Peguei ele de nenhum lugar, então ele fica dando esse aviso aqui, mas o que importa é ver aqui no local storage se a gente tem essas duas informações. Tem outras informações aqui do view, mas eu tenho aqui as minhas duas informações. Tem outras informações aqui do Vue, mas eu tenho aqui as minhas duas informações. Então, a princípio para eu ver se eu estou autenticado no browser é checar se essas duas informações estão aqui. Inicialmente o access token que permite que eu faça as chamadas lá para minha API. É isso. Aí, claro que eu tenho que proteger essa página, a gente vai ter que reusar esse HTTP em algum outro lugar e aqui a gente poderia implementar um serviço para poder fazer esse armazenamento sem usar o local storage direto e entrar em outra seara que não é o nosso objetivo aqui, é entender como que a gente trabalha nesse contexto de front-end com a autenticação.

**[07:31]** Então, essa primeira parte já está feita.

---

← [Overview da aplicação Single Page Application](../m06-jwt-em-clientes-frontend/f428-m06-a02-overview-da-aplicacao-single-page-application.md) · [Localstorage - validação e renovação da autenticação](../m06-jwt-em-clientes-frontend/f428-m06-a04-localstorage-validacao-e-renovacao-da-autenticacao.md) →
