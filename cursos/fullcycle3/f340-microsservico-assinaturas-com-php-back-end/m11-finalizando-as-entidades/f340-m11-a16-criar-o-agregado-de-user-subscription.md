---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 16
titulo: "Criar o agregado de user subscription"
duracao: "09:25"
status: transcrita
conteudo_id: 13466
video_id: "ec7f7f04-043e-4f71-a531-6edc3685f9c8"
temas: []
---

# Criar o agregado de user subscription

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Testar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a15-testar-a-entidade-plan-cost.md) · [Testar o agregado de user subscription](../m11-finalizando-as-entidades/f340-m11-a17-testar-o-agregado-de-user-subscription.md) →

## Transcrição

**[00:00]** Então agora a gente chega na nossa próxima entidade, que é justamente a entidade de User Subscription. Como a gente já tem User e Plano, então tá bem fácil implementar ela. Novamente, como disse, a criação dessa entidade, como a gente já fez de forma bem detalhada nos módulos anteriores, especialmente de plano e também de usuário, nessa agora a gente pode ser um pouco mais produtivo, mais direto ao ponto. Então, bora fazer isso aí. Vamos começar com esse cara aqui. Então aqui dentro de Source, Core, aqui está o New Folder. Por esse módulo de User Subscription, teremos o nosso Domain. Dentro do Domain teremos nossas entidades. E aqui a gente coloca o nosso User Subscription. Eu vou copiar de algum outro que já tem plano. Vou pegar daquele Plano Closed, que é o mais simples. E agora a gente coloca o que é respectivo a esse cara. Então a gente tem Plano Closed, a gente vai colocar User Subscription. Perfeito? Então o que nós temos aqui? Primeiro, o que a gente tem? Uma entidade tem ID, se ela não tiver ID não faz sentido. Segundo ponto, temos o User, que é a nossa próxima entidade. Esse é um agregado com outras entidades.

**[01:34]** O User. Temos o Plano. O próximo que é o plano. Cuidado para importar do lugar certo. Aí nós temos o EndZap, que é do tipo DateTime. ProtectedDateTimeEndZap, que é quando se encerra essa assinatura. LastBilling. Ativo, um boolean.

**[02:32]** Se está ativo ou não. E um cancelado, para dizer se está cancelado ou não, que é do tipo boolean também. Perfeito. Então essas são as propriedades. O que eu vou poder atualizar deste plano do usuário? Porque tem que ter um comportamento para essa justificar. No Update, eu vou permitir atualizar, por exemplo, o usuário não faz sentido, eu posso trocar o plano. O plano eu acho que faz bastante sentido. Um plano. O que mais que eu vou permitir alterar? Eu vou permitir alterar a data de encerramento. Vou pegar os caras aqui também. LastBilling. Posso, eventualmente, atualizar, dependendo do clima só para isso. Modo, por exemplo, Update LastBilling. Para atualizar o último pagamento. Porque toda vez que eu atualizar, ou seja, assinar todo o usuário, eu vou lá e insiro o valor do último pagamento. Isso faz sentido em um método específico só para essa ação de atualização. Outra para cancelar, outra para inativar, enfim. Essa que fica um pouco mais complexa, essa entidade. Eu vou pegar aqui o plano, vou passar um novo plano. Aliás, eu posso até criar um bem específico para cada um dos itens. Se eu estou presentendo Update, Plano. Aí eu passo apenas o plano. Aí novamente eu chamo a validação. Eu posso ter um agora chamado de Update, por exemplo, UpdateUser não faz sentido, zero. Eu atualizarei

**[04:21]** o próprio usuário com a entidade do usuário. Eu posso até chamar aqui de UpdatePlanoSubscription. Embora o próprio modem já, ou seja, a própria entidade já está bem clara que é Subscription. Não faz sentido ficar redundante. Esse é o que o Teco Ancobol fala bastante no seu livro de Geek & Code. Próximo então, vamos atualizar este. UpdateLastBilling. Aqui vamos usar um DateName. Eu pego o nosso LastBilling e atualizo ele. Esse EndZeta é bem interessante.

**[05:15]** Veja que essa entidade tem bastante comportamento. Vamos atualizar este e este. Eu posso trocar o plano do usuário. E a gente tem um que ativa e um que desativa. Vamos pegar aqui. Public Function Active. Vai retornar um Void. Aqui ele vai pegar o plano atual e ativar.

**[06:09]** Posso ter um Deactive para desativar. Deactive. Inativa. Passo a falar para Falsa. Beleza? Um ativa o plano, outro inativa o plano do usuário. E eu posso ter mais um também para cancelar. Cancela. Cancel.

**[06:58]** Vai pegar o nosso. Passo para Falsa. Beleza? Beleza? A gente tem um Cancela. Vai reativar. Vai pegar o Cancel e passar para True. Beleza? Devaloração. O que eu posso ter? Por que eu não vou receber os valores aqui? Os chips estão bem específicos. Por exemplo, eu estou indo passar um valor de dateTime e ele não vai aceitar. Se eu não passar um valor de dateTime ele não vai aceitar. Um valor de Boolean ele não vai aceitar.

**[07:44]** Então, a valoração ficou bem simples. Eu vou deixá-lo aqui, mas não implementado. Beleza? A única coisa que eu poderia validar também é a data de assinatura. Por exemplo, esse cara aqui. Eu poderia verificar se ele não passou de 200 anos. Se fizer sentido para o meu business aqui, talvez sim. Mas, no geral, o próprio chip em si já vai validar bem esses valores. Então, a própria entidade se valida pelos próprios tipos. Beleza? Deixa eu pensar aqui. Vamos rever aqui os métodos. Eu posso atualizar o plano.

**[08:30]** Eu posso atualizar a última data de pagamento. Eu posso ativar essa assinatura. Ou seja, ativar. Posso inativar ela. Eu posso cancelar. Esse reativo ficou estranho. Ficou parecendo que eu estou reativando. Vamos aqui de cancel. Subscription. Enfim, ativo. Vou deixar assim por enquanto. Depois eu peço outro nome e a gente muda aí. Esse aqui atualiza o vencimento da assinatura. E validação, por enquanto, não precisa.

**[09:16]** Vou dar um composer paint aqui, só para corrigir o código. E está feito. Então, é isso aí. E bora continuar.

---

← [Testar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a15-testar-a-entidade-plan-cost.md) · [Testar o agregado de user subscription](../m11-finalizando-as-entidades/f340-m11-a17-testar-o-agregado-de-user-subscription.md) →
