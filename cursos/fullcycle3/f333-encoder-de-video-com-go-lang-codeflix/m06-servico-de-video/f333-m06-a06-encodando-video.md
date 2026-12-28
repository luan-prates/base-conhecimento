---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Serviço de vídeo"
aula: 6
titulo: "Encodando vídeo"
duracao: "13:06"
status: transcrita
conteudo_id: 6216
video_id: "8882b5d4-e43f-438b-a852-ab366b7ecc8c"
temas: []
---

# Encodando vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Serviço de vídeo](f333-m06-servico-de-video.md)

← [Testando download e fragmentação](../m06-servico-de-video/f333-m06-a05-testando-download-e-fragmentacao.md) · [Introdução ao upload manager](../m07-upload-manager/f333-m07-a01-introducao-ao-upload-manager.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a parada é a seguinte, a gente já está conseguindo fazer o download do vídeo, a gente está conseguindo fragmentar o vídeo, agora a gente vai fazer o processo de packaging do vídeo, ou encoding do vídeo, legal? Encoding é um termo mais técnico quando a gente está exportando um vídeo para um formato, tá? No nosso caso, a gente está fazendo, mudando isso pra um outro formato, tá? Muita gente pode falar que isso é encoding, isso é transpiling, isso é só print packaging. Eu vou chamar isso de encoding durante o processo, somente pra gente falar a mesma língua. Beleza? Então, vamos fazer o seguinte. Vamos implementar essa parada aqui no meu service.

**[00:46]** Então eu vou fazer o seguinte. Eu vou aqui criar uma função funk v video service. E nesse video service aqui eu vou colocar encode. E como sempre eu vou terminar com um belo de um erro Caso dê algum problema, beleza? E agora pessoal que a gente tem que ficar ligado O parado é o seguinte Esse processo de encoding rola muito comando lá no Bento Muito comando mesmo Então a gente vai passar todos os parâmetros Daí a gente vai combinar esses parâmetros E executar o que a gente está querendo Então vamos organizar esses nossos parâmetros aqui, tá? E é isso que eu quero mostrar aqui para você. É algo bem específico da ferramenta do Bento que a gente vai chamar.

**[01:34]** Então eu vou colocar o seguinte, cmd args, os comandos dos args, é igual a um slice de string, tá? Basicamente é isso. Então vão ser várias strings aí que a gente vai trabalhar então eu vou fazer o seguinte, eu vou colocar aqui cmd args igual a append, eu vou sempre dar um append no cmd args eu vou appendando as paradas e aqui eu vou colocar os.getenv getenv vou chamar aquele bendito local storage path vou colocar barra mais aqui, e vou colocar aqui, v.video.id.frag, tá?

**[02:21]** Então deixa eu até fechar aqui porque vai ser bastante comando. Então essa aqui é a nossa ideia aqui O primeiro comando é eu tenho que achar qual é o arquivo que eu quero passar Legal? Então aqui a gente vai encodar o vídeo para o formato do mpeg- Então a entrada desse comando vai ser passar A gente vai rodar um comando chamado m4- e daí, o primeiro parâmetro que a gente tem que passar é qual é o vídeo. Legal? E daí a gente vai passar outros parâmetros aqui pra mim, deixa eu duplicando essas linhas, porque vai ficar muito fácil, muito coisa. Agora, um outro parâmetro interessante é esse aqui, ó, use segment timeline, Agora um outro parâmetro interessante é esse aqui, ó. Use Segment Timeline, tá?

**[03:08]** O que esse cara faz? Ele faz picar em diversos arquivinhos para que a gente não tenha que carregar tudo de uma vez, tá? Aqui eu vou duplicar também. Eu vou passar "-o", que é a output, aonde que ele vai salvar. Vai ser em os.getenv. Eu vou passar "-o", que é a output, onde que ele vai salvar. Vai ser in os.getenv. Vou até copiar daqui, tá, pessoal? localStoragePath, que vai ser para essa pasta. Lembra que a gente criou uma pasta aqui no nosso teste? Essa azulzinha é uma pasta, né? Então a gente criou essa pasta. Então ele vai jogar para essa pasta. Legal?

**[03:57]** Menos F. Qual é o camarada que a gente vai? Aí são alguns outros comandos tá? menos menos exec traço dir barra user local barra bin, é isso? m4 dash vamos ver where is m4- vamos ver where is m4 mas provavelmente é user local b ls barra user local bin mp4 então pode ser local bin local bin, acho que está o dito errado MP4 dash ou ele está buscando na pasta opt onde que eu salvei, eu tenho que lembrar onde que eu salvei o bendito.

**[05:25]** Aqui, evento for, barra bin, mp for, dash. Esse é o caminho que eu tenho que colocar. Pensou que ia me enganar? Beleza. E agora aqui eu vou passar qual que é o comando. O comando vai ser o seguinte. exec. command E aqui eu vou passar mp for dash e os argumentos. semidear. Então quando ele rodar os argumentos. Semi-ideais. Então quando ele rodar esses argumentos aqui, simplesmente a parada vai rolar.

**[06:12]** Passar os pontinhos pra ele pegar tudo aquilo e combinar num único comando. Beleza? E agora simplesmente eu vou fazer o que eu fiz da outra vez. Output Output Mariscoçando, galera. I'm so sorry. Error é igual a cmd.combine up output. Então eu vou conseguir pegar a output dessa parada. If error for diferente de new return error ifError for diferente de new, returnError, e aqui eu vou dar aquele printOutput que eu criei, e returnNew, legal? Essa que é a ideia, vamos ver se essa parada funciona, e para isso eu vou lá naquele meu teste e vou fazer o seguinte erro é igual a vídeo serve ponto em code e aqui tem que ser erro igual a mim legal vamos rodar a parada agora aqui pra gente, pra ver se vai funcionar.

**[07:26]** Vou ao teste. Passou o meu teste. Deixa eu dar uma olhada na pasta TMP. Agora eu tenho que... o certo seria eu apagar essa pasta TMP, né? Eu acho que é nessa pasta 9.3. Aqui, ó, estão os arquivos pequenininhos, todos picadinhos aqui que a gente estava trabalhando. avc1 Ó, todos os pedacinhos do nosso vídeo que a gente acabou de encodar, galera. Então, tá funcionando mais uma parte, já foi pro saco e depois disso a gente só vai implementar um método finish. Vamos implementar isso agora, porque daí a gente já resolve, esse vídeo fica um pouco longo, mas a gente já passa por cima dessa parada aqui para a gente.

**[08:16]** Então vamos fazer o seguinte, eu vou colocar aqui encode, tá? eu tenho um encode aqui, deixa eu fechar e eu vou criar um método chamado de a v video service finish error esse finish aqui ele vai apagar todas as paradas, tá? ele vai apagar os arquivos que ele gerou, ele vai fazer um monte de coisa, então eu vou colocar o seguinte error dois pontos igual a os.remove legal? Ele vai pagar os arquivos que ele gerou, ele vai fazer um monte de coisa. Então eu vou colocar o seguinte. Error dois pontos igual a os.remove. Legal? E aqui eu vou colocar toda aquela parada de novo. os.getenvy, local storage path, barra. Depois seria legal criar uma constante, né?

**[09:02]** Alguma coisa assim, pessoal. Barra v ponto vídeo ponto id barra ponto mp4. Legal? Então eu vou querer remover esse camarada, eu vou colocar if error, foi diferente de new, o que eu vou fazer? Eu vou dar um return error aqui pra mim e eu também vou querer um log aqui também log.println eu vou colocar error removing mp4 .v.video .id.mp4 Então eu pego esse logzinho aqui, caso a gente tenha esse problema.

**[09:55]** Aonde mais que a gente quer remover? A gente quer remover o arquivo frag, né? Então eu vou... Sei que o frag tá aqui. Sei que o frag tá aqui. aqui então foi pro saco e o que mais que a gente quer remover a gente quer remover o diretório inteiro né então aqui é o caminho do diretório e aqui é remove all tá é o comando aqui eu vou matar todo mundo aqui e já era legal aí eu vou colocar aqui um blog.com.br e n eu vou colocar faios have been remove it e filas não.

**[10:47]** Files have been removed. E aqui eu vou colocar v.video.id. Beleza? Então a gente deu um finish. E agora a gente vai pro nosso teste. E aqui a gente vai rodar vídeo.finish. Legal? E agora eu vou fazer uma parada um pouco diferente, tá, pessoal? Somente para não gerar confusão. A ls barra tmp. Eu vou fazer rm menos f barra tmp asterisco ponto mp4. Asterisco ponto frag. ls barra tmp isso aí rm menos rf barra tmp 8c alguma coisa aqui pra mim. PS barra TMP.

**[11:46]** Tá aqui. Zeradinho pra gente, pessoal. E agora eu vou rodar meus testes, tá? Então vou dar um go test. No final das contas, não é pra dar erro e a pasta tem que estar vazia, tá? Então vamos rodar aqui. Video service. Ele já achou um erro aqui, pessoal. Ah, eu não tô retornando nada, né? Return new aqui para mim. Como é bom testar, né, galera? Vou rodar aqui, testando, está baixando e etc. Aparentemente não deu erro, não tem que ter nada nessa pasta. Perfeito, pessoal. Então, o nosso vídeo, o nosso vídeo service, ele já tá fazendo o que era pra ele fazer. Baixa o vídeo, fragmenta o vídeo, encode o vídeo e remove todos os temporários naquele processo que a gente tava precisando.

**[12:38]** Beleza? Agora, o que a gente vai fazer é partir pro próximo passo, que é fazer o upload desses milhares de arquivinhos que são gerados, essas centenas de arquivinhos que são gerados, lá para o servidor, lá para o Google Cloud Storage. E a partir de agora, o bicho vai começar a pegar. Está preparado? Então, bora!

---

← [Testando download e fragmentação](../m06-servico-de-video/f333-m06-a05-testando-download-e-fragmentacao.md) · [Introdução ao upload manager](../m07-upload-manager/f333-m07-a01-introducao-ao-upload-manager.md) →
