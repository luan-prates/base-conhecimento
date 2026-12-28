---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Banco de dados e repositories"
aula: 5
titulo: "Testando vídeo repository"
duracao: "09:27"
status: transcrita
conteudo_id: 6209
video_id: "4c54e4c0-eef8-45f0-abe0-817b78272055"
temas: []
---

# Testando vídeo repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Banco de dados e repositories](f333-m05-banco-de-dados-e-repositories.md)

← [Implementando vídeo repository](../m05-banco-de-dados-e-repositories/f333-m05-a04-implementando-video-repository.md) · [Criando e testando jobepository](../m05-banco-de-dados-e-repositories/f333-m05-a06-criando-e-testando-jobepository.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente já implementou tudo bonitinho o nosso vídeo repository a gente tem que ver se essa parada tá funcionando. A melhor forma pra gente ver é criar um teste, tá? Então o que eu vou fazer? Eu vou criar aqui um arquivo chamado vídeo repository test. Eu vou colocar vídeoRepositoryTest aqui pra mim. Eu vou colocar esse underline teste aqui, pro Gol saber que esse camarada aqui é um teste que a gente tá rodando e eu quero ver se esse camarada funciona. Legal? Agora, o grande ponto aqui que a gente tem que se ligar é que toda vez que a gente criar um teste, lembra que a gente criou uma funçãozinha aqui para ele gerar essa parada no formato teste.

**[00:53]** Criar a conexão no nosso formato teste. E é agora que a gente vai colocar essa parada à prova, tá? Então vamos ver como é que a gente vai fazer isso. Vamos lá. Eu vou... vamos lá... Video.go... Cadê... aqui, Video Repository, tá? Ah, somente pra você saber, depois tudo isso que a gente tá mudando aqui, a gente poderia trazer a partir de variáveis de ambiente, tá? São essas variáveis aqui que a gente trabalhou. Então vamos lá. Aqui então eu vou criar uma função cham teste new video repository e eu vou colocar o insert, tá? Repository DB. Insert. Legal? E agora como que eu vou fazer? Primeira coisa eu tenho que criar minha conexão com o banco de dados. DB é igual a database.newdbtest. Eu preciso do banco de dados test, né?

**[01:46]** Que ele vai utilizar o SQLite aqui. E esse aqui é um recurso muito louco da Golang, tá, pessoal? A gente consegue colocar aqui defer.db.close. O que que acontece? O Golang, ele mesmo consegue perceber quando a gente parou de utilizar esse banco de dados. E daí ele mesmo vai fechar a conexão automaticamente pra gente. A gente não tem que chegar lá no final e depois dar um close. Ele não. Ele consegue ser espertinho o suficiente pra fechar essa conexão. E agora a gente vai fazer o nosso processo aqui do vídeo. Então eu vou colocar aqui, ó. Vídeo tá? Dois pontos igual a a new vídeo, aqui pra mim. Aí eu vou colocar video.id é igual a uid new before.string a video.filePath eu vou colocar como path aqui eu vou colocar video.createdAt é igual a time.

**[02:49]** time.now e agora vem a hora da verdade. Olha só o que eu vou fazer. Eu vou instanciar meu repositório repo é igual a repositories.video repository.db onde eu estou injetando aqui o meu banco de dados. Aqui dentro do meu repositório. E agora eu vou dar aqui, olha que maneiro, repo.insert, vídeo, aqui para mim. Então agora em tese eu devo ter inserido essa parada no banco de dados. Como que eu consigo ver, tá? Se eu inseri mesmo algo no banco? Buscando, então eu já quero testar num teste a minha função de insert e a minha função de find.

**[03:36]** Então vamos lá, olha só que louco. Eu vou colocar v, né, que é meu vídeo vírgula error, dois pontos igual a repo ponto find aqui para mim. E a string que eu quero buscar de id é o id desse cara. Então aqui eu vou colocar video.id. Então se ele conseguir achar esse video.id no banco de dados, é porque definitivamente deu tudo certo. E agora vamos ver o que vai acontecer. Primeiramente eu vou colocar require.notempt, tá? No v.id. Se o vídeo.id não for em branco, quer dizer que o dado foi inserido. Legal? Eu posso também colocar require.new, que é o t.error.

**[04:23]** Ou seja, se não retornou nenhum erro para mim, quer dizer que está ok. E olha só que muito louco. Se o require.equal o v.id for igual ao vídeo.id, quer dizer que ele está buscando o registro certo. Então, se não está branco, se o erro veio vazio, e que se o dado que eu passei aqui for igual ao dado que eu passei aqui, ou seja, se os ids baterem, quer dizer que o meu teste absolutamente passou. Vamos ver se essa parada funcionou? É difícil funcionar em primeira. Já vou falando para você, mas quem sabe essa parada rola. Então eu vou rodar aqui os meus testes e eu aproveito pra ver se eu não quebrei nenhum teste da outra vez que eu mexi.

**[05:11]** Então eu vou dar um Enter aqui. Tá baixando o GoRM, tá baixando todas aquelas paradas, né? Vamos ver a hora da verdade. Vamos, amigão. Bora, bora, bora, bora. Ele está tentando buscar os pacotes. Ah, somente pra te falar, todo esse download automático que ele faz aqui, que a gente tá vendo no final das contas, é feito porque a gente tá trabalhando com o GoMod, tá? Se eu não tivesse trabalhando com o GoMod, eu ia ter que dar um GoGet no nome do pacote de forma manual.

**[06:01]** E isso era muito chato, tá? Ou você poderia trabalhar com o GoDep, que era uma outra forma de você gerenciar dependências, tá? De qualquer forma o GoMod, ele facilita muito a vida em relação a tudo isso, tá? E vamos ver, falhou aqui um teste, porque ele falou aqui, ó, que teste, erro aqui, ele deu um teste DB erro, é o driver não pode ser em branco, se eu esqueci de importar. Será que eu esqueci de importar o Cicolite ou fiz alguma coisinha ali que não rolou direito? Vamos ver então, aqui no DB, tá aqui para mim, vamos ver, se eu fiz alguma besteira em relação a parte do Cicolite 3 aqui para mim, vamos ver se eu fiz alguma besteira em relação a parte do Cicolite 3 aqui pra mim, tá?

**[06:51]** Então vamos dar uma olhada nesse camarada Eu botei o Cicolite Dialects Cicolite ORM Cicolite GORM, domain GORM Cicolite Libpq Aparentemente está tudo ok Será que eu digitei alguma coisa errada? Cicolite Aparentemente está tudo em ordem Alguma coisa está fazendo A sacanagem aqui com a gente, tá? deixa eu olhar o erro direito testdb error sql unknown driver vamos lá, vamos bater a cabeça na frente de todo mundo porque provavelmente tem alguma coisa errada aqui vamos lá d.db type na frente de todo mundo porque provavelmente alguma coisa errada aqui vamos lá de ponto de betai casos o envi seja diferente de ponto dsm erro ponto de ponto de betai ptc e aqui o DSN test e aqui é DB type test e o DSN test ah, já sei olha só pessoal depois a gente pode até implementar um teste disso aqui Ah, já sei. Olha só, pessoal.

**[08:26]** Depois a gente pode até implementar um teste disso aqui. Olha como é que é importante testar. O DBInstance, instance Envy, eu coloquei T maiúsculo de teste. E aqui ele está fazendo o if se o Envy for diferente de teste. E o que está acontecendo? Ele caiu nesse else, então. Então, esse teste aqui, vamos mudar aqui. diferente de teste. E o que que tá acontecendo? Ele caiu nesse else, então. Então, esse teste aqui, ó, vamos mudar aqui, colocar pra teste em minúsculo. E agora, a parada em tese, pelo menos esse erro não vai dar mais. Vamos lá. Beleza, passou, pessoal. Olha só que maravilha, galera. Então, quer dizer que é muito interessante esse processo. A gente já realmente conseguiu inserir no banco de dados, então está tudo funcionando.

**[09:13]** E agora a gente pode partir para o outro repositório, que é o repositório também de job, que a gente vai precisar trabalhar. Então, bora lá.

---

← [Implementando vídeo repository](../m05-banco-de-dados-e-repositories/f333-m05-a04-implementando-video-repository.md) · [Criando e testando jobepository](../m05-banco-de-dados-e-repositories/f333-m05-a06-criando-e-testando-jobepository.md) →
