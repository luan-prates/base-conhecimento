---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Segurança e boas práticas"
aula: 4
titulo: "None attack"
duracao: "06:20"
status: transcrita
conteudo_id: 15808
video_id: "f47af001-385c-47ae-82f3-1a15be3304f1"
temas: []
---

# None attack

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Segurança e boas práticas](f428-m09-seguranca-e-boas-praticas.md)

← [RS256 as HS256 Attack](../m09-seguranca-e-boas-praticas/f428-m09-a03-rs256-as-hs256-attack.md) · [XSS Attack](../m09-seguranca-e-boas-praticas/f428-m09-a05-xss-attack.md) →

## Transcrição

**[00:00]** Vamos falar do non-attack, que tem a ver com aquele algoritmo non que nós vimos lá atrás no curso. Nós vimos que uma variação válida do JWT é gerar somente as duas primeiras partes com o header e com o payload, não tem assinatura. Isso aqui é muito utilizado para ambientes mais seguros ou para poder ficar trafegando informações do header, do servidor e do cliente. do header do servidor e do cliente. Obviamente nós não devemos confiar, mas podem ter aplicações que estão sujeitas ao ataque do non. Justamente que como não vai ser validada assinatura nenhuma, a nossa validação ali faz um bypass e acaba passando. Então imaginando que eu tenha um token desse tipo aqui, nós podemos ter o primeiro cenário, que é você tem uma Lib que está vulnerável a isso.

**[01:05]** você pode, por acidente ou alguma coisa da sua aplicação, por algum motivo, você tem o secret aqui, ou não tem, pode ser um null, aconteceu alguma coisa que você não conseguiu ler a variável de ambiente, mas não é especificado qual é o algoritmo de assinatura. É o mesmo problema do ataque passado, do RS256 e HS-256. Como vai ser o token que está ditando as regras e a biblioteca está aceitando? Mesmo que eu estou passando o secret aqui, ela viu que é o non, então ela desconsidera. Já tiveram muitas libs que tiveram essa vulnerabilidade. As libs mais conhecidas não, mas cuidado, porque muitas vezes você pode ter uma aplicação legada. Então esse ataque aqui costuma acontecer em aplicações que são mais antigas, justamente por usar versões mais antigas destas bibliotecas.

**[01:58]** Mas acaba-se que hoje, quando você passa um secret aqui, mesmo forçando um non, ele vai mas o erro na verdade foi porque eu não importei o JWT. Ele está falando que a assinatura é requerida, então no caso aqui eu teria que passar um null e ainda colocar o algoritmo non.

**[02:48]** Então, ponto é, nunca deixe isso aqui vazio em hipótese nenhuma. Mesmo que você está trabalhando com o non, passe ali o non como algoritmo que está disponível. Então vamos separar isso aqui como é vulnerabilidade de non-atac para aplicações legadas que utilizam bibliotecas mais antigas. Você tem que verificar se a bibliotecas mais antigas. Você tem que verificar se a biblioteca tem essa vulnerabilidade ou não. Você consegue checar ali nos changelogs ou algo do tipo. Mas existem aplicações que tem uma necessidade mais complexa.

**[03:38]** Pode ter um servidor de identidade que você está criando para poder atender a vários tipos de aplicações que vão usar vários tipos de tokens. Isso é possível. Então você recebe o token, faz um decode complete para que seja capturado o header. Então, já que eu posso trabalhar com vários algoritmos, eu vejo se é HS256, então a minha chave secreta vai ser MySecret. Se for RS256, então vai ser o meu certificado privado. Mas aí você esquece de colocar uma condição aqui de fallback e acaba fazendo isso aqui, passando o token, o secret, que a princípio não está definido, né?

**[04:29]** Vamos supor que a gente criasse ele aqui com um null, com um vazio, no caso JavaScript. Mas é que o algoritmo está sendo definido pelo token. Então, se eu pegar esse token aqui e passar para cá, será que eu consigo fazer a extração do payload? Olha só. Na verdade, aqui, vou fazer um console.log, porque já deu certo, não deu erro. log, porque já deu certo, Olha só. ele não deu erro. Olha só. Esse console.log aqui é porque eu tinha colocado algo lá dentro do JSON Web Token de acordo com a última aula, mas eu consegui fazer invasão. Você pode olhar para isso aqui e não fazer sentido, mas tem aplicações que lidam com vários tipos de algoritmos de assinatura.

**[05:24]** Então você vai forçar o nome, ele vai cair aqui no fallback, o secret é no, e o algoritmo você está pegando direto. Então dessa forma que o atacante pode determinar o que ele quiser no token para poder fazer a invasão. Ele tem acesso dependendo do que ele colocar ali pelo próprio payload. Então tem que ficar muito ligado com isso. A lição, mais uma vez, é, vamos até pegar o outro index aqui, não deixe o token determinar qual é o algoritmo para verificar a assinatura. É porque nesse caso aqui, se eu não tivesse nenhum dos dois para poder mudar a minha Secret, eu deveria retornar no Wave informando que esse token não é compatível, é inválido, enfim, um 401 com uma mensagem dessa já seria mais que o suficiente, mas vamos ficar atentos.

---

← [RS256 as HS256 Attack](../m09-seguranca-e-boas-praticas/f428-m09-a03-rs256-as-hs256-attack.md) · [XSS Attack](../m09-seguranca-e-boas-praticas/f428-m09-a05-xss-attack.md) →
