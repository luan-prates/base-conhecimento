---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Módulo ClientAdm"
aula: 8
titulo: "Implementando Add da Facade"
duracao: "16:57"
status: transcrita
conteudo_id: 8635
video_id: "e7a9904a-b4ea-433f-9efe-4305e5acaf99"
temas: []
---

# Implementando Add da Facade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Módulo ClientAdm](f323-m06-modulo-clientadm.md)

← [Definindo interface da facade](../m06-modulo-clientadm/f323-m06-a07-definindo-interface-da-facade.md) · [Finalizando Facade e Factory](../m06-modulo-clientadm/f323-m06-a09-finalizando-facade-e-factory.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente já tem a interface da nossa façade, a gente vai começar a fazer a implementação dela aqui, legal? E para isso, o que eu vou fazer? Eu vou criar e colocar assim, ó, client-adm.façade.spec.ts, legal? E eu vou criar também um client-adm.façade.ts, maravilha? E agora, o que acontece agora aqui, galera? Novamente eu vou buscar testes prontos, porque eu não quero copiar toda essa parte de conexão com o banco novamente aqui para a gente. Então vamos colocar esse cara aqui, e agora eu vou mudar o nome do teste, é test-client-adm-façade-teste.

**[00:57]** Vou importar esse meu cara aqui, vou importar o meu client-model, legal? E agora eu vou começar a fazer o meu teste. Primeiro teste que eu vou fazer aqui é, a gente precisa criar um novo client através da minha façade, legal? Então vamos lá, it should create a client. Opa, aqui para a gente, show de bola, para a gente, opa, fiz alguma coisa errada, if não é it, show de bola. Então a primeira coisa que eu preciso fazer é definir a minha façade, eu preciso criar a minha façade. E a minha façade, como que ela vai ser definida?

**[01:45]** A minha façade, ela vai precisar de um repositório, depois ela vai precisar de um caso de uso, legal? E esse caso de uso tem que ser injetado na minha façade. Então vamos fazer isso aqui, galera. Eu vou colocar const repository é igual a new client-repository. E eu vou colocar const use case é igual a new, eu vou até chamar esse cara aqui, eu vou chamar de const add use case como um add client use case aqui para a gente.

**[02:33]** Add client use case aqui para a gente. E agora o que eu vou fazer, eu vou colocar const façade é igual a new client-adm façade passando use case aqui para a gente, legal? Sendo que eu posso ter diversos use cases, então eu vou até definir isso aqui da seguinte forma. Eu vou falar que add use case, dois pontos é igual a use case, add use case aqui para mim. E eu vou colocar aqui o find use case, vou passar no momento como undefined, legal?

**[03:19]** E agora, uma vez que a gente tem isso, o que esse cara, a gente vai esperar desse cara? Eu vou esperar o seguinte, eu vou dar um await façade.add e eu vou passar aqui no final das contas o meu input. Eu vou passar o input, então eu vou colocar assim const input client, vou passar aqui no meu caso id1, opa, eu vou passar o e-mail x.com, vou passar o address, vou fechar essa parada aqui e vou passar esse input aqui para dentro, legal?

**[04:11]** E agora que a gente está passando isso aqui para a nossa façade, a gente está dando um add e a gente está passando esse input, o que vai acontecer? Lembrando que esse input aqui, ele tem que corresponder a esse dto, id, name, e-mail e address. Agora que a gente inseriu, o que eu vou fazer? Eu vou fazer aquela querida busca que a gente já fez naquela hora no nosso repositório. A gente vai copiar e colar, que é somente para ver, fazer os nossos expects. Eu dou um buscar, to be defined, name, e-mail, endereço e está aqui para a gente, beleza?

**[04:58]** E agora, o que simplesmente a gente tem que fazer? Implementar essa nossa façade, tá? Então o que eu vou fazer? Vamos lá, vamos implementar esse cara aqui em relação a nossa façade, dona bonitona. Então o que eu vou fazer? Eu vou dar um export default class client-adm-façade, implement client-adm-façade-interface, onde ele vai pedir para implementar dois métodos importantes, um add e um find. Primeiro a gente vai trabalhar no add. Para isso, essa minha façade, ela vai precisar do quê? Ela vai precisar de um underline find-use-case, que é um use-case interface, e ela vai precisar também de um add-use-case, que é um use-case interface, legal?

**[06:00]** E aqui eu vou criar um constructor, e eu vou até criar aqui um use-case-props. Então vamos lá, export interface use-case-props, onde eu tenho o find-use-case, é igual use-case-interface, e o add-use-case, use-case-interface. E agora aqui, eu vou passar um use-case-props, que é o nosso use-case-props aqui, tô feliz e contente. E agora sim, galera, eu passo os meus use-cases, eu faço a atribuição desses meus use-cases, e agora o que vai acontecer?

**[06:52]** Eu vou no meu add, eu vou dar um async, e eu vou simplesmente chamar o meu use-case de add. Então eu vou dar um await, diz use-case, execute, e eu vou passar aqui o meu input. E aí eu tô feliz, tô super contente, porque no final das contas tá dando certinho aqui pra mim, legal? Então a minha façade chama o meu use-case, eu injetei o meu use-case na minha façade, e agora a gente vai importar esse cara aqui, e vamos ver se funciona, vamos ver se não deu nenhum errinho, aparentemente não, vamos dar um npm test, e falhou galera, por essa eu assumo pra você que eu não esperava, por que que falhou hein, client.name, um input onde d igual a 1, galerinha, não está passando o nosso código querido, agora a gente tem que ver o porquê que realmente não tá funcionando esse cara.

**[08:13]** Agora nos complicou a nossa vida galera, porque eu não tava esperando, eu tenho que assumir pra vocês que eu estava esperando que essa parada passasse. Então vamos lá, vamos procurar esse erro meu povo, seguinte, eu chamei a minha façade, a minha façade eu chamei um add, o add eu passei os dados do input, esses dados do input são os mesmos, e ele executou. Aí eu tô dando um const client, aqui tá como async, client.model.find1, o rd é igual a 1.

**[09:08]** Vamos fazer o seguinte meu povo, vamos tentar debugar esse negócio, console.log, client aqui pra gente, vamos tentar descobrir galera, vamos bater um pouquinho de cabeça, ao vivo não né, na gravação, mas vamos ver o que que ele tá rolando, porque que ele tá reclamando aqui pra gente. Hum, esse cara tá retornando NULL, e se ele tá retornando NULL, pode ser que ele realmente não esteja adicionando o cara no banco, client.model, client.model, aparentemente esse cara tá certo, addUseCase tá aqui, então galera vamos fazer o seguinte, vamos ver os dados chegando né, então vamos lá, eu vou chegar aqui no meu addFaçade, e é aqui que parte do nosso useCase ele tem que funcionar né, addUseCase, vamos ver só uma coisa, se esse addUseCase tá chamando exatamente esse nome, só pra garantir que eu não tô neurótico, vamos lá.

**[11:04]** Ele tá voltando NULL mesmo, então aqui eu vou fazer o seguinte, eu vou dar um console.log aqui no meu addUseCase, vamos lá meu povo, vamos botar isso pra resolver, às vezes você já bateu o olho e sabe que é e eu estou batendo a cabeça aqui sem saber o que que tá rolando. Hmm, ele recebeu um client repository aqui dentro, perfeito, então meu cara tá aqui, meu useCase tá aqui.

**[12:07]** E aqui no meu teste da minha façade, eu estou passando o meu repositório pro meu useCase galera, e eu estou fazendo a busca, adicionando o cara com o id1, e ele tá trazendo, vou fazer o seguinte, uma coisa que eu preciso ver tá, vou dar um findAll aqui, só pra ver se tá vindo todo mundo, eu vou dar um console.log em client, só pra ver o que que rola aqui galera, a gente precisa dessa parada pra ver se funciona, é possível, vamos que vamos meu povo.

**[13:02]** Hmm, ele adicionou o cara, mas o id não funcionou, hmm, obviamente galera, o id não funcionou porque na hora da gente criar o useCase, olha só, pegamos o erro galera, pegamos o erro, eu tô passando o id aqui, mas eu não sei se você tá lembrado, mas quando a gente tá criando algo no nosso useCase, a gente não tá passando o id.

**[13:47]** Tá, olha só, quando a gente tá aqui no nosso useCase, cadê o useCase, addClient, a gente não tá passando o id, então ele tá gerando um id automaticamente aqui pra gente. Tá, então esse que é o grande ponto, o que a gente poderia fazer é, se eu passar um id, ele usa, caso ele não passe o id, ele usa o id gerado né, então seria algo, input.id ou unir o id aqui pra esse cara, ou unir o id pra esse cara aqui, será que isso vai funcionar? Vamos ver o que que vai rolar galera, se é que ele não vai bichar outras partes do nosso software.

**[15:17]** Aí, agora aqui vamos ver se o id é 1, ah o id é 1 agora, show de bola, olha só galera, olha só, essa foi que foi hein, então agora eu vou voltar aqui do jeito que estava antes e tem que passar. Show, na realidade vocês estão ligados né, que era só eu passar esses dois nomes ele já ia descobrir automático, mas tudo bem, vale ser expressivo as vezes. Vamos lá, eu vou rodar o teste agora, tem que funcionar, vamos nessa, passou tudo bonitinho, só vou tirar meu console.log aqui da minha façade, cadê a minha façade original aqui?

**[16:11]** Tem um console.log somente para não ficar debugando. Galera, eu vou ser honesto pra você, eu poderia ter cortado essa parada do vídeo, mas erro na hora que a gente está desenvolvendo acontece com todo mundo. Eu acho que é interessante a gente passar em alguns momentos com essas coisas juntas, mesmo que o vídeo fique um pouco mais longo, mas pelo menos deu pra gente ir vendo a linha de raciocínio né, a gente vai fazendo um drill down até chegar num ponto que a gente consegue entender o que que está acontecendo na nossa aplicação. Beleza? Agora que a gente já está adicionando, no próximo vídeo a gente vai fazer a busca utilizando a nossa façade. Abração!

---

← [Definindo interface da facade](../m06-modulo-clientadm/f323-m06-a07-definindo-interface-da-facade.md) · [Finalizando Facade e Factory](../m06-modulo-clientadm/f323-m06-a09-finalizando-facade-e-factory.md) →
