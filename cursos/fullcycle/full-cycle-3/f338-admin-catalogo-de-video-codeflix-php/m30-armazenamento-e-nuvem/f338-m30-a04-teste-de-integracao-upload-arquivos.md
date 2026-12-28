---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Armazenamento e nuvem"
aula: 4
titulo: "Teste de integração upload arquivos"
duracao: "08:21"
status: transcrita
conteudo_id: 9006
video_id: "83d31cac-8ff6-4075-8742-975afb1bccd3"
temas: []
---

# Teste de integração upload arquivos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Armazenamento e nuvem](f338-m30-armazenamento-e-nuvem.md)

← [Converter files para uploadfile do laravel](../m30-armazenamento-e-nuvem/f338-m30-a03-converter-files-para-uploadfile-do-laravel.md) · [Teste de integração deletar arquivos](../m30-armazenamento-e-nuvem/f338-m30-a05-teste-de-integracao-deletar-arquivos.md) →

## Transcrição

**[00:00]** Embora que nesse caso eu acabei seguindo um ciclo diferente, o que é que nós vamos fazer agora? A gente vai fazer o nosso teste. Então é importante fazer um teste, um teste de migração, para validar que essa nossa class, nossa FileStore, que é o nosso serviço aqui, ele realmente está funcionando como a gente espera. Então, vamos escrever com a class de teste para a gente testar as funcionalidades dele, no caso o metastore e o metodelete. Então o que a gente precisa testar aqui? Vou dar um Ctrl J para abrir o nosso terminal, vou dar aqui um comando php, artisan, make, dois pontos, teste. Onde esse teste nosso vai ficar? Vai ficar dentro de app, services, aí eu poderia, se eu tivesse vários serviços aqui, aí eu poderia subdividir, service storage, no caso aqui está bem fácil, então eu vou chamar de simplesmente file, storage, teste.

**[00:48]** Tirou um teste de integração mesmo. Vamos conferir aqui, ele foi criado, testes, feature, app, services, perfeito. O mspace está correto, então nele a gente vai trabalhar o nosso teste. E nesse teste aqui, eu vou testar primeiramente o store, vou chamar de teste store. E como que a gente testa esse cara? Primeiramente, eu preciso ter um arquivo. Então como que a gente trabalha com arquivos aqui no larval? O larval já tem algo que gera arquivos para a gente de forma fake, a gente utiliza justamente aquela upload file, cuidado onde você importa ele aqui, aí você passa um fake, para criar um arquivo fake, e nesse fake a gente pode passar várias informações.

**[01:36]** Então temos aqui o create, eu posso passar o nome do arquivo, por exemplo, vou criar um arquivo chamado video.mp4, posso passar um tamanho, o default é 0, vou passar um tamanho de 1, para ter um arquivo bem enxuto, para deixar o nosso tipo aqui bem tranquilo, e por último o mimetype, no caso vou deixar video.mp4. Perfeito, então nós temos aqui um arquivo fake, um arquivo temporário, smackd fakefile, perfeito. Então agora o que a gente vai fazer? Eu vou criar uma instância do nosso Firestore, ele já criou isso para mim, meio que magicamente, e aqui agora eu vou chamar o nosso método store, estou passando o path e o fakefile, mas aqui eu percebo que estou passando o próprio fakefile, mas esse fakefile é o tipo do larval, então eu nunca vou trabalhar com o tipo do larval, então o que a gente vai ter aqui?

**[02:40]** A gente vai ter no final das contas um files, e aqui eu vou estar pegando, por exemplo, um arquivo chamado video, que é um arquivo que a gente recebeu do usuário, que veio do frontend e etc. Então eu no final das contas vou ter algo desse tipo, isso daqui a gente tem aquele formato de array que eu mostrei lá no início, então no final eu vou ter aqui um file, e agora eu vou preencher isso aqui com os valores desse nosso fakefile, ele completou aqui para mim, vamos ver se está certo, se estiver certo já facilitou bastante. Então tempName já pegou aqui nosso próprio fakefile, ele completa o getPath, ele tem esse método getPath, importante caso você nunca tenha trabalhado com esse tipo de fazer teste de arquivos no larval, você faça um dump, eu convido você a fazer um dump desse cara daqui, para saber o que tem nele, então estou passando o tempName, o getPath, estou passando o name, getClient original name, tem outro método que faz a mesma coisa, que é o getName, getFileName, getBaseName, ainda vai dar na mesma, o tipo, estou pegando o tipo original, que no caso vai ser um vídeo mp4, embora no teste aqui, no final das contas, o tipo pouco importa para mim, até mesmo porque a nossa classe de FireStorage, ela vai fazer upload de arquivos independente do tipo, então se eu mando imagem ela vai fazer, então se a responsabilidade dele é fazer upload de arquivos, independente do que chega para ele.

**[04:02]** Estou mandando o erro, são basicamente as 4 informações que eu preciso, as 4 informações que eu utilizo aqui, para converter de volta, o arquivo puro do PHP, para o tipo uploadFile. Beleza? E agora aqui no final a gente passa o nosso, olha aí, é um array, isso que me retorna um path, aí tem várias formas, de a gente testar isso daqui, tem o próprio teste aqui do larval, esse aqui, do próprio storage, posso importar aqui o meu storage, e tem aqui um assert, existe o FireStorage, ele vai verificar se existe, no caso que eu pego o path, vou chamar de FilePath, porque onde que o path vai armazenar esse arquivo? FilePath. Então se existir esse arquivo aqui, vai passar pelo teste, ou seja, fez o upload certinho e está tudo certo.

**[04:52]** Antes de rodar esse teste aqui, quero mostrar aqui também a dinâmica de configurações já arquivos do larval, por enquanto a gente vai deixar as configurações de full. Vamos olhar aqui dentro de configs, nós temos o nosso filesystems.p2p e nele, temos todas as configurações, então veja que de full, ele já pega uma variável de ambiente chamada filesystems.disk, o valor de full é local, essa variável existe aqui no nosso .inv, .eu e .inv, aqui, filedisks, aqui em teste que eu fiz estava Google Cloud Service, então local, o valor de full, então como está local, ele vai pegar essa configuração aqui, o driver local e o path vai ser dentro do storage.path.app. Por enquanto, como é um arquivo que a gente simplesmente está fazendo upload, eu quero simplesmente testar a dinâmica, isso aqui está mais do que ótimo.

**[05:42]** Obviamente se eu quisesse achar aqui barra vídeos, poderia, mas não vai mudar muita coisa pra gente não. Por enquanto vou deixar assim, de full mesmo, só é importante saber que tem essas configurações que a gente pode mudar e nós vamos mudar depois. Então aqui está certo, percebe? A gente criou um arquivo do tipo do Largo, convertei-lo para o tipo puro do PHP, mandou para o nosso file storage, ele converte de novo para o tipo do Largo, para fazer o upload de forma mais simples. Por que a gente fez todo esse processo? Porque depois quando a gente mudar simplesmente o driver, que hoje está local para o Google Cloud Service, já vai continuar funcionando tudo normal, sem ter que mudar nada aqui. Então a gente simplesmente muda o driver. Esse é um ponto bem importante. Para conferir se é realmente o upload, a gente abre aqui o nosso storage, vamos ver se ele vai fazer o upload, vou deletar esse cloud, vou fazer outro teste, ele vai fazer o upload para dentro do storage, app, vou deletar aqui.

**[06:38]** Beleza, vamos rodar esse teste aqui, ctrl-alt-e para rodar todos os testes do arquivo e, olha, falhou. É importante entender porque falhou. Vou dar um ctrl-b aqui, vamos ver, é file not found. Não encontrou o nosso arquivo. Agora vamos ver porque, onde foi o erro, o que de errado aqui está. Para a gente conseguir debugar aqui, eu vou começar debugando aqui, vou dar um dump nesse cara. Rodo de novo, ctrl-alt-f. Veja que não chegou o nosso dump, então o erro está antes do dump. Vou fazer um dump nesse file aqui para ver como ficou. Vamos encher de dump aqui. Rodo de novo.

**[07:24]** Opa! TempName está errado. Veja que pegou apenas o temp, então a gente já sabe onde está o erro. Porque o arquivo nunca está armazenado neste path aqui. Ele só pegou o path do arquivo, mas o arquivo está dentro de tempName. Get, então, get, getPath, getPathName. Vamos debugar de novo, ctrl-alt-f. Veja que agora já passou, então era um erro simples.

**[08:10]** Posso remover nossos dumps. E está passando, veja que o nosso processo de upload em si funcionou perfeitamente. É isso que a gente precisa, e bora para a nossa próxima aula.

---

← [Converter files para uploadfile do laravel](../m30-armazenamento-e-nuvem/f338-m30-a03-converter-files-para-uploadfile-do-laravel.md) · [Teste de integração deletar arquivos](../m30-armazenamento-e-nuvem/f338-m30-a05-teste-de-integracao-deletar-arquivos.md) →
