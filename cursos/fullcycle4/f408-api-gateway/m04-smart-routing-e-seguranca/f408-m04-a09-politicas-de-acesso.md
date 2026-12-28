---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Smart Routing e segurança"
aula: 9
titulo: "Politicas de acesso"
duracao: "03:37"
status: transcrita
conteudo_id: 16254
video_id: "d09cf8d7-fee7-4f53-a2cc-8fdc723e1a87"
temas: []
---

# Politicas de acesso

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Smart Routing e segurança](f408-m04-smart-routing-e-seguranca.md)

← [Autorização baseada em contexto](../m04-smart-routing-e-seguranca/f408-m04-a08-autorizacao-baseada-em-contexto.md) · [Desprovisionamento](../m04-smart-routing-e-seguranca/f408-m04-a10-desprovisionamento.md) →

## Transcrição

**[00:00]** Bom, agora com essa conversa que a gente teve aqui minimamente sobre autorização, talvez você deva estar se perguntando como que você poderia implementar um fluxo RBAC ou um fluxo ABAC, ou fazer uma análise de autorização contextual ali, ou de repente como você poderia fazer para validar os scopes que vêm presentes no token JWT. Uma boa opção disso é o OPA, que é o Open Policy Agent, que ele tem por objetivo a gente ter uma forma de separar as regras de autorização e as nossas políticas de decisão da lógica da aplicação, né, ou seja, ele atua ali como um PDP, um Policy Decision Point, né, que aí ele responde muito ali de maneira boleana, ou seja, ele permite ou não permite, que é o Allow ou Deny, ou às vezes ele pode até retornar um objeto mais estruturado ali.

**[01:08]** O OP trabalha com uma linguagem própria, que é o Rego, mas ela não é muito complicada de se escrever as regras ali. Aqui tem um exemplo onde você seta que o allow é falso por padrão e depois você consegue imputar vários blocos de lógica allow ou deny e aí você escrever várias lógicas boleanas aqui nesse contexto aqui ou escrever funções que vão avaliar coisas que vão dar um resultado dessa avaliação dessa política para a aplicação que está pedindo com base no contexto que ela está enviando, com base no input que ela está fazendo dentro do OPA, se aquela política permite ou não, dado o contexto, aquela aplicação ou aquele usuário conseguir o acesso.

**[02:00]** As vantagens aqui é a centralização de lógica de autorização em ambientes distribuídos. Na empresa que eu trabalho hoje, a gente usa a OPA em algumas partes da solução. Facilidade de governança de políticas em larga escala. Então, no OPA você consegue criar várias regras lá dentro, vários arquivos diferentes de regras, inclusive. E ele é de fácil integração com ecossistemas amplamente utilizados. Então, o Kong, ele já tem uma, na versão Enterprise, ele tem um plugin que você consegue integrar se você estiver usando o Kong Gateway ou o Kong Ingress Controller, no caso do Kubernetes, você consegue integrar ele através de um plugin. Ele consegue chamar um O de um plugin, ele consegue chamar um OPA logo após ele validar um token JWT, por exemplo.

**[02:52]** Ou, por exemplo, o Kubernetes, para quem talvez conhece um pouco mais de administração, a gente tem uma parte da solução do cluster que são os admission controllers, que já vem algumas coisas pré-implementadas, inclusive, mas são os admission controllers, que já vem algumas coisas pré-implementadas, inclusive, mas aqui, por exemplo, um contexto de uso de OPA, muitas vezes pode ser num image policy dentro do Kubernetes, onde você pode avaliar se aquela imagem que está sendo implantada naquele cluster, vem dos registries que são autorizados pela governança da sua empresa. Então, ele é bem, o OPA como solução, ele é bem flexível.

---

← [Autorização baseada em contexto](../m04-smart-routing-e-seguranca/f408-m04-a08-autorizacao-baseada-em-contexto.md) · [Desprovisionamento](../m04-smart-routing-e-seguranca/f408-m04-a10-desprovisionamento.md) →
