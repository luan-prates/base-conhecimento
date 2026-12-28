---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 9
titulo: "Cookie http only - aceitando access token via cookie"
duracao: "05:33"
status: transcrita
conteudo_id: 15739
video_id: "97caea57-0da2-44fe-afd5-00fe799082ab"
temas: []
---

# Cookie http only - aceitando access token via cookie

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Cookie http only - criação do cookie pelo backend](../m06-jwt-em-clientes-frontend/f428-m06-a08-cookie-http-only-criacao-do-cookie-pelo-backend.md) · [Cookie http only - aceitando refresh token via cookie](../m06-jwt-em-clientes-frontend/f428-m06-a10-cookie-http-only-aceitando-refresh-token-via.md) →

## Transcrição

**[00:00]** Uma vez que nós temos aqui os cookies sendo gerados pela nossa API de autenticação, agora eu preciso aceitar que esse access token, a princípio, venha do cookie também. Então nós precisamos fazer uma mudança aqui no middleware, porque ele só está reconhecendo vindo ali do header authorization. Então eu preciso pegar dos cookies. Quando eu tenho o objeto request aqui do express, eu consigo pegar os cookies, mas aí eu vou ter que fazer uma transformação aqui, porque vem tudo em texto e etc. a minha execução para instalar o cookie parser.

**[00:49]** Aí eu vou importar ele aqui em cima, eu vou chamar de cookie parser from cookie parser. Ele vai chiar que eu tenho que instalar aqui a tipagem, né, a lib mais antiga também, a tipagem dela é separada. Então, vou fazer a execução dela aqui. E aí eu posso colocar, sei lá, no bom lugar, depois do JSON, antes do course. O que essa lib vai fazer? Ela vai entregar os cookies, já falando do inglês e português parciados, ela vai fazer uma transformação entregando como um objeto. Então, aqui eu vou continuar recebendo via authorization, mas agora eu tenho mais uma opção, que vai ser o rec.cookies.

**[01:42]** Eu tenho que tomar cuidado porque eu posso não ter o access token. Então, no caso aqui do JavaScript, eu resolvo isso facilmente com o optional chain, porque se esse cookies aqui for undefined, qualquer problema, ele não vai dar erro porque eu estou tentando acessar o access token de undefined. ele não vai dar erro porque eu estou tentando acessar o access token em GNDefined. Então, pronto. Daqui para baixo, eu não tenho que fazer mais nada. É só fazer a mudança desse acesso. Então, vamos pegar aqui o login para poder fazer uma chamada novamente. Então, vamos dar preferência para poder pegar o token daqui, que é melhor. Agora, eu tenho esse camaradinha.

**[02:34]** Vamos ver se eu passar no authorization, não quebrei o comportamento. Ótimo. Então, vamos duplicar isso aqui. E agora eu posso passar com, é assim que o browser enviaria lá via FAT ou qualquer outra biblioteca, eu passo o cookie access token igual. Eu posso passar mais cookies, aí é só colocar ponto e vírgula e aí passam os outros cookies. Então se eu acessar aqui também, tá vendo? Tô clicando aqui só pra poder mostrar que teve diferença. Se eu tentar passar algo estranho, ele continua aceitando aqui. Bom, aí temos algum problema.

**[03:34]** Passei. Ah, agora sim. Em VLA Access Token, vamos gerar um novo token aqui e fazer o teste novamente. Aqui embaixo é um token válido e eu estou conseguindo acesso. Então tem alguma coisa de errado aqui com os cookies. Tem o CUX. O que acontece também com essa extensão é que quando eu passo essas restrições aqui, que é o same site, o rest client, está vendo que ele está sobrescrevendo o que eu estou enviando, na verdade se eu enviar sem, ele vai dar a resposta aqui a gente pode ver que ele, inclusive tem até um php por trás esse aqui é um session dele, que está que ele... inclusive tem até um PHP por trás.

**[04:52]** Esse aqui é um session dele, que está enviando aqui o RefreshToken. Também, ele envia todos os cookies. Porque essa é uma política do browser, né? Se a aplicação client não está fazendo a implementação dela, que a gente colocou aqui o path com barra refresh token. Mas pronto, então agora eu consigo acessar também, posso receber esse token de várias formas. Esse token inclusive pode ser passado, tem muitas APIs que aceitam no BORI. Eu poderia de forma antecipada pegar o BORI, que ele fazia a verificação também, enfim. Eu poderia de forma antecipada pegar o Bore e fazer a verificação também, enfim. Então já está habilitado aqui e vamos continuando para a gente poder habilitar esse suporte e testar lá no FrontEnd.

---

← [Cookie http only - criação do cookie pelo backend](../m06-jwt-em-clientes-frontend/f428-m06-a08-cookie-http-only-criacao-do-cookie-pelo-backend.md) · [Cookie http only - aceitando refresh token via cookie](../m06-jwt-em-clientes-frontend/f428-m06-a10-cookie-http-only-aceitando-refresh-token-via.md) →
