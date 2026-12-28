---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando outras camadas"
aula: 12
titulo: "Aprofundando teste até o domínio"
duracao: "11:09"
status: transcrita
conteudo_id: 15020
video_id: "8bf36766-24ec-4748-96f8-f4c160e707a5"
temas: []
---

# Aprofundando teste até o domínio

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando outras camadas](f410-m04-testando-outras-camadas.md)

← [Cobrindo teste com as exceções](../m04-testando-outras-camadas/f410-m04-a11-cobrindo-teste-com-as-excecoes.md) · [Testando cancelamento de reserva](../m04-testando-outras-camadas/f410-m04-a13-testando-cancelamento-de-reserva.md) →

## Transcrição

**[00:00]** agora pessoal, seguinte novamente a gente conseguiu testar as principais condições na hora que a gente vai fazer uma reserva aqui no Create Booking, tá? E eu tô super feliz, se pensar bem tudo isso aqui funcionou perfeitamente, tá? Mas ainda a gente pode ter algumas condições aqui que possam fazer com que a gente tenha determinado erro, mas entenda o erro que a gente pode encontrar aqui nesses casos são mais erros referentes a agendamentos que já estavam realizados, eu tentar a agendamentos que já estavam realizados, eu tentar realizar uma reserva que já estava criada, como é que isso aqui acaba se aplicando? Por exemplo, o que acontece se eu fizer um Booking Repository Save para criar um novo Booking, mas como que eu garanto aqui nesse caso que eu não posso fazer uma reserva já existente?

**[01:10]** Como que eu consigo trabalhar com esses tipos de situação? Então, eu tenho que conseguir também dar uma cobertura maior para esses tipos de casos. Em tese, caso eu não consiga receber, né, mais nenhuma reserva, em tese aqui, eu deveria tá buscando se essa reserva ela já existe. Como que eu consigo ver, no final das contas, se essa reserva ela já existe? Ou como que eu consigo ver se essa propriedade, ela já existe, né? Ou como que eu consigo ver se essa propriedade, ela já está num período, como que eu posso dizer, existente, né? Ou seja, se já não existe uma reserva específica para aquela propriedade naquele momento, tá?

**[01:59]** Então, nesse tipo de caso, eu não queria ficar fazendo a validação aqui, né? Se a propriedade tá disponível, eu não queria ficar validando coisas aqui no meu Creating Booking, porque eu tô trazendo responsabilidade demais pra esse método. Porque quem tem que validar isso são classes mais internas e que eu não dependo delas, no final das contas. Mas, se eu quiser forçar realmente para ver como isso se comportaria, eu posso criar mais um teste fazendo isso aqui. Na real, eu não precisaria, na minha opinião, cobrir com esse nível de teste, porque se eu estou testando unidade, isso aqui já me basta. Mas se eu quero gerar um aprofundamento maior, eu posso fazer algo desse tipo aqui, tá? Eu posso deixa eu até copiar o meu primeiro teste que eu fiz aqui, ó.

**[02:52]** Porque a gente vai precisar de mais dados. Só pra eu não sair escrevendo tudo do zero. Eu posso chegar aqui, ó e fazer o seguinte. Deve lançar um erro. Deve lançar um erro ao tentar criar reserva para um período já reservado. Legal? Nesse caso, o mock property, eu preciso que ele vai rodar o calculate total price e eu preciso o ad booking aqui para mim. Certo? O ad booking não vai retornar nada. Beleza. O mock user vai retornar o usuário 1 aqui para mim.

**[03:40]** Beleza. Eu mando os dois caras a fazerem parte do findProperty e o findUserById que a gente fez. Vou colocar o mesmo esquema que a gente fez até agora. Vou dar o meu createBooking e em tese aqui, ele vai até conseguir rodar, certo? Mas, nesse momento, o que que eu tô fazendo? Eu estou simplesmente adicionando um novo cara no meu repositório. O que eu vou fazer agora é fazer o seguinte. Uma vez que esse cara rodou, eu vou fazer assim, mock property, e eu vou falar que esse meu mock property, ponto is available, eu vou colocar aqui o mock, eu vou colocar aqui o mock return value, é false, e o adbooking, que é esse cara aqui, eu vou adicionar uma implementação aqui para ele, bem simples, para falar que a propriedade não está mais disponível naquele período.

**[04:42]** Eu vou fazer o seguinte, mock property, ponto adbooking e eu vou colocar mock implementation e nesse mock implementation once, ele tem que rodar só uma vez essa implementação. Esse mock implementation, eu vou retornar um erro. True new true true true new esse mock implementation, eu vou retornar um erro. True new error. E aqui eu vou colocar, aqui, né? A propriedade não está disponível para o período selecionado. E agora, o que vai acontecer? Eu vou tentar criar um novo booking. Legal? Então, basicamente, o que eu vou fazer vai ser o seguinte.

**[05:31]** Eu vou colocar aqui um await. Basicamente, o que eu vou fazer é o que já está escrito aqui. Aqui para mim. Booking service, e aqui eu vou colocar né que ele tem que retornar esse erro aqui pra mim a propriedade não tá disponível pelo período selecionado então eu criei um cara normal depois disso eu falei que não tá mais disponível a propriedade e falei que toda vez que ele der um add booking, porque isso vai acontecer lá na propriedade, a gente vai ter esse erro. E quando eu der um create booking, eu preciso receber esse erro de alguma forma. Se eu não receber, é porque tem coisa errada.

**[06:19]** Então, vou rodar esse cara aqui. Não passou aqui. E validate guest count is not a function. Vou rodar esse cara aqui. Não passou aqui. Validate guest count is not a function. Ah, isso aqui pode ser porque eu não coloquei o validate guest count ali em cima. Na realidade, deixa eu só olhar uma coisa aqui. Na realidade, esse cara aqui, o mock property aqui na realidade esse cara aqui o mock property não era só esse cara né, eu tô viajando galera é esse cara inteiro aqui né, porque senão não vai funcionar mesmo porque ele precisa de todos esses métodos aqui pra rodar né, então eu tenho o get id isAvailable validate validateGasCount, a calculateTotalPrice e o adBooking aqui sem nada.

**[07:12]** Depois disso eu preciso do mockUser também, né? Que é o mockUserService que estava faltando. const mockUser, que é para ele retornar o ID1 aqui para mim. E nesse user service aqui no final das contas, aqui eu tenho que passar o mock user, senão ia dar erro beleza, vamos rodar esse cara agora aqui pra ver se vai funcionar deu erro aqui porque ele tá falando que tem o date range instead of rejected, ele tá dando algum pau de data aqui para a gente olhar. Então, vamos dar uma olhada como é que essa parada está aqui para a gente ver. Galera, não faz sentido nenhum ter esse erro de data, cara.

**[07:57]** Eu acho que eu fiz alguma besteira aqui. Não é possível. Ah, galera, eu já sei o que eu fiz. Milhões de perdão. O mock property, o mock user, eu coloquei aqui em cima, galera. Deixa eu dar um monte de Ctrl Z. Eu coloquei isso no lugar errado, na realidade. Esse cara aqui... Deixa eu até dar um copy nesse cara aqui. Deixa eu até dar um copy. Eu vou dar Ctrl Z em várias coisas aqui, galera. Eu mexi no nosso cara errado aqui no final das contas. E eu fiz isso porque o meu zoom está muito grande, pessoal. Está me atrapalhando esse zoom tão pequeno aqui. Aqui que é o cara, na realidade. É aqui que é o cara na realidade é aqui que é o cara mock user mock property esse cara é nu eu acho que deve ser isso eu tinha jogado pro lugar errado agora tá rolando, provavelmente é selecionado e solicitado só período solicitado a propriedade não está disponível propriedade não está disponível recebeu a mensagem e expected era essa mensagem, porque isso deve vir lá do domínio então deixa eu colocar aqui deixa eu ver se esse cara está aqui

**[09:39]** na realidade não é solicitado, né? é selecionado selecionado selecionado aqui pra mim vou dar um run, tem que passar aí, passou galera então a gente conseguiu fazer um teste um pouco mais profundo entendeu? retornando um erro caso a gente focasse falando que a propriedade, ela não estivesse disponível. Esse erro vem lá debaixo do domínio. Eu quis jogar ele um pouco mais para cima para eu precisar pegar. Honestamente, é o tipo de teste que, em tese, você não precisaria fazer, principalmente porque depois a gente vai rodar com testes de mais integração, end-to-end, então não sei até que ponto esse tipo de teste seria válido.

**[10:29]** Válido é, sempre, né? É mais uma opção que a gente tem. É porque a resposta que a gente retornou, que não está disponível, veio lá do nosso domínio. Então eu consegui bater um pouco mais fundo esse tipo de fazer esse teste funcionar. Mas, né, novamente eu não tô aqui pra testar domínio em si, mas como criar uma reserva repetida faz sentido, é bom ver os erros aqui sendo estourados aqui na nossa frente também, beleza? Próximo vídeo a gente vai pra uma outra parte, né, que é conseguir cancelar uma determinada reserva. Então, vamos nessa, galera.

---

← [Cobrindo teste com as exceções](../m04-testando-outras-camadas/f410-m04-a11-cobrindo-teste-com-as-excecoes.md) · [Testando cancelamento de reserva](../m04-testando-outras-camadas/f410-m04-a13-testando-cancelamento-de-reserva.md) →
