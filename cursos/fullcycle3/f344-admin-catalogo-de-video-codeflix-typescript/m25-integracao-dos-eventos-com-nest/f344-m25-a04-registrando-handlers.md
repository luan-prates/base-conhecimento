---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração dos eventos com Nest"
aula: 4
titulo: "Registrando handlers"
duracao: "15:09"
status: transcrita
conteudo_id: 12172
video_id: "54d510c2-378b-47e7-9ee3-fb430d438745"
temas: []
---

# Registrando handlers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração dos eventos com Nest](f344-m25-integracao-dos-eventos-com-nest.md)

← [Organizando ApplicationService e DomainEventMediator](../m25-integracao-dos-eventos-com-nest/f344-m25-a03-organizando-applicationservice-e.md) · [Sobre a dinâmica dos eventos de domínios e handlers](../m25-integracao-dos-eventos-com-nest/f344-m25-a05-sobre-a-dinamica-dos-eventos-de-dominios-e.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuamos a sair aqui o nosso CodeFlix, o nosso admin do catálogo. Agora, pessoal, nós vamos criar pela primeira vez o nosso ouvinte com uma classe bacana, que vai ser um serviço do Nest, que vai acabar ouvindo um evento de domínio ali do vídeo. Aqui nós temos o evento do VideoMediaReplaced, que eu acho que a gente já criou. E nós vamos publicar depois isso no WebChemical, nós não vamos ver isso nesse capítulo, mas eu já quero criar a classe aqui e já mostrar ali a dinâmica do que seriam esses handlers, esses ouvintes que são notificados quando os eventos acontecem e explicar também o que a gente poderia fazer nesses ouvintes.

**[00:49]** Então, bora lá! Nós já fizemos todo o registro, temos o event emir lá bonitinho e nós sabemos que é só pegar uma classe, colocar um onEvent nela no método e registrar no Nest que ela já está ok. Mas aí entra uma questão. Os ouvintes que eu teria, esses ouvintes, teriam que ficar no core. E no core a gente quer o mínimo de interferência de tecnologia. Mas no caso desse decorator onEvent, vale a pena demais a gente colocar ele numa classe que está no core, porque a interferência vai ser mínima se amanhã aconteceu qualquer coisa que não tenha que usar o Nest ou estou trabalhando com um teste desse decorator, ele não vai ter nenhuma consequência.

**[01:44]** Então, a gente tem que avaliar exatamente o que vale a pena. Vale a pena ser purista e registrar isso manualmente aqui no Nest ou acabar utilizando o próprio framework para poder facilitar a vida também. Então, vamos supor aqui que no vídeo a gente queira criar um ouvinte para poder receber a notificação quando um novo upload de vídeo acontece, que é aquela situação que a gente vai fazer ainda de publicar lá no RabbitMQ quando esse novo upload acontece, tem ainda a volta que vai acabar fazendo a chamada desse use case. Então, nós podemos chegar aqui na camada de aplicação porque esse ouvinte está no mesmo nível hierárquico da Clean Architecture que os use cases.

**[02:43]** Aí eu quero fazer uma coisa que provavelmente pode acontecer um erro, mas como eu estou com um git, dá para voltar. Eu quero organizar os use cases numa pastinha use cases, olha só o que eu vou fazer. E aí, se eu mover tudo de uma vez, eu acho que vai dar zica. Então, eu vou mover tudo para essa pasta, mas eu vou mover a granel, né? Colocar pouco a pouco para ver se minimiza os erros dos reflexos dos importes. Então, vamos fazendo aqui. Eu acho que se eu mover tudo, já tive experiências não muito agradáveis. Aí, tá vendo? Ele já moveu uma coisa, esqueceu de mover outra.

**[03:37]** Então, vamos movendo aqui. Se você for fazer isso aí no VSCode... Estou falando que em outra ideia pode acontecer isso, mas no VSCode já tive ingratas surpresas. Vamos dar uma olhada aqui no use case para ver como ficou. Aparentemente, ele não fez o refactor correto. Teria que voltar mais um diretório. Tá vendo que ele não fez o refactor correto mesmo movendo tudo de uma vez? Então, eu tenho que fazer o seguinte aqui, pessoal.

**[04:23]** Eu vou ajustar esses importes aqui para a gente poder continuar a aula. Pronto, ele saiu quebrando a aplicação inteira, mas sorte que tem testes e o VSCode rastreia os paths que estão com problema. Então, rodando testes, mais o npx tsc no emit, a gente consegue consertar o estrago. A ideia poderia fazer de forma correta. Então, beleza. Por que eu criei aqui a pasta use cases? Porque aí eu posso colocar, por exemplo, handlers. E aí eu quero criar... Eu poderia criar listeners, handlers. Você vai encontrar esse nome, cada comunidade, framework, lida, quiz de uma forma, então eu vou criar o meu ouvinte, que vai lidar com o evento.

**[05:15]** Vamos colocar aqui que a gente vai publicar. Já estou adiantando aqui. O bom de colocar o nome do evento é colocar o objetivo dele. Então, eu quero publicar isso em uma fila. Então, eu quero publicar o vídeo Media Replaced, porque esse vai ser o nosso evento, em Kiwi, por exemplo. Aí eu coloco o handler.s. Então, a gente vai ter aqui uma classe que vai ter o mesmo nome. Vamos colocar aqui. Vou pegar o nome que eu já tenho como referência aqui porque esse nomezinho é grande. Não tem problema o nome do handler ser grande.

**[06:02]** Mas aqui vai ser somente em Kiwi. Aí eu coloco o handler no final. E aí nós podemos delimitar uma interface para que todo o handler que a gente vai trabalhar aqui no core tenha que implementar. Então, vamos fazer aqui o seguinte. Eu vou criar esse cara dentro de application, porque ele ficaria aqui em application. Vou colocar um domain event handler .interface .ts Então, teria um export interface idomain event handler E aí eu vou ter aqui o meu handle event que é um idomain event, por exemplo.

**[07:06]** E aqui eu já falo que ele trabalha com promessa porque a gente habilita ali o comportamento padrão para poder trabalhar aí com a sincronicidade. Se eu quisesse uma outra modelagem também, eu poderia colocar que eu tenho aqui o meu evento. Aqui seria o meu evento. Como um generic. E aqui receberia esse T também. Isso aqui é muito simples. Não vejo necessidade de fazer isso. Então, eu posso colocar que eu vou implementar esse idomain event handler. Ele vai me exigir o método handle com o evento em si.

**[07:55]** Então, o que a gente vai ter de evento aqui? Eu vou ter o vídeo vídeo-áudio-mídia replaced que é o que a gente vai receber aqui. Então, por enquanto não tem nada para poder fazer com isso. Eu só quero fazer um console.log no evento para ver se ele foi disparado. Então, aqui que entra a questão de tornar a ligação desse ouvinte com o evento burocrática. Por isso que colocar aqui o on event seria uma interferência mínima que valeria a pena. Então, até fica elegante. Eu coloco aqui em cima o próprio nome da classe .name porque o domain event mediator vai acabar pegando o próprio construtor o nome da própria classe através do construtor para poder publicar o evento.

**[08:56]** Então, show de bola. Aí, como que funcionaria essa questão agora desse eu coloquei errado aqui, né? vídeo Como que funcionaria lá no Nest porque a gente tem que registrar isso em algum lugar. Não tem mágica. Ele teria que ser um serviço para que a gente possa fazer essa publicação. Vamos chegar lá no providers, né? Porque como a gente está concentrando tudo em providers. Poderia colocar dentro direto do vídeo mod, né? Mas aí nós podemos colocar aqui como que a gente está fazendo. Export Esse export ali de cima nem precisaria, né?

**[09:51]** Depois, na hora que eu digitar use case não vem muita coisa. Isso aí também é um ajuste que a gente faria nos nossos modos. Aí a gente poderia colocar assim, handlers. Aí eu vou ter aqui o mesmo nome. Porém, tudo em maiúsculo. Vamos colocar Publish Vídeo mídia Replaced In Kiwi Handler Então Eu iria prover a class que agora eu importo ela.

**[10:47]** Aí tiro daqui. E aí eu não tenho nenhuma dependência aqui, né? Na verdade daria para poder só colocar um use class aqui, na verdade. Use class não teria nenhuma dependência, mas aí seria aquela história de colocar Factory. E aqui então eu tenho handlers. E aí dentro do módulo a gente vai passar agora handlers ou de bola. O que eles cheiam aqui agora? Tem algum formato errado?

**[11:44]** O que eles estão cheiando aqui comigo? O meu posso fazer um Ah, na verdade é porque eu fiz errado mesmo. Tenho que falar que aqui eu vou prover a classe como a gente está declarando manual. Tem que colocar provide e use class. Tá certo. Então vamos rodar aqui o npm run start dev. Tá aí ó. Então pessoal, eu não tenho que fazer nada para poder registrar. Eu até acho que ele faz aqui um log. Se não estou enganado. Quando o event emitter vai sendo executado, ele inicializou o módulo.

**[12:51]** Vamos fazer um teste aqui então. A gente tem já um vídeo aqui. Se eu fizer upload. O upload foi feito. E olha só. O event já veio pra cá. Isso aqui é fantástico. Então agora eu tenho um ouvinte que já houve um evento de domínio. Então só pra recapitular o que aconteceu lá no application service. Porque nós temos o nosso caso de uso de áudio e mídia visual. Então quando ele vai fazer aqui a execução, nós vamos ter o range of work iniciando a transação.

**[13:42]** Porque ele vai fazer o start. E o start é o all start. Depois ele vai executar ali o código que está no callback. E vai fazer o finish. Então ele rastreia todos os agregados. Para cada agregado ele vai fazendo a publicação dos eventos encontrados, registrados naquele agregado. Marcando que já foi publicado. Para não publicar novamente. E aí ele vai fazer o finish. Para não publicar novamente. E emitindo o evento. Então antes de fazer aqui o commit. Então eu posso... Isso aqui é camada de aplicação também. O meu ouvinte. Eu posso chamar aqui repositórios.

**[14:28]** Que eu queira. Qualquer outro tipo de serviço. Para poder fazer uma regra de negócio. E é interessante porque eu estou fazendo uma regra de negócio. Que é desencadeada quando um evento acontece. Então esses eventos de domínio agora. Eles são propagados aqui para toda a nossa aplicação. Eu quero reservar uma aula. Só para poder mencionar isso mais uma vez. E deixar isso bem claro. Porque aí fica no título. Se você voltar de novo provavelmente você não vai voltar nessa aula. Mas já fica aí o aviso. E já demonstrado que a gente conseguiu fechar esse arco aí. Com os eventos de domínio. Então pessoal vamos seguir a nossa saga. E até a próxima.

---

← [Organizando ApplicationService e DomainEventMediator](../m25-integracao-dos-eventos-com-nest/f344-m25-a03-organizando-applicationservice-e.md) · [Sobre a dinâmica dos eventos de domínios e handlers](../m25-integracao-dos-eventos-com-nest/f344-m25-a05-sobre-a-dinamica-dos-eventos-de-dominios-e.md) →
