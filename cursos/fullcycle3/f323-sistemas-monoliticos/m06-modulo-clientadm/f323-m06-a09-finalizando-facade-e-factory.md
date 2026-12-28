---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Módulo ClientAdm"
aula: 9
titulo: "Finalizando Facade e Factory"
duracao: "09:27"
status: transcrita
conteudo_id: 8636
video_id: "351f1389-2a43-490d-9ffc-0df6d0a05236"
temas: []
---

# Finalizando Facade e Factory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Módulo ClientAdm](f323-m06-modulo-clientadm.md)

← [Implementando Add da Facade](../m06-modulo-clientadm/f323-m06-a08-implementando-add-da-facade.md) · [Iniciando com Payment](../m07-pagamento/f323-m07-a01-iniciando-com-payment.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior tomei um couro, mas a gente conseguiu botar essa parada pra funcionar. Agora, o grande ponto que talvez você deve ter se perguntado é, Wesley, por que a gente foi pegar esse problema só na implementação da façade e a gente não pegou na implementação do use case? Então essa é a primeira coisa que você pode esperar dessa pergunta. E a pergunta é o porquê, porque a gente tinha testado o use case apenas de uma única forma. Se a gente tivesse testado o input passando um dado aqui, a gente teria pegado esse nosso erro. Então fica a dica sempre aí pra você em relação a essas coisas.

**[00:49]** Por isso que testar de diversas perspectivas o código faz muita diferença. Obviamente a gente está super simplificando aqui pra ter um mínimo de teste pra gente não se perder no meio do curso, mas de forma geral, teste sempre com mais de uma opção, com diversas formas pra que você tente ao máximo cercar os principais bugs do seu sistema. Dito isso, a gente tem que finalizar a implementação da nossa façade. Então pra que a gente consiga fazer isso aqui, a gente precisa escrever mais um testezinho aqui pra conseguir fazer o nosso find da nossa façade. Então vamos lá, it should find a client e vamos ver o que o nosso copilot consegue nos ajudar.

**[01:43]** Vamos ver, as vezes o copilot mais atrapalha do que ajuda. Então vamos lá, eu tenho o client repository, aqui, galera eu vou apagar esse cara aqui, a façade, o nosso copilot realmente nesse ponto ele atrapalha. Então o que vai acontecer? Eu vou precisar de um repositório, igualzinho que a gente fez lá, mas aqui não vai ser o add use case, aqui vai ser o find use case. Então aqui eu vou chamar de find use case, e aqui vai ser o meu find use case, eu vou importar.

**[02:29]** E aqui eu vou dar um undefined mesmo, e aqui eu vou passar o nosso find use case. E agora o que a gente vai precisar fazer, vai ser o seguinte, a gente vai precisar adicionar um cara na mão, ou seja, a gente vai ter que forçar a adição de um cara, mas a gente pode até fazer uma coisa do seguinte ponto, já que a gente vai fazer adicionar um cara, eu posso pegar por exemplo essa input e usar essa minha façade anterior para testar. É boa prática? Dependendo da situação não, isso pode te ajudar, é bom que um teste seja bem independente do outro. Os testes aqui estão independentes, mas se essa façade aqui estiver com um problema, esse teste vai ser afetado, mas eu estou colocando isso aqui para simplificar um pouco a nossa vida.

**[03:19]** E agora que a gente adicionou, a gente tem que buscar e verificar se realmente esse cara existe. Como que a gente vai fazer? Eu vou dar um const client é igual a await façade find, e eu vou passar o id 1 que eu quero buscar. E agora a gente vai expect client to be defined, client name, email e o address aqui para gente e o id tem que ser client.id, input ... eu acho que é isso mesmo, né?

**[04:04]** Estou pegando esse cara, ele foi adicionado, o retorno desse cara vai ser um Ditto, tá certo? Então em tese isso aqui tem que funcionar, o grande ponto é que quando a gente rodar o teste, não vai funcionar porque a gente não implementou esse cara ainda aqui, obviamente. Então vamos fazer a implementação agora aqui. A implementação de forma geral não tem nada de difícil, é só uma chamada cega aqui quase e a gente vai ter o retorno, então a gente vai dar um return, await, this find use case, execute e aqui tem um async, tá? E aí em tese, se a gente rodar essa parada agora aqui, o negócio tem que funcionar.

**[04:53]** Vamos ver. Ih, não funcionou, vamos ver o que está rolando. Ah, é lógico que não funcionou, lembra que eu falei que um teste pode afetar o outro? A gente está dando um add aqui de uma façade, mas a gente não adicionou esse cara aqui. Então o que eu vou fazer? Eu vou adicionar o nosso add use case aqui também e esse add use case aqui não pode estar mais no defined, legal? Então vamos ver agora se vai, porque ele não estava conseguindo adicionar o cara ali para a gente. Vamos ver, perfeito galera, conseguimos rodar esse cara agora aqui.

**[05:40]** E o nosso ponto, basicamente por último, para a gente fechar com chave de ouro, esse nosso módulo é a nossa parte da nossa factory para qualquer pessoa poder chamar o nosso cara aqui. Então vamos aproveitar já que a gente está aqui, eu vou colocar aqui factory e eu vou criar o nome desse cara aqui de chamado de façade.factory e na realidade deveria ser client-dm.façade.factory.testing, conceitualmente eu acho que esse nome seria bom, depois a gente pode até renomear o dos outros que a gente fez.

**[06:30]** Mas essa factory aqui ela é bem simples na realidade, é um factory method basicamente que ele vai fazer o seguinte, eu vou dar um client-adm.façade.factory e aqui nesse cara o que eu vou ter? Eu vou ter um método estático, static create e aqui nesse cara eu vou chamar todo mundo. Vamos ver se esse cara conseguiu me ajudar. Eu chamo repositório, é um client-repository, eu chamo find-use-case que é um find-client-use-case, eu preciso de um add-use-case e eu preciso criar minha façade passando esses dois caras e retornando esse cara aqui.

**[07:15]** Wesley, como que eu sei que esse cara funciona? Faça um teste Wesley, a gente pode fazer um teste, somente uma prova de conceito aqui uma forma para a gente simplesmente ver, a gente poderia simplesmente aqui trocar a variável façade, por isso aqui, const façade é igual a client-adm.façade.factory.create e deveria funcionar da mesma forma agora com esse cara aqui gerando para a gente. Se não funcionar tem alguma coisinha errada na nossa factory, mas está funcionando, mas aquela história galera, testando as factories sempre aí também.

**[08:06]** Maravilha? Pessoal, fechamos mais um módulo aqui e falta um módulo ainda galera, olha, falta o nosso módulo de invoice, falta o nosso módulo de checkout e falta o nosso módulo de payment, faltam mais três módulos, mas você vai perceber que tanto o de payment quanto o de invoice a gente vai tentar simplificar um pouco para facilitar um pouco a nossa vida, senão esse nosso curso vai ficar desnecessariamente grande, porque muita coisa é repeteco, se eu tivesse por exemplo trazido esse nosso módulo de client-adm você ia ver que basicamente até mesmo você não teria tanto prejuízo de forma geral, porque a gente sabe que é sempre uma replicação da estrutura de outros módulos que a gente está utilizando, por outro lado a gente acabou abordando alguns outros detalhezinhos né, passar o input na façade, alguns ajustes que a gente fez ali no nosso Base Entity, então isso aí acaba ajudando, mas de forma geral eu acho que essa grande pegada.

**[09:22]** Maravilha? Então, até o nosso próximo capítulo.

---

← [Implementando Add da Facade](../m06-modulo-clientadm/f323-m06-a08-implementando-add-da-facade.md) · [Iniciando com Payment](../m07-pagamento/f323-m07-a01-iniciando-com-payment.md) →
