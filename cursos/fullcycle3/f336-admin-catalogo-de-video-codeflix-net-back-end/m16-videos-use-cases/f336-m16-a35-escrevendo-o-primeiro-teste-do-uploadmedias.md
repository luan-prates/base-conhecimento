---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 35
titulo: "Escrevendo o primeiro teste do UploadMedias"
duracao: "25:21"
status: transcrita
conteudo_id: 9972
video_id: "31021006-80b2-4a4a-9023-a428323fb311"
temas: []
---

# Escrevendo o primeiro teste do UploadMedias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Setup dos testes do use case UploadMedias](../m16-videos-use-cases/f336-m16-a34-setup-dos-testes-do-use-case-uploadmedias.md) · [Implementando o use case UploadMedias](../m16-videos-use-cases/f336-m16-a36-implementando-o-use-case-uploadmedias.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, conforme a gente falou no último vídeo, a gente vai seguir fazendo o aproveito das mídias e a gente vai precisar de alguns itens aqui. Vamos então começar a escrever esse teste. Pensando no input, o input ali, eu vou escrever o vídeo, o trailer e o ID do vídeo. O ID do vídeo é obrigatório, o trailer e o... Tanto o trailer quanto o vídeo em si não são obrigatórios. Eu posso receber ou posso não receber. Então vamos criar esse input aí. var input igual a new uploadMidiasInput E aí nesse uploadMidiasInput primeiro vai ser o ID do vídeo.

**[00:50]** var vídeoID vai ser igual... vou gerar um guia aqui mesmo. E vou gerar um guia com esse cara. Então aqui o primeiro carinha que eu vou passar vai ser de fato esse vídeoID. vídeoID, ok. Na sequência eu vou precisar de uma mídia também, e aí nossa, fixer já tem um carinha que gera imagens na verdade. Mas eu acho que vale para mídia também, vamos ver. getValue de imageFileInput. Acho que esse getValue de mídia é somente o nome da mídia.

**[01:38]** Ele retornou a mídia inteira. Mas aqui vamos pegar igual o imageFileInput, vamos pegar aqui de geral o getValue de mídiaFileInput. E no final aqui em vez de jpg vai ser um mp4. Tem alguns outros formatos, mas bora trabalhar com mp4, pensar em mp4. Então vamos voltar lá. Aí é que eu vou pegar um getValue de mídiaFileInput. E vai ser dois carinhas desse, mesma coisa. fixer Nosso input vai ter esses dois caras, perfeito.

**[02:38]** Agora então com o input, vou usar o useCade também. Nosso useCade vai ser o new, nosso uploadMidias. New, uploadMidias. E aqui eu vou precisar colocar useCase. Se eu não me engano a gente chama de useCase aqui, só useCase, beleza. Então eu vou chamar de useCase esse cara, porque a gente não tem useCase aqui. Perfeito, perfeito. Inclusive, ok, a gente trabalha com application. Só para não dar conflito com o Elias que a gente vai usar como restante.

**[03:26]** Aqui também eu posso colocar useCase aqui. useCase.ok E aí no upload das mídias, a gente já pode pensar o que a gente vai precisar. A gente vai precisar de alguns carinhas ali. Primeiro a gente vai, bom, primeiro a gente vai colocar o mock aqui. Depois a gente separa conforme a gente for pensando que a gente vai precisar de mais. Mas primeiro eu vou precisar do nosso... A primeira coisa que a gente vai precisar vai ser do nosso repository, né. Então vamos já criar esse cara aqui. mockOff E videorepository. Eu vou precisar do repositório do vídeo, com certeza. mock.off e o videorepository.

**[04:16]** Vamos pensar também que eu vou precisar de um... do unitOfWork, né. Já que eu vou trabalhar ali, eu vou alterar e precisar enviar de volta. unitOfWork Esse aqui não pegou aqui. Ok. unitOfWork também. Bom, a gente vai precisar do nosso storage também. mock.off e o nosso storage.service Perfeito. E bom, beleza. A gente recebeu ali o ID. Enviou ele para a subdivisão ou não.

**[05:02]** Depois a gente vai fazer o upload. E por fim a gente vai salvar e comitar. Então, ok. Os três caras que a gente precisa estão aqui. Porém, para facilitar um pouco, né. Vamos passar isso aqui, então, lá para a nossa fixer. Inclusive, dessa vez, a gente vai passar também o useCase para a fixer, para facilitar um pouquinho a nossa vida aí, para ficar criando esses caras. Ok. Então, eu vou pegar esse cara aqui e vou fazer o seguinte. Vai ser o fixer.get verde fixer get verde verde input Ok. Vamos lá.

**[05:48]** Generate method. Certo. Eu venho aqui. Então, ele vai retornar. Vou só colocar aqui primeiro. Return new useCase Upload. Beleza. Aqui eu posso falar, só que ele vai retornar esse cara. Vou usar o expression aqui. Quebrar aqui só para ficar mais fácil de ver. E ok. Aqui eu posso colocar ele para receber esses parâmetros também, né, caso ele não receba. Aí a gente coloca um default aqui. Mas vamos usar. Vamos lá. Certo. Esse cara vai ser public.

**[06:34]** Pode ser public mesmo. Public. E os inks ainda não existem. A gente não criou. Get verde input. Vai pegar um input válido. E aí aqui vai ter o video ID. Na verdade, por que que a gente poderia ter gerado, né? Acho que eu posso gerar o video ID aqui. Meu vídeo. É, agora a gente gerou lá, né? Mas é que a gente pode gerar logo no input. E aí já vai pegar uma imagem válida. Aí eu já não preciso mais disso, né? Também não preciso disso. E eu vou criar o alias aqui. Bom, vamos... Não precisamos desse cara não. Codefix, na verdade. Codefix.Category. Application.

**[07:20]** UseCase. Video. E aí a gente tem o createVideo aqui. Vai ser o upload. Upload. Medias. E esse cara vai ser o use case. Deixa eu dar um alias pra ele. E pronto, aqui pegando o alias agora. Tudo certo. New video. Get verde media file input. Get verde media file input também. Bom, perfeito aqui. E aí aqui eu vou dar alguns parâmetros só pra gente... pra gente pensar, né? Aqui eu vou passar. Na verdade conforme a gente for precisando, a gente vai colocando esses parâmetros aí. Ok? Por enquanto a gente vai mandar esses dois caras e boa. Então vamos lá.

**[08:06]** Upload medias test. Esse cara aqui também. Eu vou vir aqui, dar um ctrl x, fazer fixer. . Create use case. Vamos tirar esse cara. Ok, vou aqui então. E aí eu vou criar o use case. Bom, por hora também posso usar a expression. E esse cara aqui por enquanto é isso. Esse cara pode ser public também. Public. E por hora vai ser isso aí. Use case. Upload medias input. Public. Opa, aqui a gente pode colocar que ele vai retornar, né?

**[08:54]** Assistir use case. Upload medias. Upload medias, na verdade. Ok, vamos voltar. Voltar aqui. Então, belezinha até aqui, né? Peguei o video ID. Na verdade eu nem preciso. Vamos pensar se eu vou precisar. É. Talvez eu precise sim. Mas apesar de que eu posso pegar o input e depois trabalhar. Primeira coisa eu pego o input e depois eu trabalho os mocks baseados no input. Então, eu poderia fazer isso mesmo. Então, ok. E aqui eu tenho o use case que eu criei lá, né? Ele já criou ali com tudo que eu preciso. Só que tem algumas coisas que a gente vai precisar fazer, né? Alguns mocks que a gente vai precisar passar. Na verdade, tanto o vídeo, né? A gente vai precisar fazer um get e vai precisar criar um mock. Também o unit of work.

**[09:40]** A gente não precisa criar um mock no unit of work. Mas, mas bom. Pensando que é que talvez, né? Esses caras aqui serão caras que a gente vai precisar fazer os assertions nele. Então, pode ser que vai ser legal esses caras virem de fora. Até pra gente só garantir que o unit of work chamou e etc. Então, eu vou acabar criando também os parâmetros pra gente receber esses caras aqui de fora, né? Vamos colocar aqui só que a gente pode receber um mock do eVideo.

**[10:30]** Bom, na verdade, esse cara talvez a gente pode não trazer ele da fixture, né? A gente pode criar ele ali no próprio teste, por exemplo. Fazer o seguinte. Esse use case específico aqui, a gente pode vir aqui na classe de teste. Porque, bom, vai ter os carinhas que a gente vai ter que fazer os assertions e etc, né? Não vai ser só criar como, por exemplo, o input, né? A gente vai precisar fazer bastante coisa nele. A gente pode fazer o seguinte. Fazer isso aqui. Trazer a fixture aqui de volta. Eita, aqui eu vacilei, né? Vou só vir aqui. Tirar esse cara daqui. Tirar esse cara aqui e tirar esse cara aqui. Boa, perfeito.

**[11:18]** Se esse case não existe aqui, vou só puxar ele igual a gente fez aqui. Vamos ver esse caso que a gente não vai usar. Vou colocar esse cara aqui. Perfeito. E por que a gente pode fazer isso aqui, né? Se eu fizer isso aqui, eu posso usar esses carinhas. Eu venho aqui. private read-only Aí eu vou ter um use case uploadMedia que vai ser o nosso use case. E eu vou ter também os mocks. Eu poderia fazer isso. Eu vou ter aqui um mock do nosso irRepository. Vai ser um repositoryMock.

**[12:10]** Também posso ter aqui o mock do nosso iUnitOfWork. É uma outra maneira, um pouco diferente do que a gente trabalhou nas últimas aulas lá no use case do CreateVideo, mas é apenas para mostrar também uma outra maneira que a gente poderia fazer e aí a gente compara. Ver se dessa maneira aqui a gente vai acabar escrevendo e reaproveitando mais. E aí dependendo, né? Se isso não tem nenhuma penalidade no nosso teste, vai a pena. iUnitOfWork. Opa! Queria criar um iUnitOfWork. StorageServiceMock. Beleza!

**[13:02]** E aí aqui então, o que faremos? Na verdade faremos o seguinte. RepositoryMock vai ser igual a new Não precisa ser assim, mas também não tem importância se for. Poderia ser um mock-off, mas ok. Pode ser assim também. E aí a gente cria todos os carinhas. Acho que ele já criaria, né? Acho que ele fez partitioning primeiro e já vai saber fazer o restante. E aí aqui então, eu vou criar esse cara, mas já com o nosso repositoryMock. Já também com o nosso iUnitOfWorkMock. E já também com o nosso StorageServiceMock. Ah!

**[13:50]** Opa! Tem que ser .obj .obj e .obj Perfeito! Só tem que verificar se a gente fazendo o setup depois do .obj já ter sido chamado, se ele vai ter algum problema, mas a gente vai confirmar isso já já. Ok, então, setei todos aqui. Ah! E o nosso UseCase, né? UseCase igual Perfeito! Ok! Então agora, a gente já tem o UseCase aqui dentro. A gente pode fazer, na verdade, nem precisa desse cara, né?

**[14:42]** A gente criou o input var do prefixo, a gente já tem aqui a criação do nosso UseCase. Então, a gente já tem o UseCase aqui. Mas, a gente vai precisar de alguns caras, né? Primeiro, a gente vai precisar fazer o nosso repositório e retornar um vídeo válido ali, quando a gente tiver... Enfim, quando a gente for subir um vídeo, né? Então, eu venho aqui e vou chamar o nosso repositório repositoryMock.setup aí eu preciso avisar pra ele, né? Quando for chamar o get, get você vai receber então um guide, né? git.xaml guide e o cancellation token, né?

**[15:36]** git.xaml cancellation token Ok. E aqui eu vou, então, return JSON, ele vai retornar de maneira simples o nosso vídeo, né? E nossa fix, a gente tem um getValidVideo getValidVideo Só confirmar se esse getValidVideo não retorna com imagem também.

**[16:22]** Não, ele só retorna ali os dados básicos que eu preciso. E aqui eu vou até fazer um var exampleVideo E aí eu puxo daqui, porque caso a gente precise de algum dado Na verdade eu acho que pensando aqui, acho que a gente vai acabar precisando do ID desse cara, né? Confirmar se o ID está batendo ali. Então vamos lá. getExampleVideo return JSON getExampleVideo. Então, ok. Na primeira variação que a gente vai fazer na nossa implementação, né? Se o vídeo está... Se aquele vídeo existe, a gente já colocou aqui para retornar o vídeo, perfeito.

**[17:10]** Logo após isso, a gente vai acabar fazendo o upload das mídias de fato. Vai ser o upload de uma e o upload de outra. E bom, esse upload vai retornar ali a string, o path da mídia gravada. Então a gente pode... A gente pode retornar qualquer path e depois só verificar se ele chamou duas vezes. Ele vai ter que chamar duas vezes, verificar se o vídeo existe. Ele vai atualizar o vídeo, subir uma mídia, subir outra mídia e dar o commit. Então a gente pode confirmar apenas isso, se ele vai subir as mídias. Ele vai retornar que um vídeo vai... Na sequência disso, a gente poderia até usar o input aqui.

**[17:56]** O input como valor aqui. Mas acho que não precisa. Qualquer input que vier a gente pode aceitar. Enfim, beleza. Então o primeiro vai retornar o vídeo válido. Depois vai fazer o upload das mídias. Então a gente precisa também mockar o upload. StorageServiceMock.setup E aí vai ser o upload. x x.upload E aí qualquer nome que vier vamos colocar aqui então upload it.isn Qualquer nome, string, qualquer nome que vier e um cancellation token it.isn, qualquer cancellation token Com qualquer cancellation token a gente vai retornar uma string também.

**[19:02]** .return async Opa, não era o return ainda não. Setup, upload Ok, aí vai ser uma string. Ah, na verdade faltou, né? A string, o string, it.isn Aqui tem que ser um string. Qualquer string e o cancellation token. Ok. Aí vindo todos esses caras aqui Aí sim eu dou um . return async E aí o que eu preciso retornar? De maneira síncrona.

**[19:48]** Um nome de arquivo, porque aqui eu posso dar um um guide mesmo. Guide.newguide E aqui todos os nocks que eu precisava Agora eu vou pegar o nosso useCase e executar ele Então vem aqui useCase .loadMedia useCase.handle Aí eu passo o input aqui, até pensando por exemplo o vídeo a gente vai usar só aqui então eu posso colocar aqui como a fixForgetVideo aqui dentro mesmo E o input aqui eu acabei não usando ele em lugar nenhum eu vou colocar lá assim de simplificar um pouco E esse handle vai ser o input e na sequência vai ser o CancelationToken que eu não tenho então eu vou acabar gerando Na verdade eu posso usar o CancelationToken .none E ele vai executar então o meu useCase E eu espero que ao final ele tenha executado um GET Vamos lá RepositoryMock.

**[21:28]** E aí eu posso dar um VerifyAll VerifyAll que ele vai verificar se tudo que eu fiz aqui Setup foi chamado que foi o nosso GET verificado se foi chamado GET Na sequência também, vou verificar se o StorageMock foi chamado duas vezes, então StorageService . Verify pode ser o VerifyNormal vai ser x. vai ser o nosso Upload E aí o Upload tem que ser chamado igual a gente passou aqui, com os três Na verdade eu posso copiar esse cara inteiro aqui Verify A diferença é que aqui deixa eu só ver onde terminou Ok, aqui não é Verify então vai ser x x Na verdade não né Verify Ok, chamou o Verify o Upload, aí o Upload com esses três caras tá aqui Fail por que será que ele está pegando Fail?

**[22:48]** Verify SystemLinkExpression Action Bom, verificar se ele chamou o Upload com esses caras Upload com esses caras Ok Upload com esses caras Ok E duas vezes Ah, mas ele está dentro do Upload ainda Então beleza, vou tirar esse cara daqui Tá aqui Está ali no Upload Times.

**[23:34]** Exactly True Na verdade ele estava só mostrando uma assinatura diferente Mas tá ok Bom, Repository verificou se eu chamei esse cara como Ok Então posso dar um Verify else Ele vai verificar exatamente como Ok Aí o Store também Verificar se ele chamou duas vezes esse carinha aqui Beleza Na sequência também eu posso verificar se o UnitOfWork foi chamado UnitOfWorkMock . Verify Aí vai ter um Verify também porque eu não fiz mock Então não dá para dar Verify else x.commit Tem que chamar o commit E vai chamar com um it.isnCancellationToken isn Cancellation CancellationToken .

**[24:30]** CancellationToken Bom, em tese a princípio é isso Eu só quero verificar ali Chamei o UseCase, bom, chamou o mock fez um get, depois de fazer um get fez o upload duas vezes que são as duas mídias que eu mandei e depois chamou um commit ali para comitar Então a princípio é isso que eu quero testar Se a gente tentar rodar esse teste ele não vai rodar? Com certeza Vamos só pegar aqui então o nosso nosso outro UseCase, o vídeo upload mídia Já temos esse teste aqui Vamos só tentar rodar Vai dar erro, não é? Porque tem muitos métodos que a gente está chamando que nem existem ainda Na verdade não existe nada do upload mídia Ok, é o que a gente esperava mesmo E bora lá então Na próxima aula a gente parte para implementar o upload mídia Beleza? Obrigado por estar comigo mais uma aula e até a próxima. Abração. Valeu

---

← [Setup dos testes do use case UploadMedias](../m16-videos-use-cases/f336-m16-a34-setup-dos-testes-do-use-case-uploadmedias.md) · [Implementando o use case UploadMedias](../m16-videos-use-cases/f336-m16-a36-implementando-o-use-case-uploadmedias.md) →
