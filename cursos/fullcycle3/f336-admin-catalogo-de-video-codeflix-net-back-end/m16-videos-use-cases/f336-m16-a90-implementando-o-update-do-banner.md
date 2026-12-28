---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 90
titulo: "Implementando o Update do Banner"
duracao: "10:01"
status: transcrita
conteudo_id: 10161
video_id: "ac310e76-ce21-484a-9bc9-bb5330d27791"
temas: []
---

# Implementando o Update do Banner

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o update do banner no UpdateVideo](../m16-videos-use-cases/f336-m16-a89-testando-o-update-do-banner-no-updatevideo.md) · [Testando quando o banner vier null no UpdateVideo](../m16-videos-use-cases/f336-m16-a91-testando-quando-o-banner-vier-null-no-updatevideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E vamos dar o prosseguimento aí, né? Só que agora a gente vai implementar esse carinha aqui de fato, que é o nosso update do banner. Eu venho aqui, coloco ele aqui. Bom, temos aí alguns problemas, né? O input não tem o banner. Vamos resolver isso. Primeiro vamos vir aqui, cadê a criação do nosso input? Esse cara aqui. Então vamos lá. Feito o input, ele está reclamando que não tem banner, então vamos resolver isso primeiro. Vamos colocar o banner aqui de fato. Que vai ser, então, um FileInput, que vai ser o nosso banner. Banner, por default, vai ser nulo. Belezinha, até aqui. Se a gente for tentar rodar, vai ter outro problema aí. Vamos rodar só pra ver.

**[00:48]** Que é o problema lá do nosso, do user case, que não recebe um construtor, né? Um Jetsafe Storage Service. É outro cara que a gente vai lá corrigir. Corrigir não, né? Implementar. Bom, agora a gente vai receber aqui também um PStorageService. Vai ser o nosso StorageService. E esse StorageService aqui vai ser StorageService, igual a StorageService aqui. Beleza. E aqui em cima a gente cria esse cara, né? Vai ser um private. Private, BridgeOnly. E StorageService. Vai ser o nosso StorageService.

**[01:33]** StorageService aqui. Ok. Ah, tá reclamando que não foi usado, mas tá ali embaixo. Como não foi usado? Vamos ver se tá ok aqui. Ah, tá. Não foi usado, né? Fora o construtor. Então tá aí, StorageService. Belezinha. Então agora, ao menos em tese, é pra não dar erro na hora que a gente tentar pausar o teste, né? Mas também é pra dar erro, dar falha no teste. Opa, deu erro de build, então alguma coisinha tá errada. Argument cannot convert from mock. Ah, tá. Passar o object, né? Acabei vacilando aqui. Vamos lá tentar novamente. Tentar buildar.

**[02:23]** Cannot in this convert by string to boolean. Coloco aqui. String to boolean. Name of. Esse cara aqui. Ah, tá. Saquei, saquei. Na verdade aqui, né? Seria name igual esse cara, né? Não... Não direto esse cara aqui. Então, boa. Tem que ser uma string aonde o nome seja igual a esse cara. E aqui a gente vai criar uma string e bate os dois. Beleza. E aqui a gente sabe que vai ter um banner porque a gente tá passando, né?

**[03:11]** Ok. Vamos ver se agora vai rodar. Eita, mais um errinho aqui de build. Vamos ver o que houve dessa vez. Esse banner path aqui, mas ele tá aqui em cima. Bar banner path. Popload. Checa o popload e vai retornar mesmo? Ah, é return async. Agora vamos ver aqui. Um outro ponto aqui. Vamos ver o que foi. Operator cannot be applied between image and string.

**[03:58]** Banner com banner path. Ah, boa, né? Vídeo, banner e aqui a gente tem que bater o path dele, né? Vídeo, banner, path com banner, path. Agora sim vai estar ok. Vamos ver. E agora, em tese, buildou. Bom, vai quebrar, né? Não tem nada implementado, né? Só tá buildando. Ele esperava, né, que o banner file fosse ele storage barra file input. Eita. File input, extension, file stream, but found, no. Ok. Só que a gente tem que corrigir esse cara aqui também, né?

**[04:44]** Que ele acabou serializando ali, que na verdade não era para ser esse, não. Banner, ponto, e aqui a gente vai que patch. O nosso file input banner, extension, file stream e cadê o nosso path? Então, extension, file stream. É, acho que é só esses dois que a gente tem mesmo, né? Vamos só confirmar aqui. Extension e file stream mesmo. Ok. O name, então, o name fica como banner aqui. Banner traço. E aqui o extension, a gente vai usar o extension mesmo. Beleza. Agora ele vai pegar certinho, sem serializar. O extension já é uma string, então tá tudo certo.

**[05:31]** Vou dar mais uma vez, só para ver que tá tudo certinho aqui. Vamos lá. E boa. Belezinha. Agora realmente ele está na sua história de banner de traço JPG. É, para ficar mais legal, a gente vem aqui e bota um ponto, né? E aqui eu posso garantir que o banner vai vir, né? Já que foi eu que fiz aqui. Então, beleza. Agora é a hora da gente ir lá no nosso use case. E aí a gente pode pegar aqui bastante aqui do que a gente fez no create video. Como que a gente fez no create video? Se a gente lembra bem, a gente tinha vários date and add relations. E aí a gente fez um try aqui com as questões do upload. Upload images mídias, upload vídeos.

**[06:18]** Então a gente vai fazer um igual esse cara, upload images mídia. E aí a gente pode aproveitar aqui do banner e pegar esse nome aqui também. A gente vai fazer exatamente igual a gente fez aqui lá no nosso update. Update vídeo. Update vídeo. Beleza. Esse update vídeo aqui, vamos lá. Na verdade, pode ser lá embaixo mesmo, né? A gente vai criar um cara aqui. Private. Que vai ser o nosso upload images mídia. E aí aqui nesse cara a gente vai passar esse cara aqui. E aí ok, né? A gente não tem o vídeo.

**[07:05]** E a gente não tem o input, nem o cancelation token. Então a gente já sabe o que a gente vai receber. Primeiro, a gente vai receber o vídeo. Vídeo. E aí vai ser aqui o vídeo. E esse vídeo aqui, acho que ele vai estar com erro, né? Porque ele não sabe. Usar namespace, ok. Então a gente deve ter aqui o domain. Entities, ponto vídeo. Que é o vídeo. A gente vai ter também o input, que é o nosso update video input. Update video input. Que vai ser o nosso input. E a gente vai ter também o nosso cancelation token. Cancelation token, ok. Cancelation token. E aqui é isso, beleza. Bom. Isso aqui a gente vai pegar aqui o file. Vídeo ID. Banner, beleza.

**[07:50]** Extension. Aí o banner a gente pega lá. Storage upload. Faz o upload desse cara. E vídeo update banner pra esse carinha. Beleza, tá aqui. Então é isso. A gente já pode ir direto. É. Upload images mídias. Que aí ele verifica se não for nu. Aí ele faz. Se for nu ele nem faz nada, né. A gente vem aqui no nosso fluxo principal. No fluxo que orquestra tudo. Logo depois do adicionar os relacionamentos. A gente faz aqui também a validação. Esse cara aqui. É o update video, né. Inclusive. Validation and relations. A gente poderia talvez. É, mas deveria ser antes mesmo, né. Porque, bom.

**[08:36]** O validation handle aqui ele. Pode acabar, né. Validando o algo. Mas eu acho que realmente a gente vai fazer esse cara depois. A gente deixa que ele. A gente deixa ele fazer a validação dele primeiro. E aí depois a gente chama o nosso validation relations. E também depois a gente chama o nosso, né. Upload images mídia. Update. Upload images. E a gente tem o vídeo. A gente tem o input. E a gente tem o cancellation token. Vamos só ver se tudo que a gente já fez ali com o teste. Continua passando bonitinho. E se nosso novo teste aí também vai passar belezinha. Vamos ver. Beleza.

**[09:26]** Tudo continua passando. E o nosso teste agora passou também. Então chamou tudo que precisava chamar ali bonitinho. Beleza. Bom, na próxima aula a gente parte. Então só para fazer alguns outros testes ainda sobre o banner. Porque por exemplo. Se o banner vier nu. A gente vai deixar um banner que já veio antes. E se o banner vier uma string vazia. A gente vai arrancar o banner que já estava antes. Então a gente só precisa fazer esses dois últimos testes aí para fechar o banner. E aí as próximas mídias vão ser mais rapidinhas. Que a gente vai conseguir fazer tudo junto, né. Aqui a gente teve que fazer bastante setup. Adicionar a interface ali. O serviço de storage e etc. Então os próximos vão ser mais rápidos. Beleza. Muito obrigado por estar comigo. E até a próxima aula. Abração. Valeu.

---

← [Testando o update do banner no UpdateVideo](../m16-videos-use-cases/f336-m16-a89-testando-o-update-do-banner-no-updatevideo.md) · [Testando quando o banner vier null no UpdateVideo](../m16-videos-use-cases/f336-m16-a91-testando-quando-o-banner-vier-null-no-updatevideo.md) →
