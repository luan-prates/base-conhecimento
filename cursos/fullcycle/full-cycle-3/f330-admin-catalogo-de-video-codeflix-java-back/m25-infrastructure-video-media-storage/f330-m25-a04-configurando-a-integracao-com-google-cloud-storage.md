---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure video media storage"
aula: 4
titulo: "Configurando a integração com google cloud storage"
duracao: "12:57"
status: parcial
conteudo_id: 9998
video_id: "c407d3be-9196-437c-98c7-604b2ab2078c"
temas: []
---

# Configurando a integração com google cloud storage

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure video media storage](f330-m25-infrastructure-video-media-storage.md)

← [Incluindo a biblioteca do google cloud storage ao projeto](../m25-infrastructure-video-media-storage/f330-m25-a03-incluindo-a-biblioteca-do-google-cloud-storage-ao.md) · [Criando a facade storage service](../m25-infrastructure-video-media-storage/f330-m25-a05-criando-a-facade-storage-service.md) →

## Transcrição

> A legenda da plataforma termina em 10:50 de 12:57. O restante está pendente.

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na hora de hoje a gente vai terminar as configurações dos bins que a gente vai usar para se conectar com o storage do Google e revisar o que a gente fez também, né, pra caso você não entendeu muito bem, agora é a hora. Então, abrindo aqui a linha de project, né, temos aqui nossos sub-módulos dentro de infraestrutura, no package principal a gente criou dois arquivinhos de properties e criamos também uma classe de configuração que, no momento, só está configurando o property. Ponto 1, que eu vou explicar aqui agora, mas eu também vou explicar quando fizeram o outro exemplo, tá, mas neste exemplo daqui eu coloquei o configuration com properties na declaração do bin desta forma aqui, tá, ou seja, eu configurei qual a property que será feita o bind na hora de declarar e instanciar o bin.

**[01:06]** Uma outra maneira de fazer isso é colocar este cara aqui direto aqui dentro. Então, eu posso colocar ele aqui, colocar arroba component e aí eu nem precisaria declarar esse cara aqui, por exemplo, que ele vai estar declarado direto aqui na classe. É possível fazer isso também, e aí tem os trade-offs, né, fazer aqui direto na classe tem uma vantagem de que, ao entrar na classe de properties, fica mais claro o que é feito o bind, né, mas tem a desvantagem que essa classe fica 100% acoplada àquele bind. Então, se eu quiser, por exemplo, conectar com duas contas diferentes da Google Cloud, eu precisaria duplicar essa classe e colocar um outro nome, o que não é muito legal.

**[01:58]** Então, para estes casos, onde existe a possibilidade de eu ter um segundo cara, eu prefiro já deixar desta maneira. Enfim, bom, dando continuidade então aqui, o que a gente precisa fazer agora para se conectar com o storage? Primeiro de tudo, a gente precisa definir, ou melhor, configurar um bind que vai expor credentials, que vai expor essa classe aqui do Google, que é com.google.alphcredentials. Então, vamos declarar ela aqui, e aí ela vai receber como parâmetro o Google Cloud Properties, que é para que a gente possa utilizá-lo na hora de instanciar as credentials, porque a gente vai precisar das credentials que a gente configurou lá no nosso YAML, né?

**[02:54]** Lembra rapidamente aqui, configuramos aqui as credentials no YAML, que está vendo sobre Environment Variables, e esse cara está vendo como um id, esse cara está vendo como uma base64 do arquivo em JSON, exatamente. Então, isso aqui, galera, é de suma importância que vocês coloquem em variáveis de ambiente, e não deixe aqui hardcodes no projeto, né? Respeitando aí também um pouquinho do que o Hiroko compartilhou de boas práticas lá no 12-Factor Apps. Então, voltando aqui, agora como é que a gente vai declarar? Bom, se a gente vier em properties.getCredentials, aqui a gente tem o nosso arquivo de credenciais, só que ele está em base64, então a gente tem que desconverter de base64.getDecoder.decode.

**[03:46]** Beleza, então, finalvar, deixa eu colapsar aqui pra gente focar no centro da tela, finalvar, jsonContent. Beleza, então aqui a gente já tem o arquivinho em JSON. Agora, a gente vai usar um cara chamado google.credentials.fromString, e aí vamos passar new ByteArray.inputString, passando o jsonContent aqui. Ah tá, ele está dentro de um, ele lança um IOException, então a gente tem que, a gente precisa ficar esperto com isso, e aí o que a gente pode fazer é isso aqui, try, vamos colocar esse cara no try with resources, então finalvar byteArray.inputString.

**[04:53]** Ah tá, agora a gente vai lidar com o IOException, e a gente vai passar esse cara aqui pra dentro e vamos retornar ele aqui. Se der algum tipo de exception, a gente vai encapsular numa runtime e vamos lançar também. Daí o bin vai falhar a criação e o contexto do Spring não vai subir, a aplicação não vai subir. Pronto, declaramos como um bin também, agora a gente tem acesso às credenciais que vamos usar pra se conectar ao Google Cloud Storage. Agora, por último, vamos declarar de fato o Storage, essa classe aqui, Storage do Google, que é justamente o Storage, é a classe que a gente vai usar pra manipular os itens do bucket, e aí a gente vai injetar aqui, credentials, vamos precisar usar, que a gente acabou de criar lá em cima, Google Cloud Properties, GCP Properties, e também o Google Storage Properties. E aí finalzada aqui, pra não perder o costume. Bom, já vamos colocar o costume aqui em cima, porque ele vai ser um bin que a gente vai utilizar. E aqui, galera, prestem bastante atenção, porque aqui começa a ter umas coisas um pouquinho mais baixo de nível, que é fundamental que vocês iluminem também. Pra quem tá vindo pela primeira

**[06:36]** vez, ver algo do gênero, se ficar com dúvida, não hesite em perguntar lá na plataforma. Então, vamos lá. Primeiro de tudo, a gente vai declarar o artefato final, que é o Storage. Então, StorageOptions.NewBuilder.Build, aí aqui a gente tem as options, então aqui seria Options, vai inovar, Options, e aí a gente vai chamar este dito cujo chamado GetService, e esse GetService, ele vai ser de fato o produto final que a gente quer utilizar.

**[07:25]** Beleza. No Options, a gente vai setar alguns caras importantes, como por exemplo o SetCredentials. O SetCredentials aqui, ele vai ler o arquivo de credenciais, se for um ServiceAccountCredentials, ele vai até pegar o ProjectID aqui, e se a gente for dar uma olhada aqui nele, ele tá gerando um ServiceAccount. Ele gera um ServiceAccount que foi o que a gente passou pra ele, como um arquivo. Então, como ele já gera um ServiceAccount, de fato, a gente não precisa desse cara pra setar o ProjectID, já vai vir no arquivo JSON. Então a gente não precisa dele. Depois disso, a gente quer configurar quem? A gente vai configurar o TransportOptions, e depois a gente vai configurar o RetrySettings. Então, a gente vai configurar estes dois caras. Vamos começar com o Transport. Então, FinalVar, TransportOptions, igual a HTTPTransportOptions.NewBuilder.Build. Esse cara vamos passar aqui pra baixo, e aí já vamos instanciar também o FinalVarRetrySettings, igual a RetrySettings.NewBuilder.Build, e vamos passar aqui pra baixo. Configurações de Transport. Quem que a gente vai setar aqui?

**[09:08]** Bom, setConnectTimeoutStorageProperties.ConnectTimeout, setReadTimeoutStorageProperties.GetReadTimeout. Aqui agora no Retry, InitialRetryDelayStorageProperties.GetRetryDelay mesmo. Ele tá como que tipo aqui. Ah tá, é um Duration. Então, Duration.milis, passando esse cara. Agora, setMaxRetryDelayDuration.of milis, passando esse cara. setMaxAttemptStorageProperties.GetMaxAttempts. E esse aqui é GetMaxRetryDelay.

**[10:06]** E aí, por último, setRetryDelayMultiplierStorageProperties.GetRetryMultiplier. Vamos ver aqui se todos eles foram usados. Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get, Get,

---

← [Incluindo a biblioteca do google cloud storage ao projeto](../m25-infrastructure-video-media-storage/f330-m25-a03-incluindo-a-biblioteca-do-google-cloud-storage-ao.md) · [Criando a facade storage service](../m25-infrastructure-video-media-storage/f330-m25-a05-criando-a-facade-storage-service.md) →
