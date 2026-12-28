---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Ataques no authorization code"
aula: 1
titulo: "Sobre riscos de seguranca e a importância de ter fundamentos"
duracao: "04:37"
status: transcrita
conteudo_id: 10975
video_id: "a88a4e63-5494-40f0-ac87-592505279408"
temas: []
---

# Sobre riscos de seguranca e a importância de ter fundamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Ataques no authorization code](f328-m07-ataques-no-authorization-code.md)

← [Trocando um authorization code pelos tokens](../m06-fluxo-de-auth-authorization-code/f328-m06-a03-trocando-um-authorization-code-pelos-tokens.md) · [Replay attack](../m07-ataques-no-authorization-code/f328-m07-a02-replay-attack.md) →

## Transcrição

**[00:00]** Salve das belezas, continuamos essa saga aqui no CodeFlix, nossa diminuição do catálogo. Agora nós iniciamos um capítulo bem legal, ele vai dar uma visão sobre como que as coisas funcionam por debaixo dos panos aqui na autenticação, que nem tudo é tão perfeito quanto parece. O mundo real, ele vai envolver uma série de riscos e a gente precisa estudar e entender essa base como a gente está entendendo para saber das consequências, saber dos riscos que envolvem trabalhar com a autenticação. A gente precisa sempre lembrar daquela máxima que não existe nada 100% seguro. Nem HTTPS, nem qualquer outra coisa que você vai imaginar é 100% seguro.

**[00:47]** É no momento seguro até que alguém consiga arrumar uma forma de fazer um ataque. E a gente vai ver, nesse capítulo aqui, os riscos que envolvem o Authorization Code da forma que nós estamos trabalhando com ele. Aquela forma que nós estamos trabalhando seria muito recomendado para um ambiente muito seguro ou que não envolve muitos riscos para a sua aplicação. Se acontecer alguma vulnerabilidade de autenticação, isso não vai ser uma catástrofe. Mas daquela forma que a gente está trabalhando ali envolve várias brechas que atacantes vão poder utilizar ou para poder pegar o acesso do usuário ou para poder fazer, inclusive, o usuário logar num client que não era o client que ele devia logar.

**[01:41]** Enfim, a gente vai ver isso aqui durante o capítulo. Então, essa aula aqui serve como uma introdução para o que a gente vai ver no final das contas, que é focado no Authorization Code. Mas o que eu recomendo aqui é que você, na hora de implementar esses fluxos de autenticação, autorização do OAuth, no mínimo, pegue ali a documentação do QCLO, que é a documentação lá bem vasta, fala, inclusive, de vários riscos de segurança que você tem que se tocar. E também recomendo aqui a RFC 6749, que fala, justamente, sobre a implementação do OAuth 2. Então, aqui no índice, aqui abaixo, nós temos o Authorization Code.

**[02:32]** E aí, a gente tem outros documentos aqui falando. Tudo o que a gente vai ver aqui nesse capítulo está descrito nessa RFC e também lá na documentação do QCLO. Aqui, eu trago uma provocação. Muitas vezes, a gente utiliza muitas coisas sem saber ali os fundamentos ou não querendo entender detalhes. Vou dar um exemplo, fazer uma analogia de uma coisa que a gente não se preocupa muito e não tem que se preocupar, porque a gente não é especialista nisso. Estou dirigindo um carro. Você sabe, você sabe me falar como funciona o motor por debaixo dos panos e os detalhes? Não. A gente, como usuário do carro, não precisa saber desses detalhes.

**[03:21]** A gente vai começar a se preocupar com esses detalhes quando o carro não funciona, então abre lá o motor, verifica alguma coisa. Mas você, como mecânico, mecânico que não é da parte elétrica, ali da parte mecânica mesmo, você vai precisar saber dos detalhes do motor. Essa é a analogia que eu estou fazendo. Então, o usuário, ele não tem a responsabilidade de saber desses riscos aqui, mas você, como profissional, está trabalhando com a aplicação, você tem que saber, pelo menos, os riscos básicos. Então, isso exige da gente essa leitura. Então, a provocação, muitas vezes, a gente vai usando as coisas no automático, pega ali a biblioteca e acredita que está tudo ok até você sofrer um ataque, até acontecer alguma coisa que você não esperava.

**[04:11]** Então, aí sim que você vai precisar correr atrás, estudar e etc. Então, vamos começar aqui uma nova saga, a gente vai corrigir os riscos de segurança do Authorization Code para ter esse padrão de forma mais segura para poder ser implementado. Então, vamos seguir na nossa saga, é isso aí. E até a próxima.

---

← [Trocando um authorization code pelos tokens](../m06-fluxo-de-auth-authorization-code/f328-m06-a03-trocando-um-authorization-code-pelos-tokens.md) · [Replay attack](../m07-ataques-no-authorization-code/f328-m07-a02-replay-attack.md) →
