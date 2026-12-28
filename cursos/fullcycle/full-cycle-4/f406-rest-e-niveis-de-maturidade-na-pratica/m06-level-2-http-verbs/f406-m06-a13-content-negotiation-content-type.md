---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 2 - HTTP Verbs"
aula: 13
titulo: "Content negotiation - Content-Type"
duracao: "09:22"
status: transcrita
conteudo_id: 14805
video_id: "1fab6280-fdd1-4e6b-a68f-7aff1c45423b"
temas: []
---

# Content negotiation - Content-Type

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 2 - HTTP Verbs](f406-m06-level-2-http-verbs.md)

← [Status code 500](../m06-level-2-http-verbs/f406-m06-a12-status-code-500.md) · [Content negotiation - Accept](../m06-level-2-http-verbs/f406-m06-a14-content-negotiation-accept.md) →

## Transcrição

**[00:00]** Salve Deus, beleza? Continua a nossa saga aqui no nosso curso de REST. Agora vamos para a parte de Content Negotiation. A gente vem falando aqui que esse nível 2 é uma baita de uma responsabilidade, porque nesse momento agora, a sua API REST já tem que saber negociar conteúdo. Então, vamos ver isso aqui na prática com a nossa API. Então vamos ver isso aqui na prática com a nossa API. Toda vez que nós estamos fazendo uma chamada, independente de qual seja o verbo, e é passado aqui um content type, no caso do get a gente não está passando, mas estou passando aqui um content type, significa que eu estou dizendo para a API qual é o formato de mídia que eu estou enviando para que ele faça o processamento.

**[00:48]** Então, o content type é definido ali pelo cliente no momento da requisição. Então, nós estamos utilizando o JSON, mas se eu quisesse utilizar um XML, eu passaria aqui dessa forma também. aqui dessa forma também. Então, a nossa API precisa saber a negociar esses conteúdos através dos medias types. Muitas APIs não só trabalham com JSON, elas trabalham com XML, trabalham com form URL encoded, para permitir que clientes diferentes, às vezes você tem um cliente que é mais antigo ali, já está formado, você não vai trabalhar com o JSON nele, a sua API tem que permitir que ele envie o form URL encoded. Então, a gente faz isso no content type, os headers fazem o nosso vocabulário ser muito mais diverso.

**[01:46]** Então, vamos supor aqui um cenário em que a gente queira trabalhar com esse form url encoded também. Então, eu vou chegar aqui no meu app.ts, junto aqui com esse JSON, eu vou colocar assim, o app use express, parece até que o Copilot adivinha a minha mente. Vou usar esse url encoded extended igual a true. O que isso aqui significa? Estou adicionando esse suporte para que quando ele pega esse conteúdo de forma URL encoded, ele consiga fazer essa codificação para mim, porque senão na hora que eu pego, por exemplo aqui um post de um produto, a gente já pega direto aqui do Bory já pega o mastigadinho significa que ele pegou o JSON e fez a conversão então ele tem que saber também como que ele vai converter esse formato, beleza então vamos lá isso vai servir pra toda a nossa aplicação vamos rodar ela aqui e vamos tentar fazer aqui a criação de um customer. O meu customer continua sendo criado.

**[02:48]** Mas agora eu consigo fazer aqui a criação desse customer. Deixa eu copiar ele. Vou fazer uma cópia aqui. Vou colocar um comentário conforme URL encoded. Certo? Então, aqui o nosso content type é diferente. Application, x www form URL encoded. Ele é bem grandão dessa forma aqui. E esse formato é o formato que normalmente os formulários lá do HTML trabalham. Muitas vezes a gente não se toca disso, né? Então, como que a gente envia as informações? Esse formato é o formato que normalmente os formulários lá do HTML trabalham. Muitas vezes a gente não se toca disso, né? Então, como que a gente envia as informações? É como se eu estivesse fazendo uma carry string de uma URL. Então, eu coloco o nome é igual a John Doe.

**[03:42]** Coloco o i e vou fazendo, né? Então, vamos pegar aqui o e-mail, é igual ao e-mail tal, aí coloca o ipassword, é igual ao password que a gente está passando, e aí resta, acho que ele já pegou o restante aqui para mim, beleza. Então, tiro aqui. É sempre de uma linha, porque é assim que a gente forma o HTML mesmo. Eu tenho que ter um espaço dos headers aqui e do BORI em uma linha. Então, eu vou enviar esse conteúdo. Deixa eu só salvar de novo para ele não dar um erro, para ele resetar o banco de dados. Então, vamos lá. Está aqui o meu address, né? Que ele ficou totalmente estranho aqui.

**[04:36]** O que eu acabo fazendo de errado? Será que foi por conta desse espaço aqui? Aqui. Salvar e enviar de novo. Será que foi por conta desse espaço aqui? Salvar e enviar de novo. Ele está colocando content type com name e etc. Ah, já sei porque não é isso não. Achei que era um espaço aqui porque eu preciso sempre colocar essas três hashtags aqui. Agora vai dar certinho. Vou só salvar novamente,za. Salvei. E pronto. Eu tenho o mesmo resultado do que eu tinha antes. Agora ele vai dar aquele erro aqui de conflito. Então eu consigo agora informar a API. Olha, processa através desse tipo de mídia. Então eu posso enviar qualquer coisa informando aqui no content type.

**[05:24]** Mas vamos supor... Deixa eu copiar isso aqui novamente. Vamos supor que eu vá enviar aqui um XML. E aí, obviamente, eu não vou colocar um XML válido aqui, mas só como exemplo. Se eu colocar um XML e fazer um envio desse aqui, o que ele vai acabar fazendo? Retornando as validações. Então, ele acabou interpretando o meu content type aqui e acabou chegando lá no meu endereço. Eu devo saber negociar o conteúdo também na hora de avaliar o que está disponível ou não. No caso aqui do Express ele não faz essa validação. Normalmente o framework que você trabalha com o framework que conhece da sua linguagem acaba fazendo esses tipos de validação. Mas eu quero mostrar como que funcionaria para que a gente tivesse uma validação em mas eu quero mostrar como que funcionaria para que a gente tivesse uma validação em torno disso. Eu vou colocar logo abaixo, aqui eu já tenho esse código implementado, para a gente poder ganhar um pouquinho mais de tempo, vai ser mais um midware, né? Um midware, ele vai passando a execução para o outro, para o outro chegar na rota e depois pode executar vários, igual a gente está fazendo aqui, né? Nós temos esses middlers que estão sendo executados antes das rotas. Então, essa ordem aqui importa, a autenticação é executada antes e depois.

**[06:54]** As rotas vão ser chamadas e depois vem os pós-middlers, que são esse aqui de tratamento de erro, aquele lá do resultado. Então, esse middler aqui vai executar antes de chegar lá nas nossas rotas. E ele vai fazer uma validação do media type, para a gente poder fazer a nossa negociação de conteúdo. Então primeiro eu verifico se eu não tenho content type. Beleza, assim que a gente verifica aqui com o express, você pode colocar no minúsculo headers, na verdade vai ser um objeto com os valores, caso contrário continua o processamento. headers na verdade vai ser um objeto com os valores, caso contrário continua o processamento. Mas aí eu coloquei aqui quais são os headers que nós aceitamos como conteúdo. Então, application.json e o form.url.encoded. Então eu verifico se o content type não está presente, o status code seria o 415, que é o unsupported media type. E aí eu tô falando aqui que eu poderia até pegar essa variávelzinha, interpolar ela aqui, enfim.

**[07:52]** Caso contrário, eu continuo aqui o conteúdo com o next, né. Então agora, o que vai acontecer? Quando eu fizer essa chamada, ele vai retornar um erro para mim. Ah, e se eu mudar isso aqui para JSON e passar um XML ali? Aí vai dar um erro. Na hora que ele foi fazer a interpolação aqui por conta do Content Type. Então, olha só como a API agora já está em um outro nível de comunicação. Ela faz validações de mídias que estão sendo recebidas, e as vezes a gente pode desprezar ou menosprezar, isso aqui não é importante você receber JSON, as vezes clientes podem estar se comunicando de maneira incorreta eles não perceberam que o conteúdo não está ok, o media aqui do content type também está incorreto, tudo isso aqui melhora o vocábulo da sua API.

**[08:49]** O objetivo do REST é justamente usar headers, status codes, verbos, URIs, para a gente poder formar uma comunicação mais uniforme, que é isso que a gente tem feito aqui o tempo inteiro. Então, muito legal essa parte de poder negociar os conteúdos. Na próxima aula, nós vamos trabalhar com o Acept, que é uma outra forma da gente negociar conteúdo também. Então, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Status code 500](../m06-level-2-http-verbs/f406-m06-a12-status-code-500.md) · [Content negotiation - Accept](../m06-level-2-http-verbs/f406-m06-a14-content-negotiation-accept.md) →
