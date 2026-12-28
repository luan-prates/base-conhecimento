---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 6
titulo: "Testar os métodos de adicionar e remover itens relacionados da entidade"
duracao: "09:52"
status: transcrita
conteudo_id: 11687
video_id: "b29c8f1a-0a48-4960-9023-3586d25138e2"
temas: []
---

# Testar os métodos de adicionar e remover itens relacionados da entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Adicionar e testar id de outras entidades na entidade de video](../m17-videos/f339-m17-a05-adicionar-e-testar-id-de-outras-entidades-na.md) · [TDD adicionar objetos de valor a entidade de video](../m17-videos/f339-m17-a07-tdd-adicionar-objetos-de-valor-a-entidade-de-video.md) →

## Transcrição

**[00:00]** Continuando aqui nossos testes então, eu tenho que fazer esses mesmos testes aqui tanto para Generals e para CastMembers Vamos testar agora o segundo caso, vamos adicionar e remover Generals, e no segundo caso, CastMembers Então vamos para o General primeiro, a gente vai em Categories, e eu coloco General ID A gente vai em Categories, e a gente coloca Generals, e a gente vai adicionar no Categories A gente utiliza General, roda esse cara aqui, e passou, bem fácil Esse segundo, CastMembers Beleza, e aqui, Add CastMember Roda esse cara aqui, falhou, vamos ver porquê CastMember IDs, esse deu um erro ao tentar acessar CastMembers

**[01:40]** Roda aqui, está funcionando tudo certinho, muito bom Então, as nossas opções de adicionar e remover, tanto Categories, Generals e CastMembers funcionou certinho Então, o que a gente pode fazer também, vou aproveitar que está com tempo para fazer isso, vou só adicionar a descrição Beleza, já adicionei aqui a descrição, só para ficar com o omit salvo, o que a gente pode fazer?

**[02:36]** Se eu rodar aqui um cover write, vamos ver aqui, Rodar aqui um tpArtsonTestCoverWrite Vamos ver como está a nossa cobertura de teste Nossos objetos de valor aqui, entende que não estão testados, então vamos testar esse carinha, sem problema Então, a gente tem um Domain, temos aqui um NewFolder, chamado ValueObjects E temos aqui uma imagem, Pionix Test Perfeito E vamos testar o nosso objeto de valor aqui Cortar aqui o nosso objeto de valor, sobre ele aqui ao lado, para a gente ver o que tem nele Vamos clicar no primeiro teste O que a gente pode testar nele aqui? Vamos ver se eu criei um consultor Ou é simplesmente teste Pionix Ou que eu faça um NewImage, nesse primeiro caso que eu passo perto da imagem Beleza Uma vez que eu fiz isso, ou seja, testei esse cara

**[04:16]** Vamos fazer esse objeto de valor aqui, uma variável E eu vou testar se eu consigo acessar, então expect Se eu acesso aqui o nosso objeto de valor O que eu vou testar? O metapath, para ver se eu tenho acesso Não é null, então not toBeNull E o que eu vou validar também? Se esse valor é um String, então toBeString E eu vou validar o valor também, para ver se está dando o valor certinho Então toBe, este valor aqui Perfeito, está passando, tudo bonitinho O NewImage está certo, vou dar um CTRL SHIFT S, vamos gravar o nosso vídeo, o vídeo é um pouquinho mais complexo O objeto de valor Agora o de vídeo Vou abrir o vídeo aqui Mídia Vou abrir o mídia, só para ver o que tem nele, para ficar mais fácil fazer esse teste Então no mídia a gente tem as propriedades, então vamos defini-las aqui

**[06:00]** Eu posso fazer assim, no mídia vamos passar as propriedades que ele espera O que ele espera? Ou seja, quais são as propriedades? A gente tem o filePath O que mais nós temos aqui? Nós temos um mídiaStatus Que é do tipo mídiaStatus Um status qualquer E nós temos também o encodedPath Que é opcional Passar aqui um path com a extensão encoded, OGG por exemplo Legal E o que que a gente tem que testar nesse carinha daqui?

**[07:16]** Vamos testar essas propriedades, primeiro vamos testar se tem as propriedades Como posso ver exatamente como a gente fez nesse aqui Aqui a gente testou esse hasProperties, vou fazer a mesma coisa HasProperties, eu vou verificar se tem as propriedades FilePath mídiaStatus encodedPath Já faço essa validação Já deu um erro aqui porque Eu fiz desvídeo né? Passou, ele tem essas propriedades, beleza Agora eu vou testar o acesso a essas propriedades, esse recurso A gente tirou nosso método mágico lá, mas pra garantir que realmente está retornando isso É importante ter o teste pra garantir isso Vou pegar nosso objeto de valor, vou acessar aqui o filePath E eu quero que esse valor seja true Eu posso fazer até outro tipo também toBeExtended mídiaStatus toBeExtendedOf mídiaStatus, aí eu garanto que ele é o nosso enum E por último aqui, o encodedPath vai ser string também Roda aqui, está passando tudo certinho

**[08:58]** Beleza? Então já garanti os tipos aqui também E agora, vou fazer uma segunda etapa de validação Onde eu pego esse cara aqui e ele tem que ser toBe Ou seja, eu vou garantir que está retornando exatamente como está aqui E esse mídiaStatus, eu espero que esse valor Seja igual ao valor que eu coloquei ali Gente, pra garantir que não mudou nada E esse último aqui, o encodedPath tem que devolver Esse path daqui Perfeito, então foi isso, eu testei todos os getters também Agora se a gente rodar aqui o nosso cobertor de teste de novo Test, overwrite Agora sim, a gente está com 100% de cobertura de teste Isso é bem importante e bora continuar

---

← [Adicionar e testar id de outras entidades na entidade de video](../m17-videos/f339-m17-a05-adicionar-e-testar-id-de-outras-entidades-na.md) · [TDD adicionar objetos de valor a entidade de video](../m17-videos/f339-m17-a07-tdd-adicionar-objetos-de-valor-a-entidade-de-video.md) →
