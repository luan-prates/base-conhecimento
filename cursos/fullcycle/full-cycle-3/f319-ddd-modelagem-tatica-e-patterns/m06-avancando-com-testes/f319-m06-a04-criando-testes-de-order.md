---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Avançando com testes"
aula: 4
titulo: "Criando testes de Order"
duracao: "13:40"
status: transcrita
conteudo_id: 7665
video_id: "1ab6ca8d-f9ed-4f3b-96b4-2d48d0ac521d"
temas: []
---

# Criando testes de Order

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Avançando com testes](f319-m06-avancando-com-testes.md)

← [Testando Customer](../m06-avancando-com-testes/f319-m06-a03-testando-customer.md) · [Criando classe Product](../m06-avancando-com-testes/f319-m06-a05-criando-classe-product.md) →

## Transcrição

**[00:00]** Bom, meu povo, agora chegou a hora de a gente fazer a mesma coisa com orders, tá? E vai se acostumando com essa pegada de teste que a gente vai utilizar isso agora até o fim desse módulo, legal? Então o que nós vamos fazer agora? A gente precisa testar o nosso order. Pra facilitar a nossa vida, eu vou duplicar aqui o meu customer.expect, vou chamar esse cara de order.expect.ts, legal? Vou tirar esses imports, vou remover alguns desses testes aqui, vou deixar só um, vamos lá meu povo, e vou colocar order.unit.tests, legal?

**[00:59]** Vamos deixar essa parada bonitona aqui. Maravilha, então acho que dá pra gente começar bem esse cara agora aqui. Vamos lá pessoal, eu vou fazer o seguinte, quando eu for aqui em order, primeira coisa que eu já vou fazer, eu vou dar um private nesses caras aqui, aqui. Uma coisa que você deve ter percebido, é que na aula anterior eu não tinha esse total e eu já tomei a liberdade de colocá-lo. O que esse total faz? Ele pega os nossos itens e soma o valor de cada item nosso pra gente ter o valor da nossa ordem.

**[01:47]** E como que isso funciona no final das contas? Eu tenho um método aqui chamado total, legal? E ele vai dar um return, e ele vai fazer um reduce aqui, então basicamente o que ele vai fazer, ele vai pegar um valor que é um acumulador, e vai pegar cada item, e cada item nosso tem um price, e o acumulador inicial é 0, então o que vai acontecer? Pra cada item ele vai pegar 0 mais o valor do item, ok? Daí ele vai pegar um outro item, vamos imaginar que o acumulador aqui virou 10, ele vai pegar o próximo e vai falar 10 mais o price, 20 mais o price, então a gente tem o acumulador e o item, e é assim que esse camarada funciona, legal?

**[02:33]** Então somente pra gente testar, mas a gente vai botar esse cara a prova pra ver se realmente ele tá funcionando, porque a gente vai testar, legal? Então a primeira coisa que a gente pode testar aqui, é que a gente tem que garantir que nós tenhamos sempre um ID, um Customer ID, e os nossos itens, se a gente não tiver esses caras, o nosso teste tem que falhar, legal? Então vamos primeiro fazer o nosso teste falhar, e depois a gente implementa pra ver se a parada tá funcionando. Então eu vou falar assim, should throw a error when ID is empty, legal? E aqui eu vou fazer o seguinte, eu vou fazer aquela mesma pegada do meu expect, então eu vou falar que eu vou ter um expect, legal?

**[03:19]** E nesse meu expect, aqui no final das contas, eu vou colocar to throw error, ID is required, aqui eu vou dar um ctrl espaço pra ele preencher esse camarada aqui pra mim, tudo bonitão, legal? E agora ele tem que dar um erro aqui pra mim, caso o ID ele seja required, legal? E agora, o que que eu vou fazer? Eu vou rodar o teste, e ele tem que dar ruim, legal? Já que eu não tenho que ficar rodando todos os testes, toda hora, eu posso rodar especificamente só um teste, tá?

**[04:05]** Eu tenho uma extensão aqui do meu Javascript, eu acho que é o TestRunner, aí eu clico aqui e ele vai rodar, o meu Zshell aqui ele tá com um pauzinho, e ele vai dar o erro que a gente precisava que ele desse, legal? Então, a gente fez esse cara dar um erro, então o que que eu vou fazer agora? Eu vou implementar um validate aqui pra mim, pra facilitar um pouco a minha vida, então eu vou colocar um validate aqui pra mim, e nesse meu validate, ele já vai, o meu copilot já tá me ajudando um pouco aqui, eu não quero implementar a outra validação ainda aqui pra mim, return true aqui pra mim, né?

**[05:03]** E eu vou falar que esse cara é um booleão, legal? Então, com isso aqui, o nosso teste, ele já tem que ser capaz de passar, então vamos rodar esse nosso teste agora e ver se esse cara tá passando, ele tem que conseguir passar agora aqui pra gente, não passou, ah, lógico que ele não passou, eu tenho que colocar o validate aqui agora, né? Vamos lá, vamos rodar o nosso teste agora aqui, e vamos ver se ele passa, tem que passar esse camarada, passou, maravilha! Agora eu vou fazer a mesma coisa que a gente fez aqui com o ID, com o CustomerID, então eu vou falar true ou error, when CustomerID is empty, então eu vou colocar 1, 2, 3 aqui e o CustomerID vai em branco, tá?

**[06:01]** E aqui deixa eu ver como é que ele tá, como que eu vou colocar um erro, eu vou colocar assim, CustomerID is required, e aqui no meu validate, eu vou fazer o seguinte, ele vai dar esse erro aqui, vamos rodar e o nosso teste, ele tem que passar, passou o nosso teste, aqui bonitão, ah, ele deu um skip, obviamente, porque eu rodei só esse cara aqui, show de bola, o outro cara que eu tenho que fazer, passar, são os nossos itens, tá? Porque o que vai acontecer, eu não posso permitir que um item, ele venha em branco, ou seja, toda vez que eu vou criar uma ordem, essa minha order, ela tem que ter um item, então eu vou colocar, eu posso, eu vou colocar o seguinte, como que eu posso colocar, vou colocar o seguinte, itemQuantity must be greater than zero, legal?

**[07:24]** E o item tá vazio, então vamos ver se esse cara vai dar um throw no erro aqui, nosso teste não tem que passar agora, não pode passar, falhou mesmo, e agora a gente vai implementar esse cara aqui, legal? Como que nós vamos fazer o seguinte? Nós vamos fazer o seguinte, tá galera? Olha só que interessante, eu vou chegar, vou ver se o meu item é required, legal? Então eu vou falar aqui itensRequired, é melhor, itensAreRequired, não, melhor deixar aí, itensQuantity tem que ser maior que zero, vou colocar assim, melhor, acho que fica mais expressivo, não, melhor, itensAreRequired, melhor.

**[08:22]** Show, então vamos ver se esse camarada passa agora aqui pra gente, opa, não passou, o que que tá rolando, itensAreRequired, ah, eu não troquei o nome, aí eu não tinha salvado o arquivo, aí não ia rolar mesmo, hein, vamos lá, vamos esperar esse camarada passar, tem que passar agora, passou o nosso carinha, né, então os meus itens aí, eles tem que rolar, show de bola, agora o que que acontece aqui pra gente, meu povo, seguinte, eu tenho agora essa minha validação básica nesses meus caras, agora o que que um outro cara que eu tenho que testar é esse meu total, né, pra ver se o total ele tá somando correto, né, pra ver se essa nossa teoria do nosso acumulador tá correta, tá, porque se não tiver também, nós não podemos dar um erro vacilão desse tipo, né, então eu vou colocar o seguinte, tá, eu vou colocar assim, ó, duplicar, eu vou colocar assim, should calculate total, legal, e aqui eu vou mudar um pouco, agora eu tenho que preparar, né, arrange, então como é que vai ficar, eu vou criar um item, então item é igual a newOrderItem, sendo que o meu newOrderItem eu tenho o id dessa minha, dessa minha ordem

**[10:06]** que é item1, legal, aí eu tenho o nome do meu item, que eu vou chamar de x, vou chamar de item1, certo, vou ter o preço do meu item1, e depois do preço eu não tenho mais nada, é isso aí, legal, e agora o que que acontece, eu vou criar mais, eu agora eu vou criar a realidade, uma order aqui pra gente, então vamos lá, eu vou dar um const order é igual a newOrder aqui pra mim, e nessa minha order eu vou colocar uma order1, legal, onde aqui eu vou colocar o customer1, e eu vou colocar o meu item, legal, e aqui eu vou colocar aqui const total, tem que ser order total, e agora eu vou dar um expect total seja 100, legal, e esse cara tem que dar 100, porém como eu sou um cara teimoso, o que que eu vou fazer agora, eu vou duplicar esse item agora aqui, eu vou colocar um item2 aqui pra mim, e esse meu item2 vai ser adicionado na minha order também, então o que que eu vou fazer, eu vou criar um order2 aqui pra mim, só pra ficar mais claro, eu vou criar um order2 só

**[11:55]** pra não misturar as bolas, e aqui nesse ordem2 eu vou passar um item2, e agora eu vou falar aqui pra mim o seguinte, na realidade eu vou fazer assim, só pra deixar um pouco mais claro o que a gente tá fazendo, ordem2, eu vou criar um const order2 e eu vou falar que o let total agora aqui é o order2 aqui pra mim, legal, show de bola, e agora eu tenho que esperar que o total retorne pra mim 300, legal, porque ele vai ter que somar o preço do item1 e do item2, e ele tem que retornar esse cara aqui como 300 agora, legal, então vamos lá, eu vou dar um run aqui pra mim, e ele tem que passar, e passou, então agora galera eu já tô conseguindo aí ter um pouco mais de firmeza em tudo que a gente fez, legal, e daqui pra frente nós vamos começar a melhorar um pouco a nossa aplicação, e melhorando a nossa aplicação a gente vai guiando isso aí por testes, pra que a gente chegue numa outra necessidade que nós vamos ter, pra daí eu apresentar o nosso próximo conceito, nosso próximo padrão do Domain Driven Design que você vai ter que manjar, maravilha?

**[13:35]** Então um grande abraço e até o nosso próximo vídeo.

---

← [Testando Customer](../m06-avancando-com-testes/f319-m06-a03-testando-customer.md) · [Criando classe Product](../m06-avancando-com-testes/f319-m06-a05-criando-classe-product.md) →
