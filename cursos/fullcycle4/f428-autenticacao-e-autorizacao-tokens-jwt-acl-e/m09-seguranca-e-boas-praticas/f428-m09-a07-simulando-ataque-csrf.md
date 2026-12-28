---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Segurança e boas práticas"
aula: 7
titulo: "Simulando ataque CSRF"
duracao: "08:21"
status: transcrita
conteudo_id: 15811
video_id: "c7ccba16-50ea-4ddf-b94c-2108efa1d534"
temas: []
---

# Simulando ataque CSRF

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Segurança e boas práticas](f428-m09-seguranca-e-boas-praticas.md)

← [Teoria do CSRF Attack](../m09-seguranca-e-boas-praticas/f428-m09-a06-teoria-do-csrf-attack.md) · [Gerando CSRF Token](../m09-seguranca-e-boas-praticas/f428-m09-a08-gerando-csrf-token.md) →

## Transcrição

**[00:00]** Vamos simular um ataque usando o CSRF. Então, a primeira coisa que nós temos que ter é a nossa aplicação front-end rodando, nós vamos usar o mesmo projeto. Então, tem o SPA login já com a API rodando. Eu quero só mostrar um detalhe, que é a mudança que eu fiz aqui do tempo de expiração do token, porque estava um minuto e isso fazia tempo do cookie. Deixa eu verificar essa informação também. Eu não tinha pensado nisso. A gente tem aqui um minuto. Eu vou acrescentar mais um zero aqui só pra... mais um zero aqui só pra...

**[00:48]** vai dar até mais de um zero. Porque senão o cookie fica sumindo, eu tenho que ficar fazendo refresh ali na página pra ele fazer refresh token. Então eu tenho aqui a minha aplicação, vou fazer o login nela, já tenho aqui o cookie criado pro o localhost. É HTTP only, com o same site, non-secure, e o browser está deixando acessar isso aqui justamente porque é localhost. Beleza. Então, vamos pegar aqui um site do atacante. Posso fazer qualquer coisa. Estou pegando aqui algo bem prático com o Node que é um executável chamado de serve que é provido pela Vercel eu consigo criar um site que mostra todas as pastas que estão aqui no ambiente que eu estou rodando ele roda aqui na porta 9000, posso acessar o co-host na porta 9000 e vai acabar mostrando todas as pastas ali.

**[01:53]** Então vamos supor que isso aqui fosse o site do atacante. Aqui eu estou autenticado com esse access token. Agora dentro do projeto, lembrando do que foi falado na última aula, nós não estamos nos preocupando, a princípio, em operações que são seguras, a gente está falando dentro dos verbos HTTP, porque se eu estou usando o GET, espera-se não causar nenhuma mudança no servidor, só quero recuperar uma informação. Mas vamos supor que a gente tenha aqui um protected, um protected que seja post. E aqui não importa, ele vai executar alguma coisa, vai fazer alguma coisa no banco de dados, enfim.

**[02:45]** Enfim, a rota protegida, mas não segura. Ok. Tendo em vista que eu estou logado aqui, vamos aqui do site do atacante tentar fazer a seguinte chamada. Então, aqui nós estamos usando o DevTools, mas obviamente o atacante iria fazer alguma coisa. Você acabou de ganhar um prêmio, um site pirata, alguma coisa assim, que vai apontar lá para o seu site idôneo. Então, a gente vai fazer a chamada aqui para http://localhost na porta 3000, barra protected. E aqui vem o método post. Se eu fizer essa chamada aqui, eu não vou conseguir fazer o ataque, porque ele não vai enviar esse access token.

**[03:39]** Eu tenho que acrescentar aquela informação de credentials include. Senão, não vai fazer o envio, né? Beleza, então vamos fazer aqui a nossa chamada ele vai dar um erro de course, né, porque tem o course aqui envolvido a política está presente no browser a gente vê aqui que ele fez a chamada, a questão é verificar aqui nos logs, olha só nós conseguimos acessar ou melhor, a requisição bateu na API e deu certo.

**[04:34]** Diferente se eu fizesse aqui sem o include, ele vai retornar o 401. Então isso aqui prova que aquela outra chamada está fazendo o envio das informações. Vamos verificar essa primeira chamada aqui. Está aqui o Access Token. Então eu estou de uma origem cruzada, que é a lockout na porta 3000 usando os cookies que estão na outra aba justamente por conta dessa política aqui tá inclusive até dependendo de como se eu criasse aqui até o cookie não HTTP only eu conseguiria utilizá-lo aqui de forma não segura esses cookies eles são compartilhados entre origens cruzadas dependendo da política e essa é a questão se a gente tem aqui um cookie de autenticação que está sendo enviado automaticamente, independente se ele é HTTP only ou não, ele vai ser enviado.

**[05:54]** Então uma outra origem pode fazer a chamada mesmo se tiver problema com o CORS. Ele até fala aqui, ó, você pode colocar aí o modo no CORS, a questão é que ao fazer essa chamada aqui se eu tentasse pegar os dados dessa chamada com a resposta, fazer alguma coisa o browser não vai deixar eu acessar se eu tentasse pegar aqui um response.json, etc, pela política do CORS ele só vai deixar eu acessar se tiver o allow orange ali passando o localhost na porta 9000. Então, olha que grave isso, né? Fiz uma falsificação da chamada. Então, a gente está fazendo aqui com ajax, mas eu poderia ter um formulário de forma convencional e fazer a simulação da mesma forma, né?

**[06:47]** Teria uma tagzinha form aqui com os campos e eu coloco a chamada faço o método post mais a action lá para o outro site. Beleza, então a gente já viu isso aqui. É uma falha que está estritamente ligada à questão do cookie. Como se proteger disso? Eu já quero deixar aqui avisado um ponto que talvez a gente possa começar a pensar. eu já quero deixar aqui avisado um ponto que talvez a gente possa começar a pensar ah, mas então vamos colocar aí local storage local storage está acessível a cross-site scripting ele está acessível de qualquer forma então a gente sai do espeto e cai na brasa. O ponto é que a questão do cookie, se nós conseguimos trabalhar muito bem com ele, fazendo uma proteção de XSRF, então eu consigo mitigar mais ainda. Mas se você tem também uma aplicação que não está vulnerável a XSRF, você pode ir lá no local storage, tá vendo?

**[08:04]** A questão é fazer o trade-off. Você quer correr mais riscos de CSRF ou de XSS. Então, vamos fazer na próxima aula a mitigação desse CSRF.

---

← [Teoria do CSRF Attack](../m09-seguranca-e-boas-praticas/f428-m09-a06-teoria-do-csrf-attack.md) · [Gerando CSRF Token](../m09-seguranca-e-boas-praticas/f428-m09-a08-gerando-csrf-token.md) →
