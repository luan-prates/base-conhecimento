---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Anatomia JWT"
aula: 5
titulo: "Payload"
duracao: "04:26"
status: transcrita
conteudo_id: 15629
video_id: "b8e6d07a-ec1f-4fe4-8381-425632e8a009"
temas: []
---

# Payload

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Anatomia JWT](f428-m03-anatomia-jwt.md)

← [Header](../m03-anatomia-jwt/f428-m03-a04-header.md) · [Tabela das registered claims](../m03-anatomia-jwt/f428-m03-a06-tabela-das-registered-claims.md) →

## Transcrição

**[00:00]** Vamos falar um pouco sobre o payload do token, a segunda parte do token JWT. O payload contém as informações diversas do token, como o nome do usuário, o e-mail, as permissões, além das chamadas head-start climbs, que são informações padrões do token, como quando ele foi criado, quando ele expira e etc. Essas informações são definidas pela RFC 7519, que é a especificação do JWT. Todas as informações dentro do payload, independente de quais sejam, são chamadas de reivindicações ou claims. Essa palavra pode ser um pouco estranha para entender por ser uma tradução direta do inglês, mas claims representa as informações que o token está reivindicando, ou seja, o token está dizendo que o usuário é o João, que ele tem um e-mail tal, que ele expira em tal horário, etc.

**[00:56]** As reivindicações são divididas em três tipos. Headstead CLIMBS, que são as reivindicações padrões do token, como Isher, Subject, Audience, Expiration Time, Not Before, Ished At, DIT, etc. Essas reivindicações são definidas pela RFC do JWT e são comuns a todos os tokens. Alguns tokens podem não usar todas, e isso depende do quão seguro específico você quer ser Por exemplo, se você não se importa com o tempo de expiração do token Não precisa usar o XP Mas se você quer que o token expire em uma hora Você precisa usar o XP Esses nomes são definidos pela RFC para evitar conflitos de nomes Qualquer novo nome padrão deve ser registrado na IANA, na Internet Assigned Numbers Authority.

**[01:48]** Nós podemos ver um exemplo aqui que o issher, que é esse ISS, é quem está emitindo o token, o meu servidor, poderia ser o endereço dele, já o subject ID do usuário, que é a abreviação de sub, e o expiration time é um timestamp com relação a quando esse token vai expirar. Então todas essas informações vão sendo listadas no payload do token. Já as public clients são reivindicações definidas pelo usuário, como nome, e-mail, qualquer coisa que você queira. Essas reivindicações podem ser qualquer coisa desde que não entre em conflito com as reivindicações padrões. E claro que também não sejam informações sensíveis. Lembre-se que o payload é uma informação acessível a qualquer um.

**[02:39]** Então nós podemos definir o name, e-mail, as permissions dele, qualquer coisa que for necessária pode ser encaixada nesse payload. Já as private clients são as reivindicações criadas para um sistema específico como permissões, roles, etc. Também não devem entrar em conflito com as permissões padrões e não devem ter também informações sensíveis. Essas informações são chamadas de privadas justamente porque seu uso é específico de um sistema. Só para ele fará sentido verificar essas informações, porque o token pode ser usado por múltiplos sistemas, mas vamos supor que essa parte de roles e permissions aqui eu poderia até ter um nível superior para colocar que a informação estaria para um sistema X ou algo assim, esse role e permissions só vai ser lido por esse sistema, só vai fazer sentido lá nesse sistema específico que vai utilizar esse token.

**[03:41]** Com isso, percebemos que o JWT não é só um token para garantir autenticação. A partir dele, estamos trocando informações entre sistemas. E essa é uma das principais diferenças para um token opaco. O JWT é transparente e acessível. Qualquer um pode acessar as informações sem dificuldade. Além de que todas as informações que precisamos estão no próprio token, por isso o chamamos de autocontido. Eu vou deixar um material adicional em texto mostrando todas as climes padrões, qual é a sua abreviação, seu significado e por que utilizá-la, porque isso é importante para que você vá aprendendo e vá criando tokens cada vez melhores.

---

← [Header](../m03-anatomia-jwt/f428-m03-a04-header.md) · [Tabela das registered claims](../m03-anatomia-jwt/f428-m03-a06-tabela-das-registered-claims.md) →
