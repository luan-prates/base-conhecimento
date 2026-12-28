---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testar exceções de eventos"
aula: 4
titulo: "Testar exception de upload de arquivos parte 1"
duracao: "08:13"
status: transcrita
conteudo_id: 9145
video_id: "dc6acba7-ef1d-47b3-9496-72ed358c062d"
temas: []
---

# Testar exception de upload de arquivos parte 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testar exceções de eventos](f338-m32-testar-excecoes-de-eventos.md)

← [Testar exception de transactions](../m32-testar-excecoes-de-eventos/f338-m32-a03-testar-exception-de-transactions.md) · [Testar exception de upload de arquivos parte 2](../m32-testar-excecoes-de-eventos/f338-m32-a05-testar-exception-de-upload-de-arquivos-parte-2.md) →

## Transcrição

**[00:00]** Então na última aula a gente fez o nosso teste onde nós garantimos que quando tiver algum erro de transaction, ele já zera a nossa tabela e com isso não vai ter registro nos orphans. Agora o que a gente vai fazer o teste? Vou pegar aqui o nosso use case só pra gente analisar o que a gente tem que testar de possibilidades e exceções. O que a gente está testando agora é basicamente um banco de dados, verificar se tem ou não registro nos orphans no banco. Então o próximo que a gente pode validar aqui é o nosso próprio storage. Vamos verificar se por algum motivo tem algum processo de acceptance desse cara aqui, o banco de dados está limpo ou ele chegou a persistir. Então vou fazer primeiro um teste pra falhar, depois a gente vai fazer o teste real. Vamos clicar aqui no nosso, vamos procurar com a annotation, teste, vou chamar ele aqui de qualquer uma que eu coloquei de cá, transaction acceptance, que eu vou chamar então de charge, upload, files, etc. Beleza, então esse que vai ser o nosso teste agora.

**[01:05]** Vou pegar o nosso SUT, recebe o nosso dismake SUT, agora eu faço o nosso SUT recebe, e pra testar arquivo agora, o que a gente precisa fazer pra testar esse arquivo aqui? Nós já temos o nosso método que cria o nosso editor de entrada e o arquivo ele é opcional, então a gente precisa passar de alguma forma pra conseguir fazer esse teste de arquivo. Então eu preciso passar por o nosso editor de entrada, esse nosso videofile, vamos passar isso. Vou mostrar primeiramente, pra não confundir, o nosso input, aqui eu pego o nosso método aqui em cima, o nosso dis, input, editor, nele a gente tem vários parâmetros que são opcionais, um desses parâmetros opcionais é o próprio videofile, eu vou passar esse videofile, videofile, e no videofile ele espera um array, vou passar esse array aqui, vou ocupar isso mais atrapalhando que ajudando agora.

**[02:20]** Então o que um vídeo tem? Basicamente, como eu já disse, no vídeo aqui a gente tem que trabalhar pra passar pra cá aquele files, então vou passar esse cara pra cá, então eu vou passar todas as informações então, por exemplo, vou passar o name do arquivo, vídeo mp4, vou passar tipo, mais o tempname, o tempname que é só passar um pnp, e o error com a zero, são as informações que eu preciso, acho que eu não esqueci nada, se eu tiver esquecido a gente vai ter um outro recado. Beleza? Então agora eu criei um auditor de entrada onde eu estou passando um arquivo pra ele, que é só pra gente testar mesmo o evento, lembrando que a gente tem um stub injetado lá que vai fazer isso, que vai simular esse processo.

**[03:13]** Então agora o que a gente vai fazer? Eu pego o nosso sut, chamo o método exec, faço o nosso input, auditor de entrada, perfeito? E agora eu vou verificar se no banco não tem nenhum registro, isso aqui vai falhar porque no banco vai ter um registro porque a gente não fez nenhum tipo de exception. Vou dar um ctrl cr aqui e veja que falhou porque no banco tem um registro, porque justamente não teve um exception. E como que a gente vai conseguir testar isso? Por mais que o nosso teste prático depois, ou seja, o exemplo em produção não mockado, não trabalhando com stub, é justamente que vem do nosso base, pra gente entender a dinâmica, esse cara daqui, a gente criou o nosso sut.

**[04:05]** Ele, a gente vai injetar, na prática mesmo, uma classe real, que vai fazer o upload de arquivos de forma real mesmo. Porém aqui a gente criou um stub. Por mais que esse cara aqui, ele tivesse um evento vinculado a ele, pra mim conseguir fazer aquele event listener e depois conseguir interceptar esse evento e fazer um exception, aqui não é possível. Então a gente tem um stub que faz isso. Então como que eu consigo monitorar esse cara aqui, por exemplo, como se ele fosse um evento? Faço simplesmente o nosso store, por exemplo, eu faço um event, é possível deixar até no construtor, por exemplo, esse stub, aí ele funcionaria tanto pro nosso store quanto pro elite.

**[05:00]** E aqui no construtor dele, eu faço um event, e o event eu mando o nosso próprio class, eu podia mandar um diss, mas eu vou mandar um string name. Ou seja, eu estou disparando esse cara como evento, por quê? Após o momento que eu disparei ele como evento, eu consigo vir aqui, no nosso create, e monitorar esse evento. Vem aqui no nosso teste que eu estou fazendo, agora eu vou pegar aqui o nosso event listener, qual evento que eu vou escutar? O nosso evento que eu acabei de disparar aqui, o nosso stub que eu estou fazendo o evento dele, faço uma função de callback, e aqui eu vou dar um db só pra gente ver se realmente está chegando aqui, vamos com o import r, o db é o class de principiante, estou escutando esse evento, ver que esse evento foi chamado, acho que é isso que não está disparando o evento, porque ele cria esse cara antes, não está chegando aqui, deixa eu conferir de novo, veja que não caiu no nosso dump, é bom ter colocado um dump aqui pra testar.

**[06:12]** Então o que eu vou fazer? Eu tiro isso aqui do construtor sem problema, e jogo ele pra cá, aí só precisa testar o nosso delete também, joga um evento lá também, é algo bem simples. Então ctrl alt r de novo, não caiu aqui no nosso event stub, deixa eu ver por que, deixa eu mudar aqui, não dá pra ter isso. Depois eu vou colocar um db aqui pra ver se realmente está chegando aqui, nesse store talvez não esteja chegando porque eu passei de alguma coisa errada, enfim, talvez tenha algum outro bug que a gente não pegou.

**[07:03]** Dei de novo, veja que não chegou. Vou vir aqui ó, e dar um dd aqui, desse cara, pra ver se está chegando aqui no metastore do nosso stub. r, ó, está chegando. Sim. E, como eu sei que está chegando aqui, vou deixar um event, então realmente está disparando um evento, da classe certinha, fortify stub, feito, ctrl alt r, realmente não tem problema aqui, não está escutando esse cara como um evento. Simples. Veja que está chegando aqui, realmente está disparando um evento.

**[07:51]** O que a gente pode fazer também pra testar, quando chega nesse caso aqui, você pode pegar esse próprio event aqui, só pra ver se, está chegando aqui, deixa eu só, ctrl alt r, veja que não chegou lá também, veja que está chegando aqui, está disparando um evento. Simples.

---

← [Testar exception de transactions](../m32-testar-excecoes-de-eventos/f338-m32-a03-testar-exception-de-transactions.md) · [Testar exception de upload de arquivos parte 2](../m32-testar-excecoes-de-eventos/f338-m32-a05-testar-exception-de-upload-de-arquivos-parte-2.md) →
