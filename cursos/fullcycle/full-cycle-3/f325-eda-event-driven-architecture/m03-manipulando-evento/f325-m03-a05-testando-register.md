---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 5
titulo: "Testando Register"
duracao: "04:01"
status: transcrita
conteudo_id: 10343
video_id: "59519364-7c73-4830-b2ee-713304b3cf0c"
temas: []
---

# Testando Register

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Criando suite de testes](../m03-manipulando-evento/f325-m03-a04-criando-suite-de-testes.md) · [Testando Registro de Handlers Repetidos](../m03-manipulando-evento/f325-m03-a06-testando-registro-de-handlers-repetidos.md) →

## Transcrição

**[00:00]** Bom pessoal, agora o que a gente vai fazer? Só para você saber o que eu fiz aqui nesse entretempo, eu adicionei o ID 1, 2 e 3 somente para os handlers se diferenciarem, para eles ficarem um handler diferente do outro, mas o nosso objetivo aqui basicamente é registrar o nosso evento e ver se o evento foi registrado. Nada mais disso, é o que o nosso teste vai fazer. Como que nós podemos fazer esse tipo de coisa? Bom, já que eu tenho os meus eventos e os meus handlers aqui, o que eu vou fazer vai ser o seguinte, eu vou pegar o meu dispatcher, então eu vou colocar assim, error, dois pontos igual, switch.eventDispatcher e eu vou dar um register aqui para mim.

**[00:48]** Então o que eu estou fazendo é, eu estou dando um registrar, o nome do meu evento, que é o meu evento 1 que eu coloquei aqui na minha switch, e agora eu registro o handler que eu estava querendo. Legal? Então eu tenho um handler que eu acabei de registrar, vou ver se deu erro, não pode dar erro, então vou dar um enter aqui, aparentemente está ok, enter não né, vou dar um teste e agora o que eu quero ver? Eu quero ver se a quantidade de eventos registrados no meu dispatcher é 1, porque eu só registrei um carinha aqui, então eu vou colocar o seguinte, eu vou fazer switch.equal, aí eu vou colocar 1, opa, 1, e eu vou colocar o len do nosso, na quantidade de handlers que a gente tem, com o nome do evento que a gente passou.

**[01:51]** Então essa que é a nossa ideia, se tiver 1 aqui, esse é o resultado, significa que ele registrou um evento para a gente. Legal? Então eu tenho um handler, o evento 1 com o nosso handler, essa que é a nossa ideia. Agora eu vou repetir esse processo e verificar se eu tenho dois eventos registrados, então vamos lá, vou registrar, agora eu vou registrar o meu handler número 2 agora aqui para mim, e vou verificar se eu tenho algum erro ou não, tem algum erro? Não tenho erro, então está sossegado, agora eu vou fazer a mesma coisa aqui, mas agora eu tenho que ter dois eventos registrados, vamos lá, vou rodar meu teste, está funcionando.

**[02:38]** Agora é a minha prova, como se diz, é a prova real, porque eu vou verificar se o handler que a gente registrou lá é exatamente o mesmo handler que a gente passou para ser registrado. Como que eu faço isso? Eu vou fazer o seguinte, eu vou dar um assert equal switch.t, switch.t que é o nosso teste no final das contas, e eu vou falar o seguinte, se o meu switch.handler que a gente registrou é exatamente igual a switch.handler registrada lá na posição 0, e eu vou fazer a mesma coisa aqui com a minha switch.handler 2, lá ser a mesma da posição 1, se eu fizer isso eu tenho certeza que o que eu registrei é o que está guardado lá mesmo, então vou rodar, passou aqui para mim, então a gente conseguiu fazer o teste verificando se está tudo bem.

**[03:48]** No próximo vídeo a gente tem que fazer o teste numa outra pegada, que é o teste verificando se tem algum erro, quando a gente tenta registrar um evento que já existe, mas isso a gente vê no próximo vídeo.

---

← [Criando suite de testes](../m03-manipulando-evento/f325-m03-a04-criando-suite-de-testes.md) · [Testando Registro de Handlers Repetidos](../m03-manipulando-evento/f325-m03-a06-testando-registro-de-handlers-repetidos.md) →
