---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "ID e Access Token"
aula: 3
titulo: "Gerando um-id_token"
duracao: "06:55"
status: transcrita
conteudo_id: 10922
video_id: "d4a59389-2d19-40a9-863e-6ed5d130acbf"
temas: []
---

# Gerando um-id_token

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [ID e Access Token](f328-m04-id-e-access-token.md)

← [Gerando um access_token](../m04-id-e-access-token/f328-m04-a02-gerando-um-access-token.md) · [Como vamos estudar os fluxos de autenticação](../m05-fluxos-de-autenticacao/f328-m05-a01-como-vamos-estudar-os-fluxos-de-autenticacao.md) →

## Transcrição

**[00:00]** Salve, Zé da Beleza. Continuamos a saga aqui no Kikloke. Na última aula, nós geramos o primeiro token do Kikloke, que foi o access token. A gente entendeu que esse access token ali faz parte do Auth2. Ele é usado para você poder mandar ali, junto com a sua requisição, para o próprio Kikloke, para você poder consumir as informações dele, ou para as aplicações do seu ecossistema, para poder garantir que você, de fato, está autorizado a consumir os recursos. Mas, como nós estamos trabalhando com o API de Konect, nós temos a autenticação do usuário que foi gerada pelo Kikloke. Então, como a gente faz o acesso, a geração desse ID token? Precisa de fazer uma outra requisição?

**[00:46]** Não. Aqui na nossa própria requisição que foi feita, a gente já consegue pedir para ele incluir o ID token, porque, por padrão, ele só retorna o access token, justamente porque, muitas vezes, ou a maioria das vezes, a gente nem precisa desse ID token, porque a gente já tem as informações do próprio usuário no próprio access token. Então, vou deixar essa requisição aqui, como, sei lá, gerando access token. E aí, eu vou duplicar. E aqui eu estou gerando o access token e ID token. O que eu tenho que fazer para poder inserir o meu ID token?

**[01:33]** Eu até coloquei o I esperando que o Copilot preenchesse isso para mim, porque isso aqui é muito emblemático. A gente vai entender ainda, usar um pouco mais a questão dos escopos, que a questão do escopo também faz parte do OAuth2. O escopo significa que eu estou pedindo acesso de determinadas informações. Podem ser tanto dos próprios usuários, do client, ou do Key Cloak, de uma forma geral. Tenho vários tipos de escopos padrões ali do Key Cloak. Então, esse OpenID significa que eu quero ter acesso à informação do OpenID. Ao fazer essa requisição, nós vamos ter o ID token também retornado aqui, que vai ser também o JWT, não tem diferença nenhuma.

**[02:27]** Porém, ele tem informações um pouquinho diferentes em relação ao access token. Aqui está o access token que foi gerado na última aula, a gente tem a lei de expiração e tal. O session state, que é o ID da sessão que foi gerada lá no Key Cloak. Se você acessar o banco de dados, você vai ver essa ID de sessão lá. Essa sessão é gravada no banco. Então, eu vou colar aqui o meu ID token. E a gente vai ver que ele é mais simples, ele é menor que o access token, porque ele não vai ter aquelas informações de autorização. Normalmente, não é incluído aqui. A gente tem aquelas roles em nível de realme, em nível do client, posso também ter outras informações. Essas informações, elas ficam no token de acesso.

**[03:13]** A ID token é só relativo à autenticação que aconteceu, do padrão do OpenID Connect, que adicionou a camada de autenticação. Então, a gente vai ter também aqui a nossa expiração, que está de cinco minutos. Acho que é o padrão que está lá dentro, pelo que eu me lembro do tempo de vida do token. Tem o próprio subject, que é o mesmo ID do usuário, que é quem é o sujeito do token, que é o dono dessa informação. Tem a sessão que foi gerada. Agora, no caso, foi gerada uma outra sessão para essa nova autenticação que foi feita, o e-mail está verificado, informações relativas. Fazendo uma comparação em relação ao token que estava aqui, a gente vai ver que no formato dos dados, o access token já contém todas as informações do ID token.

**[04:08]** Então, o ID token serve como uma formalização. Pode acontecer, às vezes, de você pegar um outro servidor de identidade, que não vai incluir muitas informações ou nenhuma do próprio usuário no access token, e ele deixa para o ID token. Então, o ID token tem que existir, porque aconteceu autenticação ali dentro do padrão, mas ele pode ser útil para você poder colocar, condensar informações mais específicas do usuário, ou acessar essas informações ali, em vez de colocar no access token. Porque a gente tem que pensar em tomar cuidado com o tamanho de um JWT, isso é só um aviso, a gente pode falar isso depois em aulas mais para frente, que quanto maior é o JWT também, pode ficar inviável para as comunicações que vão acontecendo, porque isso aqui consome dados ali na rede, porque eu estou trafegando tanto enviando quanto devolvendo em respostas.

**[05:13]** Então, se ele é maior, ele vai fazer com que tanto a minha requisição quanto a minha resposta fiquem maiores, aumentando a latência dessa comunicação. Então, eu não estou falando que nesse caso aqui vai acontecer isso, mas vamos supor que você tenha uma aplicação que tenha muitas regras de autorização, isso é um dos principais problemas que acontece, aí você quer incluir todas essas regras aqui no payload do token. Aí ele fica enorme e começa a gerar latência e um monte de outros problemas, aí tem alternativas para a gente poder trabalhar, mas é só um aviso que fica aí para vocês. Então, lembrando que não precisaria necessariamente colocar o scope aqui, porque a autenticação já é gerada internamente lá, mas se você quiser ter acesso aos dois tokens, se inclui o scope OpenID.

**[06:06]** E lembrando que quando a gente vai realizar uma comunicação com alguém que vai exigir que você esteja autenticado pelo KeyCloak, a gente envia access token, a gente não envia o ID token, que é apenas a formalização da autenticação. Isso precisa ficar bem claro aí na cabeça de vocês. Show de bola, pessoal. Então, nós já tivemos aqui o primeiro cenário, o primeiro contato com a autenticação do KeyCloak em baixo nível, quando ela está acontecendo, o contato com os tokens. Agora, a gente pode começar a trabalhar com a visão dessa autenticação de um modo geral. Isso vai ser bem legal e você vai consolidando o conhecimento aqui durante as aulas. Então, vamos seguir na nossa saga.

**[06:52]** É isso aí e até a próxima.

---

← [Gerando um access_token](../m04-id-e-access-token/f328-m04-a02-gerando-um-access-token.md) · [Como vamos estudar os fluxos de autenticação](../m05-fluxos-de-autenticacao/f328-m05-a01-como-vamos-estudar-os-fluxos-de-autenticacao.md) →
