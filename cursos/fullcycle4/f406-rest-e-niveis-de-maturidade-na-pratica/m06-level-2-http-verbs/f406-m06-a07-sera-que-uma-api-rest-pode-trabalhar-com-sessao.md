---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 2 - HTTP Verbs"
aula: 7
titulo: "Será que uma API REST pode trabalhar com sessão"
duracao: "08:01"
status: transcrita
conteudo_id: 14799
video_id: "bc7072ef-75d1-43ed-b2b2-cfec4af4e2fb"
temas: []
---

# Será que uma API REST pode trabalhar com sessão

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 2 - HTTP Verbs](f406-m06-level-2-http-verbs.md)

← [Aplicação do conceito de stateless na API](../m06-level-2-http-verbs/f406-m06-a06-aplicacao-do-conceito-de-stateless-na-api.md) · [Padronização das respostas da API](../m06-level-2-http-verbs/f406-m06-a08-padronizacao-das-respostas-da-api.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando nossa saga aqui no nosso curso de REST, eu queria voltar àquela questão do stateless que nós aplicamos ali na nossa API. Agora a API não depende de mais nada de sessão, porque eu vejo muitas APIs, às vezes, que trabalham com sessão e eu quero discutir sobre se pode, se não pode, que nós podemos refletir sobre isso. Eu tinha deixado justamente aqueles endpoints aqui de sessão, eu faço aqui o login e ele tem aqui o cookie da autenticação que aconteceu, e esse cookie tem que ser passado. A questão é que poder não pode, porque senão você não está preenchendo aquele requisito ali, dos cinco pilares, dos princípios que nós vimos.

**[00:54]** Mas acontece que às vezes tem APIs que estão dessa forma. É comum APIs terem múltiplas formas de autenticação. Isso acontece. Dessa forma, como que a gente poderia não estar dentro da arquitetura REST? Porque você está sendo stateful. E a questão é, vai chegar aí o pessoal lá do IETF, o W3C para poder te prender ou poder fechar a sua API? Não. A questão não existe certo ou errado. Mas uma vez que você está trabalhando de modo stateful, saiba que você vai ter que lidar com uma série de questões para poder lidar com o esclonamento da CPI. Você vai ter que jogar sua sessão num serviço como um Redis ou banco de dados ou alguma coisa assim, não vai poder deixar em memória se você quer ter várias réplicas toda vez que você receber a requisição você vai ter que recuperar essa sessão à medida que essas sessões vão aumentando também, você vai ter que gerenciar muitos dados.

**[02:09]** É bom que você destrua essas sessões de tempos em tempos. Tem linguagens como PHP lá que trabalham com o conceito de garbage collector da sessão. Enfim, você vai ter que lidar com várias coisas para que você consiga fazer o escalonamento. é lidar com várias coisas para que você consiga fazer o escalonamento. Se a gente fosse trabalhar no Express, assim, nesse código comentado aqui, que a gente conseguiria verificar se o usuário está autenticado com a questão da sessão, porque ele acaba montando aqui a questão da sessão, e aí quando o Express recebe a chamada, a gente já consegue pegar o objeto session, no login ele cria esse user ID ali. Então, ele armazena ali na sessão e salva, gerado o cookie, e aqui a gente consegue fazer a verificação.

**[03:00]** Para que eu consiga trabalhar com múltiplas autenticações, eu só estou mostrando que é possível fazer isso, nós temos que trabalhar de forma não tão restritiva com esses dois midranges aqui. O Express todo é formado no ONU Style, que é essa arquitetura baseada em midranges. Eu tenho várias funções que vão ser executadas no processo de requisição e resposta. Uma função passa para outra, passa para outra, às vezes alguma pode decidir já retornar a resposta, ela vai chegar lá na rota e depois ainda eu posso ter outras funções sendo executadas após. Eu poderia trabalhar de forma não restritiva, por exemplo, se eu não achei aqui no caso da sessão, o usuário não retornaria um erro.

**[03:47]** Só não achei aqui o usuário. Na hora que eu estivesse trabalhando com o token, se eu não tiver o token aqui também, por exemplo, se eu passei o token em outra história, se eu não tiver o token, eu não retornaria esse erro aqui. Aí eu poderia colocar um app use aqui, eu recebo a requisição, a resposta e o next que passa a requisição para os próximos. Depois disso tudo aqui, eu poderia estabelecer no mid-wire de cima esse hack user. Se eu conseguir achar o hack user aqui, eu colocaria Hack User ID é igual a Hack Session User ID, até mesmo para a gente não ficar acessando a sessão lá nos nossos, nossas rotas, eu acesso diretamente dessa forma aqui, tá?

**[05:01]** Então a gente poderia ter esse Protected Routes, ele não precisaria ficar aqui, ele poderia ficar justamente nesse trecho na verdade poder ficar aqui então eu olho assim ó se a rota é protegida e eu não tenho o REC e o userID significa que ele passou pelos dois middlers porque esse aqui vai ser executado depois deles então aí eu devolvo aqui uma resposta de erro e aí eu posso ter várias maneiras de retornar esse erro. Eu posso pegar o header da resposta, a gente vai falar disso depois, posso pegar o header ali e ver qual é o accept dele, ele aceita em HTML ou JSON, e aí eu retorno da forma que é também, porque às vezes a minha API aqui está com sessão, porque está com alguma ligação com uma aplicação HTML antiga, aí eu poderia retornar uma página de erro, ou algo desse sentido, enfim.

**[05:55]** Mas aí são modos de trabalhar, posso ter múltiplas formas de autenticar o usuário, e eu não posso retornar um erro ali quando eu não tenho a informação, no caso aqui por exemplo da sessão eu não tenho ela, mas não significa que eu não passei o token, se eu não passei o token também, eu vou deixar pra frente esse carinha aqui que vai verificar tudo, eu vou deixar isso aqui comentado mas no final das contas nós não vamos trabalhar com sessão, então eu vou deixar isso aqui comentado também, isso aqui também. Não temos mais essa necessidade de trabalhar com sessão, mas esse cenário, ele acontece, mas é que a gente tem que ter aquela consciência de saber lidar, saber que a nossa API vai ser mais difícil para poder atender a muitas solicitações, para poder escalonar.

**[06:51]** E a gente tem que ter consciência que não estamos trabalhando com REST, tá? Porque para ser REST, você tem que fazer a sua API ser stateless. Você está quebrando um princípio por alguma restrição de negócio que está dentro do jogo. Mas aí a gente não pode falar que essa API é RESTful. Porque está no DNA do RESTful ser stateless. E você adicionou seção aqui. Ah, mas a gente não pode falar que ela é stateless. Você tem uma API REST que utiliza os princípios, mas ela não é a glória do REST que a gente está chegando ali, porque apesar dos níveis ali não falarem, especificamente que ele está focando mais na implementação e nos pilares ali de URIs, verbos e etc., você está quebrando aqueles princípios lá.

**[07:43]** Então, eu queria deixar isso claro pra mostrar que a autenticação de várias formas, isso acontece em APIs tem muitas aplicações dessa forma e que a gente tem que ter ciência das coisas. Então, pessoal, vamos continuar nossa saga, é isso aí e até a próxima.

---

← [Aplicação do conceito de stateless na API](../m06-level-2-http-verbs/f406-m06-a06-aplicacao-do-conceito-de-stateless-na-api.md) · [Padronização das respostas da API](../m06-level-2-http-verbs/f406-m06-a08-padronizacao-das-respostas-da-api.md) →
