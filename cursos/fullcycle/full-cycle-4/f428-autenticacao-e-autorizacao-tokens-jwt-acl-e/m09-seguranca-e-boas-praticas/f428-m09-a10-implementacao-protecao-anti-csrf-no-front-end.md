---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Segurança e boas práticas"
aula: 10
titulo: "Implementação proteção anti CSRF no front-end"
duracao: "18:55"
status: transcrita
conteudo_id: 15814
video_id: "c2608685-00d9-4c4d-8b63-0f8187114323"
temas: []
---

# Implementação proteção anti CSRF no front-end

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Segurança e boas práticas](f428-m09-seguranca-e-boas-praticas.md)

← [Testando proteção anti CSRF Token diretamente na API](../m09-seguranca-e-boas-praticas/f428-m09-a09-testando-protecao-anti-csrf-token-diretamente-na.md) · [JWT ID, Replay Attack e bloqueio de tokens](../m09-seguranca-e-boas-praticas/f428-m09-a11-jwt-id-replay-attack-e-bloqueio-de-tokens.md) →

## Transcrição

**[00:00]** Vamos agora fazer a implementação do anti-CSRF no front-end SPA. Então, a intenção aqui não é fazer essa proteção exatamente com Vue, a gente tem que entender o conceito, que aí você pode implementar com Vue, com React, com Angular, com Svelte, com qualquer coisa que você queira. A questão é que nós vimos que tem que se implementar o signer double submit cookie, então, como o front-end se carrega totalmente no browser, antes de fazer qualquer coisa, eu já tenho que garantir que esse token esteja na minha aplicação. Então, nós vamos ter que fazer aquela chamada para o barra CSRF Token.

**[00:50]** A questão é, onde que nós vamos armazenar isso? No cookie já tem o armazenamento, eu vou fazer com outro cookie. Nós podemos usar local storage ou algum outro storage qualquer. Na verdade, o que se recomenda para poder fazer o armazenamento não é nenhum deles. Se recomenda armazenar dentro do próprio HTML na tag mera, que fica ali no header. Por quê? Uma vez que você estabeleceu esse CSRF, é como se você tivesse iniciado uma sessão. Então, está esse valor, vai estar o valor aqui em cima. E aí, fechou o browser, fechou a aba e abriu novamente, vai se gerar um novo, permitindo mais segurança.

**[01:46]** Porque se você acaba gerando e armazenando no local storage, você vai ter que identificar quando tem um novo acesso para poder fazer uma renovação. Então, a ideia é justamente criar uma sessão que quando o usuário fecha o browser, ela morre, eu perco esses dados. Então, se torna mais fácil. Aí, para poder fazer e consolidar essa mudança, nós temos que fazer algumas modificações lá naquele client de cookie que nós tínhamos criado antes. Aqueles métodos de login e refresh token que estavam fazendo um FAT manual vão agora estar usando sempre o POST, porque ele vai acabar caindo no make request que vai posicionar o refresh token ali no header, que é o que a gente precisa porque o cookie já vai ser enviado de forma automática.

**[02:56]** Então, aqui eu fiz essa mudança, no refresh token também a mesma coisa. Isso torna até mais simples. Mas o ponto é que agora, na hora que eu for enviar a chamada, eu vou tentar aplicar o CSRF Token no header, gerando a nova config que é passada para o FAT API. Então aqui embaixo nós temos o método que vai fazer isso. Então aqui mais uma vez, analiso se, inclusive até esqueci, olha a vulnerabilidade aqui, esqueci de passar um outro verbo inseguro que é o pet. Analiso se é um verbo inseguro e tento extrair a informação do mera, a gente ainda não tem, nós não criamos isso, nós vamos fazer juntos.

**[03:44]** do mera, a gente ainda não tem, nós não criamos isso, nós vamos fazer juntos. Tento pegar aqui com o carrySelector um csrftoken e vai estar lá no content o valor. Então se é um método inseguro e eu tenho esse csrftoken concateno tudo que eu já tenho em config e acrescento o valor do meu csRF token. Aqui é acrescentado esse decode, o R content, porque na hora que é gerado, eu posso ter um valor que é decodificado na hora que se faz a transmissão. Então, aqui a gente corrige isso. Mas aí é aplicado ali e feito o envio. A gente vai testar tudo isso nessa aula. Então, o ponto é, eu tenho que, de algum modo, independente se o usuário está acessando a página de login, inclusive a gente esquece que o login deve ser protegido também, o ataque de CSRF não permite somente que o atacante faça solicitações em seu nome, mas ele pode fazer que você faça solicitações no nome dele.

**[04:53]** Pode-se ter um e-commerce que o atacante tem a conta dele lá bonitinha e ele quer que você faça uma compra pra ele. Então, desse local host na porta 9000, que seria o site do atacante, como eu não acrescentei a proteção aqui no formulário de login, por exemplo, porque aqui eu não tenho nem que estar autenticado, mas a questão é que está envolvendo o cookie. Se está envolvendo o cookie, pode-se ter vulnerabilidade de CSRF. É isso que a gente tem que ter, pode pregar assim na parede e sempre lembrar disso. Então ele força o login na conta dele, porque ele tem a senha e tudo mais, com o FET com qualquer outra coisa.

**[05:44]** O access token e refresh ficam ali no cookie. Então, sei lá, você está fazendo outra coisa, fez um F5 aqui e não percebeu que aqui no cantinho está lá o usuário XPTO, não sei se tem em foto alguma coisa assim, mas aí você escolhe lá um iPhone e faz a compra. O que vai acontecer? Você vai fazer a compra na conta do atacante e vai enviá-la para o endereço dele. Isso acontece. Então, às vezes, ele pode logar no nome dele para você poder fazer alguma coisa para ele. Então, no login também nós temos que ter essa proteção aqui. A questão é justamente que o SPA carrega-se totalmente no front-end, como que eu faço para, antes do usuário fazer qualquer coisa, carregar esse CSRF token, que nós temos agora o endpoint ali na API.

**[06:46]** Eu poderia colocar isso diretamente no componente de login, mas vamos pensar que eu posso estar em uma página 1 ou qualquer outra página aqui do meu SPA e eu posso dar um Enter, fazer um Refresh, então ele tem que carregar em qualquer lugar. Então no caso do Vue.js, tem aquele evento de antes de renderizar uma rota, que seria o local mais adequado. Então, vamos fazer o seguinte aqui, eu vou pegar, tentar extrair o CSRF token, pegando da tag mera que está lá no header. Então, eu vou pegar exatamente isso aqui. Eu tenho um selector que eu tento pegar o mera e vou chamar assim CSRF-token e o content.

**[07:39]** Vou tentar pegar o valor. Aí eu já posso iniciar o meu http que está aqui embaixo esse http aqui poderia sempre pegar essas informações aqui pra cima porque senão não vou conseguir extrair isso aqui, né? Depois a gente faz a verificação aqui embaixo. Então, eu inicio o meu objeto. E aí, em caso, o primeiro if vai ser assim, independente se é login, se é qualquer outra coisa, se eu não preciso passar acho que as informações eu vou ter que passar todas porque o requires alph aqui ele é true, por padrão né, aí ele vai tentar fazer refresh token aqui, não tem isso então eu passo vazio aqui não tem nenhuma configuração e falso pra ele não tentar fazer refresh token.

**[09:05]** Uma vez feito isso, tenho aqui os dados, aí nós vamos pegar aqui a tag mera de document, create element mera, que é a mera que eu vou criar coloco o nome pra ela qual é o conteúdo que ele veio lá da API e adiciono no header com append child pronto, então isso aqui é a criação usando apenas o próprio DOM do JavaScript, pronto então isso aqui já vai analisar, aí depois ele verifica se é login, se é logout, aí se não tem o expiry time dos dois, ele faz um logout também.

**[09:54]** Então foi uma pequena mudança. Então isso aqui agora vai fazer com que quando eu faço refresh, acesso a aplicação, ele sempre vai fazer a chamada para poder pegar a informação. Então, aqui em elements, em header, numera csrftoken, está aqui o meu token. E aqui está o ponto, o atacante, ele vai fazer a chamada cruzada, o cookie vai ser enviado, mas ele não vai ter acesso aqui. Então, ele teria que combinar um XSS com um CSRF, e é legal que a gente consegue entender agora como as coisas estão funcionando por debaixo dos panos, apesar que se ele consegue fazer um XSS, ele não precisaria de CSRF porque ele já tem controle ali pra poder fazer qualquer chamada mas se ele quisesse fazer via CSRF, teria que extrair esse valor e não tem.

**[10:50]** Nós vamos adicionar ele de forma manual, como nós vimos aqui anteriormente. Então sempre quando for algo não seguro, ele vai fazer a proteção. Então agora vamos fazer aqui a chamada. Vou limpar tudo aqui. Pronto. Então vamos ver o que foi enviado. Nós temos aqui o cookie e vai ter também o cookie do csrf, deveria ter. A questão é achá-lo. Aqui se eu fiz a chamadinha.

**[11:37]** Vamos até verificar uma coisa aqui. Vou fazer um logout. Quando eu fiz isso aqui, ele tem que ter inscrito lá o cookie, o cookie da resposta. Não, http on, secure, etc. Tá, então, ok. aqui deu certo, mas eu não consegui achar ainda do request acho que eu estava olhando o response, né? por isso, aqui está sendo passado a gente já testou a API, ela daria errado com o login quando eu passo um csrf, mas ele vai ter que ser passado aqui também, está vendo que os dois valores são iguais?

**[12:31]** E aí quando eu faço agora a chamada do protected, que é get, não vai usar, mas aí, para que a gente possa consolidar o nosso teste, eu posso fazer aqui uma outra chamada, fazendo um post. Aqui eu não vou fazer nada, vou deixar vazio só para que a gente veja ele acontecendo lá no browser. Então, esse aqui é o post. Então nós vamos ter que ver aqui que na request passou o access token e o csrftoken, mais ele aqui. Vamos testar agora com o atacante. Não adianta nada eu tentar fazer qualquer chamada, até mesmo para poder tentar emitir um csRF token aqui ou acessar a área protegida, eu vou receber um 403. Ele nem vai testar o CSRF.

**[13:33]** Ele vai acabar caindo na proteção do Orange e do Heifer, porque na hora que ele faz a chamada, olha só como que vai ser feito aqui. Está vendo? Porque eu não tenho nenhuma página específica, então o ref é igual ao orange, exceto pela barra. Então já é feita ali a validação, e tem o chorus também que impede que o JavaScript acesse qualquer dado, mas a gente viu que só isso não é suficiente. Mas vamos fazer aqui uma adição do http://localhost na porta 9000. Dessa forma aqui nós vamos permitir que ele faça a chamada.

**[14:22]** Então, ao fazer aqui a chamada, vamos ver qual é o erro que ele... Na verdade, é bom colocar o CORS aqui, porque senão a gente não consegue nem ver o erro acontecendo. A gente não consegue nem ver o eu acontecendo. Aí, ó. Nós tivemos um CSRF token missing. Ele continua passando token de acesso, né? Mas ele vai passar o CSRF que já está gravado no cookie, mas eu vou ter que passar o meu. Eu não vou ter acesso a esse valor aqui.

**[15:10]** Quando a gente faz um document.cookie aqui em modo localhost eu tenho esse acesso, tem que tomar cuidado. Por isso que é necessário rodar em modo seguro com o HTTPS. Eu não vou ter acesso a esse valor aqui. Então mesmo que eu tente fazer essa chamada aqui para poder colocar um novo valor no cookie e o browser aceite essa chamada, olha só, network, nós vamos ver aqui que agora ele está usando ali um WK alguma coisa. Então eu tenho esse camaradinho aqui, mas a questão é que numera, numera, eu tenho esse valor.

**[16:02]** eu tenho esse valor. Então, quando eu tentar fazer essa chamada, por aqui, eu vou ter que primeiro tentar fazer uma nova um storage no cookie com csrf se eu conseguir fazer esse storage, pronto, aí eu posso pegar o valor dele e jogar no header, que eu consigo mandar a duplinha.

**[16:50]** Mas aí que está a questão, o double sub-mead cookie não trabalha sozinho. Quando eu tiver com o https, eu não vou conseguir, posso até conseguir fazer o storage do cookie mas pela proteção do cores eu não vou ter o valor do csrftoken para poder adicionar numera ou gravar ele em algum lugar, ele não vai dar acesso então ele pode até adicionar no cookie, mas eu não vou conseguir passar o outro que é a garantia que vai a gente está fazendo uma requisição não falsificada então olha que complexo toda essa questão de manusear browsers e a web.

**[17:51]** Esclarece muito mais e eu tenho certeza que a partir dessas aulas, você vai se proteger você mesmo sabendo o que você deve fazer para não vazar as suas próprias credenciais também. Uma dica importante é se você está acessando um site que tem a procedência duvidosa, acesse em modo anônimo, porque aí você não vai estar autenticado com nenhuma credencial de nada. de nada. Então se esse site tentar fazer um CSRF e o site idôneo está com essa falha, o site não vai conseguir no final das contas. Mas enfim, então essa aqui é a proteção mínima que a gente deve fazer com o SPA, fazer esse double submit cookie para que o atacante não consiga de fato fazer a chamada em nosso nome.

**[18:54]** Eu vou deixar esse localhost na porta 9000 aqui para que vocês possam fazer a brincadeira.

---

← [Testando proteção anti CSRF Token diretamente na API](../m09-seguranca-e-boas-praticas/f428-m09-a09-testando-protecao-anti-csrf-token-diretamente-na.md) · [JWT ID, Replay Attack e bloqueio de tokens](../m09-seguranca-e-boas-praticas/f428-m09-a11-jwt-id-replay-attack-e-bloqueio-de-tokens.md) →
