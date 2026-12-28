---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 10
titulo: "Implementando Facade"
duracao: "08:07"
status: transcrita
conteudo_id: 8505
video_id: "6a38bb10-8bb7-444c-957e-94f84d121883"
temas: []
---

# Implementando Facade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Criando interface da nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a09-criando-interface-da-nossa-facade.md) · [Testando nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a11-testando-nossa-facade.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora chegou a hora de a gente implementar realmente a nossa façade. Eu já logo de cara vi que eu criei um nome errado aqui, né, ProductADM, tá? Bom, como que a gente vai criar a implementação dessa façade? Essa façade aqui, ela é a façade que vai falar com o nosso caso de uso. Como eu disse pra você, se eu criasse uma outra façade implementando essa mesma chamada, eu não teria problema nenhum, o módulo que fosse se comunicar não saberia de nada disso, legal? Então, o que que eu vou fazer? Eu vou fazer o seguinte, eu vou criar um ProductADM.façade.ts e aqui é onde que eu vou fazer a minha brincadeira.

**[00:49]** Então eu vou colocar export default class ProductADM.façade, implementa o meu ProductADM.façade.interface aqui pra mim e eu vou pedir pra ele implementar os dois métodos que eu preciso, né? Um método é o AddProduct e o outro método é o meu CheckStock, legal? Agora o que que a gente precisa se ligar? Que para que nós possamos implementar esse cara, eu preciso do quê? Eu preciso do meu caso de uso, porque eu vou precisar do caso de uso AddProduct pra adicionar o produto e eu vou precisar do caso de uso de CheckStock pra eu conseguir verificar o meu estoque aqui pra mim, legal?

**[01:39]** Então esses aí são os meus pontos principais. Eu criei meu caso de uso de CheckStock? Não ainda, né? Só criei o AddProduct, então vamos deixar só com ele por enquanto, mas eu vou deixar o CheckStock aqui sem implementação por enquanto, legal? Então como que nós vamos fazer agora aqui? Eu vou fazer o seguinte, galera. Eu vou criar um construtor onde eu posso passar os meus casos de uso, legal? Então eu posso colocar assim, constructor, eu posso colocar os meus dois casos de uso, por enquanto eu vou colocar apenas um, onde eu vou colocar Private AddUseCase, vou deixar como N, depois a gente pode criar um UseCase interface, e depois eu posso deixar um Private CheckStockUseCase, que por enquanto a gente não tem, a gente nem implementou esse cara, legal?

**[02:54]** E agora, o que que eu posso fazer aqui simplesmente? Eu vou dar um ExportInterface, UseCase, Props, e aqui eu vou colocar assim, AddUseCase, que é o meu UseCase interface, eu vou precisar de um UseCase interface, galera, senão a parada não vai ficar legal aqui pra gente. Vamos fazer o seguinte, eu vou chegar aqui no meu Shared, vou criar uma pasta chamada de UseCase, e eu vou chamar de UseCase.interface.ts, onde eu vou dar um ExportDefaultInterface, onde eu vou ter um UseCase interface.

**[03:54]** O que que vai ter? Um execute aqui pra gente. Legal? E o que que o nosso UseCase tem? Ele tem um input onde ele recebe alguma coisa, e um output onde ele retorna uma promise de alguma coisa aqui também. Show? Então, com isso aqui, eu consigo chegar agora aqui e falar o seguinte, eu tenho um UseCase interface, e esse cara aqui é do tipo UseCase interface, e esse cara aqui é do tipo UseCase interface. Legal? E aqui eu vou ter um Stock UseCase, que é um UseCase interface, e o meu construtor aqui, o que que é? É UseCase props, que vai ser desse tipo, e quando eu chegar aqui, ele simplesmente está fazendo essa atribuição.

**[04:49]** Show de bola? Então olha só que interessante, galera. Olha só que interessante. Eu tô criando a minha façade pra quê? Porque eu tô injetando todos os meus UseCases, ou tudo que eu preciso pra executar aquela minha transação. Legal? E quando alguém der um AddProduct, eu vou utilizar esse meu UseCase, basicamente é isso. Tá? Então essa aqui é a minha grande sacada. Legal? Agora, um ponto que a gente não pode se ligar, é o seguinte, quando eu tô dando um AddProduct aqui pra mim, eu preciso de um DTO, que é o AddProduct Façade Input, DTO. Se você olhar, esse cara aqui, esse DTO, ele é praticamente igual ao DTO do meu caso de uso.

**[05:41]** Então, nesse caso, o que que eu posso fazer aqui? Eu posso fazer isso aqui ó, return this.addUseCase.executeInput. E acabou, galera, tá? Tá feito a minha façade aqui do jeito que eu tô precisando. E o porquê que eu tô dizendo isso? Porque eu tenho essa pegada, legal? Porque eu consigo garantir, nesse caso, por coincidência, que o meu DTO daqui é igual ao DTO do caso de uso. Caso o meu DTO do caso de uso, então eu vou colocar até aqui ó, caso o DTO do caso de uso for diferente do DTO da façade, você vai ter que converter o DTO da façade para o DTO do caso de uso.

**[06:45]** Legal? Então é basicamente isso que ele tem que fazer. E a mesma coisa aqui, galera, é com esse, com esse cara aqui, tá? É onde eu vou dar um return this.checkStockUseCase e ele vai trabalhar. A minha façade, de forma geral, tá pronta, tá? O que que simplesmente vai acontecer agora é o seguinte, todo mundo que for precisar trabalhar com essa façade, o que que vai acontecer simplesmente, vai chamar essa façade e essa façade aqui, ela vai chamar meu caso de uso. Então eu consegui reduzir completamente o meu acoplamento e se um dia eu quiser implementar outro tipo de façade, eu implemento e quem vai chamar nem vai perceber, beleza?

**[07:42]** Próximo vídeo a gente vai implementar os testes dessa façade, obviamente que quando a gente for testar essa façade aqui, não vai ter jeito. Nós vamos ter que fazer o que? Nós vamos ter que implementar o nosso caso de uso de checkStock, beleza? Então um grande abraço e até o nosso próximo vídeo.

---

← [Criando interface da nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a09-criando-interface-da-nossa-facade.md) · [Testando nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a11-testando-nossa-facade.md) →
