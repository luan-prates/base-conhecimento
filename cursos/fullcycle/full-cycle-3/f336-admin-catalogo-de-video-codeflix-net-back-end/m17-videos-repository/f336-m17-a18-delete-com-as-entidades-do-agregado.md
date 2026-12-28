---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 18
titulo: "Delete com as entidades do agregado"
duracao: "07:45"
status: transcrita
conteudo_id: 10355
video_id: "5b83933e-a763-4208-b231-3ea592980526"
temas: []
---

# Delete com as entidades do agregado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Iniciando a implementação do Delete no repositório](../m17-videos-repository/f336-m17-a17-iniciando-a-implementacao-do-delete-no-repositorio.md) · [Ajuste na configuração de mapeamento](../m17-videos-repository/f336-m17-a19-ajuste-na-configuracao-de-mapeamento.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Sejam muito bem-vindos a mais uma aula. Nesta aula a gente vai dar para seguimento. Na última aula a gente fez ali a questão do teste Delete e do Delete with Properties. Só que a gente não fez os relacionamentos ainda. E nesta aula aqui a gente vai seguir para fazer os relacionamentos. Belezinha? Então vamos lá. Vamos lá para o nosso teste. É este último aqui, não é? Este daqui, Delete with All Properties and Relations. Então a gente já teve o ID, fez tudo aqui, colocou alguns itens e depois verificou se os relacionamentos foram realmente apagados. Se os relacionamentos não existem mais. E agora a gente vai tentar verificar as sub-entidades. Porque este cara aqui ainda tem as duas sub-entidades.

**[00:45]** Que são o nosso... Onde a gente colocou aqui? Ou a gente não colocou ainda? Ah, na verdade colocou sim. Está aqui até. As duas entidades são... A hora que a gente pega o Get Values in Media, o Get Values in Media já acerta aqui. Então a gente tem este cara, a gente até coloca já como encoded. Então a gente tem a mídia e o trailer. E a gente precisa que eles sejam apagados também. Então o que a gente pode verificar? Eu posso verificar lá no nosso banco de dados. Eu venho aqui e faço o seguinte. Eu tenho aqui o nosso DBContext. Que é o nosso AssertsContext. Asserts... Cadê o Asserts... DBContext. Aqui também eu não preciso dessa linha.

**[01:34]** Posso dar o AssertsDBContext. E aí eu vou pegar as mídias. Acho que eu não tenho aqui. Eu não tenho as mídias assim. Mas eu posso dar um 7. E aí eu pego a mídia. E aí eu vou pegar ali a tabela de mídias. E vou dar um Count. Porque a única coisa que eu inseri nesse cara, ele está zerado. A única coisa que eu inseri foram esses dados. Então eu preciso que o Count... Should... Should be zero. Eu preciso que o Count seja zero. Eu preciso que não exista mais mídia. Porque as únicas mídias que eu tinha, né? Eram as do vídeo. Então vamos ver como que ele vai se comportar. Se eu venho aqui e rodo esse cara então agora. Vermelhinho, né?

**[02:21]** Como certeza ele não conseguiu apagar. Estou falando que ficou somente uma, né? Uma até foi excluída, né? Foi excluída por... Por... Por CapsCade ali. Mas a gente vai mudar um pouquinho isso aqui. Ok? A gente vai vir aqui no nosso Solution. Vamos lá. Primeiro aqui no nosso Mapping. E a gente tem aqui o Configuration. E a gente tem o Configuration desse cara. Na verdade a gente não precisa mais... Falar isso aqui. Na verdade aqui a gente só deixa ele tendo mídia, né? HasOneMedia, HasOneTrailer. Ele já vai entender, já vai saber que é o vídeo que comanda. Só que aí se eu rodo de novo. Na verdade agora ele vai acabar que ele... Vai deixar ambos. Ele nem vai excluir, né? Ele vai acabar excluindo a nossa...

**[03:08]** O nosso agregado. Mas não vai excluir a subentidade do banco de dados. Olha lá. Agora ele está falando que encontrou dois. Ou seja, continua aqueles dois caras aqui, né? Então o que a gente vai fazer? A gente vai lá no nosso repositório. Lá no nosso Delete mesmo. Acho que aqui ele vai pegar... Delete do agregado. Vamos na verdade lá no Delete. Aqui. Repositório. Aqui o Repository. E vamos aqui no nosso Delete. Delete, Delete. Aqui o Delete. Tá bom. Arranquei os relacionamentos, né? Antes de eu excluir de fato o vídeo. Eu vou fazer o seguinte, né? If. E aí eu... Chamo aqui o nosso vídeo. Que está contando o vídeo mesmo.

**[03:53]** If video.trailer. If not null. Eu venho aqui. E aí aqui eu posso acabar... Criando aqui o medias também, né? Igual eu estou com o vídeo aqui. Eu posso também ter o medias. Medias. Eu venho aqui no set. E coloco o medias. Acho que ele está reclamando, né? Tem o que trazer. Não, não está reclamando não. Acho que ele não está achando. Ah, a gente precisa de convert. Ah, tá. Aqui também, né? Passport. Tem que colocar certo. Beleza. Então medias, né? Eu já peguei o BB7. Medias. Então agora medias... Vai ser a tabela de medias que eu tenho. Então antes de continuar... Eu venho aqui no medias. E aí eu dou um...

**[04:38]** Remove, né? Remove. A gente não tem o remove async. Então deixa o remove sozinho. E aí eu venho aqui. Vídeo.trailer. E aí mesma coisa... Para a nossa mídia também. If video.media. If not null. Eu venho aqui. Underline medias. . Medias. Underline medias. . Na verdade... Remove, né? Remove video.media. Então eu vou remover a mídia também, né? Se esse cara tinha a mídia aqui. Se ele tinha a trailer. Eu vou ter que remover o meu banco de dados. Removo os dois. E aí removo o vídeo também. Enfim. Eu passo removendo, né? Toda a questão da persistência. E eu, pelo menos, né?

**[05:23]** Eu sempre deixo... Manual mesmo. Para eu ter esse controle mais fino. Ali. Para ficar bem explícito, né? O que está removendo. O que não. A gente vê que agora ficou verdinho. Por quê? Porque ele passou removendo todos, né? Ele passou lá na tabela de mídias. E não tinha mais nada. Ou seja. Ele realmente conseguiu entender. Que tinha que vir aqui. E remover esses dois caras. Beleza? Só que aí. O update aqui. Update. Ele acabou quebrando, né? Na verdade. O update. That does not exist. In the store. Esse cara. Era para ele ter sido resolvido. Com o nosso tracking aqui. Deixa eu só verificar. Nosso dbcontext aqui. Create dbcontext. Ok. Beleza.

**[06:13]** Vídeo. Ok. Save video, né? Eu peguei os vídeos. Single. Ok. Atualizei esse cara. E deu um update. Mas aqui. Eu passei, né? Pelo nosso... Pelo nosso tracking. Então não era para ele ter reclamado aqui nesse final. Vamos só confirmar aqui. Na verdade. Opa. Vídeo configuration. Na verdade. Ele não precisaria desses carinhas aqui. Só fazendo um pequeno teste aqui. Para ver se ele entende esse carinha aqui. Mas. É que a configuração padrão que ele já tem. A configuração padrão que ele já faz. Ao ver o agregado. Ver que o agregado está com a entidade interna. Ele já vai fazer dessa maneira que a gente fez. Mas ele vai acabar dando um note atento.

**[06:59]** Deixa eu só rodar novamente tudo aqui. Então. Belezinha. Bom. Eu vou dar um double check nesse probleminha aqui. E na próxima aula a gente já resolve ele. E já pula. E aí a gente fecha o nosso delete. E a gente a parte ali para o nosso get. Belezinha? Mas na próxima aula a gente só mata esse pequeno probleminha aqui. Eu vou só verificar. Porque a gente pesquisou tirar aqueles carinhas aqui. Porque eles estavam fazendo com que. Vocês viram né. Acabou deletando somente um. Porque ele colocava o mesmo ID do vídeo. Na entidade de mídia. Na tabela. E como a gente tinha duas. Uma ficava com o ID do vídeo. E a outra ficava com outro ID. Que ele não achava. E não conseguia descobrir. Mas na próxima aula a gente passa. Resolvendo esse carinha. E aí já parte para o nosso get também. Belezinha? Obrigado por estar comigo mais uma aula. E até a próxima.

**[07:44]** Valeu. Abraço.

---

← [Iniciando a implementação do Delete no repositório](../m17-videos-repository/f336-m17-a17-iniciando-a-implementacao-do-delete-no-repositorio.md) · [Ajuste na configuração de mapeamento](../m17-videos-repository/f336-m17-a19-ajuste-na-configuracao-de-mapeamento.md) →
