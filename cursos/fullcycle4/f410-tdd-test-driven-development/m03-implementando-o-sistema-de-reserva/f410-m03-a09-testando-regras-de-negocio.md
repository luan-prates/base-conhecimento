---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Implementando o sistema de reserva"
aula: 9
titulo: "Testando regras de negócio"
duracao: "09:38"
status: transcrita
conteudo_id: 14893
video_id: "5f2e51e4-db0e-4a43-b4c2-d74b6eaeb02b"
temas: []
---

# Testando regras de negócio

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Implementando o sistema de reserva](f410-m03-implementando-o-sistema-de-reserva.md)

← [Iniciando com Property](../m03-implementando-o-sistema-de-reserva/f410-m03-a08-iniciando-com-property.md) · [Aplicando regras de negócio para precificação](../m03-implementando-o-sistema-de-reserva/f410-m03-a10-aplicando-regras-de-negocio-para-precificacao.md) →

## Transcrição

**[00:00]** Bom, galera, no vídeo anterior, a gente criou aqui a nossa nova entidade, a Property aqui, passou os nossos tests, mas agora a gente precisa fazer algumas descrições, algumas validações bem simples aqui. E, novamente, são steps bem simples que a gente faz passar e a gente consegue trabalhar. Por exemplo, eu nunca vou fazer todas as validações aqui com vocês para não ficar até diante, mas eu sempre vou fazer algumas também para não deixar de dizer que esses pontos são importantes. Ainda mais validação que mantém a integridade do domínio, tá? Então, eu vou colocar algumas aqui somente para a gente deixar registrado. Então, eu vou colocar algumas aqui somente pra a gente deixar registrado então eu vou colocar assim ó deve lançar um erro se o nome for vazio, legal?

**[00:52]** então, vamos lá com mais um caso aqui pra gente validar, então eu posso colocar aqui ó, expect né? e aqui no meu querido expect, eu posso simplesmente colocar, eu posso simplesmente colocar. Vou criar uma new property. E nessa minha new property, eu vou falar que o id dela é 1. Vou falar que o nome dela é vazio. Vou falar que tem uma descrição. Vou falar que tem 4 pessoas. E aqui 200 reais. 200 moedas. vou falar que tem quatro pessoas e aqui 200 reais 200 moedas aqui na realidade, tá? e quando isso acontece o que eu espero no final das contas eu espero que eu tenha to throw tá?

**[01:43]** to throw o nome é obrigatório, beleza? então, novamente, se eu rodar esse cara, meu teste vai falhar e aí a gente continua ali naquele ciclo básico do TDD, né? e que algo que a gente já fez bem parecido antes a gente pode fazer uma validação bem clara. Por exemplo, fazer passar de uma forma simples. Se o nome não existir, ou new error, né? O nome é obrigatório. Vamos fazer esse cara passar, deixa eu só ver se... Vamos fazer esse cara passar, meu teste vai passar, tô feliz da vida. Então, novamente, pessoal, é sempre esse tipo de dinâmica que a gente vai trabalhar. Agora, existem alguns pontos aqui que são muito importantes.

**[02:31]** Óbvio, o ID não pode deixar de existir, ele é muito importante, a descrição em tese também é importante, e daí a gente tem número máximo de guest e base price. Mas como eu falei para vocês, esses dois campos, eles são muito importantes realmente porque eles mudam a nossa regra de negócio, tá? Então, eu quero focar mais na validação desses tipos de cara, beleza? Então vamos lá. Vou criar aqui um teste pra gente garantir que o número máximo de hóspedes a gente tem uma regra. Então eu vou colocar aqui, ó. Deve lançar um erro se o número máximo de hóspedes for zero ou negativo. Tá? Então eu não posso ter número de hóspedes ruins aqui, né? No final das contas.

**[03:22]** E daí então eu vou dar um expect e vamos ver o que ele gera aqui pra mim. Uma propriedade igual que a gente fez, tem um número, casa, descrição, e agora aqui zero, né, então aqui o número máximo de hóspedes é zero e aqui a gente tem 200 e vamos ver o erro que ele coloca, que o número máximo de hóspedes deve ser maior que zero. Então, está bom aqui esse teste. Obviamente, esse teste não tem que passar para garantir que a gente resolve esse problema. Então, agora, já que a gente tem isso aqui, eu posso fazer essa validação. If max guests for menor ou igual a zero, eu posso fazer aquele throw new error, o número máximo de hóspedes deve ser maior que zero.

**[04:08]** Vou rodar esse cara aqui e fazer esse meu cara passar. Passou meu teste, vou continuar. Então você consegue perceber, galera, que apesar de a gente ter várias interações dessa, nunca mais a gente vai ter problema de alguma regra de negócio do nosso sistema ou qualquer coisa ali, deixar esse dado poder entrar. E esse teste está registrado para dentro, para sempre. E a gente tem diversas regras claras e específicas aqui por conta dos nossos testes. E a mesma coisa, por exemplo, eu quero, por exemplo, poder validar um número máximo de hóspedes na minha casa. Então, eu posso criar algo do tipo, olha só como é importante, deve validar o número máximo de hóspedes ali para a gente.

**[05:02]** ali pra gente, tá? Então, vamos lá, como é que essa parada funciona? Vamos lá. Então vamos lá, como é que essa parada funciona? Vamos lá. Então, se eu tenho uma casa, eu posso na hora que eu crio ela, eu posso colocar um número de hóspedes, tá? Então vamos lá. Eu vou criar uma nova propriedade aqui, aproveitando esse código. Então eu tenho uma casa, uma descrição, eu vou colocar aqui só pra não ficar casa de campo, né, eu vou colocar aqui só pra não ficar, casa de campo, né, a descrição da casa. E aqui o número máximo de hóspedes eu vou colocar 5. E o valor aqui é 150. Maravilha? Agora que eu tenho, né, essa minha propriedade, né, property, aqui, const property aqui, né. Agora que eu tenho essa minha propriedade criada, eu quero validar o número máximo de hóspedes. Isso pra mim é importantíssimo, porque não tem como eu não trabalhar dessa forma, tá? Então, o que que eu posso fazer?

**[05:58]** Eu posso colocar aqui, ó, um expect e falar o seguinte, né? Eu posso fazer assim, quer ver? Eu vou expect o quê? Eu vou dar um property ponto validate guest count. Ou seja, e vou colocar seis aqui pra mim. O que que isso significa? Tá? Significa que se, quando eu fizer isso, eu tenho que, de alguma alguma forma receber uma exception dizendo que o número de hóspedes foi excedido, o máximo permitido é 5, por exemplo. Então, o que eu posso fazer? Eu posso colocar assim, né? To throw, novamente, como a gente coloca, e eu vou colocar aqui, ó, número máximo de hóspedes excedido, ponto, máximo permitido é 5, tá?

**[07:01]** 5, tá? Vou colocar aqui, ó, máximo permitido é 5. Vou colocar aqui, máximo permitido é 5. Então, o que que acontece? Quando eu rodar agora o meu teste, meu teste, obviamente, ele vai falhar, mas agora a gente já tá começando a fazer algumas validações, que não é aquela validação mais simples de getter e setter, se o campo tá vazio, ou etc. Isso aqui é regra de negócio, certo? Então, o que que eu vou fazer aqui pra eu conseguir fazer esse tipo de validação? Vou fazer implementação desse cara aqui, e agora a gente já tá indo pra métodos que tem regras de negócio né, então eu vou criar aqui um validate guest count com um number, né e esse cara aqui é um void eu não preciso retornar a quantidade eu só quero validar, e se tiver algum erro, eu vou retornar um new error. É o que o meu teste exige.

**[07:48]** O meu teste apenas garante isso, que eu não possa passar. O meu teste não está exigindo mais nada desse método. Por isso que é importante as coisas serem bem claras. O teste define o efeito colateral que o sistema gera. Nesse caso, é apenas uma exception não significa que eu tenho que retornar a quantidade máxima, nada disso, o que eu preciso saber que quando acontecer isso eu tenho que ter essa exception por isso que eu já coloco o void eu não tenho nem dúvidas disso porque o teste não está pedindo a mais se em algum momento eu precisar saber no validate quantos foram trazidos, né, aí eu tenho que mudar a assinatura desse método. Mas por ora, nesse momento, eu tenho que seguir apenas o que o teste coloca.

**[08:35]** Então, eu vou colocar assim, ó. If guest count, tá? For maior que this, ponto, max guests, aqui para mim, né? O que eu vou fazer? Eu vou dar um throw new error e nesse error aqui eu vou colocar eu vou ter que concatenar, né? Pela quantidade. Deixa eu colocar aqui. Ah, vamos ver se ele já me ajudou aqui, tá? Vamos ver se esse cara me ajudou se o meu copilot aqui, ele me ajudou. Então vamos lá, ó. Throw new error, número máximo de osps excedido, máximo permitido, e eu coloquei o número de máximos de caras aqui. Não retorno nada, totalmente void, vamos rodar meu teste e vamos ver se ele passa. Passou meu teste aqui? Beleza, então ó, já tenho algo importante aqui pra gente trabalhar.

**[09:28]** Então, próximo vídeo a gente vai pra outras regras aqui e que fazem uma diferença grande no impacto do nosso software. Então, vamos nessa.

---

← [Iniciando com Property](../m03-implementando-o-sistema-de-reserva/f410-m03-a08-iniciando-com-property.md) · [Aplicando regras de negócio para precificação](../m03-implementando-o-sistema-de-reserva/f410-m03-a10-aplicando-regras-de-negocio-para-precificacao.md) →
