---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Módulo ClientAdm"
aula: 2
titulo: "Implementando caso de uso AddClient"
duracao: "10:24"
status: transcrita
conteudo_id: 8629
video_id: "fa15bc0c-5205-4057-9eb6-1ff412cad7d3"
temas: []
---

# Implementando caso de uso AddClient

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Módulo ClientAdm](f323-m06-modulo-clientadm.md)

← [Iniciando módulo Client-Adm](../m06-modulo-clientadm/f323-m06-a01-iniciando-modulo-client-adm.md) · [Implementando FindClientUseCase](../m06-modulo-clientadm/f323-m06-a03-implementando-findclientusecase.md) →

## Transcrição

**[00:00]** Bom, meu povo, então vamos agora diretamente para os nossos testes, né? Então vamos nessa, galera. A primeira coisa que a gente tem que saber é que para a gente fazer o nosso use case funcionar, o nosso use case vai ter que executar ações, não necessariamente em um banco de dados, em algum lugar externo. E para a gente fazer isso, a gente precisa ter um contrato, a nossa definição, a nossa gateway que vai falar com o mundo externo. E o use case, ele não sabe como é que vai fazer isso, mas a gente vai fazer isso definindo aqui o nosso gateway, tá? Então vou criar uma pasta aqui chamada de gateway, tá? E aqui na minha pasta gateway, o que eu vou fazer? Eu vou criar aqui o meu client.gateway.ts e aqui eu vou definir a minha interface, que é o export, default interface e nessa interface eu vou ter um client gateway aqui para mim e nessa gateway eu vou ter dois métodos, um add, onde eu vou receber realmente um client aqui para mim, que é a nossa entidade, e ele vai retornar uma promise, que nesse caso é um void.

**[01:23]** Na realidade, o certo é ele retornar um client, não precisa, ele pode retornar void aqui, não tem problema, legal? E aqui eu vou ter o find, onde eu tenho o id, que vai ser uma string e eu vou retornar um client aqui para mim. Então se eu tiver isso, eu sei que o meu use case vai poder continuar funcionando, legal? A gente vai utilizar, obviamente, nesse caso, o nosso padrão repositório para trabalhar com a persistência de dados. Então eu vou mocar essa parada, eu vou colocar aqui mock repository, porque eu não quero falar com banco de dados agora, eu simplesmente quero fazer com que o meu use case trabalhe de forma unitária, única, como uma unidade.

**[02:10]** Então para isso eu vou ter um add, que vai me retornar nada, e eu vou ter o find, que também não vai retornar nada, porque eu não vou usar o find e o add retorna void realmente para mim. Então está ótimo aqui para mim, eu vou começar a implementar o meu teste. Como que vai ser o meu teste? Eu vou dar um describe e eu vou colocar o seguinte, add client use case unit test, legal? E agora aqui eu vou fazer o meu teste simples, que é it should add a client, legal?

**[02:56]** E esse cara aqui no final das contas, como é que ele funciona? Ele é um async, né? E agora como que eu vou fazer isso? Eu vou precisar de um repositório, então eu vou dar um const repository é igual a mock repository. O segundo ponto é que eu preciso de um use case, que é o nosso new add client use case, porém eu não tenho esse arquivo ainda, por isso que o nosso teste vai falhar, obviamente. E eu vou ter então o meu input, que é o const input, que vai ser o quê? Eu posso passar um ID, posso passar um name, posso passar um email x arroba x ponto com, e posso passar o meu endereço aqui para eu trabalhar.

**[03:54]** E agora como resultado eu vou ter aqui, o result vai ser eu executar esse meu use case e eu esperar algumas coisas aqui, tá? O que que eu vou esperar? Eu vou esperar que o nosso método add tenha sido chamado, ou seja, o add do meu repositório. Então eu vou dar um expect client repository ponto add to have been called, legal? Outra coisa que eu espero é que o meu result ponto id seja igual o meu input ponto id.

**[04:45]** Espero também que o name seja name, o email e o address sejam iguais, legal? Obviamente se eu dar um npm test vai falhar aqui para mim, porque eu nem tenho esse meu use case. E é agora que vem a nossa beleza, a gente vai implementar esse cara, tá? Sem muitos segredos, basicamente, porque é o que a gente faz, né galera? Acho que você já deve estar até meio enjoado de fazer tanta vez a mesma coisa, mas faz parte do jogo. Eu poderia copiar e colar, mas eu resolvi, vamos desenvolver mesmo essa parada. Então vamos lá. Eu vou dar um export default, add client use case, onde eu vou ter aqui o nosso client repository, que vai ser o nosso client gateway aqui, do tipo client gateway aqui para mim.

**[05:42]** Legal? Agora eu preciso passar esse cara no construtor, maravilha, e agora eu preciso ter um método de executar, que é esse cara aqui. Primeira coisa, eu vou importar meu input, vou importar o meu output, e agora vamos fazer a implementação. Primeira coisa para a gente fazer a implementação, a gente vai ter que pegar esses dados do input e criar um novo cara, né? Então eu vou fazer o seguinte, const props, só para garantir que está tudo ok, é igual a, o id é igual a um new id que a gente pode receber aqui, caso nós recebamos, né?

**[06:31]** Caso nós recebamos. Se a gente não receber, não tem problema também, a gente não é obrigado a ter um id nesse momento, tá? A gente no use case, para adicionar um novo cara, a gente não precisa estar passando um id de forma geral, né? Aí a gente tem o input name, o input email e o input address, que a gente vai trabalhar aqui. Beleza, e agora o que a gente vai fazer é criar o nosso cara, então const client é igual a new client, eu vou importar esse cara aqui, e eu vou chamar meu repositório agora, né? Dis.clientRepository, add, e eu vou passar o client que eu acabei de criar.

**[07:19]** E finalmente, meu povo, o meu return vai ser, add client.id.id, o client name, o client email, o client address, o created at, o updated at, aqui para a gente. Então galera, olha só que interessante, a gente implementou esse cara, agora eu quero chegar, vamos ver se a gente consegue colocar, add client use case, e vamos ver se o nosso teste roda. Já pensou passar de primeira dessa forma, eu ia ficar feliz, hein? Vamos ver, show de bola, mas tem uma coisa que eu tô incomodado, eu não quero ser obrigado a passar o id aqui, tá?

**[08:08]** Isso é uma verdade, eu não quero passar o id porque eu não sou obrigado a passar o id na hora que eu vou criar um novo cara. Então eu vou tirar o id daqui, e eu vou ter que receber, quando eu tiro o id, automaticamente a minha entidade, ela vai criar o id para mim, tá? Ela vai criar, a minha entidade, ela vai criar o id para mim, e como que eu vou fazer? Eu vou aqui no meu shared domain, entity, na verdade base entity, e eu vou falar que quando o id não é passado, eu crio um novo id. Então eu não fico mais preocupado em ficar passando o id o tempo inteiro, tá?

**[08:57]** Então isso aqui vai me ajudar bastante. Espero que não quebre outra parte do nosso código, tá? Mas eu acho que é isso, vamos ver se a gente não quebrou nada com essa mudança que a gente fez. Em tese não deveria, mas vai saber. Aí ó, quebramos, quebramos, e a gente quebrou aonde? Vou adicionar um cliente. Result1, a gente quebrou esse id aqui porque eu não vou passar um id, né? Esse cara aqui. E esse cara aqui, o result.id, eu não tenho ele nesse momento, obviamente, eu não sei mais quem é esse cara.

**[09:44]** Então eu vou ter que falar que ele tem que ter sido definido. To be defined, to be defined, isso aqui pra mim já é o suficiente. Vamos ver. Show de bola, galera! Então fechamos o nosso primeiro caso de uso aqui, né? Obviamente com um teste bem simples, a gente não tá testando a exceção, a gente não tá testando um monte de coisa, mas de uma forma geral a gente conseguiu trabalhar. Bacana? Próximo vídeo vamos implementar outro caso de uso aí, vamos nessa!

---

← [Iniciando módulo Client-Adm](../m06-modulo-clientadm/f323-m06-a01-iniciando-modulo-client-adm.md) · [Implementando FindClientUseCase](../m06-modulo-clientadm/f323-m06-a03-implementando-findclientusecase.md) →
