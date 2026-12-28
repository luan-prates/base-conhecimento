---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 22
titulo: "Testar o agregado de subscription transaction"
duracao: "08:29"
status: transcrita
conteudo_id: 13472
video_id: "d9180e5c-c6ff-4172-81f0-9f5b1bba5eb6"
temas: []
---

# Testar o agregado de subscription transaction

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Criar o agregado de subscription transaction](../m11-finalizando-as-entidades/f340-m11-a21-criar-o-agregado-de-subscription-transaction.md) · [Comecando o capítulo de aplicação de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a01-comecando-o-capitulo-de-aplicacao-de-usuario.md) →

## Transcrição

**[00:00]** Então agora o que a gente vai fazer? Justamente o teste para esse subscription transaction. Então vamos lá, nome de testes, unit, core. A gente faz o nosso novo módulo e como eu disse poderia ficar dentro de user também? Poderia. main, entities Esse cara aqui eu vou copiar daqui para adiantar para gente e a gente vai removendo tudo aquilo que não faz sentido. beleza então aqui onde a gente tiver user subscription, vou ctrl D vou colocar subscription transaction maravilha vamos buscar um novo subscription transaction, nele o que eu preciso?

**[01:03]** o user, o que eu não preciso do plan, eu preciso do plan cost no plan cost eu passo apenas o valor e o price e o recurrence eu pego nosso enum, recurrence onde eu desespecifico cada tipo, por exemplo, anual enfim, uma que está feita, vamos chamar de plan cost plan cost, não preciso desses agregados aqui de ZPF, do endereço só para o usuário e o que mais a gente precisa aqui? Então nós temos o date payment feito e agora temos o amount o mesmo valor do plan de transaction feito maravilha aqui a gente valida as propriedades vamos focar nesse daqui por enquanto enfim, é um only que só tem que testar

**[02:46]** eu vou testar primeiramente vou testar aqui nosso transaction, vou testar primeiramente o user, tem que ser do tipo user nosso plano tem que ser do tipo plan cost date payment tem que ser do tipo date time e o nosso amount amount tem que ser do tipo e vault, porque ele tem essa validação, vault vamos rodar aqui passou, de primeira, legal a gente já testou aqui os tipos, a gente já fixou as propriedades vamos ver se o segundo cenário aqui agora a gente passa o nosso id passa o nosso new eu vou passar o nosso id vou colocar um only aqui vamos ver muito bom agora a gente tem que atualizar, esse número aqui ficou estranho para o date plan para aquele contexto lá fazer sentido, agora para aqui é um contexto totalmente diferente então eu vou remover todos esses testes aqui

**[04:27]** e a gente vai criar testes específicos desse cara por exemplo, o que eu atualizo aqui? a gente tem duas atualizações eu tenho a atualização do date e eu tenho a atualização do amount eu não vou atualizar aqui, porque tem alguns dados aqui que podem ser úteis isso aqui por exemplo, se eu dar um CTRL X nele, removo esses outros vamos lá não tem que perder o meu CTRL X aqui pegar aqui e remover todos esses outros deixa apenas esses dois ali, que é o update, o que a gente valida as propriedades o que atualiza, o que para criar um objeto com um id e agora a gente vai atualizar o que?

**[05:26]** o data de pagamento então a gente pega o nosso datePayment vamos chamar nosso método updateDatePayment ok, e aqui só o valor, tem que ser igual ao valor que está lá em cima o valor lá em cima está vou criar ele aqui no formato certo o ano vai ser 2012 mês 01 e dia 20 então aqui tem que ser isso esse valor eu atualizo para este mês aqui esse ano mês e dia e é isso vamos ver atualização da data do pagamento porque o formato foi NULL beleza datePayment aqui não é subscription vou atualizar aqui onde vai ser subscription é transaction agora sim vamos ver acho que vai passar de primeira não foi de primeira porque a gente tinha errado o outro mas está indo agora o que nós vamos atualizar

**[07:11]** o amount o update amount então nós temos a nossa transaction poderia até testar o amount mas não faz sentido vamos ver aqui o amount aqui eu passo um novo valor o valor de folha é 12.12 certo 12.12 vou passar um 14.14 e agora pego a nossa transaction o amount tem que ser 14.14 a gente zerou essa entidade também foi bem fácil na realidade vamos ver passou então com isso a gente zerou todas as nossas entidades então a gente fez aqui a nossa entidade de usuário a gente fez a nossa entidade plano o preço do plano e da transação isso aí e bora continuar

---

← [Criar o agregado de subscription transaction](../m11-finalizando-as-entidades/f340-m11-a21-criar-o-agregado-de-subscription-transaction.md) · [Comecando o capítulo de aplicação de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a01-comecando-o-capitulo-de-aplicacao-de-usuario.md) →
