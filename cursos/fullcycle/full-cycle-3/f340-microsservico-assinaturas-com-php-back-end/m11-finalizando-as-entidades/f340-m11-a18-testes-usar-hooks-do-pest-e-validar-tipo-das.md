---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 18
titulo: "Testes usar hooks do pest e validar tipo das propriedades"
duracao: "03:47"
status: transcrita
conteudo_id: 13468
video_id: "d06c506e-286a-431d-9fdb-f869f7ad475b"
temas: []
---

# Testes usar hooks do pest e validar tipo das propriedades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Testar o agregado de user subscription](../m11-finalizando-as-entidades/f340-m11-a17-testar-o-agregado-de-user-subscription.md) · [Testar comportamentos da entidade de assinatura do usuário](../m11-finalizando-as-entidades/f340-m11-a19-testar-comportamentos-da-entidade-de-assinatura.md) →

## Transcrição

**[00:00]** O que eu vou fazer aqui? Para facilitar eu vou utilizar os hooks, vamos usar aqui um B4HIT Vou passar uma Function, a Function não vai funcionar para a gente aqui, já que tem várias coisinhas, aí eu pego todo esse código aqui e jogo para cá. Se eventualmente eu for ter acesso a algumas outras coisas, por exemplo o CPF, o endereço, o usuário, outras coisas aqui, eu posso colocar o Então por enquanto o meu interesse é apenas nesse subscription, para que eu consiga acessar todos os nossos métodos. Beleza? Eu poderia também fazer ele fora, mas eu vou querer de forma genérica aqui mesmo, acho que vai atender bem, mas como a gente tem um método que é bem específico aí eu posso fazer para lá, só que eu terei que fazer isso em todos, certo?

**[01:00]** O que eu vou fazer? Vou renomear esse método, no nome dele MagistrateAccessProperties, do nosso subscription, da nossa assinatura, então vamos começar a brincadeira Vamos começar a testar o que realmente importa, uma vez que a gente definiu o hook, vamos pegar a nossa assinatura e o que eu quero acessar aqui? O que a gente tem? Vamos acessar primeiramente o usuário Eu tenho que acessar o user, ele tem que me devolver instanceOfUser, vamos ver se isso aqui vai passar, ele está com o nome aqui ainda Perfeito O próximo é o plano, ele tem que ser uma instancePlano, porque a gente está validando o tipo em si, de cada propriedade Ele está validando o tipo, eu estou validando o tipo, então temos que ser um DateTime É bom também que a gente está validando se eu estou conseguindo acessar ou não A gente tem agora o ativo, ele tem que ser um boolean

**[03:05]** O boolean não existe, deixa eu ver se o bool existe O bool e o cancelado também, a gente está validando agora o tipo de todas as propriedades, embora fique meio redundante Agora a gente amarrou o teste com a implementação das classes, então se eventualmente eu vou lá na classe e mudo o tipo, eu não posso porque eu tenho um teste amarrado Ou eu mudo os dois, ou nem um Beleza, então com isso a gente conseguiu validar aqui os tipos, é isso ai e bora continuar

---

← [Testar o agregado de user subscription](../m11-finalizando-as-entidades/f340-m11-a17-testar-o-agregado-de-user-subscription.md) · [Testar comportamentos da entidade de assinatura do usuário](../m11-finalizando-as-entidades/f340-m11-a19-testar-comportamentos-da-entidade-de-assinatura.md) →
