---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Smart Routing e segurança"
aula: 6
titulo: "Zero trust"
duracao: "03:18"
status: transcrita
conteudo_id: 16251
video_id: "3efdabbe-3519-4212-ab34-73711d4898ff"
temas: []
---

# Zero trust

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Smart Routing e segurança](f408-m04-smart-routing-e-seguranca.md)

← [Segurança com API Gateway](../m04-smart-routing-e-seguranca/f408-m04-a05-seguranca-com-api-gateway.md) · [Autenticação em API Gateway](../m04-smart-routing-e-seguranca/f408-m04-a07-autenticacao-em-api-gateway.md) →

## Transcrição

**[00:00]** Nunca confie e sempre verifique. Bom, acho que essa frase já fala bastante, né? Vamos falar rapidamente sobre o Zero Trust. O Zero Trust é um modelo de segurança, tá? Então, ele tem ali alguns princípios que a gente vai ver daqui a pouquinho, mas basicamente ele tem uma forma de pensar onde nenhuma entidade, seja ela externa à empresa, seja ela interna à empresa, ela deve ser considerada como confiável. Então, partindo dessa premissa, toda entidade tem a sua identidade, seu contexto e políticas sempre sendo validadas antes de conceder qualquer acesso.

**[00:49]** E aí o Zero Trust tem aqui talvez cinco princípios, que é a verificação contínua, ou seja, a cada requisição, a autenticação e a autorização, ela é sempre validada. Seja ela certificado, seja ela tokens, verificando o contexto. Ela adota o princípio do list privilege, do menor privilégio. Então, quando a gente concede scopes, quando a gente concede permissões, é sempre necessário que aquele usuário ou aquela aplicação precisa ter acesso. Isso acaba reduzindo o impacto de invasões e introdução de falhas.

**[01:35]** Então, quando a gente coloca aquelas permissões muito abrangentes, quando a credencial falha, pode ser um grande problema. Quando a credencial falha, pode ser um grande problema. Realizar segmentação de rede ou micro segmentação. A ideia aqui é que a gente tem as aplicações meio que isoladas por zona. E garantindo que aquelas aplicações só consigam acessar determinadas outras aplicações. Então aqui um exemplo aqui. A aplicação de pagamento não acessa diretamente a APIs de marketing, por exemplo. Autenticação e autorização fortes. Então, é só a gente não implementar, talvez, só uma autenticação a nível de aplicação, talvez a gente tenha alguma coisa a mais a nível de infraestrutura, como um MTLS, ou se é, talvez, na visão de um usuário, a gente colocar um MFA, que é Multifactor Authentication, colocar autorização com base em contexto, que a gente tenha entidade, e alguns outros atributos que a gente ajuda a validar validar se dinamicamente, né, se aquele acesso é um acesso saudável para a nossa infraestrutura, né, seja através do IP, horário, dispositivo, localidade, né, e ter visibilidade e auditorias contínuas, né, não é só a questão de monitorar os acessos e logs, mas talvez ter ferramentas para detectar se existe alguma anomalia, algum padrão naqueles acessos que pode fazer com que a gente entenda que estamos tendo um incidente de segurança naquele contexto.

---

← [Segurança com API Gateway](../m04-smart-routing-e-seguranca/f408-m04-a05-seguranca-com-api-gateway.md) · [Autenticação em API Gateway](../m04-smart-routing-e-seguranca/f408-m04-a07-autenticacao-em-api-gateway.md) →
