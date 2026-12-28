---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 19
titulo: "Testar comportamentos da entidade de assinatura do usuário"
duracao: "08:53"
status: transcrita
conteudo_id: 13469
video_id: "8d4df633-a8cd-4844-a917-bc96e1818d71"
temas: []
---

# Testar comportamentos da entidade de assinatura do usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Testes usar hooks do pest e validar tipo das propriedades](../m11-finalizando-as-entidades/f340-m11-a18-testes-usar-hooks-do-pest-e-validar-tipo-das.md) · [Testar comportamentos de atualizar a entidade de assinatura do usuário](../m11-finalizando-as-entidades/f340-m11-a20-testar-comportamentos-de-atualizar-a-entidade-de.md) →

## Transcrição

**[00:00]** agora vou continuar testando aqui a nossa entidade essa entidade ela é bem complexa porque ela tem bastante ações então a gente tem que testar aqui um por um eu vou testar aquele ID, para isso a gente tem outros testes, a gente já fez isso então deixa eu pegar aqui, para exemplo, um plan test aqui é um teste do ID, quando eu passo o ID esse é um eu troco esse ID para o teste pegar com o nosso UID, nosso objeto de valor New ID e o que eu vou fazer aqui? eu vou mudar esse cara que eu vou criar aqui aí eu vou ter que ter acesso a esse user lá e eu vou ter que ter acesso ao plano lá também então eu faço um dis aqui e aqui eu troco para dis não muda muita coisa mas é que eu consigo ter acesso ao nosso user plano lá aí eu vou trazer essa implementação para cá ou seja, ao invés de ser dessa forma aqui eu faço ao invés de ser plano é subscription subscription ID beleza só que agora eu tenho que passar o UID passo o UID e vamos ver vai rodar todos os testes, porque eu não passei um bom ali beleza vou aumentar isso aqui para ficar separado

**[01:44]** testinho lanço simples semante com o commit e vamos para a nossa próxima ação vamos testar aqui, quando eu atualizo um plano então vamos atualizar um plano teste prove update plano então a gente tem o nosso assinatura, posso dizer que o nosso subscription vou acessar o subscription subscription e vamos chamar o nosso update plano vou passar um novo plano então vou criar aqui um novo plano um novo plano pegado o nosso plano que a gente fez então está aqui o nome e a descrição, ok então eu já criei um novo plano aí eu vou fazer só uma verificação de antes e depois faço aqui expect, fazer uma verificação antes então o plano nome tem que ser qual que é o nome do plano antigo vou pegar o plano que já está lá em cima então faço display name, então isso aqui já vai passar depois que eu atualizo depois que eu atualizo o plano o plano agora

**[03:25]** subscription plano o nome do plano tem que ser esse aqui new plan, tem que bater com este e não com o plano antigo porque agora tem que ser premium poderia até passar aqui o premium para validar porque antes era um outro nome e agora é esse daqui vamos usar daqui e vamos atualizar ok, vamos usar daqui e vamos ver atualizou com sucesso o plano atualizou, perfeito o nosso próximo agora vamos atualizar aqui a data do último pagamento é isso temos o plano, o usuário não atualiza eu posso mudar o plano do usuário tinha um plano A e agora tem um plano B vamos este daqui update last billing last billing eu pego o próprio date last billing beleza faz uma acertação antes para verificar o valor que tinha antes e depois subscription last billing

**[05:05]** tem que ser igual a aqui na realidade eu pego a própria data no formato de string então vou pegar aqui eu vou fazer aqui um format já que é um date format eu pego o ano mês e dia então se eu pego aquela data que eu passei aqui no formato ano, mês e dia vai me retornar isso daqui essa string me retorna a string nesse formato igual a este valor beleza depois que atualizar o valor new date time eu vou passar uma outra data agora vou passar 01 01 de 2026 por exemplo vamos ver se ele atualizou não atualizou porque retornou ano, mês e dia

**[06:49]** eu passei ano, mês e dia ano mês e dia que é o formato que eu defini inclusive com Y e de novo novamente falhou agora foi 2026 que está errado eu precisaria especificar qual é o formato que eu tenho que passar também o formato correto ano 2026 01 dia 25 eu poderia passar o formato full se eu quisesse com time e tudo mais igual eu estava sugerindo aqui mas para mim não faz sentido passou beleza e vamos para o próximo então a gente atualizou este data vamos para o próximo de data também que a gente atualizou o last billing e o end set agora vamos para o end set update end set update end set

**[08:31]** é isso vamos ver passou então vou finalizar aqui para essa aula não ficar tão longa e na próxima aula a gente continua e finaliza as validações do update, do comportamento da nossa entidade e bora continuar

---

← [Testes usar hooks do pest e validar tipo das propriedades](../m11-finalizando-as-entidades/f340-m11-a18-testes-usar-hooks-do-pest-e-validar-tipo-das.md) · [Testar comportamentos de atualizar a entidade de assinatura do usuário](../m11-finalizando-as-entidades/f340-m11-a20-testar-comportamentos-de-atualizar-a-entidade-de.md) →
