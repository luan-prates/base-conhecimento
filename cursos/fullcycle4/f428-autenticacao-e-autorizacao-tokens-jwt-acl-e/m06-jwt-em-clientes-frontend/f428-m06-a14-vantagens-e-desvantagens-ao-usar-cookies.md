---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 14
titulo: "Vantagens e desvantagens ao usar cookies"
duracao: "06:30"
status: transcrita
conteudo_id: 15744
video_id: "bebf33c6-150a-4198-a511-849b80caaf53"
temas: []
---

# Vantagens e desvantagens ao usar cookies

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Cookie http only - logout no back-end e front-end](../m06-jwt-em-clientes-frontend/f428-m06-a13-cookie-http-only-logout-no-back-end-e-front-end.md) · [Introdução aos modelos de autorização](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a01-introducao-aos-modelos-de-autorizacao.md) →

## Transcrição

**[00:00]** Agora vamos falar, como a gente falou lá por local storage, sobre vantagens e desvantagens dos cookies. Poderia usar o não HTTP only, que aí nós já falamos que é parecido com local storage, porque ele seria acessível, mas a gente está focando aqui mais no não HTTP only. A vantagem, a gente viu ali justamente, que é a restrição desse acesso. Você ainda tem ali o secure e mais algumas políticas do browser, impedindo que algum script, quando a gente está falando de XSS, injetar algum script ali no browser. E aqui é o tal ponto, vamos sempre lembrar que você tem a aplicação single page application, você está usando, às vezes, uma lib para HTTP fora do FAT, está usando lib para formatação de data, formatação de número e outras coisas, e qualquer lib dessa é um potencial para que código seja injetado.

**[01:07]** Você pode até procurar, inclusive eu estava olhando hoje, uma vulnerabilidade do Axios, que é um dos libs mais famosos, para quem mexe com front-end, se você faz uma configuração do Axios instance, aí você acaba passando ali o http://3000, por exemplo. Aí você pega essa instância e faz um get. Em uma versão específica, se algum atacante passar aqui o endereço de novo, por exemplo, ataque.com, ele faz o envio para esse ataque.com da chamada ao invés de fazer para o localhost.com.

**[02:06]** Então, isso aqui poderia estar vindo, sabe de onde? Você poderia ter um user ID que o atacante conseguiu colocar, ou talvez até um e-mail, ele conseguiu fazer com que colocasse o valor desse endereço ao invés da informação que deveria vir e fez a chamada que está querendo pegar o ID do usuário e se você estivesse usando local storage com header HTTP a gente não faz o envio manual? Pois é. A gente não faz o envio manual? Pois é. A gente não faz aqui o envio via Alphabarer? Seria enviado. No caso do cookie não, por conta do domínio que iria se diferir e a política do browser também. Agora depende, né? Se você tiver um browser mais antigo, enfim. Então, essa restrição do token, ela ajuda em muitas coisas, mas aí tem um ataque que você pode pegar em vários sistemas.

**[03:22]** Sistemas mais antigos tem muito disso. Que a gente vai falar depois, que mais antigos tem muito disso. Que a gente vai falar depois que é o CSRF token. Ou melhor, CSRF só, não tem token. Já que o token é enviado para o endereço, para esse aqui sempre, não precisa fazer nada, eu posso tentar forçar uma operação ali para o sistema de saque de qualquer coisa assim, já pensou? Tentar forçar uma operação de saque, fazer um PIX para uma conta qualquer então eu tenho que criar um novo valor aqui de sessão, depois a gente vai entrar nisso pra poder evitar isso, então de qualquer forma não é só porque eu estou trabalhando com cookie e http only se eu trabalhasse com cookie normal ou com cookie não http ele é enviado automaticamente aí cai aqui então eu não tenho nenhum cenário 100% seguro a gente vai ter até aplicações que não se armazena nada fica tudo em memória, enfim você vai ter várias estratégias o ponto é que você tem que ficar ligado de como que local storage funciona as vulnerabilidades de como que local storage funciona, as vulnerabilidades, de como que funciona as opções, as vulnerabilidades e o contexto da sua aplicação, os tipos de usuários que vão manipular a sua aplicação.

**[04:56]** Tudo isso conta. Tudo isso faz parte do risco. Como eu tinha falado algumas aulas atrás, você pode ter a sua aplicação e a aplicação do Google. A sua aplicação, com certeza, vão ter muito menos invasões, não significa que ela não vai ser invadida do que o Google. de tentativas de invasão diária. Sua aplicação pode ter muito menos. Ou podem ter ataques muito menos sofisticados. Então é o risco que a gente quer correr. Às vezes a sua aplicação, se acontecer qualquer coisa, você recupera e tal, não vai ter muitos problemas. Agora o Google, se acontecer uma invasão, vazamento de dados ou qualquer coisa assim, pode custar milhões no processo.

**[05:47]** Então a gente tem que ficar ligado nisso. Na parte de ataques, a gente fala sobre esses pontos e volta novamente a... que vai ter ataques do lado back, do lado front. Nós repassamos essas informações novamente, mas fica então essa parte do front que foi bem legal essa construção, essa visão. Espero que você tenha gostado de todo esse arco que a gente foi fazendo aqui. Não é apresentar de fato a solução que você vai usar, porque não existe a solução correta, porque existem outras formas também. O ponto é mostrar formas diferentes de fazer e você vai tomar a decisão de qual é que você vai usar na sua aplicação.

---

← [Cookie http only - logout no back-end e front-end](../m06-jwt-em-clientes-frontend/f428-m06-a13-cookie-http-only-logout-no-back-end-e-front-end.md) · [Introdução aos modelos de autorização](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a01-introducao-aos-modelos-de-autorizacao.md) →
