---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Domain Events"
aula: 6
titulo: "Implementando testes do agregado do video e test data builder"
duracao: "09:06"
status: transcrita
conteudo_id: 11979
video_id: "e3603ce3-2eb6-46bd-b22a-30e1eb9508d9"
temas: []
---

# Implementando testes do agregado do video e test data builder

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Domain Events](f344-m20-domain-events.md)

← [Formas diferentes de disparar os eventos de domínio](../m20-domain-events/f344-m20-a05-formas-diferentes-de-disparar-os-eventos-de.md) · [Abstração do repositório de Video e in memory](../m21-video-repositorio/f344-m21-a01-abstracao-do-repositorio-de-video-e-in-memory.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Conte nosso, saiba que o nosso Codefix vai se diminuir do catálogo. Agora, para poder encerrar esse capítulo, vamos terminar ali os testes do Testeira Builder e também do agregado para poder finalizar. Agora, com o evento, a gente consegue ter tudo ali bonitinho para poder aplicar o teste em todos os lugares. Então, bora lá. Um detalhe que eu queria falar antes da gente ver ali os testes é que aquele Try Mark As Published estava sendo utilizado aqui no Create. Agora, não preciso mais porque eu tenho o evento. Então, lembrar de tirar. Eu tirei ele aqui. Inclusive, na hora que eu fui jogar o teste, estava dando o erro. Bom ter o teste para poder fazer essa validação.

**[00:48]** Beleza. Então, vamos olhar aqui o teste. O teste é nos mesmos moldes que a gente aprendeu, exceto na questão dos eventos. Então, tem ali aquele Before Each lá para poder fazer esses primeiros testes aqui sem se preocupar com validação. Aí, na hora do teste do construtor, a gente trabalha ali com os relacionamentos, geramos ali um map para poder passar aqui no construtor e verifica-se ali todas as propriedades. No caso dos relacionamentos, verifica-se se é igual ao map que a gente está passando. Beleza. Até utilizei aqui os objetos de valores sem a extensão ali. Depois, fiz a criação com eles, que aqui em cima eu fiz sem eles, só para poder validar que eles não são necessários.

**[01:35]** Depois, faz as verificações também. Aí, tem o video.it. Aí, tem agora a criação do comando. Ou melhor, o comando de criação. Eu tenho que ver se o evento está sendo disparado. Isso aqui é muito importante, porque muda totalmente a nossa regra de negócio. Então, eu já estou pegando o prototype do vídeo, mais o método onVideoCreated, colocando ele no spy.on, e também o trymark asPublished. Aqui eu acho que, como ele está privado, ele vai chear, tem que colocar o sn aqui ou no outro também. Aí, quando eu fizer o create, qual que é a minha intenção desse teste?

**[02:23]** É criar o vídeo e não publicar o vídeo mídia. Vou colocar aqui vídeo mídia. Colocar noPublished. Então, o que acontece? Eu testo todas as propriedades aqui na hora de fazer o create, mas aqui eu vejo se eles foram chamados, pelo menos uma vez. Poderia até, se eu quisesse, fazer um toHaveBeenCalledWith para poder passar ali a instância do evento, fazer a comparação também. Mas como eu já vi que o isPublished é falso e eles foram chamados, então eu sei que o evento foi disparado, e a minha regra aconteceu.

**[03:09]** E claro também que eu posso testar aquele método privado do trymark asPublished de forma separada também. Mas aí eu faço o outro teste, passando agora os uploads como completed. E aí agora na hora de chamar o create, eles vão ter que ser chamados e o isPublished igual a true. Então, isso aqui é a forma de validar quando eu acho que se torna bem simples também. Aí tem o título que eu estou criando, porque vai se tornando complicado ficar toda vez usando o construtor. Se eu for usar ele em cima agora para os outros métodos, eu posso utilizar o testDataBuilder. Então, eu crio aqui, aí eu fiz o chantitle, aí verifico ali e se o validate foi chamado três vezes, porque ele vai ser chamado uma vez aqui no construtor.

**[04:06]** E ele é chamado três por quê? Porque eu estou chamando uma aqui e uma aqui. Agora, até eu que implementei o código, eu fiquei com dúvida porque aqui no construtor ele não é chamado, o create é executado, porque ele é chamado pelo menos uma vez aqui. E no build a gente está usando... Ah, está usando o create aqui no caso. Então, é por isso que o validate é chamado três vezes, o validate é chamado ali embaixo. Aí tem o changeDescription, a gente vai verificando, sempre utilizando o testDataBuilder.

**[04:58]** Aí o markAsNotOpened. Aí vem os replaces, que a gente vai apenas... Fazendo as verificações, é aquele método privado. Se eu chamar ele, ele vai ter que ser aqui falso, continuar como falso, e se eu passar os uploads e fizer o replace ali, ele vai ter que ser marcado como true. E vem a validação conforme a gente já está acostumado. Então, a questão é o spyOn com o prototype que a gente utilizou para os eventos. Aí o testDataBuilder vai ter alguma questão de evento aqui. Vamos pegar cada um. Tem o videoId, que tem aquela mesma...

**[05:45]** Se eu tentar fazer um... um fake videoId, ele vai falar que não tem nenhum valor por padrão. Se eu chamar a propriedade, ela é undefined. O padrão é a mesma coisa que a gente fez para os outros. Aí tem o título. Eu estou utilizando aqui sem as mídias. Tem um evento que está sendo utilizado. Aqui, na verdade, eu tenho que fazer uma correção que aqui ele tem que ser da instância do trailer. Aqui tem que ser da instância do videoMedia. Aqui ele tem que ser da instância... Eu coloquei tudo... com abstração.

**[06:35]** E aqui o thumbnailRef. Hora de fazer a verificação de criação. Vamos ver se tem mais algum lugar que ele está sendo utilizado. Sim, então aqui vai o banner. Thumbnail. ThumbnailRef. Trailer e videoMedia. Agora sim eu posso tirar. Não tem porquê eu tê-lo aqui. Em questão de evento, acho que a gente não está utilizando nada de evento aqui. A gente não está utilizando nada de evento aqui.

**[07:22]** No final das contas é testar cada propriedade e fazer as verificações. Aqui a gente vê um grande ganho de utilizar esse builder porque dada a complexidade que já está esse agregado, imagina ficar toda vez fazendo um constructor passando todas as propriedades. Não, eu posso passar aqui, chamar cada método conforme for necessário. Se eu quiser mudar tudo, vou fazendo if, ifTimedOut, se quiser desativar, enfim. Isso torna muito fácil. Então essa dica aí do Testeira Builder é essencial para os nossos testes, senão a gente estaria com testes muito mais complicados. Isso aqui também já está presente aí no commit para vocês. E aqui todos os testes estão passando. Vamos rodar todos os testes de forma geral só para ver se tem alguma coisa que ainda...

**[08:13]** Está tudo passando ali. E a gente roda o famoso TSC. O que a gente está fazendo? TSC no emit. Na verdade a gente está fazendo assim. Empx. Tem. Duplo dash. Tem um detalhe aqui no gênero. Deve ser por causa do nu aqui. Tem mais uma correção. E nem é nada do vídeo. Então está tudo limpinho. Show de bola, pessoal. Terminamos aqui então o nosso agregado de vídeo.

**[09:01]** Agora a gente vai lá para o banco de dados. Então vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Formas diferentes de disparar os eventos de domínio](../m20-domain-events/f344-m20-a05-formas-diferentes-de-disparar-os-eventos-de.md) · [Abstração do repositório de Video e in memory](../m21-video-repositorio/f344-m21-a01-abstracao-do-repositorio-de-video-e-in-memory.md) →
