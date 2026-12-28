---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validando a Entidade de Plano + TDD"
aula: 3
titulo: "TDD validando a description da entidade"
duracao: "07:42"
status: transcrita
conteudo_id: 12778
video_id: "be896040-868f-4170-945c-d5d607aad74c"
temas: []
---

# TDD validando a description da entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validando a Entidade de Plano + TDD](f340-m06-validando-a-entidade-de-plano-tdd.md)

← [Garantir que a entidade esteja validada](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a02-garantir-que-a-entidade-esteja-validada.md) · [TDD adicionando comportamento na entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a04-tdd-adicionando-comportamento-na-entidade.md) →

## Transcrição

**[00:00]** Então, continuando nossas validações da nossa entidade aqui, vamos criar novamente mais um teste, agora a gente vai validar a description, então duplique esta aqui, muito cuidado para não esquecer aqui de mudar o nome, tem que escrever exception quando description mesmo, se você pensar uma documentação melhor aqui, pode colocar conforme você quiser, a description eu vou personalizar, vou falar que ela não pode ser mais do que por exemplo 10 mil caracteres, ai eu vou inclusive validar a mensagem, e na description, deixar passar 10 mil caracteres, que vai gerar mais do que 10 mil, eu vou chamar aqui de description, aqui no nome eu vou passar um nome só para passar mesmo, e na nossa description, eu passo uma description que vai ter com certeza mais de 10 mil caracteres, vai gerar aqui 255 palavras das sentenças, na duvida eu posso tirar aqui umas 10 mil, porque eu tenho a certeza absoluta que meu teste vai estar sempre estourando, porque isso eventualmente vai que ele gera apenas 255 palavras e cada um com 2 caracteres, porque é de forma randômica que ele gera isso, então pronto, isso é que eu espero que tenha um exception, não vai ter nenhum então vai falhar, tem que falhar mesmo, ai já falhou, agora a gente vem aqui no nosso

**[01:43]** domain, e eu duplico isso daqui, vou aplicar esse maxlenv agora para a nossa description, lembrando que em muitos casos, não nesse caso aqui em especifico, não seria obrigatório informar a description, ai nesse caso a gente pode utilizar aquele outro validator que a gente fez, que é justamente esse daqui, ele pode ser nu, mas se for nu, ou se for diferente de nu, a quantidade máxima de caracteres, a gente pode personalizar, ai nesse cara aqui eu vou falar que, aquelas informações, então o value é o nosso description, o length eu vou passar aqui 10 mil caracteres, beleza, a gente personaliza os valores, então se eu venho aqui agora, roda o nosso teste, veja que passou certinho, inclusive com a mensagem de validação corretamente, então com isso a gente validou a quantidade máxima, posso validar também a quantidade mínima, para isso eu vou copiar isso aqui em cima, vou fazer ele na ordem, vou falar que tem que ter pelo menos uns 10 caracteres, personaliza aqui a mensagem de erro também, o nimbus é para passar, beleza, e na description eu vou deixar aqui uma task, bem simples, isso aqui tem que falhar, assim eu espero, falhou,

**[03:28]** e agora a gente vai fazer a implementação para passar, essa aqui, eu vou passar os parâmetros com os nomes certinhos, no value a gente passa a nossa description, no length a gente passa a quantidade mínima que a gente colocou no teste, 10 caracteres, eu passo que tem que ter 10 caracteres pelo menos, eu rodo isso aqui, eu espero que passe, opa, não passou, vamos ver porque, é bom entender aqui o que está acontecendo, esse meu teste está certinho, só para desencarar de consciência, a mensagem que está aqui, vou dar um exception aqui, vou conferir a minha validação, o que está errado, porque eu fui só utilizar esse cara aqui, minvalidator, por hora, só para a gente debugar, aí eu poderia colocar um dump ali também para ver o que está acontecendo, vou fazer assim, só para ver se o erro é certo, deixa eu ver se o problema está na mensagem, não é na mensagem, então eu posso

**[05:11]** deixar aqui, interpassar a nossa description, o length está 10, vou deixar assim, pegar 3, já está indo, só que agora não estourou o exception, porque ultrapassou, ou seja, passou, o ponto foi nesse length, será que nós falamos deitor errado? Vou dar de novo para a gente ver o que tem de erro aqui, ele estourou sim, só que estourou o nosso show deals, o IDPasted, estourou outro teste, nesse aqui, nesse que a gente passou, 5 caracteres, o que eu vou fazer então, só para evitar o erro aqui, vou deixar 5 caracteres, porque aí não estoura o exception nesse teste aqui, porque ele já ficou ok, mas nesse aqui, a nossa description, eu vou deixar com menos caracteres do que precisa, com 4 caracteres, agora sim, eu acredito que passa, agora sim, e agora sim, deve passar todos os testes, com

**[07:17]** isso passou todos os nossos testes, a gente tem uma entidade agora com comportamento, comportamento no sentido de ser autovalidado, então a gente nunca vai ter, pelo menos não deveria, nesse caso já não vai ter esse problema mais, a gente nunca vai ter a nossa entidade de plano em um estado inválido, então com isso a gente finalizou a validação da entidade de plano, entidade bem simples, e já está validada, e esse é o que a gente precisa, bora continuar.

---

← [Garantir que a entidade esteja validada](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a02-garantir-que-a-entidade-esteja-validada.md) · [TDD adicionando comportamento na entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a04-tdd-adicionando-comportamento-na-entidade.md) →
