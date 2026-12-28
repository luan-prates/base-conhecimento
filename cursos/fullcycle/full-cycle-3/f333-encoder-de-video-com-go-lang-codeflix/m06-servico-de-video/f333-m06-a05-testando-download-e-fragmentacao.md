---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Serviço de vídeo"
aula: 5
titulo: "Testando download e fragmentação"
duracao: "11:41"
status: transcrita
conteudo_id: 6215
video_id: "072912b5-2763-47c1-871c-ce6f07325bff"
temas: []
---

# Testando download e fragmentação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Serviço de vídeo](f333-m06-servico-de-video.md)

← [Fragmentando vídeo](../m06-servico-de-video/f333-m06-a04-fragmentando-video.md) · [Encodando vídeo](../m06-servico-de-video/f333-m06-a06-encodando-video.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Vamos dar uma testada e uma boa brincada aqui com o nosso vídeo, somente para garantir que a parada está tudo funcionando. Então o que eu vou fazer? Eu vou chegar aqui na minha pasta Application, eu vou aqui na minha pasta Services e eu vou criar um vídeo service test, tá? Esse vídeo service test, tá, pessoal? De cara, somente para você saber, não é um teste unitário. A gente, de fato, vai testar o download da parada. Então, o que eu vou fazer? Eu vou fazer o seguinte. Eu vou precisar fazer algumas paradas né eu vou eu vou precisar criar um vídeo é um repositório para eu conseguir configurar o meu certo então vou fazer o seguinte eu vou criar uma função.

**[01:09]** Eu vou chamar essa função de prepare, aqui por enquanto. Nessa função, o que eu vou fazer? Eu vou criar um vídeo. Nessa função o que eu vou fazer? Eu vou criar um vídeo. Então vamos aproveitar aqui para chegar no nosso repositório do teste para eu copiar um pouco de código que eu tenho. Então eu vou precisar criar um vídeo e vou precisar criar um repositório. Bom que está tudo aqui. Então eu vou chegar aqui nesse meu camarada, vídeo service test, vou colar esse camarada aqui. Então eu estou criando um domínio aqui, um vídeo ID, o string e o path desse camarada vai ser esse cara aqui, pessoal.

**[02:00]** Vai chamar convite.mp4. Então se você for no Google Cloud Storage eu criei um bucket, tá o nome do bucket aqui, né, ele é aqui chamado Code Education Test e eu criei aqui convite.mp4 legal? então o que vai acontecer aqui nesse momento? eu vou chamar esse cara aqui de convite.mp4 e vou chamar esse cara aqui de convite com MP4 e vou configurar aqui o meu repositório e nesse caso uma vez que eu fizer essa parada aqui para mim eu quero esses caras aqui então eu quero retornar um vídeo e o meu vídeo repository um vídeo repository DB Então toda vez que eu fizer isso, eu vou dar um return no meu vídeo e no meu repo.

**[03:15]** Legal? E aqui esse vídeo provavelmente... Ele trabalha dessa forma. Fechou? Então agora, meu povo, vamos lá, a gente tem aqui essa minha função prepare, e toda vez que eu tenho essa minha função, eu consigo pegar um novo vídeo e um repositório aqui pra eu conseguir trabalhar, fechou? Agora, então vamos brincar, agora que eu tenho um vídeo repositório, eu vou fazer o seguinte. Func, teste, download, tá? Então, vamos testar essa parada aqui no download aqui pra gente. E aqui eu só quero saber, na realidade, se eu consegui fazer o download da parada, tá?

**[04:01]** Então, como que a gente faz o download? Não sei se vocês lembram como a gente configurou Mas a gente tem um video service A gente tem que falar que esse video service Ele tem um video e um video repositório E a gente tem um new video service aqui pra gente Então vamos lá Eu vou falar que vídeo serve sim é igual a anil vídeo serve sim aqui pra mim e agora eu vou falar que vídeo serve sim Opa. Vídeo. Service. Ponto. O que tá acontecendo, gente?

**[04:55]** Deixa eu só dar uma olhada aqui. Vídeo. Service. Blá, blá, blá, blá, blá, blá. Dois pontos igual, né, bonitão? Beleza. Ponto vídeo. E aqui eu vou falar aqui. Vídeo, vírgula, repo é igual a prepare. Legal? Então aqui eu vou fazer o seguinte. Vídeo service ponto vídeo, aqui é igual a vídeo. Vídeo service ponto vídeo repository é igual a rep. Então aqui eu já tenho meu video service bonitão. E agora em tese eu quero fazer o download dessa parada. Então em tese se eu colocar assim ó. Download 2 pontos igual. Tá? A video service.download e aqui eu tenho que passar o meu bucket name. O meu bucket e aqui eu tenho que passar o meu bucket name.

**[05:48]** O meu bucket name aqui, se você for aqui em navegar, aqui ele tem vários buckets que ele cria, o bucket que eu estou é no code-education-test, que é esse cara aqui. Então eu vou colocar aqui code-education-test, aonde eu vou trabalhar com esse meu bucket, e em tese eu vou conseguir trabalhar e ele não pode retornar erro aqui para mim. Cadê o meu teste aqui? Aqui. Então eu vou falar aqui, require.new.download. Eu posso até chamar isso aqui de error. Somente pra ficar mais claro pra ver se ele tá fazendo o download. Legal? Na hora que ele fizer o download, depois a gente pode conferir se ele salvou a parada do vídeo, tá?

**[06:38]** E a gente pode testar dessa forma, dando um ID fixo pra ele depois. Mas a parada vai ser o seguinte. Vamos lá. Vamos rodar os nossos testes. forma dando um ID fixo pra ele depois. Mas a parada vai ser o seguinte, vamos lá, vamos rodar os nossos testes e a gente vai ter um erro, você vai entender o porquê que a gente vai ter um erro. A gente não setou a nossa variável de ambiente que a gente queria. Vamos fazer isso já. Para isso, eu vou criar uma função aqui. Um init. E nessa função init, eu vou chamar aqui para a gente um camarada chamado de dotenv. O que esse dotenv faz no sinal das contas? Esse dotenvv ele pega aquele ponto env aqui e transforma nas nossas variáveis de ambiente. Deixa eu colocar esse camarada aqui, vou importar o .env e eu vou colocar ele aqui. Então eu vou colocar assim error dois pontos igual go.env é isso?

**[07:43]** go.env .load go.env .load aqui é isso aí e aqui eu vou fazer aquela mágica, if error for diferente de new, o que que eu vou fazer log.fatalf errorloading.env file legal? então com isso a gente já tem que ter lido a nossa variável de ambiente e a gente tem aqui o local storage path maravilha? então vamos botar essa parada pra rodar aqui, deixa eu fechar esse monte de arquivo Porque está me incomodando Toda hora me perco Eu vou dar aqui no meu terminal Novamente, limpinho Vou rodar o meu GoTest Ele vai rodar a parada Mas deu um erro no nosso teste Que ele deu aqui Error loading env file Por que que deu esse erro aqui?

**[08:44]** É muito claro. A gente tá rodando o teste nessa pasta, e o meu .env tá aqui. Então eu tenho que descer dois níveis. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e vamos ver se essa parada está rolando. Então vou colocar aqui, Go Test, e rodou aqui, conseguiu rodar o meu teste aqui rolando. Agora vamos ver se realmente ele baixou o arquivo aqui para a gente. Primeira coisa para a gente ver é, vou dar um ls barra tmp, e você vai ver aqui, que o meu arquivo mp4,4 foi realmente baixado aqui para mim. Então de fato funcionou a parada pessoal.

**[09:35]** A gente conseguiu baixar um arquivo do GCP. Vamos ver se o tamanho desse arquivo está igual. LN, LS, menos lá. Exatamente. Tem 36 MB que nem tinha o outro. Então a gente conseguiu fazer esse primeiro teste em relação a essa parada aqui Agora a gente tem que testar a fragmentação, certo? Então eu vou fazer o seguinte A fragmentação, ela também não é muito difícil, tá? Por quê? Eu vou continuar e vou fazer tudo nesse processo de teste, tá? O que eu vou fazer aqui é basicamente eu vou colocar error é igual a videoService.fragment legal?

**[10:23]** E eu vou falar que o null tem que retornar null, legal? Então isso é uma forma de a gente ver. Depois a gente pode até implementar melhor o teste e dar uma olhada lá na pasta para ver se existe o arquivo .frag para ver se realmente ele fez o download. Vamos rodar isso aqui primeiro agora aqui. Vou rodar o teste. rodar isso aqui primeiro agora aqui, vou rodar o teste e passou a parada o meu teste e pode ver que ele demorou um pouquinho mais, vamos dar uma olhada lá no diretório, ele criou aqui realmente um arquivo .frag aqui para mim e também criou aquela pasta que provavelmente a gente vai utilizar para trabalhar depois legal então tá aqui os arquivos na pasta temporária aonde a gente conseguiu trabalhar o mp4.fr ea pasta então realmente os meus testes estão funcionando meu pessoal então dá pra gente continuar implementando mais coisas até que vai chegar o momento que a gente vai implementar todo o processo ali de conversão de um vídeo.

**[11:31]** Beleza? Um grande abraço e até o nosso próximo vídeo.

---

← [Fragmentando vídeo](../m06-servico-de-video/f333-m06-a04-fragmentando-video.md) · [Encodando vídeo](../m06-servico-de-video/f333-m06-a06-encodando-video.md) →
