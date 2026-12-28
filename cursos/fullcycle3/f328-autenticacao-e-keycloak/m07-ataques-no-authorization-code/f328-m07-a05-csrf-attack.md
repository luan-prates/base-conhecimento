---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Ataques no authorization code"
aula: 5
titulo: "CSRF Attack"
duracao: "10:23"
status: transcrita
conteudo_id: 10979
video_id: "3c4ede04-ee50-4a95-85bc-c820d3ffcfae"
temas: []
---

# CSRF Attack

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Ataques no authorization code](f328-m07-ataques-no-authorization-code.md)

← [Implementacao do nonce](../m07-ataques-no-authorization-code/f328-m07-a04-implementacao-do-nonce.md) · [Implementando protecao CSRF com state param](../m07-ataques-no-authorization-code/f328-m07-a06-implementando-protecao-csrf-com-state-param.md) →

## Transcrição

**[00:00]** Salve, galera. Beleza? Continuando essa saga aqui no Kiklokin, o próximo ataque que nós vamos ver no Authorization Code é o ataque de CSRF. Eu imagino que, pelo menos, esse nome você já tenha visto alguma vez aí no seu framework, alguma coisa que você esteja fazendo, porque, normalmente, essa proteção, que não é somente aqui para a nossa autenticação, os frameworks aí já trabalham por uma questão já básica, o pilar que a gente tem que implementar, porque um ataque é, inclusive, bem simples de ser feito. Então, primeiro, eu quero falar sobre esse tipo de ataque e, depois, a gente vai ver como fazer a implementação no formato que a gente está trabalhando aqui nesse capítulo.

**[00:50]** Então, vamos entender o que é esse CSRF Token. Pegando como exemplo aqui o próprio Kiklokin. Tenho aqui o Kiklokin, estou aberto aqui no meu formulário, que eu posso fazer modificações no meu cliente. Imagina que eu estou aqui, estou fazendo só uma brincadeira, estou em um site, abri um site malicioso, às vezes um site idôneo, mas que tem um código malicioso ali, então, eu estou aqui no Google, só uma brincadeira. Mas, imagina que eu estou aqui nesse site, e esse site faz ataque para o Kiklokin, faz o ataque lá para o meu site. Ele conhece o meu domínio, sabe que tem um formulário, que tem os seguintes campos que vão ser enviados para o servidor para a gente poder criar uma, fazer uma transação, fazer qualquer coisa do tipo.

**[01:47]** Essa é a ideia que eu quero que esteja aí na sua cabeça. Você já parou para pensar que esse site malicioso, ou esse código que está aqui nesse site, ele pode simplesmente, pelo próprio JavaScript, ele pode chegar aqui e fazer um Fetch API, ou usar o Axis, ou qualquer coisa para poder fazer uma chamada? Ele pode fazer essa chamada, ele faz lá, simplesmente, vamos pegar aqui o próprio console.

**[02:39]** Daqui, eu posso fazer um Fetch API para localhost, na verdade, se eu quiser fazer um post, essa vulnerabilidade do CSRF é para essas requisições que a gente está enviando dados para poder alterar o estado de alguma coisa lá no servidor. Então, aqui, eu teria a URL do site da vítima, método post, e etc. Passando aqui os dados e tudo mais. Como eu já estou autenticado aqui, como estou autenticado, e eu estou fazendo o envio daqui, dessa outra aba, eu consigo fazer o acesso.

**[03:41]** Justamente porque eu estou autenticado aqui, o browser vai usar os cookies que estão, apesar de eles não serem acessíveis, os cookies de autenticação não são acessíveis aqui pelo google.com.br, domínios cruzados não acessam cookies, mas se eu fizer uma chamada, como eu estou autenticado, o browser vai enviar o cookie da sessão de autenticação lá. Então, eu conseguiria fazer uma, desse site aqui, fazer uma coisa em nome do usuário, fazer uma transação no nome dele, um débito, alguma coisa assim, é um exemplo desse ataque. Então, o que a gente acaba fazendo para poder evitar esse ataque, que é, pegando aqui o acrônimo, vou até colocar o acrônimo aqui de cross-site request foraging, que é o outro site fazendo a requisição para poder fazer uma operação em nome do usuário.

**[04:44]** Quando essa página for carregada, vai ser gerado ali na sessão de usuário um código aleatório, qualquer. Esse código aleatório vem para o meio do nosso HTML. Então, ele fica, inclusive, até fazer um teste aqui, a gente pode pegar talvez um, será que eu consigo achar? Será que eu consigo achar? Ele pode estar no meio do formular, pode estar no campo hidden, pode estar em outro lugar, não tenho ideia de como isso é tratado no Qt Cloak, mas a gente coloca esse código normalmente em um campo hidden, coloca lá, ssrftoken, com esse códigozinho. Então, quando eu faço o salvamento aqui desse formular, é enviado os dados além desse código.

**[05:38]** Então, antes de fazer esse processamento ali, o meu servidor, o meu framework, vai verificar se o código csrf que eu estou recebendo é igual na minha sessão. Se não for igual, então, não necessariamente pode ser um ataque, pode ser que esse código expirou, porque também tem uma política para ser gerado novamente, mas se não está correto, normalmente os formulários pedem reenviar novamente, porque ele recarrega a página, gerou um novo token csrf, e aí você salva ali tudo mais. Mas aí o que acontece nesse site aqui do atacante, ou do código malicioso que está na outra aba ali, que vai tentar fazer a requisição, como esse código está aqui no meio do HTML, ele não tem acesso, ele não sabe.

**[06:35]** Então, quando ele for tentar enviar, ele pode tentar simular um código, não vai ser o que está gerado lá na sessão do usuário. Então, a gente não consegue fazer esse tipo de modificação. Então, o que pode acontecer também, a gente pode até falar que esse ataque de csrf seria o nonce, mas no caso contrário, eu estou fazendo do lado do servidor. Mas o que acontece para poder fazer esse ataque agora na autenticação? Vamos pensar agora em nível aqui do Kikloke. Estou aqui com o meu site, que eu estou fazendo o login, eu como vítima, e eu tenho minha outra aba maliciosa.

**[07:22]** Então, olha só, olha que interessante. Mesmo com o nonce, o nonce não me protege disso, que a gente viu na última aula. Eu posso daqui tentar fazer um... Http, o response barra a barra, localhost na porta 3000, barra callback, mais o code e etc. Como eu estou utilizando aqui o próprio browser que o usuário está manipulando, então, o nonce não me protege disso.

**[08:16]** O nonce é o real que foi gerado, então, o nonce não me protege de csrf. Na verdade, o que a gente vai precisar fazer, no final das contas, também é gerar um outro código, que a gente vai chamar de state params, para poder realizar essa proteção. Quando iniciar aqui o nosso login, a gente vai gerar esse código state, que também vai ser um hash, ele vai ser passado aqui no login, e aí no callback, esse valor do state param, ele não é acrescentado no token, ele vai ser retornado direto na url, e aí a questão é a gente verificar, espera aí, estou recebendo o state param na url.

**[09:11]** Deixa eu verificar se ele bate com o que está na minha sessão, que a gente vai armazenar esse state param, na sessão como fizemos com o nonce. Então, o que vai acontecer é que, quando tiver aqui o site que vai tentar fazer a chamada, ele não tem esse valor do state, então, não vai conseguir fazer mais um ataque de rede também que a gente tem. Então, é justamente essa questão, que toda vez que eu faço uma chamada, envolve passar esse token ali no csrf padrão, a gente passa ali no post, junto com os dados.

**[10:10]** No caso aqui da nossa autenticação, esse valor vai ser passado diretamente na url. Maravilha, pessoal, na próxima aula, a gente vai fazer a implementação dessa proteção. É isso aí, e até a próxima.

---

← [Implementacao do nonce](../m07-ataques-no-authorization-code/f328-m07-a04-implementacao-do-nonce.md) · [Implementando protecao CSRF com state param](../m07-ataques-no-authorization-code/f328-m07-a06-implementando-protecao-csrf-com-state-param.md) →
