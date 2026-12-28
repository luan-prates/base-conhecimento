---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 37
titulo: "Refactoring do teste do caso feliz do UploadMedias"
duracao: "09:03"
status: transcrita
conteudo_id: 9974
video_id: "56af26b5-dc34-4550-9dab-fdc53a6e6c52"
temas: []
---

# Refactoring do teste do caso feliz do UploadMedias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o use case UploadMedias](../m16-videos-use-cases/f336-m16-a36-implementando-o-use-case-uploadmedias.md) · [Verificando casos de not found fo Video no UploadMedias](../m16-videos-use-cases/f336-m16-a38-verificando-casos-de-not-found-fo-video-no.md) →

## Transcrição

**[00:00]** Opa, fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na minha sala aqui, a gente vai partir, então, para fazer um leve refactoring aqui no nosso teste, nosso primeiro teste do UploadMedia, porque, bom, ele está verificando, ele está trazendo, verificando se está salvando, se está fazendo upload, fez upload duas vezes, verificou se o seu antígrafo foi chamado, mas ainda está meio solto, né? Aqui, a gente está fazendo itzn, a gente não está, de fato, verificando se ele chamou com o nome que a gente queria, se ele chamou com o ID que a gente queria, e assim por diante. Então, a gente vai fazer esse teste ser um pouquinho mais estrito, um pouquinho mais, ali, verificando certinho se o ID era o ID que eu esperava e etc., para evitar qualquer problema, né? Porque ele foi um teste um pouco, um pouco amplo aí, sem ser muito específico.

**[00:47]** Então, esse getValueInput, eu realmente vou gerar esse cara aqui, ali para cima, vamos ver se ele tem que eu introduzir local, não precisa, eu vou criar aqui mesmo. var getValueInput, igual, né? O nosso getValueInput, beleza? Vou colocar ele lá, getValueInput, ok. Outro cara, também, que a gente vai colocar aqui, vai ser o vídeo. Cadê ele? Aqui. Foram carinhas que eu tirei em outro momento, aí, mas pensando bem, é melhor a gente fazer o teste com eles, aqui, né? var vídeo, igual, fixe o getVideo e eu boto o vídeo aqui, vídeo.

**[01:34]** E aí, em vez de eu dar um aqui, each is any, eu dou um each is, né? Vai ser um guide, aonde ele vai ser exatamente esse cara aqui, vídeo.guide, né? Vídeo.id, na verdade, vídeo.id. Ok? Que aí ele tem que bater certinho o id, para ele ser chamado aqui, né? E aí, no verify all, eu vou verificar se ele foi chamado com esse id certinho, perfeito, até aqui. Outro ponto, também, que eu vou verificar aqui embaixo, né? Each is any, e aí, qualquer nome. Ok, aqui pode ser qualquer nome, perfeito, só que aqui no teste, eu vou colocar o each is, e colocar os nomes que eu espero, né? Each is, e aí, aqui, eu vou colocar os dois nomes que eu espero.

**[02:23]** Each is. Each is, igual, eu poderia também, né? Fazer um array aqui, né? E aí, eu dou a listContains, né? Vou até criar aqui. Deixa eu criar aqui nesse menor range. Var, né? Uma lista de strings. E essa lista de strings, na verdade, var, né? FileNames igual, né? Uma lista de strings. New. A lista de strings, e aqui, eu passo dois caras para essa lista.

**[03:12]** O que ele está dando aqui? Using collection, ok. O primeiro cara vai ser, a gente pode chamar lá, né? O nosso storage.fileName. Storage.fileName.create E aí, o primeiro cara vai ser o nosso vídeo, né? Vídeo.id, na verdade, né? Vídeo.media. E, por último, o nosso input. ValidInput.videofile.extension Esse vai ser um dos nomes.

**[04:02]** Ok. E o outro nome vai ser o do trailer. Vai ser o create, né? Aí vai ser vídeo.id também. Vídeo.trailer E aqui, trailer.file.extension Ok. Bom, aqui ele está reclamando, né? Mas eu posso dar uma certeza aqui, né? Porque esse cara que eu estou passando, eu tenho certeza que vai chegar aqui. Perfeito. Então, eu deixo ele chamar e executar com qualquer um. Mas aí, ao final, eu vou verificar se o nosso fileNames fileNames.contents E aí, eu passo esse cara. fileNames.contents E aí, eu passo aqui o x.

**[04:50]** Ok. O que ele vai verificar é se esse cara está contido ali nos nomes de arquivos, né? Vamos ver o que ele está reclamando. x is not new here. É, not new here. Ah, tá. Facilei aqui. x, né? x vai ser, na verdade, o nome ali do fileNameParameter, né? Parameter ali, que é o parâmetro que eu vou passar. Então, eu deixo o x aqui. Só quebrei esse cara pra ficar mais fácil de ver. Porque aqui ficou muito cheio, né? Aí, perfeito. x upload, né? Ah, esse cara is n, is n times as appears. Perfeito, perfeito. Então, é isso, né?

**[05:36]** Acho que agora vamos ver aqui se o teste continua passando. Aqui. File, upload. UploadMedias. E vamos ver. Opa, quebrou. System.new.reference.object.reference.not set to an instance of object. Lá. No uploadMedias, uploadVideo. Ah, ele chegou aqui. Quebrou. Ui, uploadVideo, né? Perfeito, vamos ver aqui. UploadVideo, linha 55.

**[06:27]** Storage, arquivo de upload. Input, vídeo file. FileStream. Será que chegou aqui? O que que antes estava chegando ponto? Ah, talvez ele não achou algo ali antes, né? Talvez o próprio vídeo ele não achou. O vídeo veio nu. Vamos ver. Vamos colocar aqui e vamos rodar esse cara com o debug. Ok. Primeiro a gente vai pegar o vídeo. Até aí tudo bem. Vamos ver se a gente pegou o vídeo. Ah, vídeo nu. O vídeo.id veio esse cara. Porém ele não retornou. Não retornou nu. Vamos voltar lá.

**[07:13]** O nosso teste aqui. Setup. Get is guide, né? Ah. O guide, se ele for igual ao vídeo.id Hum, na verdade realmente, né? O vídeo.id não vai bater com o que veio do input. Porque o input está sendo gerado em outro lugar, né? Então eu vou só fazer isso aqui. Ele está gerando um guide nu-guide aqui. Vamos colocar um guide aqui. Guide. Vídeo.id. Pode ser nu. Por dentro vai ser nu. O guide aqui, né? Eu vou ver nesse cara aqui então vídeo.id ou o nosso nu-guide, ok?

**[08:00]** Ah, e bom, vamos voltar aqui. Nesse carinha aqui então. Vou inverter essa ordem. Esse cara vai estar abaixo. E esse cara recebe como vídeo.id Ele vai receber o nosso vídeo.id É, porque ele estava chamando com outro outro id de vídeo. Ele realmente não ia pegar, né? Então, perfeito. Agora ele vai chamar com o id do vídeo. Realmente quero que ele chame ali. Vamos lá, vamos ver. É até uma coisa, né? Que o nosso teste estava furando, né? Ele acabava não testando. É, apesar de que o input viria de qualquer forma ali com o id válido. Bom, perfeito. Agora está passando. Então, perfeito. Bom, fechamos aí a nossa validação, né? Na verdade, o nosso factoring aí.

**[08:46]** E melhorando a validação desse upload medias. Na próxima aula, a gente vai partir para tipo... Ah, e se ele não encontrar o vídeo ali que eu estou procurando? Aí a gente tem que soltar um erro e verificar que o erro está chegando aqui para fora, né? No nosso teste. Beleza? Na próxima aula, então, a gente vai fazer isso. Muito obrigado por estar comigo mais uma aula e até a próxima. Abração. Valeu!

---

← [Implementando o use case UploadMedias](../m16-videos-use-cases/f336-m16-a36-implementando-o-use-case-uploadmedias.md) · [Verificando casos de not found fo Video no UploadMedias](../m16-videos-use-cases/f336-m16-a38-verificando-casos-de-not-found-fo-video-no.md) →
