---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases Video"
aula: 10
titulo: "Implementando o caso de uso de atualização de vídeo"
duracao: "09:48"
status: transcrita
conteudo_id: 9473
video_id: "dfb7649c-fa77-4c7f-b461-e56a901e55c4"
temas: []
---

# Implementando o caso de uso de atualização de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases Video](f330-m23-use-cases-video.md)

← [Testes unitários do caso de uso de atualização de vídeo](../m23-use-cases-video/f330-m23-a09-testes-unitarios-do-caso-de-uso-de-atualizacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de atualização de vídeo](../m23-use-cases-video/f330-m23-a11-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar, de fato, o UpdateVideoUseCase, que a gente só fez o TDD na aula passada. A gente começou o TDD, na verdade. Então, bora lá! Bom, a gente tem que primeiro vir até aqui em cima, no srcman. Vamos fechar o do teste agora, a gente não vai focar nele. VideoUpdate. Vamos criar aqui o UpdateVideoUseCase, que está em UseCase, e ele recebe um UpdateVideoCommand e retorna... deixa eu quebrar uma linha aqui... e retorna UpdateVideoOutput, e ele é abstrato.

**[00:50]** Beleza! Vamos criar o nosso comandinho aqui, que é um RecordClass, muito parecido com o nosso Create, e inclusive até esse cara aqui faz sentido ser a mesma coisa. Vamos trazer pra cá, e só vamos mudar isso aqui. UpdateVideoCommand, e aqui UpdateVideoCommand. Aí, fechou! Vamos criar agora o Output, UpdateVideoOutput, StringId, ele é um RecordClass, public static UpdateVideoOutput from final a video, return new UpdateVideoOutput, a video.getId.getValue. E aí, show de bola!

**[01:58]** Agora, a gente pode, de fato, implementar o... deixa eu copiar aqui pra ficar mais fácil... vamos criar aqui o UpdateVideoUseCase. Então, beleza! Extends aqui de VideoUseCase, show de bola! A gente já tem aqui o nosso Update. Bacana! Então, bora lá! Vamos fazer... ele vai ser muito parecido com o que a gente fez no Create. Ele vai ser absurdamente... na verdade, praticamente idêntico ao nosso Create.

**[02:44]** Com a única diferença que ele vai chamar o método Update ao invés de NewVideo. Então, vamos lá! Vamos fazendo aqui! VideoId.from Uncommand.id. Então, faltou colocar o id aqui. UpdateVideoCommand.id. Beleza! FinalVar.unid. Agora, Rating. Vamos trazer igualzinho o do Create aqui.

**[03:32]** Vamos fazer a mesma coisa aqui. A gente vai precisar do LaunchYear, Category, Members. E vamos trazer pra cá. Opa, faltou o Rating aqui também. Vamos trazer pra cá. Vamos trazer o ToIdentifier. E também... opa, o InvalidRating faltou a gente excluir, hein? Vamos aproveitar aqui pra excluir. ToIdentifier. Perfeito! E aqui é a Acommand. Acommand.id. Aí! Depois disso, a gente pode trazer também o Notification. Mas antes disso, a gente vai chamar o FindById.

**[04:24]** Vamos só terminar de trazer aqui o Notification. Vamos trazer esses caras também. Beleza! Vamos trazer agora os nossos Gateways, porque a gente precisa pra validar esses caras. E a gente já também traz o nosso VideoGateway. Então, VideoGateway. CategoryGateway. CastMemberGateway. GeneralGateway. E MediaResourceGateway. E aí vamos adicionar todos os parâmetros aqui.

**[05:16]** Final. E aqui a gente vai trazer o Objects.RequiresNonNull, né? Garante que eles estão setados e não vai dar um NullPointer. Beleza! Então trouxemos todos os Gates que a gente precisava. Agora, as nossas validações já estão funcionando. Só que a gente precisa aqui, claro, do FindById antes. Então, Dis.VideoGate.FindById. UnID. OrElseThrowNotFoundException.

**[06:02]** Passando o ID aqui. FinalVar.AVideo. Vamos criar o nosso queridinho, que é um Supplier de DomainException. Que retorna um NotFoundException.WithVideoclass e UnID. Perfeito! Então agora a gente tem o nosso vídeo. Fizemos as validações aqui. Agora a gente precisa chamar o Update. Passando todos aqueles carinhas.

**[06:47]** Vamos lá no Create de novo. Porque vai ser a mesma coisa aqui. Cadê? Cadê? Cadê? Aqui, ó. Mesma coisa. Show de bola! Depois disso, a mesma coisa aqui também. A gente até vai trazer esses caras também. Então a gente vai validar. Se tiver, a gente só muda aqui a Exception de erro. Que agora aqui é NotUpdateAggregateVideo. Beleza! E aí aqui vai ser UpdateVideoOutput.FromUpdate. Que é basicamente o mesmo comportamento que a gente tem aqui para o Create.

**[07:33]** Chamando o método Update. Então cadê? Ele vai se chamar Update. Ele vai receber o UpdateVideoCommand. Então, ACommand, AVideo. StoreAudio. Beleza! Beleza! Beleza! Beleza! E aqui vai ser Update. Se der algum erro, a gente não vai limpar mais os MediaResources. A gente só vai encapsular esse erro aqui. Então, reparem que ficou bastante repetitivo.

**[08:27]** Porque justamente a gente tem duas classes que praticamente fazem a mesma coisa. Tanto o Create quanto o Update são muito próximos. A diferença é que a gente faz o FindBad, mas a notificação aqui é a mesma. Essa parte de armazenar os recursos é basicamente a mesma coisa. A única diferença é que a gente não está mais fazendo o Clear dos Ressources aqui. Então a gente está apenas substituindo os arquivos. Vamos lá no nosso testezinho. Vamos ver se ele está passando ou não com essa primeira versão.

**[09:14]** Update. Vamos ver o que tem de erro aqui. Ah tá, aqui faltou o ID. Então, AVideo.getId.getValue. Vamos rodar o nosso teste. E excelente! Então o primeiro teste da nossa primeira implementação passou. E na próxima aula a gente continua com os cenários aqui. Espero que vocês tenham gostado e vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de atualização de vídeo](../m23-use-cases-video/f330-m23-a09-testes-unitarios-do-caso-de-uso-de-atualizacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de atualização de vídeo](../m23-use-cases-video/f330-m23-a11-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →
