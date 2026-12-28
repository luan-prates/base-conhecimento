---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Implementando o sistema de reserva"
aula: 14
titulo: "Implementando validações importantes para Booking"
duracao: "06:12"
status: transcrita
conteudo_id: 14898
video_id: "04861f1d-2d2e-4a6c-86ac-0d0367588e52"
temas: []
---

# Implementando validações importantes para Booking

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Implementando o sistema de reserva](f410-m03-implementando-o-sistema-de-reserva.md)

← [Fazendo teste passar com grandes ressalvas](../m03-implementando-o-sistema-de-reserva/f410-m03-a13-fazendo-teste-passar-com-grandes-ressalvas.md) · [O conceito de AAA](../m03-implementando-o-sistema-de-reserva/f410-m03-a15-o-conceito-de-aaa.md) →

## Transcrição

**[00:00]** bom pessoal, então vamos dar os nossos passinhos para trás porque a gente andou mais do que a gente queria então o que nós vamos fazer vamos colocar aqui a cabeça de molho novamente e vamos pensar, poxa, minha classe booking ela está com baixa testabilidade regras de negócio não estão acontecendo dela, então vamos fazer esse cara funcionar, primeira coisa que eu tenho que garantir é que os hóspedes ali não sejam zero ali pra gente trabalhar, né? então eu vou colocar aqui it deve lançar um erro se o número de hóspedes for zero isso não pode acontecer poderia ser zero ou negativo, mas a gente tem alguns pontos importantes, zero ou negativo.

**[00:51]** E aí, o que eu posso fazer? Novamente, eu posso pegar minha propriedade, const property, um caso de inscrição, eu vou colocar aqui, sei lá, cinco, só para 150, o meu user é o José Santos aqui pra mim e eu vou colocar o nosso data range aqui de dia 10 ao dia 15 beleza? então tenho esses caras o que que eu espero então nesse momento que quando eu faça uma nova agendamento, tá quando eu fizer um novo agendamento aqui nesse meu caso, o que que eu quero acontecer eu quero ter uma exception então eu vou colocar new booking aqui pra mim eu vou buscar uma property vou ter um user, vou ter um data range e vou ter um cara como zero.

**[01:46]** E aqui eu vou ter que ter um to throw, o número de hóspedes deve ser maior que zero. Basicamente é isso que eu vou colocar. E agora, aqui na minha classe, se eu rodar, provavelmente esse meu teste tem que falhar, porque eu não estou validando isso no meu booking. Então agora eu vou lá no meu booking e vou me implementar esse pedacinho bem simples aqui, que não dói nada. É um if, mas é um passo pequeno que a gente vai trabalhar. Então, vou colocar o número de hóspedes, deve ser maior que zero. Um ponto importante é que essa regra de número de hóspedes deve ser maior que zero. Um ponto importante é que essa regra de número de ossos deve ser maior que zero é interessante porque aqui é a regra da reserva.

**[02:34]** Mas existe também uma regra da propriedade. São regras diferentes. Então é importante sempre colocar. E como que eu consigo também garantir isso? Então, vamos fazer esse teste passar. Tá? E vamos voltar aqui no Booking Tests, aqui para mim. Por exemplo, já que são regras diferentes, em tese... Deixa eu fechar aqui o meu... Só para não ter rolo. Em tese, se eu fizer isso aqui, teria que ser diferente. Então, claro, deve lançar um erro. ao tentar reservar com o número de hóspedes acima do máximo permitido.

**[03:35]** E agora eu tenho minha propriedade, tenho aqui o meu José Santos, tenho o meu Date Range aqui, a mesma coisa, mas agora a grande sacada é que quando eu criei minha propriedade, tinha quatro pessoas. E agora aqui, no meu date range, eu vou colocar cinco pessoas. Então, aqui eu vou botar o erro muito fácil, aqui ó, número máximo de hóspedes excedido, máximo permitido, quatro. Aqui pra mim. Esse erro que eu estou esperando aqui, a gente lembra que a gente tratou, mas a gente tratou aonde? Nós tratamos isso na propriedade, porque é regra, nesse caso aqui, da propriedade. Então, aqui no meu booking, o que eu vou fazer no final das contas?

**[04:22]** Eu vou validar a regra da minha propriedade agora. Então, eu vou colocar aqui, property.validate guest count. Então, agora as coisas começam a se conversar um pouco mais. Vou rodar aqui, e o meu teste aqui em tese, ele tem que passar. Passou o meu teste. E agora, a gente vai começar uma nova jornada ainda com o booking, pra quê? Pra verificar se aquele agendamento, aquele booking, consegue pegar desconto num determinado preço, num determinado num determinado agendamento. E agora que as coisas elas começam a ficar mais, não digo engraçadas, mas um pouco numa zona meio estranha.

**[05:12]** Porque, em tese, quem faz esse cálculo de preço, quem é? É a minha propriedade. É ali que a gente tem a quantidade. Mas, na hora que eu faço a reserva, o que acontece na hora que eu faço a reserva, o que acontece na hora que eu faço a reserva? Eu tenho que ter o meu cálculo com desconto ali da reserva. Ou seja, quando eu pego o preço total da minha reserva, entende? Então, uma coisa é o cálculo do preço da propriedade. Outra coisa é o cálculo preço da minha reserva. Às vezes, a minha propriedade. Outra coisa é o cálculo preço da minha reserva. Às vezes, a minha propriedade tem um preço, a minha reserva, eu posso ter o preço da propriedade, mais um valor, um preço com mais um desconto e tudo mais. Nesse caso, é igual, mas perceba que são testes diferentes. Uma coisa é eu testar o preço de uma reserva e outra coisa é eu testar o preço de uma reserva e outra coisa é eu testar o preço de uma propriedade.

**[06:09]** Beleza? Então, no próximo vídeo a gente vai fazer isso.

---

← [Fazendo teste passar com grandes ressalvas](../m03-implementando-o-sistema-de-reserva/f410-m03-a13-fazendo-teste-passar-com-grandes-ressalvas.md) · [O conceito de AAA](../m03-implementando-o-sistema-de-reserva/f410-m03-a15-o-conceito-de-aaa.md) →
